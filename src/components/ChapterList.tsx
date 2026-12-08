import React from 'react';
import { useBook } from '../lib/book';
import { useProgress } from '../lib/progress';
import { useSettings } from '../lib/settings';
import { BRANCH_LABELS, fmtNum } from '../data/i18n';
import { ProgressRing } from './StudyControls';

export const ChapterList: React.FC<{ activeId?: number; onPick: (id: number) => void }> = ({ activeId, onPick }) => {
  const { chapters, allQ, chapterTotals } = useBook();
  const { state } = useProgress();
  const { settings, tr } = useSettings();
  const lang = settings.lang;

  const mastered = new Map<number, number>();
  for (const r of allQ) if (state.q[r.q.id]?.s === 'mastered') mastered.set(r.chapter.id, (mastered.get(r.chapter.id) ?? 0) + 1);

  return (
    <div className="p-2 space-y-1">
      <div className="px-3 pt-2 pb-1 text-xs font-semibold text-[var(--ink-muted)]">{tr('অধ্যায় ১ – ২৬', 'Chapters 1 – 26')}</div>
      {chapters.map((ch) => {
        const total = chapterTotals.get(ch.id) ?? 0;
        const m = mastered.get(ch.id) ?? 0;
        const active = ch.id === activeId;
        return (
          <button
            key={ch.id}
            type="button"
            onClick={() => onPick(ch.id)}
            className={`w-full text-left px-3 py-2.5 rounded-xl transition cursor-pointer flex items-center gap-3 ${
              active ? 'bg-[var(--accent-teal)]/12 border border-[var(--accent-teal)]/35' : 'hover:bg-[var(--bg-surface-alt)] border border-transparent'
            }`}
          >
            <ProgressRing value={m / Math.max(1, total)} size={36} stroke={4}>
              {fmtNum(ch.id, lang)}
            </ProgressRing>
            <div className="min-w-0 flex-1">
              <div className="text-sm font-semibold text-[var(--ink-primary)] truncate">{lang === 'bn' ? ch.bengaliTitle : ch.title}</div>
              <div className="text-[11px] text-[var(--ink-muted)] truncate">
                {BRANCH_LABELS[lang][ch.branch]} · {fmtNum(m, lang)}/{fmtNum(total, lang)}
              </div>
            </div>
          </button>
        );
      })}
    </div>
  );
};
