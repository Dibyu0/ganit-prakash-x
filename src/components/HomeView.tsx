import React, { useMemo } from 'react';
import {
  Flame,
  CalendarClock,
  Target,
  RotateCcw,
  PlayCircle,
  ClipboardCheck,
  Sigma,
  Crosshair,
  ChevronRight,
  TrendingUp,
  Clock,
  FileStack,
} from 'lucide-react';
import { useBook } from '../lib/book';
import { usePyq } from '../lib/pyq';
import { useProgress } from '../lib/progress';
import { useSettings } from '../lib/settings';
import { todayKey, shuffle } from '../lib/storage';
import type { Nav } from '../lib/nav';
import { BRANCH_LABELS, fmtNum } from '../data/i18n';
import { SUBJECTS, subjectFromPyqId } from '../data/subjects';
import type { SubjectId } from '../types/pyq';
import { ProgressRing } from './StudyControls';

export const HomeView: React.FC<{ nav: Nav }> = ({ nav }) => {
  const { chapters, allQ, chapterTotals } = useBook();
  const { manifest, subjectPaperCount, subjectQuestionCount } = usePyq();
  const { state, today, streak, dueIds } = useProgress();
  const { settings, tr } = useSettings();
  const lang = settings.lang;
  const n = (v: number | string) => fmtNum(v, lang);

  const hour = new Date().getHours();
  const greeting =
    hour < 12 ? tr('সুপ্রভাত', 'Good morning') : hour < 17 ? tr('শুভ দুপুর', 'Good afternoon') : tr('শুভ সন্ধ্যা', 'Good evening');

  const daysLeft = useMemo(() => {
    const exam = new Date(`${settings.examDate}T10:45:00`);
    if (Number.isNaN(exam.getTime())) return null;
    return Math.ceil((exam.getTime() - Date.now()) / 86400000);
  }, [settings.examDate]);

  const mastery = useMemo(() => {
    const per = new Map<number, { mastered: number; learning: number }>();
    let mastered = 0;
    let learning = 0;
    for (const ref of allQ) {
      const p = state.q[ref.q.id];
      const cur = per.get(ref.chapter.id) ?? { mastered: 0, learning: 0 };
      if (p?.s === 'mastered') {
        cur.mastered++;
        mastered++;
      } else if (p?.s === 'learning') {
        cur.learning++;
        learning++;
      }
      per.set(ref.chapter.id, cur);
    }
    return { per, mastered, learning };
  }, [allQ, state.q]);

  const pyqMastery = useMemo(() => {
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

  const focusChapters = useMemo(() => {
    return chapters
      .map((ch) => {
        const unmasteredMustDo = allQ.filter(
          (r) => r.chapter.id === ch.id && r.q.importance.tier === 'Must-Do Board Classic' && state.q[r.q.id]?.s !== 'mastered'
        ).length;
        return { ch, unmasteredMustDo };
      })
      .filter((x) => x.unmasteredMustDo > 0)
      .sort((a, b) => b.unmasteredMustDo - a.unmasteredMustDo)
      .slice(0, 4);
  }, [chapters, allQ, state.q]);

  const last14 = useMemo(() => {
    const days: { key: string; label: string; r: number; m: number }[] = [];
    const d = new Date();
    d.setDate(d.getDate() - 13);
    for (let i = 0; i < 14; i++) {
      const k = todayKey(d);
      const a = state.act[k];
      days.push({ key: k, label: n(d.getDate()), r: a?.r ?? 0, m: a?.m ?? 0 });
      d.setDate(d.getDate() + 1);
    }
    return days;
  }, [state.act, lang]); // eslint-disable-line react-hooks/exhaustive-deps
  const maxR = Math.max(5, ...last14.map((x) => x.r));

  const lastRef = state.last;
  const lastChapter = lastRef ? chapters.find((c) => c.id === lastRef.chapterId) : undefined;
  const lastExercise = lastChapter?.exercises.find((e) => e.id === lastRef?.exerciseId);

  const mustDoDeck = () => {
    const ids = shuffle(
      allQ.filter((r) => r.q.importance.tier === 'Must-Do Board Classic' && state.q[r.q.id]?.s !== 'mastered').map((r) => r.q.id)
    ).slice(0, 10);
    nav.startPractice({ title: tr('অবশ্যপাঠ্য ১০টি', '10 Must-Do questions'), ids });
  };

  const goalPct = today.reviews / Math.max(1, settings.dailyGoal);
  const total = allQ.length;

  return (
    <div className="space-y-6 pb-4">
      {/* Greeting + countdown */}
      <section className="grid grid-cols-1 md:grid-cols-5 gap-4">
        <div className="md:col-span-3 rounded-3xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] p-5 drafting-grid">
          <div className="text-sm text-[var(--ink-muted)]">
            {new Date().toLocaleDateString(lang === 'bn' ? 'bn-IN' : 'en-IN', { weekday: 'long', day: 'numeric', month: 'long' })}
          </div>
          <h1 className="text-2xl sm:text-3xl font-bold text-[var(--ink-primary)] mt-1">{greeting} 👋</h1>
          <p className="text-sm text-[var(--ink-secondary)] mt-1">
            {today.reviews >= settings.dailyGoal
              ? tr('আজকের লক্ষ্য পূরণ হয়েছে! চাইলে আরও এগোও।', "Today's goal is done! Keep going if you like.")
              : tr(
                  `আজ আর ${n(Math.max(0, settings.dailyGoal - today.reviews))}টি প্রশ্ন অনুশীলন করলেই লক্ষ্য পূরণ।`,
                  `${Math.max(0, settings.dailyGoal - today.reviews)} more questions to hit today's goal.`
                )}
          </p>
        </div>
        <div className="md:col-span-2 rounded-3xl bg-[var(--accent-vermilion)] text-white p-5 flex items-center gap-4 shadow-sm">
          <CalendarClock className="w-10 h-10 shrink-0 opacity-90" />
          <div>
            <div className="text-xs font-semibold opacity-85">{tr('মাধ্যমিক বোর্ড পরীক্ষা', 'Madhyamik Board Exam')}</div>
            {daysLeft !== null && daysLeft > 0 ? (
              <div className="text-3xl font-bold leading-tight">
                {n(daysLeft)} <span className="text-base font-semibold">{tr('দিন বাকি', 'days left')}</span>
              </div>
            ) : (
              <div className="text-xl font-bold">{tr('শুভকামনা!', 'All the best!')}</div>
            )}
            <button
              type="button"
              onClick={() => nav.go('settings')}
              className="mt-1 h-10 px-3 rounded-lg bg-white/15 text-xs font-semibold cursor-pointer"
            >
              {new Date(settings.examDate).toLocaleDateString(lang === 'bn' ? 'bn-IN' : 'en-IN', { day: 'numeric', month: 'long', year: 'numeric' })}{' '}
              · {tr('তারিখ বদলাও', 'change')}
            </button>
          </div>
        </div>
      </section>

      {/* Stats */}
      <section className="grid grid-cols-2 lg:grid-cols-4 gap-3">
        <div className="rounded-2xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] p-4 flex items-center gap-3">
          <ProgressRing value={goalPct} size={56} stroke={6} color="var(--accent-teal)">
            {n(today.reviews)}
          </ProgressRing>
          <div>
            <div className="text-xs text-[var(--ink-muted)] flex items-center gap-1">
              <Target className="w-3.5 h-3.5" />
              {tr('আজকের লক্ষ্য', "Today's goal")}
            </div>
            <div className="text-lg font-bold text-[var(--ink-primary)]">
              {n(today.reviews)}/{n(settings.dailyGoal)}
            </div>
            <div className="text-[11px] text-[var(--ink-muted)] flex items-center gap-1">
              <Clock className="w-3 h-3" /> {n(today.minutes)} {tr('মিনিট', 'min')}
            </div>
          </div>
        </div>
        <div className="rounded-2xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] p-4 flex items-center gap-3">
          <div className="w-14 h-14 rounded-full bg-[var(--accent-gold)]/15 flex items-center justify-center shrink-0">
            <Flame className="w-7 h-7 text-[var(--accent-gold)]" />
          </div>
          <div>
            <div className="text-xs text-[var(--ink-muted)]">{tr('টানা পড়া', 'Streak')}</div>
            <div className="text-lg font-bold text-[var(--ink-primary)]">
              {n(streak)} {tr('দিন', 'days')}
            </div>
          </div>
        </div>
        <button
          type="button"
          onClick={() => nav.go('revision')}
          className="text-left rounded-2xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] p-4 flex items-center gap-3 cursor-pointer hover:border-[var(--accent-gold)] transition"
        >
          <div className="w-14 h-14 rounded-full bg-[var(--accent-indigo)]/12 flex items-center justify-center shrink-0">
            <RotateCcw className="w-7 h-7 text-[var(--accent-indigo)]" />
          </div>
          <div>
            <div className="text-xs text-[var(--ink-muted)]">{tr('রিভিশন বাকি', 'Due for review')}</div>
            <div className="text-lg font-bold text-[var(--ink-primary)]">{n(dueIds.length)}</div>
            {dueIds.length > 0 && <div className="text-[11px] text-[var(--accent-indigo)] font-semibold">{tr('এখনই শুরু করো →', 'Start now →')}</div>}
          </div>
        </button>
        <div className="rounded-2xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] p-4 flex items-center gap-3">
          <ProgressRing value={mastery.mastered / Math.max(1, total)} size={56} stroke={6}>
            {n(Math.round((mastery.mastered / Math.max(1, total)) * 100))}%
          </ProgressRing>
          <div>
            <div className="text-xs text-[var(--ink-muted)] flex items-center gap-1">
              <TrendingUp className="w-3.5 h-3.5" />
              {tr('সিলেবাস আয়ত্ত', 'Syllabus mastered')}
            </div>
            <div className="text-lg font-bold text-[var(--ink-primary)]">
              {n(mastery.mastered)}/{n(total)}
            </div>
            <div className="text-[11px] text-[var(--accent-gold)]">
              {n(mastery.learning)} {tr('রিভিশনে', 'in revision')}
            </div>
          </div>
        </div>
      </section>

      {/* All 7 Subjects Madhyamik PYQ Archive (2017-2026) */}
      <section className="space-y-3">
        <div className="flex flex-wrap items-center justify-between gap-2">
          <div>
            <h2 className="text-lg font-bold text-[var(--ink-primary)] flex items-center gap-2">
              <FileStack className="w-5 h-5 text-[var(--accent-vermilion)]" />
              {tr('সব ৭টি বিষয়ের মাধ্যমিক PYQ (২০১৭–২০২৬)', 'All 7 Subjects Madhyamik PYQs (2017–2026)')}
            </h2>
            <p className="text-xs text-[var(--ink-muted)]">
              {tr(
                `৯টি বোর্ড পরীক্ষার সম্পূর্ণ সমাধান (২০২১ বাতিল) · ${n(manifest.totalPapers)}টি প্রশ্নপত্র · ${n(manifest.totalQuestions)}টি প্রশ্ন`,
                `9 board exam years solved (2021 cancelled) · ${manifest.totalPapers} papers · ${manifest.totalQuestions} solved questions`
              )}
            </p>
          </div>
          <button
            type="button"
            onClick={() => nav.go('pyq')}
            className="h-10 px-3.5 rounded-xl bg-[var(--bg-surface)] border border-[var(--border-subtle)] text-xs font-bold text-[var(--accent-teal)] flex items-center gap-1 cursor-pointer hover:border-[var(--accent-teal)]"
          >
            {tr('সব PYQ দেখো', 'Open PYQ archive')}
            <ChevronRight className="w-4 h-4" />
          </button>
        </div>

        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-3">
          {SUBJECTS.map((subj) => {
            const st = pyqMastery.get(subj.id) ?? { total: 0, mastered: 0 };
            const papers = subjectPaperCount(subj.id);
            return (
              <button
                key={subj.id}
                type="button"
                onClick={() => nav.openPyq(subj.id, 2026)}
                className="text-left rounded-2xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] p-4 flex items-center gap-3 cursor-pointer hover:border-[var(--border-strong)] transition shadow-2xs"
              >
                <ProgressRing
                  value={st.total > 0 ? st.mastered / st.total : 0}
                  size={48}
                  stroke={5}
                  color={subj.accentColor}
                >
                  <span className="text-xs font-bold" style={{ color: subj.accentColor }}>
                    {subj.badgeChar}
                  </span>
                </ProgressRing>
                <div className="min-w-0 flex-1">
                  <div className="text-sm font-bold text-[var(--ink-primary)] truncate">
                    {lang === 'bn' ? subj.shortBn : subj.shortEn}
                  </div>
                  <div className="text-[11px] text-[var(--ink-muted)] mt-0.5">
                    {n(papers)} {tr('বছর (১৭–২৬)', 'years (17–26)')} · {n(st.total)} {tr('প্রশ্ন', 'Qs')}
                  </div>
                  <div className="text-[11px] font-semibold mt-0.5" style={{ color: subj.accentColor }}>
                    {n(st.mastered)}/{n(st.total)} {tr('আয়ত্ত', 'mastered')}
                  </div>
                </div>
                <ChevronRight className="w-4 h-4 text-[var(--ink-muted)] shrink-0" />
              </button>
            );
          })}
        </div>
      </section>

      {/* Continue + quick actions */}
      <section className="grid grid-cols-1 lg:grid-cols-2 gap-4">
        {lastChapter && lastExercise ? (
          <button
            type="button"
            onClick={() =>
              lastRef?.questionId
                ? nav.openQuestion(lastChapter.id, lastExercise.id, lastRef.questionId)
                : nav.openChapter(lastChapter.id, lastExercise.id)
            }
            className="text-left rounded-2xl border-2 border-[var(--accent-teal)]/40 bg-[var(--accent-teal)]/8 p-5 flex items-center gap-4 cursor-pointer hover:bg-[var(--accent-teal)]/12 transition"
          >
            <PlayCircle className="w-12 h-12 text-[var(--accent-teal)] shrink-0" />
            <div className="min-w-0">
              <div className="text-xs font-semibold text-[var(--accent-teal)]">{tr('যেখানে ছেড়েছিলে', 'Continue where you left off')}</div>
              <div className="text-lg font-bold text-[var(--ink-primary)] truncate">
                {lang === 'bn' ? lastChapter.bengaliTitle : lastChapter.title}
              </div>
              <div className="text-sm text-[var(--ink-secondary)]">{lastExercise.title}</div>
            </div>
            <ChevronRight className="w-5 h-5 ml-auto text-[var(--accent-teal)] shrink-0" />
          </button>
        ) : (
          <button
            type="button"
            onClick={() => nav.openChapter(1)}
            className="text-left rounded-2xl border-2 border-[var(--accent-teal)]/40 bg-[var(--accent-teal)]/8 p-5 flex items-center gap-4 cursor-pointer"
          >
            <PlayCircle className="w-12 h-12 text-[var(--accent-teal)] shrink-0" />
            <div>
              <div className="text-xs font-semibold text-[var(--accent-teal)]">{tr('শুরু করো', 'Get started')}</div>
              <div className="text-lg font-bold text-[var(--ink-primary)]">{tr('কষে দেখি ১.১', 'Kose Dekhi 1.1')}</div>
            </div>
          </button>
        )}

        <div className="grid grid-cols-3 gap-3">
          <button
            type="button"
            onClick={() => nav.go('mock')}
            className="rounded-2xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] p-3 flex flex-col items-center justify-center gap-2 text-center cursor-pointer hover:border-[var(--accent-vermilion)] transition min-h-[104px]"
          >
            <ClipboardCheck className="w-7 h-7 text-[var(--accent-vermilion)]" />
            <span className="text-xs font-semibold text-[var(--ink-primary)]">{tr('৯০ নম্বরের মক টেস্ট', '90-mark mock test')}</span>
          </button>
          <button
            type="button"
            onClick={mustDoDeck}
            className="rounded-2xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] p-3 flex flex-col items-center justify-center gap-2 text-center cursor-pointer hover:border-[var(--accent-gold)] transition min-h-[104px]"
          >
            <Crosshair className="w-7 h-7 text-[var(--accent-gold)]" />
            <span className="text-xs font-semibold text-[var(--ink-primary)]">{tr('অবশ্যপাঠ্য ১০টি', '10 Must-Dos')}</span>
          </button>
          <button
            type="button"
            onClick={() => nav.startPractice('formulas')}
            className="rounded-2xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] p-3 flex flex-col items-center justify-center gap-2 text-center cursor-pointer hover:border-[var(--accent-teal)] transition min-h-[104px]"
          >
            <Sigma className="w-7 h-7 text-[var(--accent-teal)]" />
            <span className="text-xs font-semibold text-[var(--ink-primary)]">{tr('সূত্র ফ্ল্যাশকার্ড', 'Formula cards')}</span>
          </button>
        </div>
      </section>

      {/* Focus + activity */}
      <section className="grid grid-cols-1 lg:grid-cols-2 gap-4">
        <div className="rounded-2xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] p-5">
          <h2 className="text-base font-bold text-[var(--ink-primary)] mb-1">{tr('এই অধ্যায়গুলোতে জোর দাও', 'Focus on these chapters')}</h2>
          <p className="text-xs text-[var(--ink-muted)] mb-3">
            {tr('সবচেয়ে বেশি অবশ্যপাঠ্য প্রশ্ন এখনও আয়ত্ত হয়নি', 'Most Must-Do questions not yet mastered')}
          </p>
          <div className="space-y-2">
            {focusChapters.length === 0 ? (
              <div className="text-sm text-[var(--accent-emerald)] font-semibold">{tr('সব অবশ্যপাঠ্য আয়ত্ত! 🎉', 'All Must-Dos mastered! 🎉')}</div>
            ) : (
              focusChapters.map(({ ch, unmasteredMustDo }) => (
                <button
                  key={ch.id}
                  type="button"
                  onClick={() => nav.openChapter(ch.id)}
                  className="w-full flex items-center gap-3 rounded-xl px-3 py-2.5 bg-[var(--bg-surface-alt)]/60 hover:bg-[var(--bg-surface-alt)] cursor-pointer text-left"
                >
                  <span className="w-8 h-8 rounded-lg bg-[var(--accent-vermilion)]/12 text-[var(--accent-vermilion)] text-xs font-bold flex items-center justify-center shrink-0">
                    {n(ch.id)}
                  </span>
                  <span className="text-sm font-semibold text-[var(--ink-primary)] truncate flex-1">{lang === 'bn' ? ch.bengaliTitle : ch.title}</span>
                  <span className="text-xs font-semibold text-[var(--accent-vermilion)] shrink-0">
                    {n(unmasteredMustDo)} {tr('বাকি', 'left')}
                  </span>
                </button>
              ))
            )}
          </div>
        </div>

        <div className="rounded-2xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] p-5">
          <h2 className="text-base font-bold text-[var(--ink-primary)] mb-3">{tr('গত ১৪ দিন', 'Last 14 days')}</h2>
          <div className="flex items-end gap-1.5 h-32">
            {last14.map((d) => (
              <div key={d.key} className="flex-1 flex flex-col items-center gap-1 h-full justify-end">
                <div
                  className={`w-full rounded-t-md ${d.key === todayKey() ? 'bg-[var(--accent-teal)]' : 'bg-[var(--accent-teal)]/45'}`}
                  style={{ height: `${Math.max(d.r > 0 ? 6 : 2, (d.r / maxR) * 100)}%` }}
                  title={`${d.r} · ${d.m}m`}
                />
                <span className="text-[9px] text-[var(--ink-muted)]">{d.label}</span>
              </div>
            ))}
          </div>
          {state.mocks.length > 0 && (
            <div className="mt-3 pt-3 border-t border-[var(--border-subtle)] text-sm text-[var(--ink-secondary)]">
              {tr('শেষ মক টেস্ট:', 'Last mock test:')}{' '}
              <span className="font-bold text-[var(--ink-primary)]">
                {n(state.mocks[0].score)}/{n(state.mocks[0].total)}
              </span>
            </div>
          )}
        </div>
      </section>

      {/* All chapters */}
      <section>
        <h2 className="text-lg font-bold text-[var(--ink-primary)] mb-3">
          {tr('গণিত প্রকাশ পাঠ্যবই — সব ২৬টি অধ্যায় (১.১–২৬.৪)', 'Ganit Prakash Textbook — All 26 Chapters (1.1–26.4)')}
        </h2>
        <div className="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-3 gap-3">
          {chapters.map((ch) => {
            const totalQ = chapterTotals.get(ch.id) ?? 0;
            const m = mastery.per.get(ch.id) ?? { mastered: 0, learning: 0 };
            return (
              <button
                key={ch.id}
                type="button"
                onClick={() => nav.openChapter(ch.id)}
                className="text-left rounded-2xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] p-4 flex items-center gap-3 cursor-pointer hover:border-[var(--accent-teal)] transition"
              >
                <ProgressRing value={m.mastered / Math.max(1, totalQ)} size={48} stroke={5}>
                  {n(ch.id)}
                </ProgressRing>
                <div className="min-w-0 flex-1">
                  <div className="text-sm font-bold text-[var(--ink-primary)] leading-snug line-clamp-2">
                    {lang === 'bn' ? ch.bengaliTitle : ch.title}
                  </div>
                  <div className="text-[11px] text-[var(--ink-muted)] mt-0.5">
                    {BRANCH_LABELS[lang][ch.branch]} · {n(m.mastered)}/{n(totalQ)} {tr('আয়ত্ত', 'mastered')}
                    {m.learning > 0 && <span className="text-[var(--accent-gold)]"> · {n(m.learning)} {tr('রিভিশন', 'revise')}</span>}
                  </div>
                </div>
              </button>
            );
          })}
        </div>
      </section>
    </div>
  );
};
