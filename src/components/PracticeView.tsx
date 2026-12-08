import React, { useEffect, useMemo, useRef, useState } from 'react';
import { X, Eye, ListOrdered, PenLine, RotateCcw, Sigma, BookOpenCheck, Crosshair, Shuffle, Star, Layers, PlayCircle, CheckCircle2 } from 'lucide-react';
import { useBook, type QRef, type ThRef } from '../lib/book';
import { useProgress, type Grade } from '../lib/progress';
import { useSettings } from '../lib/settings';
import { shuffle } from '../lib/storage';
import type { DeckSpec, Nav } from '../lib/nav';
import type { ChapterData } from '../types/book';
import { fmtNum, UI_TEXT } from '../data/i18n';
import { MathText } from './MathText';
import { MathDiagram } from './diagrams/MathDiagram';
import { QuestionBody, QuestionFigure, SolutionSteps, diagramRevealsAnswer } from './QuestionCard';
import { Scratchpad } from './Scratchpad';
import { GradeBar } from './StudyControls';

type Card =
  | { kind: 'q'; id: string; ref: QRef }
  | { kind: 'th'; id: string; ref: ThRef }
  | { kind: 'f'; id: string; chapter: ChapterData; label: string; latex: string; note?: string };

interface Props {
  nav: Nav;
  deck: DeckSpec | 'formulas' | null;
  onDeckConsumed: () => void;
}

