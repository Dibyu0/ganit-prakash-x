import React, { useEffect, useMemo, useState } from 'react';
import { ClipboardCheck, Timer, Pause, Play, Send, PenLine, Eye, EyeOff, Trophy, RotateCcw, History, CheckSquare, Square } from 'lucide-react';
import { useBook, blueprintBranch, type QRef } from '../lib/book';
import { useProgress, type MockResult } from '../lib/progress';
import { useSettings } from '../lib/settings';
import { readJSON, writeJSON, seededRandom } from '../lib/storage';
import type { Nav } from '../lib/nav';
import type { QuestionCategory } from '../types/book';
import { BRANCH_LABELS, fmtNum, UI_TEXT } from '../data/i18n';
import { MathText } from './MathText';
import { MathDiagram } from './diagrams/MathDiagram';
import { QuestionBody, QuestionFigure, SolutionSteps, diagramRevealsAnswer } from './QuestionCard';
import { Scratchpad } from './Scratchpad';

interface MockItem {
  key: string;
  kind: 'q' | 'th';
  id: string;
  max: number;
}

interface MockSection {
  key: string;
  slot: string;
  bn: string;
  en: string;
  attempt: number;
  items: MockItem[];
}

interface ActiveMock {
  id: string;
  createdAt: number;
  durationMin: number; // 0 = untimed
  startedAt: number;
  pausedMs: number;
  pausedAt?: number;
  phase: 'exam' | 'review';
  sections: MockSection[];
  scores: Record<string, number>;
  attempted: Record<string, boolean>;
}

const ACTIVE_KEY = 'gp10-mock-active';
const OBJECTIVE: QuestionCategory[] = ['MCQ', 'True/False', 'Fill in Blanks'];
const isGrouped = (num: string) => /[–\-,]/.test(num);
const diagramIsAnswer = (r: QRef) => diagramRevealsAnswer(r.q);

function sectionScore(sec: MockSection, scores: Record<string, number>) {
  const vals = sec.items.map((it) => scores[it.key] ?? 0).sort((a, b) => b - a);
  return vals.slice(0, sec.attempt).reduce((s, v) => s + v, 0);
}
function sectionMax(sec: MockSection) {
  const vals = sec.items.map((it) => it.max).sort((a, b) => b - a);
  return vals.slice(0, sec.attempt).reduce((s, v) => s + v, 0);
}

