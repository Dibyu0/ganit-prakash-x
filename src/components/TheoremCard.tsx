import React from 'react';
import { Flame, ShieldCheck, BookOpenCheck, Award } from 'lucide-react';
import type { TheoremEntry } from '../types/book';
import { MathText } from './MathText';
import { MathDiagram } from './diagrams/MathDiagram';
import { getTierStyles } from './QuestionCard';

interface Props {
  theorem: TheoremEntry;
}

export const TheoremCard: React.FC<Props> = ({ theorem }) => {
  const tierStyle = getTierStyles(theorem.importance.tier);

  return (
    <section
      id={`theorem-${theorem.number}`}
      className="rounded-2xl border-2 border-[var(--accent-teal)]/30 bg-[var(--bg-surface)] overflow-hidden shadow-sm"
    >
      <div className="px-5 py-3.5 bg-[var(--accent-teal)]/10 border-b border-[var(--accent-teal)]/20 flex flex-wrap items-center justify-between gap-2">
        <div className="flex flex-wrap items-center gap-2.5">
          <span className="inline-flex items-center gap-1.5 px-3 py-1 rounded-lg bg-[var(--accent-teal)] text-white text-xs font-mono-tech font-bold">
            <BookOpenCheck className="w-3.5 h-3.5" />
            WBBSE THEOREM {theorem.number}
          </span>
          <h3 className="font-serif-editorial font-bold text-base text-[var(--ink-primary)]">
            {theorem.title}
          </h3>
          {theorem.bengaliTitle && (
            <span className="font-bengali text-sm text-[var(--ink-secondary)]">
              ({theorem.bengaliTitle})
            </span>
          )}
        </div>

        <div className="flex flex-wrap items-center gap-2">
          <span
            className={`inline-flex items-center gap-1 px-2.5 py-1 rounded-full border text-xs font-semibold ${tierStyle.bg} ${tierStyle.text} ${tierStyle.border}`}
          >
            <Flame className="w-3.5 h-3.5" />
            {theorem.importance.score}/100 · {theorem.importance.tier}
          </span>
          {theorem.importance.pyqYears?.length > 0 && (
            <span className="inline-flex items-center gap-1 px-2 py-1 rounded-full bg-[var(--accent-gold)]/15 text-[var(--accent-gold)] text-[11px] font-mono-tech font-semibold">
              <Award className="w-3 h-3" />
              PYQ {theorem.importance.pyqYears.join(', ')}
            </span>
          )}
        </div>
      </div>

      <div className="p-5 space-y-4">
        {/* Official Statement */}
        <blockquote className="rounded-xl border-l-4 border-[var(--accent-vermilion)] bg-[var(--bg-surface-alt)]/70 px-4 py-3 text-[15px] font-serif-editorial italic text-[var(--ink-primary)] leading-relaxed">
          <MathText text={theorem.statement} />
        </blockquote>

        <div className="grid grid-cols-1 xl:grid-cols-12 gap-5 items-start">
          <div className="xl:col-span-5">
            <MathDiagram spec={theorem.diagram} />
          </div>

          <div className="xl:col-span-7 space-y-3 text-sm">
            <div className="rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-surface-alt)]/40 p-3.5 space-y-2">
              <div>
                <span className="text-[11px] font-bold uppercase tracking-wider text-[var(--accent-teal)] mr-2">
                  Given:
                </span>
                <span className="text-[var(--ink-secondary)]">
                  <MathText text={theorem.given} />
                </span>
              </div>
              <div>
                <span className="text-[11px] font-bold uppercase tracking-wider text-[var(--accent-vermilion)] mr-2">
                  To Prove:
                </span>
                <span className="text-[var(--ink-primary)] font-medium">
                  <MathText text={theorem.toProve} />
                </span>
              </div>
              {theorem.construction && (
                <div>
                  <span className="text-[11px] font-bold uppercase tracking-wider text-[var(--accent-gold)] mr-2">
                    Construction:
                  </span>
                  <span className="text-[var(--ink-secondary)]">
                    <MathText text={theorem.construction} />
                  </span>
                </div>
              )}
            </div>

            <div>
              <h4 className="text-xs font-bold uppercase tracking-wider text-[var(--ink-muted)] mb-2">
                Complete Madhyamik Board Proof (5 Marks)
              </h4>
              <ol className="space-y-2">
                {theorem.proofSteps.map((step, i) => (
                  <li key={i} className="flex gap-2.5 text-[var(--ink-secondary)] leading-relaxed">
                    <span className="shrink-0 w-5 h-5 mt-0.5 rounded-full bg-[var(--accent-teal)]/12 text-[var(--accent-teal)] text-[11px] font-mono-tech font-bold flex items-center justify-center">
                      {i + 1}
                    </span>
                    <div className="flex-1">
                      <MathText text={step} />
                    </div>
                  </li>
                ))}
              </ol>
            </div>

            <div className="rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-blueprint)] p-3 flex flex-col sm:flex-row sm:items-center justify-between gap-2 text-xs">
              <div className="text-[var(--ink-secondary)]">
                <strong className="text-[var(--accent-vermilion)]">Exam Strategist: </strong>
                <MathText text={theorem.importance.agentConsensus} />
              </div>
              <div className="shrink-0 inline-flex items-center gap-1 text-[var(--accent-emerald)] font-semibold">
                <ShieldCheck className="w-4 h-4" />
                Proof Audited
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
};