export const PracticeView: React.FC<Props> = ({ nav, deck, onDeckConsumed }) => {
  const { chapters, allQ, qIndex, thIndex, allTh } = useBook();
  const { state, dueIds, grade } = useProgress();
  const { settings, tr } = useSettings();
  const lang = settings.lang;
  const n = (v: number | string) => fmtNum(v, lang);

  const [session, setSession] = useState<{ title: string; cards: Card[] } | null>(null);
  const [idx, setIdx] = useState(0);
  const [reveal, setReveal] = useState<'front' | 'steps' | 'full'>('front');
  const [stepsShown, setStepsShown] = useState(1);
  const [results, setResults] = useState<Record<string, Grade>>({});
  const [scratch, setScratch] = useState(false);

  // custom builder
  const [chapterSel, setChapterSel] = useState<Set<number>>(new Set());
  const [marksSel, setMarksSel] = useState<Set<number>>(new Set());
  const [onlyMustDo, setOnlyMustDo] = useState(false);
  const [skipMastered, setSkipMastered] = useState(true);
  const [count, setCount] = useState(20);

  const formulaCards = useMemo<Card[]>(
    () =>
      chapters.flatMap((ch) =>
        ch.keyFormulas.map((f, i) => ({ kind: 'f' as const, id: `f-${ch.id}-${i}`, chapter: ch, label: f.label, latex: f.latex, note: f.note }))
      ),
    [chapters]
  );

  const toCards = (ids: string[]): Card[] =>
    ids
      .map((id): Card | null => {
        if (id.startsWith('th-')) {
          const ref = thIndex.get(Number(id.slice(3)));
          return ref ? { kind: 'th', id, ref } : null;
        }
        const ref = qIndex.get(id);
        return ref ? { kind: 'q', id, ref } : null;
      })
      .filter((c): c is Card => c !== null);

  const start = (title: string, cards: Card[]) => {
    if (cards.length === 0) return;
    setSession({ title, cards });
    setIdx(0);
    setReveal('front');
    setStepsShown(1);
    setResults({});
    window.scrollTo({ top: 0 });
  };

  // Deck handed over from another view
  useEffect(() => {
    if (!deck) return;
    if (deck === 'formulas') start(tr('সূত্র ফ্ল্যাশকার্ড', 'Formula cards'), shuffle(formulaCards));
    else start(deck.title, toCards(deck.ids));
    onDeckConsumed();
  }, [deck]); // eslint-disable-line react-hooks/exhaustive-deps

  const pool = useMemo(() => {
    return allQ.filter((r) => {
      if (chapterSel.size > 0 && !chapterSel.has(r.chapter.id)) return false;
      if (marksSel.size > 0 && !marksSel.has(r.q.importance.predictedMarks)) return false;
      if (onlyMustDo && r.q.importance.tier !== 'Must-Do Board Classic') return false;
      if (skipMastered && state.q[r.q.id]?.s === 'mastered') return false;
      return true;
    });
  }, [allQ, chapterSel, marksSel, onlyMustDo, skipMastered, state.q]);

  const card = session?.cards[idx];
  const done = session && idx >= session.cards.length;

  const next = (g?: Grade) => {
    if (!session || !card) return;
    if (g) {
      if (card.kind !== 'f') grade(card.id, g);
      setResults((r) => ({ ...r, [card.id]: g }));
    }
    setIdx((i) => i + 1);
    setReveal('front');
    setStepsShown(1);
    setDrag(0);
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  // Swipe-to-grade (only once the answer is visible)
  const [drag, setDrag] = useState(0);
  const dragStart = useRef<{ x: number; y: number; id: number } | null>(null);
  const answerVisible =
    reveal === 'full' || (card?.kind === 'q' && reveal === 'steps' && stepsShown >= card.ref.q.steps.length) || (card?.kind === 'th' && reveal === 'steps' && stepsShown >= card.ref.theorem.proofSteps.length);

  const onPointerDown = (e: React.PointerEvent) => {
    if (!answerVisible || e.pointerType === 'mouse') return;
    if ((e.target as HTMLElement).closest('button, a, input, textarea')) return;
    dragStart.current = { x: e.clientX, y: e.clientY, id: e.pointerId };
  };
  const onPointerMove = (e: React.PointerEvent) => {
    const s = dragStart.current;
    if (!s || s.id !== e.pointerId) return;
    const dx = e.clientX - s.x;
    const dy = e.clientY - s.y;
    if (Math.abs(dy) > Math.abs(dx) * 1.2 && Math.abs(drag) < 10) return; // vertical scroll wins
    setDrag(dx);
  };
  const onPointerUp = () => {
    if (!dragStart.current) return;
    dragStart.current = null;
    if (drag > 120) next('good');
    else if (drag < -120) next('again');
    else setDrag(0);
  };

  // Keyboard shortcuts (for tablets with keyboards)
  useEffect(() => {
    if (!session || done || scratch) return;
    const onKey = (e: KeyboardEvent) => {
      if ((e.target as HTMLElement)?.tagName === 'TEXTAREA' || (e.target as HTMLElement)?.tagName === 'INPUT') return;
      if (e.key === ' ') {
        e.preventDefault();
        setReveal('full');
      } else if (answerVisible && e.key === '1') next('again');
      else if (answerVisible && e.key === '2') next('hard');
      else if (answerVisible && e.key === '3') next('good');
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  });

  // ─────────────── Session screen ───────────────
  if (session) {
    const total = session.cards.length;
    if (done) {
      const vals = Object.values(results);
      const good = vals.filter((g) => g === 'good').length;
      const hard = vals.filter((g) => g === 'hard').length;
      const again = vals.filter((g) => g === 'again').length;
      const missed = session.cards.filter((c) => results[c.id] && results[c.id] !== 'good');
      return (
        <div className="max-w-2xl mx-auto py-6 space-y-5 text-center">
          <CheckCircle2 className="w-16 h-16 mx-auto text-[var(--accent-emerald)]" />
          <h1 className="text-2xl font-bold text-[var(--ink-primary)]">{tr('সেশন শেষ!', 'Session complete!')}</h1>
          <p className="text-[var(--ink-secondary)]">{session.title}</p>
          <div className="grid grid-cols-3 gap-3">
            <div className="rounded-2xl bg-[var(--accent-emerald)]/12 p-4">
              <div className="text-3xl font-bold text-[var(--accent-emerald)]">{n(good)}</div>
              <div className="text-xs font-semibold text-[var(--ink-secondary)]">{tr('পেরেছি', 'Got it')}</div>
            </div>
            <div className="rounded-2xl bg-[var(--accent-gold)]/12 p-4">
              <div className="text-3xl font-bold text-[var(--accent-gold)]">{n(hard)}</div>
              <div className="text-xs font-semibold text-[var(--ink-secondary)]">{tr('কিছুটা', 'Partly')}</div>
            </div>
            <div className="rounded-2xl bg-[var(--accent-vermilion)]/12 p-4">
              <div className="text-3xl font-bold text-[var(--accent-vermilion)]">{n(again)}</div>
              <div className="text-xs font-semibold text-[var(--ink-secondary)]">{tr('পারিনি', "Couldn't")}</div>
            </div>
          </div>
          <div className="flex flex-wrap justify-center gap-2 pt-2">
            {missed.length > 0 && (
              <button
                type="button"
                onClick={() => start(tr('ভুলগুলো আবার', 'Retry missed'), shuffle(missed))}
                className="h-12 px-5 rounded-xl bg-[var(--accent-vermilion)] text-white font-semibold flex items-center gap-2 cursor-pointer"
              >
                <RotateCcw className="w-4 h-4" />
                {tr(`ভুল ${n(missed.length)}টি আবার করো`, `Retry ${missed.length} missed`)}
              </button>
            )}
            <button
              type="button"
              onClick={() => setSession(null)}
              className="h-12 px-5 rounded-xl border border-[var(--border-strong)] font-semibold cursor-pointer"
            >
              {tr('নতুন সেশন', 'New session')}
            </button>
            <button type="button" onClick={() => nav.go('home')} className="h-12 px-5 rounded-xl border border-[var(--border-strong)] font-semibold cursor-pointer">
              {tr('হোম', 'Home')}
            </button>
          </div>
        </div>
      );
    }

    if (!card) return null;
    const rot = drag / 25;
    const tint = drag > 60 ? 'ring-4 ring-[var(--accent-emerald)]/50' : drag < -60 ? 'ring-4 ring-[var(--accent-vermilion)]/50' : '';
    const label =
      card.kind === 'q'
        ? `${card.ref.exerciseTitle} · ${UI_TEXT[lang].qPrefix}${n(card.ref.q.number)}`
        : card.kind === 'th'
          ? `${UI_TEXT[lang].theoremBadge} ${n(card.ref.theorem.number)}`
          : lang === 'bn'
            ? card.chapter.bengaliTitle
            : card.chapter.title;

    return (
      <div className="max-w-3xl mx-auto space-y-4 pb-6">
        {/* Session header */}
        <div className="flex items-center gap-3">
          <button
            type="button"
            onClick={() => setSession(null)}
            aria-label={tr('বন্ধ', 'Close')}
            className="w-11 h-11 rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] flex items-center justify-center cursor-pointer"
          >
            <X className="w-5 h-5" />
          </button>
          <div className="flex-1 min-w-0">
            <div className="flex items-center justify-between text-xs font-semibold text-[var(--ink-secondary)] mb-1">
              <span className="truncate">{session.title}</span>
              <span>
                {n(idx + 1)}/{n(total)}
              </span>
            </div>
            <div className="h-2 rounded-full bg-[var(--bg-surface-alt)] overflow-hidden">
              <div className="h-full bg-[var(--accent-teal)] transition-all" style={{ width: `${(idx / total) * 100}%` }} />
            </div>
          </div>
        </div>

        {/* Card */}
        <div
          className={`rounded-3xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] shadow-sm p-5 sm:p-6 space-y-4 select-none ${tint}`}
          style={{ transform: `translateX(${drag}px) rotate(${rot}deg)`, transition: dragStart.current ? 'none' : 'transform 200ms ease', touchAction: 'pan-y' }}
          onPointerDown={onPointerDown}
          onPointerMove={onPointerMove}
          onPointerUp={onPointerUp}
          onPointerCancel={onPointerUp}
        >
          <div className="text-xs font-bold text-[var(--accent-teal)]">{label}</div>

          {card.kind === 'q' && (
            <>
              <QuestionBody question={card.ref.q} conceal={reveal === 'front'} />
              {card.ref.q.diagram && (reveal !== 'front' || !diagramRevealsAnswer(card.ref.q)) && (
                <QuestionFigure question={card.ref.q} conceal={reveal === 'front'} compact />
              )}
              {reveal !== 'front' && (
                <SolutionSteps question={card.ref.q} shown={reveal === 'full' ? card.ref.q.steps.length : stepsShown} />
              )}
            </>
          )}

          {card.kind === 'th' && (
            <>
              <div className="text-lg font-bold text-[var(--ink-primary)]">{card.ref.theorem.title}</div>
              <div className="rounded-xl border-l-4 border-[var(--accent-vermilion)] bg-[var(--bg-surface-alt)]/70 px-4 py-3 text-[15px]">
                <MathText text={card.ref.theorem.statement} />
              </div>
              <p className="text-sm text-[var(--ink-secondary)]">{tr('প্রদত্ত, প্রামাণ্য, অঙ্কন ও প্রমাণ মনে করে লেখো।', 'Recall given, to prove, construction and proof.')}</p>
              {reveal !== 'front' && (
                <>
                  <MathDiagram spec={card.ref.theorem.diagram} compact />
                  <ol className="space-y-2">
                    {card.ref.theorem.proofSteps.slice(0, reveal === 'full' ? undefined : stepsShown).map((s, i) => (
                      <li key={i} className="flex gap-2.5 text-[15px] text-[var(--ink-secondary)] animate-fade-in">
                        <span className="shrink-0 w-6 h-6 rounded-full bg-[var(--accent-teal)]/12 text-[var(--accent-teal)] text-[11px] font-bold flex items-center justify-center">
                          {n(i + 1)}
                        </span>
                        <div className="flex-1">
                          <MathText text={s} />
                        </div>
                      </li>
                    ))}
                  </ol>
                </>
              )}
            </>
          )}

          {card.kind === 'f' && (
            <div className="py-6 text-center space-y-4">
              <div className="text-xl font-bold text-[var(--ink-primary)]">{card.label}</div>
              {reveal !== 'front' ? (
                <div className="space-y-2 animate-fade-in">
                  <div className="text-2xl text-[var(--accent-teal)]">
                    <MathText text={card.latex.includes('$') ? card.latex : `$$${card.latex}$$`} />
                  </div>
                  {card.note && (
                    <div className="text-sm text-[var(--ink-secondary)]">
                      <MathText text={card.note} />
                    </div>
                  )}
                </div>
              ) : (
                <div className="text-sm text-[var(--ink-muted)]">{tr('সূত্রটা মনে করো, তারপর উল্টে দেখো', 'Recall the formula, then flip')}</div>
              )}
            </div>
          )}
        </div>

        {/* Controls */}
        {!answerVisible ? (
          <div className="flex flex-wrap gap-2">
            {card.kind !== 'f' && (
              <button
                type="button"
                onClick={() => setScratch(true)}
                className="h-14 px-5 rounded-2xl bg-[var(--bg-surface)] border border-[var(--border-subtle)] font-semibold flex items-center gap-2 cursor-pointer"
              >
                <PenLine className="w-5 h-5 text-[var(--accent-teal)]" />
                {tr('খাতা', 'Scratchpad')}
              </button>
            )}
            {card.kind !== 'f' && (
              <button
                type="button"
                onClick={() => {
                  if (reveal === 'front') {
                    setReveal('steps');
                    setStepsShown(1);
                  } else setStepsShown((s) => s + 1);
                }}
                className="h-14 px-5 rounded-2xl border border-[var(--accent-teal)] text-[var(--accent-teal)] font-semibold flex items-center gap-2 cursor-pointer"
              >
                <ListOrdered className="w-5 h-5" />
                {reveal === 'steps' ? tr('পরের ধাপ', 'Next step') : tr('সংকেত', 'Hint')}
              </button>
            )}
            <button
              type="button"
              onClick={() => setReveal('full')}
              className="flex-1 min-w-[160px] h-14 px-5 rounded-2xl bg-[var(--accent-teal)] text-white font-semibold flex items-center justify-center gap-2 cursor-pointer"
            >
              <Eye className="w-5 h-5" />
              {card.kind === 'f' ? tr('উল্টে দেখো', 'Flip') : tr('উত্তর দেখাও', 'Show answer')}
            </button>
          </div>
        ) : (
          <div className="space-y-2">
            <GradeBar onGrade={next} large />
            <p className="text-center text-[11px] text-[var(--ink-muted)]">
              {tr('কার্ড ডানে সোয়াইপ = পেরেছি, বাঁয়ে = পারিনি', 'Swipe card right = got it, left = couldn’t')}
            </p>
          </div>
        )}

        {scratch && card.kind !== 'f' && (
          <Scratchpad
            storageKey={`scratch:${card.id}`}
            title={label}
            onClose={() => setScratch(false)}
            preview={card.kind === 'q' ? <QuestionBody question={card.ref.q} conceal /> : <MathText text={card.ref.theorem.statement} />}
          />
        )}
      </div>
    );
  }

  // ─────────────── Deck builder ───────────────
  const isBookId = (id: string) => qIndex.has(id) || id.startsWith('th-');
  const mathDueIds = dueIds.filter(isBookId);
  const mustDoIds = allQ.filter((r) => r.q.importance.tier === 'Must-Do Board Classic' && state.q[r.q.id]?.s !== 'mastered').map((r) => r.q.id);
  const starredIds = Object.entries(state.q)
    .filter(([id, p]) => p.star && isBookId(id))
    .map(([id]) => id);
  const weakIds = Object.entries(state.q)
    .filter(([id, p]) => p.s === 'learning' && isBookId(id))
    .map(([id]) => id);

  const quick: { title: string; sub: string; icon: React.ReactNode; color: string; onClick: () => void; disabled?: boolean }[] = [
    {
      title: tr('আজকের রিভিশন', "Today's revision"),
      sub: tr(`${n(mathDueIds.length)}টি বাকি`, `${mathDueIds.length} due`),
      icon: <RotateCcw className="w-6 h-6" />,
      color: 'var(--accent-indigo)',
      onClick: () => start(tr('আজকের রিভিশন', "Today's revision"), toCards(mathDueIds)),
      disabled: mathDueIds.length === 0,
    },
    {
      title: tr('অবশ্যপাঠ্য মিক্স', 'Must-Do mix'),
      sub: tr(`${n(mustDoIds.length)}টি থেকে ২০টি`, `20 of ${mustDoIds.length}`),
      icon: <Crosshair className="w-6 h-6" />,
      color: 'var(--accent-vermilion)',
      onClick: () => start(tr('অবশ্যপাঠ্য মিক্স', 'Must-Do mix'), toCards(shuffle(mustDoIds).slice(0, 20))),
      disabled: mustDoIds.length === 0,
    },
    {
      title: tr('দুর্বল প্রশ্ন', 'Weak questions'),
      sub: tr(`${n(weakIds.length)}টি`, `${weakIds.length}`),
      icon: <Layers className="w-6 h-6" />,
      color: 'var(--accent-gold)',
      onClick: () => start(tr('দুর্বল প্রশ্ন', 'Weak questions'), toCards(shuffle(weakIds))),
      disabled: weakIds.length === 0,
    },
    {
      title: tr('বুকমার্ক', 'Bookmarked'),
      sub: tr(`${n(starredIds.length)}টি`, `${starredIds.length}`),
      icon: <Star className="w-6 h-6" />,
      color: 'var(--accent-gold)',
      onClick: () => start(tr('বুকমার্ক', 'Bookmarked'), toCards(starredIds)),
      disabled: starredIds.length === 0,
    },
    {
      title: tr('সূত্র ফ্ল্যাশকার্ড', 'Formula cards'),
      sub: tr(`${n(formulaCards.length)}টি সূত্র`, `${formulaCards.length} formulas`),
      icon: <Sigma className="w-6 h-6" />,
      color: 'var(--accent-teal)',
      onClick: () => start(tr('সূত্র ফ্ল্যাশকার্ড', 'Formula cards'), shuffle(formulaCards)),
    },
    {
      title: tr('উপপাদ্যের প্রমাণ', 'Theorem proofs'),
      sub: tr(`${n(allTh.length)}টি উপপাদ্য`, `${allTh.length} theorems`),
      icon: <BookOpenCheck className="w-6 h-6" />,
      color: 'var(--accent-emerald)',
      onClick: () => start(tr('উপপাদ্যের প্রমাণ', 'Theorem proofs'), shuffle(allTh.map((ref) => ({ kind: 'th' as const, id: `th-${ref.theorem.number}`, ref })))),
    },
  ];

  const toggle = <T,>(set: Set<T>, v: T, apply: (s: Set<T>) => void) => {
    const next = new Set(set);
    if (next.has(v)) next.delete(v);
    else next.add(v);
    apply(next);
  };

  return (
    <div className="space-y-6 pb-4">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div>
          <h1 className="text-2xl font-bold text-[var(--ink-primary)]">{tr('অনুশীলন', 'Practice')}</h1>
          <p className="text-sm text-[var(--ink-secondary)]">{tr('একটা একটা কার্ড — আগে নিজে করো, তারপর মেলাও।', 'One card at a time — attempt first, then check.')}</p>
        </div>
        <button
          type="button"
          onClick={() => nav.go('mock')}
          className="h-12 px-5 rounded-xl bg-[var(--accent-vermilion)] text-white font-semibold cursor-pointer"
        >
          {tr('৯০ নম্বরের মক টেস্ট →', '90-mark mock test →')}
        </button>
      </div>

      <section className="grid grid-cols-2 md:grid-cols-3 gap-3">
        {quick.map((d) => (
          <button
            key={d.title}
            type="button"
            disabled={d.disabled}
            onClick={d.onClick}
            className="text-left rounded-2xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] p-4 space-y-2 cursor-pointer disabled:opacity-40 disabled:cursor-not-allowed hover:border-[var(--accent-teal)] transition min-h-[112px]"
          >
            <div className="w-11 h-11 rounded-xl flex items-center justify-center" style={{ color: d.color, background: `color-mix(in srgb, ${d.color} 14%, transparent)` }}>
              {d.icon}
            </div>
            <div className="font-bold text-[var(--ink-primary)]">{d.title}</div>
            <div className="text-xs text-[var(--ink-muted)]">{d.sub}</div>
          </button>
        ))}
      </section>

      <section className="rounded-3xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] p-5 space-y-4">
        <h2 className="text-lg font-bold text-[var(--ink-primary)] flex items-center gap-2">
          <Shuffle className="w-5 h-5 text-[var(--accent-teal)]" />
          {tr('নিজের মতো সেশন বানাও', 'Build your own session')}
        </h2>

        <div>
          <div className="text-xs font-semibold text-[var(--ink-muted)] mb-2">{tr('অধ্যায় (কিছু না বাছলে সব)', 'Chapters (none = all)')}</div>
          <div className="flex flex-wrap gap-1.5">
            {chapters.map((ch) => (
              <button
                key={ch.id}
                type="button"
                onClick={() => toggle(chapterSel, ch.id, setChapterSel)}
                title={lang === 'bn' ? ch.bengaliTitle : ch.title}
                aria-label={`${tr('অধ্যায়', 'Chapter')} ${ch.id}`}
                className={`h-10 min-w-10 px-2.5 rounded-lg text-sm font-semibold cursor-pointer transition ${
                  chapterSel.has(ch.id) ? 'bg-[var(--accent-teal)] text-white' : 'bg-[var(--bg-surface-alt)] text-[var(--ink-secondary)]'
                }`}
              >
                {n(ch.id)}
              </button>
            ))}
          </div>
          {chapterSel.size > 0 && (
            <div className="text-xs text-[var(--ink-secondary)] mt-2 line-clamp-2">
              {chapters
                .filter((c) => chapterSel.has(c.id))
                .map((c) => (lang === 'bn' ? c.bengaliTitle : c.title))
                .join(' · ')}
            </div>
          )}
        </div>

        <div className="flex flex-wrap gap-6">
          <div>
            <div className="text-xs font-semibold text-[var(--ink-muted)] mb-2">{tr('নম্বর', 'Marks')}</div>
            <div className="flex gap-1.5">
              {[1, 2, 3, 4, 5].map((m) => (
                <button
                  key={m}
                  type="button"
                  onClick={() => toggle(marksSel, m, setMarksSel)}
                  className={`h-10 w-12 rounded-lg text-sm font-semibold cursor-pointer ${
                    marksSel.has(m) ? 'bg-[var(--accent-indigo)] text-white' : 'bg-[var(--bg-surface-alt)] text-[var(--ink-secondary)]'
                  }`}
                >
                  {n(m)}
                </button>
              ))}
            </div>
          </div>
          <div>
            <div className="text-xs font-semibold text-[var(--ink-muted)] mb-2">{tr('কতগুলো', 'How many')}</div>
            <div className="flex gap-1.5">
              {[10, 20, 30, 50].map((c) => (
                <button
                  key={c}
                  type="button"
                  onClick={() => setCount(c)}
                  className={`h-10 w-12 rounded-lg text-sm font-semibold cursor-pointer ${
                    count === c ? 'bg-[var(--ink-primary)] text-[var(--bg-surface)]' : 'bg-[var(--bg-surface-alt)] text-[var(--ink-secondary)]'
                  }`}
                >
                  {n(c)}
                </button>
              ))}
            </div>
          </div>
        </div>

        <div className="flex flex-wrap gap-2">
          <label className="h-11 px-3 rounded-xl bg-[var(--bg-surface-alt)] flex items-center gap-2 text-sm font-medium cursor-pointer">
            <input type="checkbox" checked={onlyMustDo} onChange={(e) => setOnlyMustDo(e.target.checked)} className="w-5 h-5 accent-[var(--accent-vermilion)]" />
            {tr('শুধু অবশ্যপাঠ্য', 'Must-Do only')}
          </label>
          <label className="h-11 px-3 rounded-xl bg-[var(--bg-surface-alt)] flex items-center gap-2 text-sm font-medium cursor-pointer">
            <input type="checkbox" checked={skipMastered} onChange={(e) => setSkipMastered(e.target.checked)} className="w-5 h-5 accent-[var(--accent-teal)]" />
            {tr('আয়ত্ত করা প্রশ্ন বাদ', 'Skip mastered')}
          </label>
        </div>

        <button
          type="button"
          disabled={pool.length === 0}
          onClick={() => start(tr('কাস্টম সেশন', 'Custom session'), shuffle(pool).slice(0, count).map((r) => ({ kind: 'q' as const, id: r.q.id, ref: r })))}
          className="w-full h-14 rounded-2xl bg-[var(--accent-teal)] text-white text-base font-semibold flex items-center justify-center gap-2 cursor-pointer disabled:opacity-40"
        >
          <PlayCircle className="w-5 h-5" />
          {tr(`শুরু করো (${n(Math.min(count, pool.length))}/${n(pool.length)})`, `Start (${Math.min(count, pool.length)} of ${pool.length})`)}
        </button>
      </section>
    </div>
  );
};
