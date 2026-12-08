import React, { useCallback, useEffect, useMemo, useState } from 'react';
import {
  BookOpen,
  Calendar,
  Clock,
  Award,
  Eye,
  EyeOff,
  Flame,
  Repeat,
  Search,
  MapPin,
  CheckCircle2,
  ChevronRight,
  Info,
  Loader2,
  Star,
} from 'lucide-react';
import { SUBJECTS, SUBJECT_MAP, subjectFromPyqId } from '../data/subjects';
import { PYQ_YEARS, type PyqPaper, type PyqYear, type SubjectId } from '../types/pyq';
import { usePyq } from '../lib/pyq';
import { useSettings } from '../lib/settings';
import { useProgress } from '../lib/progress';
import { normalizeSearch } from '../lib/storage';
import { fmtNum } from '../data/i18n';
import type { Nav } from '../lib/nav';
import { PyqQuestionCard } from './PyqQuestionCard';
import { LazyMount } from './LazyMount';
import { MathText } from './MathText';

interface Props {
  subjectId: SubjectId;
  year: PyqYear;
  targetId: string | null;
  clearTarget: () => void;
  onSelectSubject: (s: SubjectId) => void;
  onSelectYear: (y: PyqYear) => void;
  nav: Nav;
}

type Mode = 'paper' | 'trends';
type FilterMode = 'all' | 'mcq' | 'visual' | 'mustdo' | 'unmastered' | 'starred';

