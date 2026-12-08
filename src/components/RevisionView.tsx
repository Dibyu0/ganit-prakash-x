import React, { useEffect, useMemo, useState } from 'react';
import { RotateCcw, Star, StickyNote, CheckCircle2, PlayCircle, AlertTriangle, ChevronRight } from 'lucide-react';
import { useBook, blueprintBranch } from '../lib/book';
import { usePyq } from '../lib/pyq';
import { useProgress, type QProgress } from '../lib/progress';
import { useSettings } from '../lib/settings';
import { dayNumber } from '../lib/storage';
import type { Nav } from '../lib/nav';
import { BRANCH_LABELS, fmtNum, UI_TEXT } from '../data/i18n';
import { SUBJECT_MAP } from '../data/subjects';
import type { MathBranch } from '../types/book';
import { MathText } from './MathText';

type Tab = 'due' | 'learning' | 'starred' | 'notes' | 'mastered';

export const RevisionView: React.FC<{ nav: Nav }> = ({ nav }) => {
  const { qIndex, thIndex, allQ } = useBook();
  const { indexMap: pyqIndex, ensureIndex } = usePyq();
  const { state, dueIds } = useProgress();

  useEffect(() => {
    if (Object.keys(state.q).some((id) => id.startsWith('pyq-'))) {
      ensureIndex();
    }
  }, [state.q, ensureIndex]);
  const { settings, tr } = useSettings();
  const lang = settings.lang;
  const n = (v: number | string) => fmtNum(v, lang);
  const t = UI_TEXT[lang];
  const [tab, setTab] = useState<Tab>(dueIds.length > 0 ? 'due' : 'learning');

  const entries = Object.entries(state.q) as [string, QProgress][];
  const lists: Record<Tab, string[]> = useMemo(
    () => ({
      due: dueIds,
      learning: entries.filter(([, p]) => p.s === 'learning').sort((a, b) => a[1].due - b[1].due).map(([id]) => id),
      starred: entries.filter(([, p]) => p.star).sort((a, b) => b[1].t - a[1].t).map(([id]) => id),
      notes: entries.filter(([, p]) => p.note).sort((a, b) => b[1].t - a[1].t).map(([id]) => id),
      mastered: entries.filter(([, p]) => p.s === 'mastered').sort((a, b) => b[1].t - a[1].t).map(([id]) => id),
    }),
    [state.q, dueIds] // eslint-disable-line react-hooks/exhaustive-deps
  );

  const branchStats = useMemo(() => {
    const map = new Map<MathBranch, { total: number; mastered: number; learning: number }>();
    for (const r of allQ) {
      const b = blueprintBranch(r.chapter.branch);
      const cur = map.get(b) ?? { total: 0, mastered: 0, learning: 0 };
      cur.total++;
      const s = state.q[r.q.id]?.s;
      if (s === 'mastered') cur.mastered++;
      else if (s === 'learning') cur.learning++;
      map.set(b, cur);
    }
    return Array.from(map.entries());
  }, [allQ, state.q]);

  const counts = {
    mastered: lists.mastered.filter((id) => qIndex.has(id)).length,
    learning: lists.learning.filter((id) => qIndex.has(id)).length,
  };
  const mathDueIds = dueIds.filter((id) => qIndex.has(id) || id.startsWith('th-'));
  const total = allQ.length;
  const fresh = Math.max(0, total - counts.mastered - counts.learning);

  const tabs: { id: Tab; label: string; icon: React.ReactNode }[] = [
    { id: 'due', label: tr('আজ রিভিশন', 'Due today'), icon: <RotateCcw className="w-4 h-4" /> },
    { id: 'learning', label: tr('দুর্বল', 'Weak'), icon: <AlertTriangle className="w-4 h-4" /> },
    { id: 'starred', label: tr('বুকমার্ক', 'Bookmarked'), icon: <Star className="w-4 h-4" /> },
    { id: 'notes', label: tr('নোট', 'Notes'), icon: <StickyNote className="w-4 h-4" /> },
    { id: 'mastered', label: tr('আয়ত্ত', 'Mastered'), icon: <CheckCircle2 className="w-4 h-4" /> },
  ];

  const list = lists[tab];
  const today = dayNumber();

  const dueLabel = (p?: QProgress) => {
    if (!p || p.s === 'new') return '';
    const d = p.due - today;
    if (d <= 0) return tr('আজ', 'today');
    if (d === 1) return tr('কাল', 'tomorrow');
    return tr(`${n(d)} দিন পরে`, `in ${d} days`);
  };

  return (
    <div className="space-y-5 pb-4">
      <section className="rounded-3xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] p-5 space-y-4">
        <div className="flex flex-wrap items-end justify-between gap-3">
          <div>
            <h1 className="text-2xl font-bold text-[var(--ink-primary)]">{tr('আমার রিভিশন', 'My revision')}</h1>
            <p className="text-sm text-[var(--ink-secondary)]">
              {tr(
                'যে প্রশ্নে "পারিনি" বা "কিছুটা" দিয়েছ, সেগুলো নির্দিষ্ট দিনে ফিরে আসবে (স্পেসড রিপিটিশন)।',
                'Questions you marked "Couldn\'t" or "Partly" come back on a schedule (spaced repetition).'
              )}
            </p>
          </div>
          {mathDueIds.length > 0 && (
            <button
              type="button"
              onClick={() => nav.startPractice({ title: tr('আজকের রিভিশন', "Today's revision"), ids: mathDueIds })}
              className="h-12 px-5 rounded-xl bg-[var(--accent-indigo)] text-white font-semibold flex items-center gap-2 cursor-pointer"
            >
              <PlayCircle className="w-5 h-5" />
              {tr(`${n(mathDueIds.length)}টি গণিত রিভিশন`, `Review ${mathDueIds.length} Maths`)}
            </button>
          )}
        </div>

        {/* Stacked syllabus bar */}
        <div>
          <div className="flex h-4 rounded-full overflow-hidden bg-[var(--bg-surface-alt)]">
            <div className="bg-[var(--accent-emerald)]" style={{ width: `${(counts.mastered / total) * 100}%` }} />
            <div className="bg-[var(--accent-gold)]" style={{ width: `${(counts.learning / total) * 100}%` }} />
          </div>
          <div className="flex flex-wrap gap-4 mt-2 text-xs text-[var(--ink-secondary)]">
            <span className="flex items-center gap-1.5">
              <span className="w-2.5 h-2.5 rounded-full bg-[var(--accent-emerald)]" />
              {tr('আয়ত্ত', 'Mastered')} {n(counts.mastered)}
            </span>
            <span className="flex items-center gap-1.5">
              <span className="w-2.5 h-2.5 rounded-full bg-[var(--accent-gold)]" />
              {tr('রিভিশনে', 'In revision')} {n(counts.learning)}
            </span>
            <span className="flex items-center gap-1.5">
              <span className="w-2.5 h-2.5 rounded-full bg-[var(--border-strong)]" />
              {tr('এখনও শুরু হয়নি', 'Not started')} {n(fresh)}
            </span>
          </div>
        </div>

        <div className="grid grid-cols-2 md:grid-cols-3 gap-2.5">
          {branchStats.map(([b, s]) => (
            <div key={b} className="rounded-xl bg-[var(--bg-surface-alt)]/60 px-3 py-2.5">
              <div className="flex items-center justify-between text-xs font-semibold text-[var(--ink-primary)]">
                <span>{BRANCH_LABELS[lang][b]}</span>
                <span className="text-[var(--ink-muted)]">
                  {n(Math.round((s.mastered / s.total) * 100))}%
                </span>
              </div>
              <div className="mt-1.5 flex h-2 rounded-full overflow-hidden bg-[var(--bg-surface)]">
                <div className="bg-[var(--accent-emerald)]" style={{ width: `${(s.mastered / s.total) * 100}%` }} />
                <div className="bg-[var(--accent-gold)]" style={{ width: `${(s.learning / s.total) * 100}%` }} />
              </div>
            </div>
          ))}
        </div>
      </section>

      {/* Tabs */}
      <div className="flex gap-2 overflow-x-auto no-scrollbar -mx-1 px-1">
        {tabs.map((tb) => (
          <button
            key={tb.id}
            type="button"
            onClick={() => setTab(tb.id)}
            className={`h-11 px-4 rounded-xl text-sm font-semibold flex items-center gap-2 shrink-0 cursor-pointer transition ${
              tab === tb.id
                ? 'bg-[var(--ink-primary)] text-[var(--bg-surface)]'
                : 'bg-[var(--bg-surface)] border border-[var(--border-subtle)] text-[var(--ink-secondary)]'
            }`}
          >
            {tb.icon}
            {tb.label}
            <span className="text-xs opacity-70">{n(lists[tb.id].length)}</span>
          </button>
        ))}
      </div>

      {list.filter((id) => qIndex.has(id) || id.startsWith('th-')).length > 0 && tab !== 'due' && (
        <button
          type="button"
          onClick={() =>
            nav.startPractice({
              title: tabs.find((x) => x.id === tab)!.label,
              ids: list.filter((id) => qIndex.has(id) || id.startsWith('th-')),
            })
          }
          className="h-11 px-4 rounded-xl border border-[var(--accent-teal)] text-[var(--accent-teal)] text-sm font-semibold flex items-center gap-2 cursor-pointer"
        >
          <PlayCircle className="w-4 h-4" />
          {tr('গণিত ফ্ল্যাশকার্ডে অনুশীলন', 'Practise Maths cards')}
        </button>
      )}

      <div className="space-y-2.5">
        {list.length === 0 && (
          <div className="rounded-2xl border border-dashed border-[var(--border-strong)] p-8 text-center text-sm text-[var(--ink-muted)]">
            {tab === 'due'
              ? tr('আজ কোনো রিভিশন বাকি নেই। নতুন প্রশ্ন অনুশীলন করো!', 'Nothing due today. Practise something new!')
              : tr('এখানে এখনও কিছু নেই।', 'Nothing here yet.')}
          </div>
        )}
        {list.slice(0, 200).map((id) => {
          const p = state.q[id];
          if (id.startsWith('pyq-')) {
            const pm = pyqIndex.get(id);
            if (!pm) return null;
            const subj = SUBJECT_MAP[pm.subjectId];
            return (
              <button
                key={id}
                type="button"
                onClick={() => nav.openPyq(pm.subjectId, pm.year, id)}
                className="w-full text-left rounded-2xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] p-4 flex items-center gap-3 cursor-pointer hover:border-[var(--accent-teal)]"
              >
                <div className="min-w-0 flex-1 space-y-1">
                  <div className="flex flex-wrap items-center gap-2 text-xs">
                    <span className="px-2 py-0.5 rounded-md font-bold text-white" style={{ backgroundColor: subj.accentColor }}>
                      {lang === 'bn' ? subj.shortBn : subj.shortEn} · {n(pm.year)}
                    </span>
                    <span className="font-bold text-[var(--ink-secondary)]">
                      {t.qPrefix}
                      {n(pm.qNo)}
                    </span>
                    {p?.s === 'learning' && (
                      <span className="px-1.5 py-0.5 rounded bg-[var(--accent-gold)]/15 text-[var(--accent-gold)] font-semibold">{dueLabel(p)}</span>
                    )}
                    {p?.star && <Star className="w-3.5 h-3.5 text-[var(--accent-gold)]" fill="currentColor" />}
                  </div>
                  <div className="text-sm text-[var(--ink-primary)] line-clamp-2">
                    <MathText text={lang === 'bn' ? pm.qSnippetBn : pm.qSnippetEn} />
                  </div>
                  {p?.note && (
                    <div className="text-xs text-[var(--accent-gold)] line-clamp-2 flex items-start gap-1">
                      <StickyNote className="w-3.5 h-3.5 shrink-0 mt-0.5" />
                      {p.note}
                    </div>
                  )}
                </div>
                <ChevronRight className="w-4 h-4 text-[var(--ink-muted)] shrink-0" />
              </button>
            );
          }
          if (id.startsWith('th-')) {
            const th = thIndex.get(Number(id.slice(3)));
            if (!th) return null;
            return (
              <button
                key={id}
                type="button"
                onClick={() => nav.openTheorem(th.chapter.id, th.theorem.number)}
                className="w-full text-left rounded-2xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] p-4 flex items-center gap-3 cursor-pointer hover:border-[var(--accent-teal)]"
              >
                <div className="min-w-0 flex-1">
                  <div className="text-xs font-bold text-[var(--accent-teal)]">
                    {t.theoremBadge} {n(th.theorem.number)} · {dueLabel(p)}
                  </div>
                  <div className="text-sm text-[var(--ink-primary)] line-clamp-2">{th.theorem.title}</div>
                </div>
                <ChevronRight className="w-4 h-4 text-[var(--ink-muted)]" />
              </button>
            );
          }
          const ref = qIndex.get(id);
          if (!ref) return null;
          return (
            <button
              key={id}
              type="button"
              onClick={() => nav.openQuestion(ref.chapter.id, ref.exerciseId, id)}
              className="w-full text-left rounded-2xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] p-4 flex items-center gap-3 cursor-pointer hover:border-[var(--accent-teal)]"
            >
              <div className="min-w-0 flex-1 space-y-1">
                <div className="flex flex-wrap items-center gap-2 text-xs">
                  <span className="font-bold text-[var(--accent-teal)]">
                    {ref.exerciseTitle} · {t.qPrefix}
                    {n(ref.q.number)}
                  </span>
                  {p?.s === 'learning' && (
                    <span className="px-1.5 py-0.5 rounded bg-[var(--accent-gold)]/15 text-[var(--accent-gold)] font-semibold">{dueLabel(p)}</span>
                  )}
                  {p?.star && <Star className="w-3.5 h-3.5 text-[var(--accent-gold)]" fill="currentColor" />}
                </div>
                <div className="text-sm text-[var(--ink-primary)] line-clamp-2">
                  <MathText text={ref.q.question} />
                </div>
                {p?.note && (
                  <div className="text-xs text-[var(--accent-gold)] line-clamp-2 flex items-start gap-1">
                    <StickyNote className="w-3.5 h-3.5 shrink-0 mt-0.5" />
                    {p.note}
                  </div>
                )}
              </div>
              <ChevronRight className="w-4 h-4 text-[var(--ink-muted)] shrink-0" />
            </button>
          );
        })}
      </div>
    </div>
  );
};
