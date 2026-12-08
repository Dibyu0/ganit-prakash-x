import React, { useState } from 'react';
import { Flame, ShieldCheck, BookOpenCheck, Award, PenLine, Brain, Eye } from 'lucide-react';
import type { TheoremEntry } from '../types/book';
import type { Language } from '../types/i18n';
import { TIER_LABELS, UI_TEXT, fmtNum } from '../data/i18n';
import { useSettings } from '../lib/settings';
import { useProgress } from '../lib/progress';
import { MathText } from './MathText';
import { MathDiagram } from './diagrams/MathDiagram';
import { getTierStyles } from './QuestionCard';
import { Scratchpad } from './Scratchpad';
import { GradeBar, StarButton } from './StudyControls';

interface Props {
  theorem: TheoremEntry;
  lang: Language;
}

export const TheoremCard: React.FC<Props> = ({ theorem, lang }) => {
  const { tr } = useSettings();
  const { grade } = useProgress();
  const tierStyle = getTierStyles(theorem.importance.tier);
  const t = UI_TEXT[lang];
  const id = `th-${theorem.number}`;

  const [practice, setPractice] = useState(false);
  const [shown, setShown] = useState(0);
  const [graded, setGraded] = useState(false);
  const [scratch, setScratch] = useState(false);

  const total = theorem.proofSteps.length;
  const visibleSteps = practice ? shown : total;

  const statementBlock = (
    <div className="space-y-2">
      <div className="font-semibold">
        {t.theoremBadge} {fmtNum(theorem.number, lang)}: {theorem.title}
      </div>
      <MathText text={theorem.statement} />
    </div>
  );

  return (
    <section id={`theorem-${theorem.number}`} className="rounded-2xl border-2 border-[var(--accent-teal)]/30 bg-[var(--bg-surface)] overflow-hidden shadow-sm scroll-mt-36">
      <div className="px-4 sm:px-5 py-3 bg-[var(--accent-teal)]/10 border-b border-[var(--accent-teal)]/20 flex flex-wrap items-center justify-between gap-2">
        <div className="flex flex-wrap items-center gap-2 min-w-0">
          <span className="inline-flex items-center gap-1.5 px-3 py-1 rounded-lg bg-[var(--accent-teal)] text-white text-xs font-bold">
            <BookOpenCheck className="w-3.5 h-3.5" />
            {t.theoremBadge} {fmtNum(theorem.number, lang)}
          </span>
          <h3 className="font-bold text-base text-[var(--ink-primary)]">{theorem.title}</h3>
        </div>
        <div className="flex flex-wrap items-center gap-1.5">
          <span className={`inline-flex items-center gap-1 px-2.5 py-1 rounded-full border text-xs font-semibold ${tierStyle.bg} ${tierStyle.text} ${tierStyle.border}`}>
            <Flame className="w-3.5 h-3.5" />
            {fmtNum(theorem.importance.score, lang)} · {TIER_LABELS[lang][theorem.importance.tier]}
          </span>
          {theorem.importance.pyqYears?.length > 0 && (
            <span className="inline-flex items-center gap-1 px-2 py-1 rounded-full bg-[var(--accent-gold)]/15 text-[var(--accent-gold)] text-[11px] font-semibold">
              <Award className="w-3 h-3" />
              {theorem.importance.pyqYears.map((y) => fmtNum(y, lang)).join(', ')}
            </span>
          )}
          <StarButton id={id} size="sm" />
        </div>
      </div>

      <div className="p-4 sm:p-5 space-y-4">
        <blockquote className="rounded-xl border-l-4 border-[var(--accent-vermilion)] bg-[var(--bg-surface-alt)]/70 px-4 py-3 text-[15px] font-medium text-[var(--ink-primary)] leading-relaxed">
          <MathText text={theorem.statement} />
        </blockquote>

        <div className="flex flex-wrap gap-2">
          <button
            type="button"
            onClick={() => {
              setPractice((p) => !p);
              setShown(0);
              setGraded(false);
            }}
            className={`h-11 px-4 rounded-xl text-sm font-semibold flex items-center gap-2 cursor-pointer ${
              practice ? 'bg-[var(--accent-vermilion)] text-white' : 'border border-[var(--accent-vermilion)] text-[var(--accent-vermilion)]'
            }`}
          >
            <Brain className="w-4 h-4" />
            {practice ? tr('অনুশীলন বন্ধ করো', 'Stop practice') : tr('প্রমাণ মুখস্থ অনুশীলন', 'Practise the proof')}
          </button>
          <button
            type="button"
            onClick={() => setScratch(true)}
            className="h-11 px-4 rounded-xl bg-[var(--bg-surface-alt)] text-sm font-semibold flex items-center gap-2 cursor-pointer"
          >
            <PenLine className="w-4 h-4 text-[var(--accent-teal)]" />
            {tr('লিখে অনুশীলন', 'Write it out')}
          </button>
        </div>

        <div className="grid grid-cols-1 xl:grid-cols-12 gap-5 items-start">
          <div className="xl:col-span-5">
            <MathDiagram spec={theorem.diagram} />
          </div>

          <div className="xl:col-span-7 space-y-3 text-[15px]">
            <div className="rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-surface-alt)]/40 p-3.5 space-y-2">
              <div>
                <span className="text-[11px] font-bold text-[var(--accent-teal)] mr-2">{t.given}</span>
                <span className="text-[var(--ink-secondary)]">
                  <MathText text={theorem.given} />
                </span>
              </div>
              <div>
                <span className="text-[11px] font-bold text-[var(--accent-vermilion)] mr-2">{t.toProve}</span>
                <span className="text-[var(--ink-primary)] font-medium">
                  <MathText text={theorem.toProve} />
                </span>
              </div>
              {theorem.construction && (!practice || shown > 0) && (
                <div>
                  <span className="text-[11px] font-bold text-[var(--accent-gold)] mr-2">{t.construction}</span>
                  <span className="text-[var(--ink-secondary)]">
                    <MathText text={theorem.construction} />
                  </span>
                </div>
              )}
            </div>

            <div>
              <h4 className="text-xs font-bold text-[var(--ink-muted)] mb-2">{t.boardProof}</h4>
              {practice && shown === 0 && (
                <p className="text-sm text-[var(--ink-secondary)] mb-2">
                  {tr('প্রথমে নিজে মনে করে লেখো — তারপর এক এক লাইন খুলে মিলিয়ে নাও।', 'Recall it first, then uncover one line at a time.')}
                </p>
              )}
              <ol className="space-y-2">
                {theorem.proofSteps.slice(0, visibleSteps).map((step, i) => (
                  <li key={i} className="flex gap-2.5 text-[var(--ink-secondary)] leading-relaxed animate-fade-in">
                    <span className="shrink-0 w-6 h-6 mt-0.5 rounded-full bg-[var(--accent-teal)]/12 text-[var(--accent-teal)] text-[11px] font-bold flex items-center justify-center">
                      {fmtNum(i + 1, lang)}
                    </span>
                    <div className="flex-1">
                      <MathText text={step} />
                    </div>
                  </li>
                ))}
              </ol>
              {practice && shown < total && (
                <div className="flex gap-2 mt-3">
                  <button
                    type="button"
                    onClick={() => setShown((s) => s + 1)}
                    className="h-11 px-4 rounded-xl bg-[var(--accent-teal)] text-white text-sm font-semibold cursor-pointer"
                  >
                    {tr('পরের লাইন', 'Next line')} ({fmtNum(shown, lang)}/{fmtNum(total, lang)})
                  </button>
                  <button
                    type="button"
                    onClick={() => setShown(total)}
                    className="h-11 px-4 rounded-xl border border-[var(--border-strong)] text-sm font-semibold flex items-center gap-1.5 cursor-pointer"
                  >
                    <Eye className="w-4 h-4" />
                    {tr('পুরোটা', 'All')}
                  </button>
                </div>
              )}
              {practice && shown >= total && (
                <div className="mt-3 rounded-2xl border border-[var(--border-subtle)] bg-[var(--bg-surface-alt)]/50 p-3 space-y-2">
                  {graded ? (
                    <div className="text-sm font-semibold text-[var(--accent-emerald)]">{tr('রেকর্ড করা হলো ✓', 'Recorded ✓')}</div>
                  ) : (
                    <>
                      <div className="text-xs font-semibold text-[var(--ink-secondary)]">{tr('প্রমাণটা কতটা মনে ছিল?', 'How much did you recall?')}</div>
                      <GradeBar
                        onGrade={(g) => {
                          grade(id, g);
                          setGraded(true);
                        }}
                      />
                    </>
                  )}
                </div>
              )}
            </div>

            <div className="rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-blueprint)] p-3 flex flex-col sm:flex-row sm:items-center justify-between gap-2 text-xs">
              <div className="text-[var(--ink-secondary)]">
                <strong className="text-[var(--accent-vermilion)]">{t.examStrategist} </strong>
                <MathText text={theorem.importance.agentConsensus} />
              </div>
              <div className="shrink-0 inline-flex items-center gap-1 text-[var(--accent-emerald)] font-semibold">
                <ShieldCheck className="w-4 h-4" />
                {t.proofAudited}
              </div>
            </div>
          </div>
        </div>
      </div>

      {scratch && (
        <Scratchpad
          storageKey={`scratch:${id}`}
          title={`${t.theoremBadge} ${fmtNum(theorem.number, lang)}`}
          onClose={() => setScratch(false)}
          preview={statementBlock}
        />
      )}
    </section>
  );
};
