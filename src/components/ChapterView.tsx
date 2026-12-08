import React, { useEffect, useMemo, useState } from 'react';
import { ChevronLeft, ChevronRight, List, Filter, EyeOff, Eye, Sigma, ChevronDown, ChevronUp, CheckCircle2, BookOpenCheck } from 'lucide-react';
import { useBook } from '../lib/book';
import { useProgress } from '../lib/progress';
import { useSettings } from '../lib/settings';
import type { Nav } from '../lib/nav';
import type { ImportanceTier } from '../types/book';
import { BRANCH_LABELS, TIER_LABELS, UI_TEXT, fmtNum } from '../data/i18n';
import { MathText } from './MathText';
import { QuestionCard } from './QuestionCard';
import { TheoremCard } from './TheoremCard';
import { LazyMount } from './LazyMount';

export const THEOREMS_TAB = '__theorems__';

interface Props {
  chapterId: number;
  exerciseId: string;
  setExerciseId: (id: string) => void;
  targetId: string | null;
  clearTarget: () => void;
  nav: Nav;
  onOpenPicker: () => void;
}

export const ChapterView: React.FC<Props> = ({ chapterId, exerciseId, setExerciseId, targetId, clearTarget, nav, onOpenPicker }) => {
  const { chapters } = useBook();
  const { state, setLast } = useProgress();
  const { settings, update, tr } = useSettings();
  const lang = settings.lang;
  const t = UI_TEXT[lang];
  const n = (v: number | string) => fmtNum(v, lang);

  const chapter = chapters.find((c) => c.id === chapterId) ?? chapters[0];
  const [tier, setTier] = useState<'ALL' | ImportanceTier>('ALL');
  const [diagramsOnly, setDiagramsOnly] = useState(false);
  const [hideMastered, setHideMastered] = useState(false);
  const [showOverview, setShowOverview] = useState(false);
  const [showFormulas, setShowFormulas] = useState(false);

  const hasTheorems = (chapter.theorems?.length ?? 0) > 0;
  const exIndex = chapter.exercises.findIndex((e) => e.id === exerciseId);

  useEffect(() => {
    if (exerciseId !== 'ALL' && exerciseId !== THEOREMS_TAB) setLast({ chapterId: chapter.id, exerciseId });
  }, [chapter.id, exerciseId, setLast]);

  // Scroll to a targeted question / theorem once it has mounted
  useEffect(() => {
    if (!targetId) return;
    const scroll = () => document.getElementById(targetId)?.scrollIntoView({ behavior: 'smooth', block: 'start' });
    const t1 = window.setTimeout(scroll, 120);
    const t2 = window.setTimeout(scroll, 650);
    const t3 = window.setTimeout(clearTarget, 1200);
    return () => {
      window.clearTimeout(t1);
      window.clearTimeout(t2);
      window.clearTimeout(t3);
    };
  }, [targetId, exerciseId, clearTarget]);

  const visibleExercises = useMemo(
    () => (exerciseId === THEOREMS_TAB ? [] : chapter.exercises.filter((ex) => exerciseId === 'ALL' || ex.id === exerciseId)),
    [chapter, exerciseId]
  );
  const showTheorems = hasTheorems && (exerciseId === THEOREMS_TAB || exerciseId === 'ALL');

  const goExercise = (id: string) => {
    setExerciseId(id);
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  const nextTarget = (() => {
    if (exerciseId === THEOREMS_TAB) return chapter.exercises[0] ? { label: chapter.exercises[0].title, go: () => goExercise(chapter.exercises[0].id) } : null;
    if (exIndex >= 0 && exIndex < chapter.exercises.length - 1) {
      const nx = chapter.exercises[exIndex + 1];
      return { label: nx.title, go: () => goExercise(nx.id) };
    }
    const nextCh = chapters.find((c) => c.id === chapter.id + 1);
    return nextCh ? { label: lang === 'bn' ? `অধ্যায় ${n(nextCh.id)}: ${nextCh.bengaliTitle}` : `Ch ${nextCh.id}: ${nextCh.title}`, go: () => nav.openChapter(nextCh.id) } : null;
  })();

  const chip = (active: boolean) =>
    `h-10 px-3.5 rounded-xl text-sm font-semibold shrink-0 cursor-pointer transition ${
      active ? 'bg-[var(--accent-teal)] text-white' : 'bg-[var(--bg-surface)] border border-[var(--border-subtle)] text-[var(--ink-secondary)]'
    }`;

  return (
    <div className="space-y-5 pb-4">
      {/* Chapter header */}
      <section className="rounded-2xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] p-4 sm:p-5 drafting-grid space-y-3">
        <div className="flex items-start justify-between gap-3">
          <div className="min-w-0 space-y-1">
            <div className="flex flex-wrap items-center gap-2 text-xs">
              <span className="font-bold text-[var(--accent-vermilion)]">
                {t.chapterOf} {n(chapter.id)} {t.ofTotal}
              </span>
              <span className="px-2 py-0.5 rounded-full bg-[var(--accent-teal)]/12 text-[var(--accent-teal)] font-semibold">{BRANCH_LABELS[lang][chapter.branch]}</span>
              <span className="px-2 py-0.5 rounded-full bg-[var(--bg-surface-alt)] text-[var(--ink-secondary)] font-semibold">{chapter.madhyamikWeightage}</span>
            </div>
            <h1 className="text-xl sm:text-2xl font-bold text-[var(--ink-primary)] leading-snug">{lang === 'bn' ? chapter.bengaliTitle : chapter.title}</h1>
          </div>
          <button
            type="button"
            onClick={onOpenPicker}
            className="lg:hidden h-11 px-3 rounded-xl border border-[var(--border-strong)] bg-[var(--bg-surface)] text-sm font-semibold flex items-center gap-1.5 shrink-0 cursor-pointer"
          >
            <List className="w-4 h-4" />
            {tr('অধ্যায়', 'Chapters')}
          </button>
        </div>

        <div className={`text-sm text-[var(--ink-secondary)] leading-relaxed ${showOverview ? '' : 'line-clamp-2'}`}>
          <MathText text={chapter.overview} />
        </div>
        <div className="flex flex-wrap gap-2">
          <button type="button" onClick={() => setShowOverview((v) => !v)} className="text-xs font-semibold text-[var(--accent-teal)] cursor-pointer">
            {showOverview ? tr('কম দেখাও', 'Show less') : tr('আরও পড়ো', 'Read more')}
          </button>
          {chapter.keyFormulas.length > 0 && (
            <button
              type="button"
              onClick={() => setShowFormulas((v) => !v)}
              className="h-9 px-3 rounded-lg bg-[var(--accent-gold)]/12 text-[var(--accent-gold)] text-xs font-semibold flex items-center gap-1.5 cursor-pointer"
            >
              <Sigma className="w-3.5 h-3.5" />
              {tr('প্রয়োজনীয় সূত্র', 'Key formulas')} ({n(chapter.keyFormulas.length)})
              {showFormulas ? <ChevronUp className="w-3.5 h-3.5" /> : <ChevronDown className="w-3.5 h-3.5" />}
            </button>
          )}
        </div>
        {showFormulas && (
          <div className="grid grid-cols-1 md:grid-cols-2 gap-2.5">
            {chapter.keyFormulas.map((f, i) => (
              <div key={i} className="rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] px-3.5 py-2.5">
                <div className="text-[11px] font-semibold text-[var(--ink-muted)] mb-1">{f.label}</div>
                <div className="text-[15px] text-[var(--ink-primary)]">
                  <MathText text={f.latex.includes('$') ? f.latex : `$${f.latex}$`} />
                </div>
              </div>
            ))}
          </div>
        )}
      </section>

      {/* Sticky exercise + filter bar */}
      <div className="sticky top-16 z-20 -mx-4 sm:-mx-6 lg:-mx-8 px-4 sm:px-6 lg:px-8 py-2.5 bg-[var(--bg-canvas)]/95 backdrop-blur border-b border-[var(--border-subtle)] space-y-2">
        <div className="flex gap-1.5 overflow-x-auto no-scrollbar">
          {hasTheorems && (
            <button type="button" onClick={() => goExercise(THEOREMS_TAB)} className={chip(exerciseId === THEOREMS_TAB)}>
              <span className="inline-flex items-center gap-1.5">
                <BookOpenCheck className="w-4 h-4" />
                {tr('উপপাদ্য', 'Theorems')} ({n(chapter.theorems!.length)})
              </span>
            </button>
          )}
          {chapter.exercises.map((ex) => {
            const done = ex.questions.filter((q) => state.q[q.id]?.s === 'mastered').length;
            return (
              <button key={ex.id} type="button" onClick={() => goExercise(ex.id)} className={chip(exerciseId === ex.id)}>
                {ex.title}
                <span className="ml-1.5 text-[11px] opacity-75">
                  {n(done)}/{n(ex.questions.length)}
                </span>
              </button>
            );
          })}
          <button type="button" onClick={() => goExercise('ALL')} className={chip(exerciseId === 'ALL')}>
            {tr('সব', 'All')}
          </button>
        </div>
        {exerciseId !== THEOREMS_TAB && (
          <div className="flex gap-1.5 overflow-x-auto no-scrollbar items-center">
            <button
              type="button"
              onClick={() => update({ quizMode: !settings.quizMode })}
              className={`h-9 px-3 rounded-lg text-xs font-semibold shrink-0 flex items-center gap-1.5 cursor-pointer ${
                settings.quizMode ? 'bg-[var(--accent-vermilion)] text-white' : 'bg-[var(--bg-surface)] border border-[var(--border-subtle)] text-[var(--ink-secondary)]'
              }`}
            >
              {settings.quizMode ? <EyeOff className="w-3.5 h-3.5" /> : <Eye className="w-3.5 h-3.5" />}
              {settings.quizMode ? tr('অনুশীলন মোড চালু', 'Quiz mode on') : tr('অনুশীলন মোড', 'Quiz mode')}
            </button>
            <button
              type="button"
              onClick={() => setHideMastered((v) => !v)}
              className={`h-9 px-3 rounded-lg text-xs font-semibold shrink-0 flex items-center gap-1.5 cursor-pointer ${
                hideMastered ? 'bg-[var(--accent-emerald)] text-white' : 'bg-[var(--bg-surface)] border border-[var(--border-subtle)] text-[var(--ink-secondary)]'
              }`}
            >
              <CheckCircle2 className="w-3.5 h-3.5" />
              {tr('আয়ত্তগুলো লুকাও', 'Hide mastered')}
            </button>
            <button
              type="button"
              onClick={() => setDiagramsOnly((v) => !v)}
              className={`h-9 px-3 rounded-lg text-xs font-semibold shrink-0 cursor-pointer ${
                diagramsOnly ? 'bg-[var(--accent-teal)] text-white' : 'bg-[var(--bg-surface)] border border-[var(--border-subtle)] text-[var(--ink-secondary)]'
              }`}
            >
              {t.diagramsOnly}
            </button>
            <div className="flex items-center gap-1 shrink-0">
              <Filter className="w-3.5 h-3.5 text-[var(--ink-muted)]" />
              <select
                value={tier}
                onChange={(e) => setTier(e.target.value as 'ALL' | ImportanceTier)}
                className="h-9 pl-2 pr-7 py-0 leading-9 rounded-lg border border-[var(--border-subtle)] bg-[var(--bg-surface)] text-xs font-semibold text-[var(--ink-primary)] cursor-pointer"
                aria-label="Importance filter"
              >
                <option value="ALL">{t.allTiers}</option>
                {(['Must-Do Board Classic', 'High Priority', 'Important', 'Standard Practice'] as const).map((tv) => (
                  <option key={tv} value={tv}>
                    {TIER_LABELS[lang][tv]}
                  </option>
                ))}
              </select>
            </div>
          </div>
        )}
      </div>

      {showTheorems && (
        <div className="space-y-4">
          {chapter.theorems!.map((th) => (
            <LazyMount key={th.number} minHeight={600} force={targetId === `theorem-${th.number}`}>
              <TheoremCard theorem={th} lang={lang} />
            </LazyMount>
          ))}
        </div>
      )}

      <div className="space-y-8">
        {visibleExercises.map((ex) => {
          const qs = ex.questions.filter((q) => {
            if (tier !== 'ALL' && q.importance.tier !== tier) return false;
            if (diagramsOnly && !q.diagram) return false;
            if (hideMastered && state.q[q.id]?.s === 'mastered' && q.id !== targetId) return false;
            return true;
          });
          return (
            <section key={ex.id} className="space-y-4">
              <div className="flex flex-wrap items-baseline justify-between gap-2 pb-2 border-b-2 border-[var(--border-subtle)]">
                <div>
                  <h2 className="text-xl font-bold text-[var(--ink-primary)]">{ex.title}</h2>
                  <p className="text-xs text-[var(--ink-muted)] mt-0.5">
                    <MathText text={ex.topic} />
                  </p>
                </div>
                <span className="text-xs text-[var(--accent-emerald)] font-semibold">
                  {n(qs.length)} {t.solvedVerified}
                </span>
              </div>
              {qs.length === 0 ? (
                <div className="rounded-xl border border-dashed border-[var(--border-strong)] p-6 text-center text-sm text-[var(--ink-muted)]">{t.noMatch}</div>
              ) : (
                qs.map((q) => (
                  <LazyMount key={q.id} id={q.id} force={q.id === targetId} minHeight={q.diagram ? 620 : 380}>
                    <QuestionCard question={q} exerciseTitle={ex.title} chapterId={chapter.id} exerciseId={ex.id} />
                  </LazyMount>
                ))
              )}
            </section>
          );
        })}
      </div>

      {/* Next / previous */}
      <div className="flex flex-wrap gap-3 pt-2">
        {chapter.id > 1 && (
          <button
            type="button"
            onClick={() => nav.openChapter(chapter.id - 1)}
            className="h-14 px-4 rounded-2xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] text-sm font-semibold flex items-center gap-2 cursor-pointer"
          >
            <ChevronLeft className="w-5 h-5" />
            {tr('আগের অধ্যায়', 'Previous chapter')}
          </button>
        )}
        {nextTarget && (
          <button
            type="button"
            onClick={nextTarget.go}
            className="flex-1 min-w-[220px] h-14 px-5 rounded-2xl bg-[var(--accent-teal)] text-white text-sm font-semibold flex items-center justify-between gap-2 cursor-pointer"
          >
            <span className="truncate">
              {tr('এরপর:', 'Next:')} {nextTarget.label}
            </span>
            <ChevronRight className="w-5 h-5 shrink-0" />
          </button>
        )}
      </div>
    </div>
  );
};