export const MockTestView: React.FC<{ nav: Nav }> = ({ nav }) => {
  const { allQ, allTh, qIndex, thIndex } = useBook();
  const { state, addMock, grade } = useProgress();
  const { settings, tr } = useSettings();
  const lang = settings.lang;
  const n = (v: number | string) => fmtNum(v, lang);

  const [active, setActive] = useState<ActiveMock | null>(() => readJSON<ActiveMock | null>(ACTIVE_KEY, null));
  const [now, setNow] = useState(Date.now());
  const [openSol, setOpenSol] = useState<Record<string, boolean>>({});
  const [scratchKey, setScratchKey] = useState<string | null>(null);
  const [result, setResult] = useState<(MockResult & { weakIds: string[] }) | null>(null);

  useEffect(() => {
    if (active) writeJSON(ACTIVE_KEY, active);
    else localStorage.removeItem(ACTIVE_KEY);
  }, [active]);

  useEffect(() => {
    if (!active || active.phase !== 'exam') return;
    const t = window.setInterval(() => setNow(Date.now()), 1000);
    return () => window.clearInterval(t);
  }, [active]);

  const remainingMs = useMemo(() => {
    if (!active || active.durationMin === 0) return null;
    const paused = active.pausedMs + (active.pausedAt ? now - active.pausedAt : 0);
    return active.durationMin * 60000 - (now - active.startedAt - paused);
  }, [active, now]);

  useEffect(() => {
    if (active && active.phase === 'exam' && remainingMs !== null && remainingMs <= 0) {
      setActive({ ...active, phase: 'review' });
      window.alert(tr('সময় শেষ! এবার উত্তর মিলিয়ে নিজে নম্বর দাও।', "Time's up! Now check the solutions and mark yourself."));
    }
  }, [remainingMs]); // eslint-disable-line react-hooks/exhaustive-deps

  // ─── Paper generator ───
  const generate = (durationMin: number) => {
    const seed = Date.now() & 0x7fffffff;
    const rand = seededRandom(seed);
    const used = new Set<string>();

    const pick = (filter: (r: QRef) => boolean, k: number, distinctChapters = false): QRef[] => {
      const cands = allQ.filter((r) => !used.has(r.q.id) && filter(r));
      const keyed = cands
        .map((r) => ({ r, key: Math.pow(rand(), 1 / Math.max(0.05, (r.q.importance.score / 100) ** 2)) }))
        .sort((a, b) => b.key - a.key);
      const out: QRef[] = [];
      const chs = new Set<number>();
      for (const { r } of keyed) {
        if (out.length >= k) break;
        if (distinctChapters && chs.has(r.chapter.id) && keyed.length > k * 2) continue;
        out.push(r);
        chs.add(r.chapter.id);
        used.add(r.q.id);
      }
      return out;
    };

    const longPick = (chapters: number[], marks: number, k: number, extra?: (r: QRef) => boolean) => {
      const base = (r: QRef) => chapters.includes(r.chapter.id) && !OBJECTIVE.includes(r.q.category) && (!extra || extra(r));
      let got = pick((r) => base(r) && r.q.importance.predictedMarks === marks, k, true);
      if (got.length < k) got = got.concat(pick((r) => base(r) && r.q.importance.predictedMarks >= marks - 1, k - got.length, true));
      if (got.length < k) got = got.concat(pick(base, k - got.length));
      return got;
    };

    const items = (refs: QRef[], max: number, sec: string): MockItem[] => refs.map((r, i) => ({ key: `${sec}-${i}`, kind: 'q', id: r.q.id, max }));

    const objective: MockItem[] = [];
    const mcq = pick((r) => r.q.category === 'MCQ', 1);
    const fill = pick((r) => r.q.category === 'Fill in Blanks', 1);
    const tf = pick((r) => r.q.category === 'True/False', 1);
    if (mcq[0]) objective.push({ key: 'obj-0', kind: 'q', id: mcq[0].q.id, max: 6 });
    if (fill[0]) objective.push({ key: 'obj-1', kind: 'q', id: fill[0].q.id, max: 5 });
    if (tf[0]) objective.push({ key: 'obj-2', kind: 'q', id: tf[0].q.id, max: 5 });

    const shortQuota: [number[], number][] = [
      [[2, 6, 14], 2],
      [[1, 5, 9, 13], 2],
      [[3, 7, 10, 15, 18, 22], 3],
      [[20, 23, 24, 25], 2],
      [[4, 8, 12, 16, 19], 2],
      [[26], 1],
    ];
    const shorts = shortQuota.flatMap(([chs, k]) =>
      pick((r) => chs.includes(r.chapter.id) && r.q.importance.predictedMarks === 2 && !OBJECTIVE.includes(r.q.category) && !isGrouped(r.q.number), k, true)
    );

    const thPool = allTh.slice().sort(() => rand() - 0.5).slice(0, 2);

    const sections: MockSection[] = [
      { key: 'obj', slot: '১–৩', bn: 'বহু পছন্দভিত্তিক, শূন্যস্থান পূরণ ও সত্য/মিথ্যা', en: 'MCQ, fill in the blanks & true/false', attempt: objective.length, items: objective },
      { key: 's4', slot: '৪', bn: 'সংক্ষিপ্ত উত্তরভিত্তিক প্রশ্ন — যে-কোনো ১০টি', en: 'Short answer — any 10', attempt: 10, items: items(shorts, 2, 's4') },
      { key: 's5', slot: '৫', bn: 'পাটিগণিত — যে-কোনো ১টি', en: 'Arithmetic — any 1', attempt: 1, items: items(longPick([2, 6, 14], 5, 2), 5, 's5') },
      { key: 's6', slot: '৬', bn: 'দ্বিঘাত সমীকরণ — যে-কোনো ১টি', en: 'Quadratic equation — any 1', attempt: 1, items: items(longPick([1], 3, 2), 3, 's6') },
      { key: 's7', slot: '৭', bn: 'দ্বিঘাত করণী / ভেদ — যে-কোনো ১টি', en: 'Surds / variation — any 1', attempt: 1, items: items(longPick([9, 13], 3, 2), 3, 's7') },
      { key: 's8', slot: '৮', bn: 'অনুপাত ও সমানুপাত — যে-কোনো ১টি', en: 'Ratio & proportion — any 1', attempt: 1, items: items(longPick([5], 3, 2), 3, 's8') },
      {
        key: 's9',
        slot: '৯',
        bn: 'উপপাদ্য প্রমাণ — যে-কোনো ১টি',
        en: 'Theorem proof — any 1',
        attempt: 1,
        items: thPool.map((t, i) => ({ key: `s9-${i}`, kind: 'th', id: `th-${t.theorem.number}`, max: 5 })),
      },
      {
        key: 's10',
        slot: '১০',
        bn: 'উপপাদ্যের প্রয়োগ — যে-কোনো ১টি',
        en: 'Geometry rider — any 1',
        attempt: 1,
        items: items(longPick([3, 7, 10, 15, 18, 22], 3, 2, (r) => r.q.category === 'Proof' || r.q.category === 'Theorem Application'), 3, 's10'),
      },
      { key: 's11', slot: '১১', bn: 'সম্পাদ্য — যে-কোনো ১টি', en: 'Construction — any 1', attempt: 1, items: items(longPick([11, 17, 21], 5, 2), 5, 's11') },
      { key: 's12', slot: '১২', bn: 'ত্রিকোণমিতি — যে-কোনো ২টি', en: 'Trigonometry — any 2', attempt: 2, items: items(longPick([20, 23, 24], 3, 3), 3, 's12') },
      { key: 's13', slot: '১৩', bn: 'উচ্চতা ও দূরত্ব — যে-কোনো ১টি', en: 'Heights & distances — any 1', attempt: 1, items: items(longPick([25], 5, 2), 5, 's13') },
      { key: 's14', slot: '১৪', bn: 'পরিমিতি — যে-কোনো ২টি', en: 'Mensuration — any 2', attempt: 2, items: items(longPick([4, 8, 12, 16, 19], 4, 3), 4, 's14') },
      { key: 's15', slot: '১৫', bn: 'রাশিবিজ্ঞান — যে-কোনো ২টি', en: 'Statistics — any 2', attempt: 2, items: items(longPick([26], 4, 3), 4, 's15') },
    ];

    setActive({
      id: `mock-${seed}`,
      createdAt: Date.now(),
      durationMin,
      startedAt: Date.now(),
      pausedMs: 0,
      phase: 'exam',
      sections,
      scores: {},
      attempted: {},
    });
    setOpenSol({});
    setResult(null);
    window.scrollTo({ top: 0 });
  };

  const finishReview = () => {
    if (!active) return;
    let score = 0;
    let total = 0;
    const byBranch: Record<string, { got: number; max: number }> = {};
    const weakIds: string[] = [];
    for (const sec of active.sections) {
      score += sectionScore(sec, active.scores);
      total += sectionMax(sec);
      const ranked = sec.items
        .map((it) => ({ it, s: active.scores[it.key] ?? 0 }))
        .sort((a, b) => b.s - a.s)
        .slice(0, sec.attempt);
      for (const { it, s } of ranked) {
        const branch = it.kind === 'th' ? 'Geometry' : blueprintBranch(qIndex.get(it.id)?.chapter.branch ?? 'Algebra');
        const b = byBranch[branch] ?? { got: 0, max: 0 };
        b.got += s;
        b.max += it.max;
        byBranch[branch] = b;
      }
      for (const it of sec.items) {
        const touched = active.attempted[it.key] || active.scores[it.key] !== undefined;
        if (!touched) continue;
        const ratio = (active.scores[it.key] ?? 0) / it.max;
        grade(it.id, ratio >= 0.8 ? 'good' : ratio >= 0.4 ? 'hard' : 'again');
        if (ratio < 0.8) weakIds.push(it.id);
      }
    }
    const paused = active.pausedMs;
    const minutesUsed = Math.round((Date.now() - active.startedAt - paused) / 60000);
    const r: MockResult = { id: active.id, date: Date.now(), score, total, minutesUsed, byBranch };
    addMock(r);
    setResult({ ...r, weakIds });
    setActive(null);
    window.scrollTo({ top: 0 });
  };

  const fmtClock = (ms: number) => {
    const s = Math.max(0, Math.floor(ms / 1000));
    const h = Math.floor(s / 3600);
    const m = Math.floor((s % 3600) / 60);
    const sec = s % 60;
    return n(`${h}:${String(m).padStart(2, '0')}:${String(sec).padStart(2, '0')}`);
  };

  const scratchPreview = (key: string) => {
    const it = active?.sections.flatMap((s) => s.items).find((i) => i.key === key);
    if (!it) return null;
    if (it.kind === 'th') {
      const th = thIndex.get(Number(it.id.slice(3)));
      return th ? <MathText text={th.theorem.statement} /> : null;
    }
    const ref = qIndex.get(it.id);
    return ref ? <QuestionBody question={ref.q} conceal={active?.phase !== 'review'} /> : null;
  };

  // ─────────── Result screen ───────────
  if (result) {
    const pct = Math.round((result.score / result.total) * 100);
    return (
      <div className="max-w-3xl mx-auto space-y-5 pb-6">
        <div className="rounded-3xl bg-[var(--accent-vermilion)] text-white p-6 text-center space-y-1">
          <Trophy className="w-12 h-12 mx-auto opacity-90" />
          <div className="text-sm opacity-90">{tr('মক টেস্টের ফলাফল', 'Mock test result')}</div>
          <div className="text-5xl font-bold">
            {n(result.score)}
            <span className="text-2xl opacity-80">/{n(result.total)}</span>
          </div>
          <div className="text-sm opacity-90">
            {n(pct)}% · {n(result.minutesUsed)} {tr('মিনিট', 'min')}
          </div>
        </div>
        <div className="rounded-2xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] p-5 space-y-3">
          <h2 className="font-bold text-[var(--ink-primary)]">{tr('বিভাগ অনুযায়ী', 'By branch')}</h2>
          {Object.entries(result.byBranch).map(([b, v]) => (
            <div key={b}>
              <div className="flex justify-between text-sm">
                <span className="font-semibold text-[var(--ink-primary)]">{BRANCH_LABELS[lang][b as keyof (typeof BRANCH_LABELS)['en']] ?? b}</span>
                <span className="text-[var(--ink-secondary)]">
                  {n(v.got)}/{n(v.max)}
                </span>
              </div>
              <div className="h-2.5 rounded-full bg-[var(--bg-surface-alt)] overflow-hidden mt-1">
                <div
                  className={`h-full ${v.got / v.max >= 0.7 ? 'bg-[var(--accent-emerald)]' : v.got / v.max >= 0.4 ? 'bg-[var(--accent-gold)]' : 'bg-[var(--accent-vermilion)]'}`}
                  style={{ width: `${(v.got / Math.max(1, v.max)) * 100}%` }}
                />
              </div>
            </div>
          ))}
        </div>
        <div className="flex flex-wrap gap-2">
          {result.weakIds.length > 0 && (
            <button
              type="button"
              onClick={() => nav.startPractice({ title: tr('মক টেস্টের দুর্বল প্রশ্ন', 'Mock test weak spots'), ids: result.weakIds })}
              className="h-12 px-5 rounded-xl bg-[var(--accent-indigo)] text-white font-semibold flex items-center gap-2 cursor-pointer"
            >
              <RotateCcw className="w-4 h-4" />
              {tr(`দুর্বল ${n(result.weakIds.length)}টি অনুশীলন করো`, `Practise ${result.weakIds.length} weak items`)}
            </button>
          )}
          <button type="button" onClick={() => setResult(null)} className="h-12 px-5 rounded-xl border border-[var(--border-strong)] font-semibold cursor-pointer">
            {tr('ঠিক আছে', 'Done')}
          </button>
        </div>
      </div>
    );
  }

  // ─────────── Landing ───────────
  if (!active) {
    const history = state.mocks;
    const best = history.reduce((m, h) => Math.max(m, h.score), 0);
    return (
      <div className="space-y-6 pb-4">
        <section className="rounded-3xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] p-6 space-y-4 drafting-grid">
          <div className="flex items-start gap-4">
            <div className="w-14 h-14 rounded-2xl bg-[var(--accent-vermilion)]/12 text-[var(--accent-vermilion)] flex items-center justify-center shrink-0">
              <ClipboardCheck className="w-8 h-8" />
            </div>
            <div>
              <h1 className="text-2xl font-bold text-[var(--ink-primary)]">{tr('৯০ নম্বরের মাধ্যমিক মক টেস্ট', '90-mark Madhyamik mock test')}</h1>
              <p className="text-sm text-[var(--ink-secondary)] mt-1">
                {tr(
                  'পর্ষদের প্রশ্নকাঠামো মেনে প্রতিবার নতুন প্রশ্নপত্র — গুরুত্বপূর্ণ প্রশ্ন আসার সম্ভাবনা বেশি। শেষে সমাধান দেখে নিজেই নম্বর দেবে; কম নম্বরের প্রশ্নগুলো রিভিশন তালিকায় চলে যাবে।',
                  'A fresh paper each time following the official blueprint — important questions are more likely. Mark yourself against the solutions; weak items go to revision.'
                )}
              </p>
            </div>
          </div>
          <div className="grid grid-cols-2 md:grid-cols-4 gap-3">
            {[
              { min: 195, bn: 'পূর্ণ পরীক্ষা ৩ ঘ. ১৫ মি.', en: 'Full exam 3h 15m' },
              { min: 120, bn: '২ ঘণ্টা', en: '2 hours' },
              { min: 60, bn: '১ ঘণ্টা', en: '1 hour' },
              { min: 0, bn: 'সময়সীমা ছাড়া', en: 'Untimed' },
            ].map((o) => (
              <button
                key={o.min}
                type="button"
                onClick={() => generate(o.min)}
                className={`h-16 rounded-2xl font-semibold cursor-pointer transition ${
                  o.min === 195 ? 'bg-[var(--accent-vermilion)] text-white' : 'border border-[var(--border-strong)] bg-[var(--bg-surface)] text-[var(--ink-primary)]'
                }`}
              >
                {tr(o.bn, o.en)}
              </button>
            ))}
          </div>
        </section>

        <section className="rounded-2xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] p-5">
          <h2 className="font-bold text-[var(--ink-primary)] flex items-center gap-2 mb-3">
            <History className="w-5 h-5 text-[var(--accent-teal)]" />
            {tr('আগের মক টেস্ট', 'Past mock tests')}
            {history.length > 0 && (
              <span className="text-xs font-semibold text-[var(--ink-muted)]">
                · {tr('সেরা', 'best')} {n(best)}/৯০
              </span>
            )}
          </h2>
          {history.length === 0 ? (
            <p className="text-sm text-[var(--ink-muted)]">{tr('এখনও কোনো মক টেস্ট দাওনি।', 'No mock tests yet.')}</p>
          ) : (
            <>
              <div className="flex items-end gap-2 h-28 mb-3">
                {history
                  .slice(0, 12)
                  .reverse()
                  .map((h) => (
                    <div key={h.id} className="flex-1 flex flex-col items-center justify-end h-full gap-1">
                      <span className="text-[10px] font-semibold text-[var(--ink-secondary)]">{n(h.score)}</span>
                      <div className="w-full rounded-t-md bg-[var(--accent-vermilion)]/70" style={{ height: `${(h.score / h.total) * 100}%` }} />
                    </div>
                  ))}
              </div>
              <div className="divide-y divide-[var(--border-subtle)]">
                {history.slice(0, 10).map((h) => (
                  <div key={h.id} className="flex items-center justify-between py-2 text-sm">
                    <span className="text-[var(--ink-secondary)]">
                      {new Date(h.date).toLocaleDateString(lang === 'bn' ? 'bn-IN' : 'en-IN', { day: 'numeric', month: 'short', hour: '2-digit', minute: '2-digit' })}
                    </span>
                    <span className="font-bold text-[var(--ink-primary)]">
                      {n(h.score)}/{n(h.total)}
                    </span>
                  </div>
                ))}
              </div>
            </>
          )}
        </section>
      </div>
    );
  }

  // ─────────── Exam / review ───────────
  const review = active.phase === 'review';
  const liveScore = active.sections.reduce((s, sec) => s + sectionScore(sec, active.scores), 0);
  const paused = Boolean(active.pausedAt);
  const lowTime = remainingMs !== null && remainingMs < 15 * 60000;
  let qNo = 0;

  return (
    <div className="space-y-5 pb-6">
      {/* Sticky exam bar */}
      <div className="sticky top-16 z-20 -mx-4 sm:-mx-6 lg:-mx-8 px-4 sm:px-6 lg:px-8 py-3 bg-[var(--bg-canvas)]/95 backdrop-blur border-b border-[var(--border-subtle)] flex flex-wrap items-center gap-3">
        {!review ? (
          <>
            <div className={`flex items-center gap-2 text-2xl font-bold tabular-nums ${lowTime ? 'text-[var(--accent-vermilion)]' : 'text-[var(--ink-primary)]'}`}>
              <Timer className="w-6 h-6" />
              {remainingMs === null ? tr('সময়সীমা নেই', 'Untimed') : fmtClock(remainingMs)}
            </div>
            {remainingMs !== null && (
              <button
                type="button"
                onClick={() =>
                  setActive(
                    paused
                      ? { ...active, pausedMs: active.pausedMs + (Date.now() - (active.pausedAt ?? Date.now())), pausedAt: undefined }
                      : { ...active, pausedAt: Date.now() }
                  )
                }
                className="h-11 px-4 rounded-xl border border-[var(--border-strong)] font-semibold flex items-center gap-1.5 cursor-pointer"
              >
                {paused ? <Play className="w-4 h-4" /> : <Pause className="w-4 h-4" />}
                {paused ? tr('চালু', 'Resume') : tr('বিরতি', 'Pause')}
              </button>
            )}
            <button
              type="button"
              onClick={() => {
                if (window.confirm(tr('পরীক্ষা জমা দেবে? এরপর উত্তর মিলিয়ে নম্বর দিতে পারবে।', 'Submit the paper? You will then mark it.')))
                  setActive({ ...active, phase: 'review', pausedAt: undefined });
              }}
              className="ml-auto h-11 px-5 rounded-xl bg-[var(--accent-vermilion)] text-white font-semibold flex items-center gap-1.5 cursor-pointer"
            >
              <Send className="w-4 h-4" />
              {tr('জমা দাও', 'Submit')}
            </button>
          </>
        ) : (
          <>
            <div className="text-2xl font-bold text-[var(--ink-primary)]">
              {n(liveScore)}
              <span className="text-base text-[var(--ink-muted)]">/৯০</span>
            </div>
            <div className="text-xs text-[var(--ink-secondary)] max-w-sm">
              {tr('প্রতিটি প্রশ্নের সমাধান দেখে নিজে নম্বর দাও। "যে-কোনো" অংশে সেরা উত্তরগুলোই গোনা হবে।', 'Check each solution and award marks. Best answers count in "any N" sections.')}
            </div>
            <button type="button" onClick={finishReview} className="ml-auto h-11 px-5 rounded-xl bg-[var(--accent-emerald)] text-white font-semibold cursor-pointer">
              {tr('ফলাফল সংরক্ষণ', 'Save result')}
            </button>
          </>
        )}
      </div>

      {paused && !review ? (
        <div className="rounded-3xl border border-dashed border-[var(--border-strong)] p-12 text-center text-[var(--ink-secondary)]">
          {tr('বিরতি চলছে — প্রশ্ন লুকানো আছে।', 'Paused — questions hidden.')}
        </div>
      ) : (
        active.sections.map((sec) => (
          <section key={sec.key} className="space-y-3">
            <div className="flex flex-wrap items-baseline justify-between gap-2 pb-2 border-b-2 border-[var(--border-subtle)]">
              <h2 className="text-lg font-bold text-[var(--ink-primary)]">
                {tr('প্রশ্ন', 'Q')} {lang === 'bn' ? sec.slot : sec.slot.replace(/[০-৯]/g, (d) => String('০১২৩৪৫৬৭৮৯'.indexOf(d)))} · {tr(sec.bn, sec.en)}
              </h2>
              <span className="text-sm font-semibold text-[var(--accent-teal)]">
                {review ? `${n(sectionScore(sec, active.scores))}/${n(sectionMax(sec))}` : `${n(sectionMax(sec))} ${tr('নম্বর', 'marks')}`}
              </span>
            </div>
            {sec.items.map((it, i) => {
              qNo++;
              const ref = it.kind === 'q' ? qIndex.get(it.id) : undefined;
              const th = it.kind === 'th' ? thIndex.get(Number(it.id.slice(3))) : undefined;
              if (!ref && !th) return null;
              const shown = openSol[it.key];
              return (
                <React.Fragment key={it.key}>
                  {i > 0 && sec.attempt === 1 && (
                    <div className="text-center text-sm font-bold text-[var(--accent-vermilion)]">{tr('অথবা', 'OR')}</div>
                  )}
                  <article className="rounded-2xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] p-4 sm:p-5 space-y-3">
                    <div className="flex items-center justify-between gap-2">
                      <span className="text-xs font-bold text-[var(--ink-muted)]">
                        ({n(qNo)}) · {n(it.max)} {tr('নম্বর', 'marks')}
                        {review && ref && (
                          <span className="ml-2 text-[var(--accent-teal)]">
                            {ref.exerciseTitle} · {UI_TEXT[lang].qPrefix}
                            {n(ref.q.number)}
                          </span>
                        )}
                      </span>
                      {!review && (
                        <button
                          type="button"
                          onClick={() => setActive({ ...active, attempted: { ...active.attempted, [it.key]: !active.attempted[it.key] } })}
                          className={`h-9 px-3 rounded-lg text-xs font-semibold flex items-center gap-1.5 cursor-pointer ${
                            active.attempted[it.key] ? 'bg-[var(--accent-emerald)]/15 text-[var(--accent-emerald)]' : 'bg-[var(--bg-surface-alt)] text-[var(--ink-secondary)]'
                          }`}
                        >
                          {active.attempted[it.key] ? <CheckSquare className="w-4 h-4" /> : <Square className="w-4 h-4" />}
                          {tr('উত্তর করেছি', 'Answered')}
                        </button>
                      )}
                    </div>

                    {ref && (
                      <>
                        <QuestionBody question={ref.q} conceal={!review} />
                        {ref.q.diagram && !diagramIsAnswer(ref) && <QuestionFigure question={ref.q} conceal={!review} compact />}
                      </>
                    )}
                    {th && (
                      <div className="text-[15.5px] font-medium text-[var(--ink-primary)] leading-relaxed">
                        {tr('প্রমাণ করো:', 'Prove:')} <MathText text={th.theorem.statement} />
                      </div>
                    )}

                    <div className="flex flex-wrap gap-2">
                      <button
                        type="button"
                        onClick={() => setScratchKey(it.key)}
                        className="h-11 px-4 rounded-xl bg-[var(--bg-surface-alt)] text-sm font-semibold flex items-center gap-2 cursor-pointer"
                      >
                        <PenLine className="w-4 h-4 text-[var(--accent-teal)]" />
                        {tr('উত্তরপত্র (খাতা)', 'Answer sheet')}
                      </button>
                      {review && (
                        <button
                          type="button"
                          onClick={() => setOpenSol({ ...openSol, [it.key]: !shown })}
                          className="h-11 px-4 rounded-xl border border-[var(--accent-teal)] text-[var(--accent-teal)] text-sm font-semibold flex items-center gap-2 cursor-pointer"
                        >
                          {shown ? <EyeOff className="w-4 h-4" /> : <Eye className="w-4 h-4" />}
                          {shown ? tr('সমাধান লুকাও', 'Hide solution') : tr('সমাধান দেখাও', 'Show solution')}
                        </button>
                      )}
                    </div>

                    {review && shown && ref && (
                      <div className="pt-2 border-t border-[var(--border-subtle)] space-y-3">
                        {ref.q.diagram && diagramIsAnswer(ref) && <MathDiagram spec={ref.q.diagram} compact />}
                        <SolutionSteps question={ref.q} />
                      </div>
                    )}
                    {review && shown && th && (
                      <div className="pt-2 border-t border-[var(--border-subtle)] space-y-3">
                        <MathDiagram spec={th.theorem.diagram} compact />
                        <ol className="space-y-2">
                          {th.theorem.proofSteps.map((s, k) => (
                            <li key={k} className="flex gap-2.5 text-[15px] text-[var(--ink-secondary)]">
                              <span className="shrink-0 w-6 h-6 rounded-full bg-[var(--accent-teal)]/12 text-[var(--accent-teal)] text-[11px] font-bold flex items-center justify-center">
                                {n(k + 1)}
                              </span>
                              <div className="flex-1">
                                <MathText text={s} />
                              </div>
                            </li>
                          ))}
                        </ol>
                      </div>
                    )}

                    {review && (
                      <div className="flex flex-wrap items-center gap-1.5 pt-1">
                        <span className="text-xs font-semibold text-[var(--ink-muted)] mr-1">{tr('পেলাম:', 'Marks:')}</span>
                        {Array.from({ length: it.max + 1 }, (_, v) => (
                          <button
                            key={v}
                            type="button"
                            onClick={() => setActive({ ...active, scores: { ...active.scores, [it.key]: v } })}
                            className={`h-11 w-11 rounded-xl text-sm font-bold cursor-pointer transition ${
                              active.scores[it.key] === v ? 'bg-[var(--accent-teal)] text-white' : 'bg-[var(--bg-surface-alt)] text-[var(--ink-secondary)]'
                            }`}
                          >
                            {n(v)}
                          </button>
                        ))}
                      </div>
                    )}
                  </article>
                </React.Fragment>
              );
            })}
          </section>
        ))
      )}

      {!review && (
        <button
          type="button"
          onClick={() => {
            if (window.confirm(tr('এই মক টেস্ট বাতিল করবে?', 'Discard this mock test?'))) setActive(null);
          }}
          className="text-sm text-[var(--ink-muted)] underline cursor-pointer"
        >
          {tr('টেস্ট বাতিল করো', 'Discard test')}
        </button>
      )}

      {scratchKey && active && (
        <Scratchpad storageKey={`mock:${active.id}:${scratchKey}`} title={tr('উত্তরপত্র', 'Answer sheet')} onClose={() => setScratchKey(null)} preview={scratchPreview(scratchKey)} />
      )}
    </div>
  );
};