export const PyqView: React.FC<Props> = ({
  subjectId,
  year,
  targetId,
  clearTarget,
  onSelectSubject,
  onSelectYear,
  nav,
}) => {
  const { index, indexLoading, ensureIndex, loadPaper, getCachedPaper, loadingKey, summaryMap, subjectQuestionCount } = usePyq();
  const { settings, update, tr } = useSettings();
  const { state } = useProgress();
  const lang = settings.lang;
  const n = (v: number | string) => fmtNum(v, lang);

  const subject = SUBJECT_MAP[subjectId];
  const [mode, setMode] = useState<Mode>('paper');
  const [groupFilter, setGroupFilter] = useState<string>('ALL');
  const [quickFilter, setQuickFilter] = useState<FilterMode>('all');
  const [localSearch, setLocalSearch] = useState('');
  const [paper, setPaper] = useState<PyqPaper | null>(() => getCachedPaper(subjectId, year) ?? null);
  const [mcqScore, setMcqScore] = useState<Record<string, boolean>>({});
  const [highlightedId, setHighlightedId] = useState<string | null>(null);

  // Reset subject-specific filters cleanly when switching subjects
  useEffect(() => {
    setQuickFilter('all');
    setLocalSearch('');
  }, [subjectId]);

  // Load selected paper lazily
  useEffect(() => {
    let alive = true;
    const cached = getCachedPaper(subjectId, year);
    if (cached) {
      setPaper(cached);
    } else {
      setPaper(null);
      loadPaper(subjectId, year).then((p) => {
        if (alive) setPaper(p);
      });
    }
    setGroupFilter('ALL');
    setMcqScore({});
    return () => {
      alive = false;
    };
  }, [subjectId, year, getCachedPaper, loadPaper]);

  // Scroll cleanly to targetId if navigated from Search / Revision / Trends
  useEffect(() => {
    if (!targetId || !paper) return;
    const exists = paper.questions.some((q) => q.id === targetId);
    if (!exists) return;
    setMode('paper');
    setGroupFilter('ALL');
    setQuickFilter('all');
    setLocalSearch('');
    setHighlightedId(targetId);
    const t1 = window.setTimeout(() => {
      document.getElementById(targetId)?.scrollIntoView({ behavior: 'smooth', block: 'center' });
    }, 120);
    const t2 = window.setTimeout(() => {
      setHighlightedId(null);
      clearTarget();
    }, 3500);
    return () => {
      window.clearTimeout(t1);
      window.clearTimeout(t2);
    };
  }, [targetId, paper, clearTarget]);

  const handleMcqAttempt = useCallback((id: string, correct: boolean) => {
    setMcqScore((prev) => ({ ...prev, [id]: correct }));
  }, []);

  // Lazy-load PYQ cross-year index when user switches to Trends mode
  useEffect(() => {
    if (mode === 'trends') ensureIndex();
  }, [mode, ensureIndex]);

  // Per-subject mastery counts computed directly from O(userProgress) + manifest totals
  const subjectMastery = useMemo(() => {
    const map = new Map<SubjectId, { total: number; mastered: number }>();
    for (const s of SUBJECTS) map.set(s.id, { total: subjectQuestionCount(s.id), mastered: 0 });
    for (const [id, p] of Object.entries(state.q)) {
      if (p?.s !== 'mastered') continue;
      const sid = subjectFromPyqId(id);
      if (!sid) continue;
      const cur = map.get(sid);
      if (cur) cur.mastered++;
    }
    return map;
  }, [subjectQuestionCount, state.q]);

  // Filtered questions inside active paper
  const filteredQuestions = useMemo(() => {
    if (!paper) return [];
    const qNorm = normalizeSearch(localSearch.trim());
    return paper.questions.filter((q) => {
      if (groupFilter !== 'ALL' && q.group !== groupFilter) return false;
      if (quickFilter === 'mcq' && q.type !== 'mcq') return false;
      if (quickFilter === 'visual' && !q.diagram && q.type !== 'map' && q.type !== 'diagram') return false;
      if (quickFilter === 'mustdo' && q.importanceTier !== 'Must-Do Board Classic') return false;
      if (quickFilter === 'unmastered' && state.q[q.id]?.s === 'mastered') return false;
      if (quickFilter === 'starred' && !state.q[q.id]?.star) return false;
      if (qNorm.length >= 2) {
        const hay = normalizeSearch(`${q.qNo} ${q.topicBn} ${q.topicEn} ${q.questionBn} ${q.questionEn} ${q.answerBn} ${q.answerEn}`);
        return qNorm.split(/\s+/).every((term) => hay.includes(term));
      }
      return true;
    });
  }, [paper, groupFilter, quickFilter, localSearch, state.q]);

  // Cross-year repeated trends for active subject (2017-2026)
  const trendsData = useMemo(() => {
    const items = index.filter((e) => e.subjectId === subjectId);
    const topicMap = new Map<string, { topicBn: string; topicEn: string; years: Set<number>; count: number; topScore: number }>();
    for (const it of items) {
      const key = it.topicEn.toLowerCase();
      const cur = topicMap.get(key) ?? {
        topicBn: it.topicBn,
        topicEn: it.topicEn,
        years: new Set<number>(),
        count: 0,
        topScore: 0,
      };
      cur.years.add(it.year);
      cur.count++;
      cur.topScore = Math.max(cur.topScore, it.importanceScore);
      topicMap.set(key, cur);
    }
    const topTopics = Array.from(topicMap.values())
      .sort((a, b) => b.years.size - a.years.size || b.count - a.count)
      .slice(0, 12);

    const repeatedQs = items
      .filter((it) => (it.repeatedYears?.length ?? 0) >= 2 || it.importanceScore >= 90)
      .sort((a, b) => (b.repeatedYears?.length ?? 0) - (a.repeatedYears?.length ?? 0) || b.importanceScore - a.importanceScore || b.year - a.year)
      .slice(0, 60);

    return { topTopics, repeatedQs, totalCount: items.length };
  }, [index, subjectId]);

  const activeSummary = summaryMap.get(`${subjectId}:${year}`);
  const isLoading = loadingKey === `${subjectId}:${year}`;
  const mcqAttempted = Object.keys(mcqScore).length;
  const mcqCorrect = Object.values(mcqScore).filter(Boolean).length;
  const activeStats = subjectMastery.get(subjectId) ?? { total: 0, mastered: 0 };

  return (
    <div className="space-y-5 pb-4">
      {/* 7-Subject Horizontal Tablet Switcher */}
      <div className="flex gap-2 overflow-x-auto no-scrollbar -mx-1 px-1 pb-1" role="tablist" aria-label="Subjects">
        {SUBJECTS.map((s) => {
          const active = s.id === subjectId;
          const st = subjectMastery.get(s.id);
          return (
            <button
              key={s.id}
              type="button"
              role="tab"
              aria-selected={active}
              onClick={() => onSelectSubject(s.id)}
              className={`min-h-12 px-3.5 py-2 rounded-2xl border flex items-center gap-2.5 shrink-0 cursor-pointer transition ${
                active
                  ? 'border-transparent text-white shadow-sm'
                  : 'border-[var(--border-subtle)] bg-[var(--bg-surface)] text-[var(--ink-primary)] hover:border-[var(--border-strong)]'
              }`}
              style={active ? { backgroundColor: s.accentColor } : undefined}
            >
              <span
                className={`w-7 h-7 rounded-lg text-xs font-bold flex items-center justify-center shrink-0 ${
                  active ? 'bg-white/20 text-white' : 'text-white'
                }`}
                style={active ? undefined : { backgroundColor: s.accentColor }}
              >
                {s.badgeChar}
              </span>
              <div className="text-left leading-tight">
                <div className="text-sm font-bold">{lang === 'bn' ? s.shortBn : s.shortEn}</div>
                {st && st.total > 0 && (
                  <div className={`text-[10.5px] ${active ? 'text-white/85' : 'text-[var(--ink-muted)]'}`}>
                    {n(st.mastered)}/{n(st.total)}
                  </div>
                )}
              </div>
            </button>
          );
        })}
      </div>

      {/* Subject Hero Banner */}
      <section className="rounded-3xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] p-5 space-y-4">
        <div className="flex flex-wrap items-start justify-between gap-3">
          <div className="space-y-1 min-w-0 flex-1">
            <div className="flex flex-wrap items-center gap-2">
              <span
                className="px-2.5 py-0.5 rounded-full text-xs font-bold text-white"
                style={{ backgroundColor: subject.accentColor }}
              >
                {tr('WBBSE মাধ্যমিক PYQ · ২০১৭–২০২৬', 'WBBSE Madhyamik PYQs · 2017–2026')}
              </span>
              <span className="text-xs text-[var(--ink-muted)] flex items-center gap-1">
                <Clock className="w-3.5 h-3.5" />
                {lang === 'bn' ? subject.durationBn : subject.durationEn} · {n(subject.fullMarks)} {tr('নম্বর', 'Marks')}
              </span>
            </div>
            <h1 className="text-2xl sm:text-3xl font-bold text-[var(--ink-primary)]">
              {lang === 'bn' ? subject.nameBn : subject.nameEn}
            </h1>
            <p className="text-xs sm:text-sm text-[var(--ink-secondary)] leading-relaxed">
              {lang === 'bn' ? subject.paperPatternBn : subject.paperPatternEn}
            </p>
          </div>

          <div className="flex flex-wrap items-center gap-2">
            {subject.hasFullTextbook && (
              <button
                type="button"
                onClick={() => nav.openChapter(1)}
                className="h-11 px-4 rounded-xl border border-[var(--accent-vermilion)]/40 bg-[var(--accent-vermilion)]/10 text-[var(--accent-vermilion)] text-xs sm:text-sm font-bold flex items-center gap-1.5 cursor-pointer"
              >
                <BookOpen className="w-4 h-4" />
                {tr('সম্পূর্ণ গণিত বই (১.১–২৬.৪)', 'Full Math Book (1.1–26.4)')}
              </button>
            )}
            <button
              type="button"
              onClick={() => update({ quizMode: !settings.quizMode })}
              className={`h-11 px-4 rounded-xl text-xs sm:text-sm font-bold flex items-center gap-1.5 cursor-pointer border transition ${
                settings.quizMode
                  ? 'bg-[var(--accent-teal)] text-white border-transparent'
                  : 'bg-[var(--bg-surface-alt)] text-[var(--ink-primary)] border-[var(--border-subtle)]'
              }`}
            >
              {settings.quizMode ? <EyeOff className="w-4 h-4" /> : <Eye className="w-4 h-4" />}
              {settings.quizMode ? tr('কুইজ মোড চালু', 'Quiz Mode ON') : tr('কুইজ মোড', 'Quiz Mode')}
            </button>
          </div>
        </div>

        {/* Mode Switch + Year Pills */}
        <div className="space-y-2.5 pt-2 border-t border-[var(--border-subtle)]">
          <div className="flex flex-wrap items-center justify-between gap-2">
            <div className="inline-flex rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-surface-alt)] p-0.5">
              <button
                type="button"
                onClick={() => setMode('paper')}
                className={`h-10 px-3.5 rounded-lg text-xs sm:text-sm font-bold flex items-center gap-1.5 cursor-pointer transition ${
                  mode === 'paper' ? 'bg-[var(--bg-surface)] text-[var(--ink-primary)] shadow-xs' : 'text-[var(--ink-secondary)]'
                }`}
              >
                <Calendar className="w-4 h-4" />
                {tr('সাল অনুযায়ী প্রশ্নপত্র', 'Year Papers')}
              </button>
              <button
                type="button"
                onClick={() => setMode('trends')}
                className={`h-10 px-3.5 rounded-lg text-xs sm:text-sm font-bold flex items-center gap-1.5 cursor-pointer transition ${
                  mode === 'trends' ? 'bg-[var(--bg-surface)] text-[var(--ink-primary)] shadow-xs' : 'text-[var(--ink-secondary)]'
                }`}
              >
                <Repeat className="w-4 h-4 text-[var(--accent-gold)]" />
                {tr('বারবার আসা প্রশ্ন (২০১৭–২৬)', 'Repeated Trends')}
              </button>
            </div>

            <div className="text-xs font-semibold text-[var(--ink-muted)]">
              {tr('আয়ত্ত:', 'Mastered:')} <span className="text-[var(--accent-emerald)]">{n(activeStats.mastered)}</span>/{n(activeStats.total)}
            </div>
          </div>

          {mode === 'paper' && (
            <div className="flex items-center gap-1.5 overflow-x-auto no-scrollbar -mx-1 px-1 py-0.5">
              {PYQ_YEARS.map((y) => {
                const active = y === year;
                const sum = summaryMap.get(`${subjectId}:${y}`);
                return (
                  <React.Fragment key={y}>
                    <button
                      type="button"
                      onClick={() => onSelectYear(y)}
                      className={`h-11 px-3.5 rounded-xl text-sm font-bold flex items-center gap-1.5 shrink-0 cursor-pointer border transition ${
                        active
                          ? 'text-white border-transparent shadow-xs'
                          : 'bg-[var(--bg-canvas)] text-[var(--ink-primary)] border-[var(--border-subtle)] hover:border-[var(--border-strong)]'
                      }`}
                      style={active ? { backgroundColor: subject.accentColor } : undefined}
                    >
                      <span>{n(y)}</span>
                      {sum && (
                        <span className={`text-[10.5px] font-semibold ${active ? 'text-white/85' : 'text-[var(--ink-muted)]'}`}>
                          ({n(sum.questionCount)})
                        </span>
                      )}
                    </button>
                    {y === 2022 && (
                      <span
                        title={tr('কোভিড-১৯ এর কারণে ২০২১ মাধ্যমিক পরীক্ষা বাতিল হয়েছিল', '2021 Madhyamik board exam was cancelled due to COVID-19')}
                        className="h-11 px-3 rounded-xl border border-dashed border-[var(--border-strong)] text-[11px] font-medium text-[var(--ink-muted)] flex items-center gap-1 shrink-0 select-none"
                      >
                        <Info className="w-3.5 h-3.5" />
                        {tr('২০২১ বাতিল', '2021 Cancelled')}
                      </span>
                    )}
                  </React.Fragment>
                );
              })}
            </div>
          )}
        </div>
      </section>

      {/* ─────────────── TRENDS VIEW ─────────────── */}
      {mode === 'trends' && (
        indexLoading ? (
          <div className="rounded-3xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] p-12 flex flex-col items-center justify-center gap-3 text-[var(--ink-muted)]">
            <Loader2 className="w-7 h-7 animate-spin" style={{ color: subject.accentColor }} />
            <div className="text-sm font-semibold">{tr('২০১৭–২০২৬ বিশ্লেষণ লোড হচ্ছে…', 'Loading 2017–2026 trend index…')}</div>
          </div>
        ) : (
        <div className="space-y-5">
          <section className="rounded-2xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] p-5 space-y-3">
            <h2 className="text-base font-bold text-[var(--ink-primary)] flex items-center gap-2">
              <Flame className="w-5 h-5 text-[var(--accent-vermilion)]" />
              {tr('সবচেয়ে বেশি প্রশ্ন আসা অধ্যায় / টপিক (২০১৭–২০২৬)', 'Highest-Frequency Topics (2017–2026)')}
            </h2>
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-2.5">
              {trendsData.topTopics.map((tp) => (
                <div
                  key={tp.topicEn}
                  className="rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-surface-alt)]/55 p-3 flex items-center justify-between gap-2"
                >
                  <div className="min-w-0">
                    <div className="text-sm font-bold text-[var(--ink-primary)] truncate">
                      {lang === 'bn' ? tp.topicBn : tp.topicEn}
                    </div>
                    <div className="text-[11px] text-[var(--ink-muted)]">
                      {n(tp.years.size)}/{n(9)} {tr('বছরে এসেছে', 'exam years')} · {n(tp.count)} {tr('টি প্রশ্ন', 'questions')}
                    </div>
                  </div>
                  <span
                    className="px-2 py-1 rounded-lg text-xs font-bold text-white shrink-0"
                    style={{ backgroundColor: subject.accentColor }}
                  >
                    {n(tp.topScore)}
                  </span>
                </div>
              ))}
            </div>
          </section>

          <section className="space-y-2.5">
            <h2 className="text-base font-bold text-[var(--ink-primary)] flex items-center gap-2">
              <Award className="w-5 h-5 text-[var(--accent-gold)]" />
              {tr('অবশ্যপাঠ্য ও বারবার আসা বোর্ড প্রশ্নসমূহ', 'Must-Do & Frequently Repeated Board Questions')}
            </h2>
            {trendsData.repeatedQs.map((item) => (
              <button
                key={item.id}
                type="button"
                onClick={() => nav.openPyq(item.subjectId, item.year, item.id)}
                className="w-full text-left rounded-2xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] p-4 flex items-center gap-3 cursor-pointer hover:border-[var(--accent-teal)] transition"
              >
                <div className="min-w-0 flex-1 space-y-1">
                  <div className="flex flex-wrap items-center gap-1.5 text-xs">
                    <span className="px-2 py-0.5 rounded-md font-bold text-white" style={{ backgroundColor: subject.accentColor }}>
                      {n(item.year)} · {tr('প্রশ্ন', 'Q')} {fmtNum(item.qNo, lang)}
                    </span>
                    <span className="px-2 py-0.5 rounded-md bg-[var(--accent-indigo)]/10 text-[var(--accent-indigo)] font-semibold">
                      {n(item.marks)} {tr('নম্বর', 'M')}
                    </span>
                    {item.repeatedYears && item.repeatedYears.length > 1 && (
                      <span className="px-2 py-0.5 rounded-md bg-[var(--accent-gold)]/15 text-[var(--accent-gold)] font-semibold flex items-center gap-1">
                        <Repeat className="w-3 h-3" />
                        {item.repeatedYears.map((y) => n(y)).join(', ')}
                      </span>
                    )}
                    <span className="text-[var(--ink-muted)] truncate">{lang === 'bn' ? item.topicBn : item.topicEn}</span>
                  </div>
                  <div className="text-sm font-medium text-[var(--ink-primary)] line-clamp-2">
                    <MathText text={lang === 'bn' ? item.qSnippetBn : item.qSnippetEn} />
                  </div>
                </div>
                <ChevronRight className="w-5 h-5 text-[var(--ink-muted)] shrink-0" />
              </button>
            ))}
          </section>
        </div>
        )
      )}

      {/* ─────────────── YEAR PAPER VIEW ─────────────── */}
      {mode === 'paper' && (
        <>
          {isLoading ? (
            <div className="rounded-3xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] p-12 flex flex-col items-center justify-center gap-3 text-[var(--ink-muted)]">
              <Loader2 className="w-8 h-8 animate-spin" style={{ color: subject.accentColor }} />
              <div className="text-sm font-semibold">
                {tr(`${n(year)} সালের প্রশ্নপত্র লোড হচ্ছে…`, `Loading ${year} question paper…`)}
              </div>
            </div>
          ) : !paper ? (
            <div className="rounded-3xl border border-dashed border-[var(--border-strong)] bg-[var(--bg-surface)] p-10 text-center space-y-2">
              <div className="text-base font-bold text-[var(--ink-primary)]">
                {tr('প্রশ্নপত্রটি এখনও প্রস্তুত হচ্ছে', 'This paper is being prepared')}
              </div>
              <p className="text-xs text-[var(--ink-muted)]">
                {tr('অন্য সাল বা বিষয় বেছে নাও।', 'Pick another year or subject above.')}
              </p>
            </div>
          ) : (
            <div className="space-y-4">
              {/* Official Section Tabs + Search + Quick Filters */}
              <div className="rounded-2xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] p-4 space-y-3">
                <div className="flex flex-wrap items-center justify-between gap-2">
                  <div>
                    <h2 className="text-base sm:text-lg font-bold text-[var(--ink-primary)]">
                      {lang === 'bn' ? paper.titleBn : paper.titleEn}
                    </h2>
                    <div className="text-xs text-[var(--ink-muted)]">
                      {n(paper.questions.length)} {tr('টি সমাধানকৃত প্রশ্ন', 'solved questions')}
                      {activeSummary && activeSummary.diagramCount > 0 && (
                        <> · {n(activeSummary.diagramCount)} {tr('টি চিত্র / মানচিত্র', 'diagrams / maps')}</>
                      )}
                    </div>
                  </div>

                  {mcqAttempted > 0 && (
                    <div className="px-3 py-1.5 rounded-xl bg-[var(--accent-emerald)]/12 text-[var(--accent-emerald)] text-xs font-bold flex items-center gap-1.5">
                      <CheckCircle2 className="w-4 h-4" />
                      MCQ: {n(mcqCorrect)}/{n(mcqAttempted)}
                    </div>
                  )}
                </div>

                {/* Section Filter Bar */}
                <div className="flex gap-1.5 overflow-x-auto no-scrollbar -mx-1 px-1">
                  <button
                    type="button"
                    onClick={() => setGroupFilter('ALL')}
                    className={`h-10 px-3.5 rounded-xl text-xs font-bold shrink-0 cursor-pointer border transition ${
                      groupFilter === 'ALL'
                        ? 'bg-[var(--ink-primary)] text-[var(--bg-surface)] border-transparent'
                        : 'bg-[var(--bg-canvas)] text-[var(--ink-secondary)] border-[var(--border-subtle)]'
                    }`}
                  >
                    {tr('সব বিভাগ', 'All Groups')} ({n(paper.questions.length)})
                  </button>
                  {paper.sections.map((sec) => {
                    const cnt = paper.questions.filter((q) => q.group === sec.id).length;
                    const active = groupFilter === sec.id;
                    return (
                      <button
                        key={sec.id}
                        type="button"
                        onClick={() => setGroupFilter(sec.id)}
                        className={`h-10 px-3.5 rounded-xl text-xs font-bold shrink-0 cursor-pointer border transition ${
                          active
                            ? 'text-white border-transparent'
                            : 'bg-[var(--bg-canvas)] text-[var(--ink-secondary)] border-[var(--border-subtle)]'
                        }`}
                        style={active ? { backgroundColor: subject.accentColor } : undefined}
                      >
                        {lang === 'bn' ? sec.titleBn : sec.titleEn} ({n(cnt)})
                      </button>
                    );
                  })}
                </div>

                {/* Quick Filters + In-Paper Search */}
                <div className="flex flex-wrap items-center gap-2">
                  <div className="relative flex-1 min-w-[200px]">
                    <Search className="w-4 h-4 text-[var(--ink-muted)] absolute left-3 top-1/2 -translate-y-1/2" />
                    <input
                      type="search"
                      value={localSearch}
                      onChange={(e) => setLocalSearch(e.target.value)}
                      placeholder={tr('এই প্রশ্নপত্রে খোঁজো…', 'Filter inside this paper…')}
                      className="w-full h-10 pl-9 pr-3 rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-canvas)] text-sm text-[var(--ink-primary)] placeholder:text-[var(--ink-muted)] focus:outline-none focus:border-[var(--accent-teal)]"
                    />
                  </div>
                  {(
                    [
                      { id: 'all', label: tr('সব', 'All'), icon: null },
                      { id: 'mcq', label: 'MCQ', icon: null },
                      { id: 'visual', label: tr('চিত্র/মানচিত্র', 'Diagrams/Map'), icon: <MapPin className="w-3.5 h-3.5" /> },
                      { id: 'mustdo', label: tr('অবশ্যপাঠ্য', 'Must-Do'), icon: <Flame className="w-3.5 h-3.5" /> },
                      { id: 'unmastered', label: tr('বাকি', 'Remaining'), icon: null },
                      { id: 'starred', label: tr('বুকমার্ক', 'Starred'), icon: <Star className="w-3.5 h-3.5" /> },
                    ] as const
                  ).map((f) => (
                    <button
                      key={f.id}
                      type="button"
                      onClick={() => setQuickFilter(f.id)}
                      className={`h-10 px-3 rounded-xl text-xs font-semibold flex items-center gap-1 cursor-pointer border transition ${
                        quickFilter === f.id
                          ? 'bg-[var(--accent-teal)] text-white border-transparent'
                          : 'bg-[var(--bg-surface-alt)]/60 text-[var(--ink-secondary)] border-[var(--border-subtle)]'
                      }`}
                    >
                      {f.icon}
                      {f.label}
                    </button>
                  ))}
                </div>
              </div>

              {/* Active section header note if single group selected */}
              {groupFilter !== 'ALL' && (() => {
                const sec = paper.sections.find((s) => s.id === groupFilter);
                if (!sec) return null;
                return (
                  <div className="rounded-2xl border-l-4 bg-[var(--bg-surface)] px-4 py-3 border border-[var(--border-subtle)]" style={{ borderLeftColor: subject.accentColor }}>
                    <div className="font-bold text-sm text-[var(--ink-primary)]">{lang === 'bn' ? sec.titleBn : sec.titleEn}</div>
                    {(sec.instructionBn || sec.marksInfoBn) && (
                      <div className="text-xs text-[var(--ink-secondary)] mt-0.5">
                        {lang === 'bn' ? sec.instructionBn : sec.instructionEn}
                        {sec.marksInfoBn && ` · ${lang === 'bn' ? sec.marksInfoBn : sec.marksInfoEn}`}
                      </div>
                    )}
                  </div>
                );
              })()}

              {/* Question List */}
              {filteredQuestions.length === 0 ? (
                <div className="rounded-2xl border border-dashed border-[var(--border-strong)] p-8 text-center text-sm text-[var(--ink-muted)]">
                  {tr('এই ফিল্টারে কোনো প্রশ্ন নেই। ফিল্টার রিসেট করো।', 'No questions match this filter. Reset filters above.')}
                </div>
              ) : (
                <div className="space-y-4">
                  {filteredQuestions.map((q) => (
                    <LazyMount key={q.id} id={q.id} force={q.id === highlightedId} minHeight={220}>
                      <PyqQuestionCard
                        q={q}
                        subject={subject}
                        year={paper.year}
                        highlight={q.id === highlightedId}
                        onMcqAttempt={handleMcqAttempt}
                      />
                    </LazyMount>
                  ))}
                </div>
              )}
            </div>
          )}
        </>
      )}
    </div>
  );
};
