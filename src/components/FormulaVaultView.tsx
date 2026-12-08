import React, { useState } from 'react';
import { Sigma, BookOpenCheck } from 'lucide-react';
import type { ChapterData } from '../types/book';
import type { Language } from '../types/i18n';
import { BRANCH_LABELS, fmtNum } from '../data/i18n';
import { MathText } from './MathText';
import { TheoremCard } from './TheoremCard';

interface Props {
  chapters: ChapterData[];
  lang: Language;
  onSelectChapter: (chapterId: number) => void;
}

export const FormulaVaultView: React.FC<Props> = ({ chapters, lang, onSelectChapter }) => {
  const [tab, setTab] = useState<'theorems' | 'formulas'>('theorems');
  const bnFont = lang === 'bn' ? 'font-bengali' : '';

  const allTheorems = chapters.flatMap((ch) =>
    (ch.theorems || []).map((th) => ({ chapter: ch, theorem: th }))
  );

  return (
    <div className={`space-y-6 ${bnFont}`}>
      <div className="rounded-2xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] p-6 drafting-grid flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div>
          <span className="inline-flex items-center gap-1.5 px-2.5 py-1 rounded-full bg-[var(--accent-gold)]/15 text-[var(--accent-gold)] text-xs font-semibold mb-2">
            <Sigma className="w-3.5 h-3.5" />
            {lang === 'bn' ? 'মাধ্যমিক দ্রুত পুনর্পাঠ ভাণ্ডার' : 'Madhyamik Rapid Revision Vault'}
          </span>
          <h2 className={`${lang === 'bn' ? 'font-bengali' : 'font-serif-editorial'} text-2xl sm:text-3xl font-bold text-[var(--ink-primary)]`}>
            {lang === 'bn'
              ? 'সকল পর্ষদ উপপাদ্য (৩২–৫০) এবং সম্পূর্ণ সূত্রাবলি'
              : 'All WBBSE Theorems (32–50) & Complete Formula Compendium'}
          </h2>
        </div>

        <div className="flex gap-2 shrink-0">
          <button
            type="button"
            onClick={() => setTab('theorems')}
            className={`px-4 py-2 rounded-xl text-xs font-semibold flex items-center gap-1.5 cursor-pointer transition ${
              tab === 'theorems'
                ? 'bg-[var(--accent-teal)] text-white'
                : 'bg-[var(--bg-surface-alt)] text-[var(--ink-secondary)]'
            }`}
          >
            <BookOpenCheck className="w-4 h-4" />
            {lang === 'bn' ? `উপপাদ্য (${fmtNum(allTheorems.length, lang)})` : `Theorems (${allTheorems.length})`}
          </button>
          <button
            type="button"
            onClick={() => setTab('formulas')}
            className={`px-4 py-2 rounded-xl text-xs font-semibold flex items-center gap-1.5 cursor-pointer transition ${
              tab === 'formulas'
                ? 'bg-[var(--accent-teal)] text-white'
                : 'bg-[var(--bg-surface-alt)] text-[var(--ink-secondary)]'
            }`}
          >
            <Sigma className="w-4 h-4" />
            {lang === 'bn' ? '২৬ অধ্যায়ের সূত্রাবলি' : 'All 26 Chapter Formulas'}
          </button>
        </div>
      </div>

      {tab === 'theorems' ? (
        <div className="space-y-6">
          {allTheorems.map(({ theorem }) => (
            <TheoremCard key={theorem.number} theorem={theorem} lang={lang} />
          ))}
        </div>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {chapters.map((ch) => (
            <div
              key={ch.id}
              className="rounded-2xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] p-5 space-y-3"
            >
              <div className="flex items-start justify-between gap-2 border-b border-[var(--border-subtle)] pb-2.5">
                <div>
                  <div className="text-[11px] font-bold text-[var(--accent-vermilion)]">
                    {lang === 'bn'
                      ? `অধ্যায় ${fmtNum(ch.id, lang)} · ${BRANCH_LABELS.bn[ch.branch]}`
                      : `CHAPTER ${ch.id} · ${ch.branch.toUpperCase()}`}
                  </div>
                  <h3 className="font-bold text-base text-[var(--ink-primary)]">
                    {lang === 'bn' ? ch.bengaliTitle : ch.title}
                  </h3>
                  <div className="text-xs text-[var(--ink-muted)]">
                    {lang === 'bn' ? ch.title : ch.bengaliTitle}
                  </div>
                </div>
                <button
                  type="button"
                  onClick={() => onSelectChapter(ch.id)}
                  className="text-xs font-semibold text-[var(--accent-teal)] hover:underline shrink-0 cursor-pointer"
                >
                  {lang === 'bn' ? 'পড়ুন →' : 'Study →'}
                </button>
              </div>
              <div className="space-y-2.5">
                {ch.keyFormulas.map((f, i) => (
                  <div
                    key={i}
                    className="rounded-xl bg-[var(--bg-surface-alt)]/55 border border-[var(--border-subtle)] px-3.5 py-2.5"
                  >
                    <div className="text-[11px] font-semibold text-[var(--ink-muted)] mb-1">{f.label}</div>
                    <div className="text-sm text-[var(--ink-primary)]">
                      <MathText text={f.latex.includes('$') ? f.latex : `$${f.latex}$`} />
                    </div>
                    {f.note && (
                      <div className="text-[11px] text-[var(--ink-secondary)] mt-1">
                        <MathText text={f.note} />
                      </div>
                    )}
                  </div>
                ))}
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
};
