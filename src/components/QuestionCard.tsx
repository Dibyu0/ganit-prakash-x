import React, { useState } from 'react';
import {
  CheckCircle2,
  ChevronDown,
  ChevronUp,
  Flame,
  ShieldCheck,
  Sparkles,
  Eye,
  EyeOff,
  Bookmark,
  BookmarkCheck,
  Award,
} from 'lucide-react';
import type { Question, ImportanceTier } from '../types/book';
import { MathText } from './MathText';
import { MathDiagram } from './diagrams/MathDiagram';

interface Props {
  question: Question;
  exerciseTitle: string;
  hideSolutionsGlobal: boolean;
  isMastered: boolean;
  onToggleMastered: (id: string) => void;
}

export function getTierStyles(tier: ImportanceTier) {
  switch (tier) {
    case 'Must-Do Board Classic':
      return {
        bg: 'bg-[var(--accent-vermilion)]/12',
        text: 'text-[var(--accent-vermilion)]',
        border: 'border-[var(--accent-vermilion)]/30',
        bar: 'bg-[var(--accent-vermilion)]',
      };
    case 'High Priority':
      return {
        bg: 'bg-[var(--accent-gold)]/14',
        text: 'text-[var(--accent-gold)]',
        border: 'border-[var(--accent-gold)]/30',
        bar: 'bg-[var(--accent-gold)]',
      };
    case 'Important':
      return {
        bg: 'bg-[var(--accent-teal)]/12',
        text: 'text-[var(--accent-teal)]',
        border: 'border-[var(--accent-teal)]/30',
        bar: 'bg-[var(--accent-teal)]',
      };
    default:
      return {
        bg: 'bg-[var(--bg-surface-alt)]',
        text: 'text-[var(--ink-secondary)]',
        border: 'border-[var(--border-subtle)]',
        bar: 'bg-[var(--ink-muted)]',
      };
  }
}

export const QuestionCard: React.FC<Props> = ({
  question,
  exerciseTitle,
  hideSolutionsGlobal,
  isMastered,
  onToggleMastered,
}) => {
  const [localReveal, setLocalReveal] = useState(false);
  const [showAuditDrawer, setShowAuditDrawer] = useState(false);

  const solutionVisible = !hideSolutionsGlobal || localReveal;
  const tierStyle = getTierStyles(question.importance.tier);

  return (
    <article
      id={question.id}
      className={`rounded-2xl border transition-all ${
        isMastered
          ? 'border-[var(--accent-emerald)]/35 bg-[var(--bg-surface)]'
          : 'border-[var(--border-subtle)] bg-[var(--bg-surface)]'
      } shadow-xs overflow-hidden`}
    >
      {/* Top Meta Bar */}
      <div className="px-5 py-3.5 border-b border-[var(--border-subtle)] bg-[var(--bg-surface-alt)]/55 flex flex-wrap items-center justify-between gap-2.5">
        <div className="flex flex-wrap items-center gap-2">
          <span className="px-2.5 py-1 rounded-lg bg-[var(--ink-primary)] text-[var(--bg-surface)] text-xs font-mono-tech font-semibold">
            {exerciseTitle} · Q{question.number}
          </span>
          <span className="px-2 py-0.5 rounded-md border border-[var(--border-subtle)] bg-[var(--bg-surface)] text-[11px] font-medium text-[var(--ink-secondary)]">
            {question.category}
          </span>
          <span className="px-2 py-0.5 rounded-md bg-[var(--accent-indigo)]/10 text-[var(--accent-indigo)] text-[11px] font-mono-tech font-semibold">
            {question.importance.predictedMarks}M · {question.importance.boardSlot}
          </span>
          {question.importance.pyqYears?.length > 0 && (
            <span className="inline-flex items-center gap-1 px-2 py-0.5 rounded-md bg-[var(--accent-gold)]/15 text-[var(--accent-gold)] text-[11px] font-mono-tech font-semibold">
              <Award className="w-3 h-3" />
              PYQ {question.importance.pyqYears.join(', ')}
            </span>
          )}
        </div>

        <div className="flex items-center gap-2">
          {/* Exam Importance Score Pill */}
          <button
            type="button"
            onClick={() => setShowAuditDrawer((v) => !v)}
            className={`inline-flex items-center gap-1.5 px-2.5 py-1 rounded-full border text-xs font-semibold cursor-pointer transition hover:opacity-90 ${tierStyle.bg} ${tierStyle.text} ${tierStyle.border}`}
            title="Click to inspect Multi-Agent Exam Rating & Math Audit"
          >
            <Flame className="w-3.5 h-3.5" />
            <span>{question.importance.score}/100</span>
            <span className="hidden sm:inline">· {question.importance.tier}</span>
          </button>

          {/* Verified Check Badge */}
          {question.verification.verified && (
            <button
              type="button"
              onClick={() => setShowAuditDrawer((v) => !v)}
              className="inline-flex items-center gap-1 px-2 py-1 rounded-full bg-[var(--accent-emerald)]/12 text-[var(--accent-emerald)] text-[11px] font-semibold cursor-pointer hover:opacity-90"
              title={question.verification.auditNote}
            >
              <ShieldCheck className="w-3.5 h-3.5" />
              <span className="hidden md:inline">Rechecked</span>
            </button>
          )}

          {/* Mastered Toggle */}
          <button
            type="button"
            onClick={() => onToggleMastered(question.id)}
            className={`p-1.5 rounded-lg border transition cursor-pointer ${
              isMastered
                ? 'border-[var(--accent-emerald)] bg-[var(--accent-emerald)]/12 text-[var(--accent-emerald)]'
                : 'border-[var(--border-subtle)] bg-[var(--bg-surface)] text-[var(--ink-muted)] hover:text-[var(--ink-primary)]'
            }`}
            title={isMastered ? 'Marked as mastered' : 'Mark as mastered'}
            aria-label="Toggle mastered"
          >
            {isMastered ? <BookmarkCheck className="w-4 h-4" /> : <Bookmark className="w-4 h-4" />}
          </button>
        </div>
      </div>

      {/* Expandable Multi-Agent Rating & Math Verification Drawer */}
      {showAuditDrawer && (
        <div className="px-5 py-3.5 border-b border-[var(--border-subtle)] bg-[var(--bg-blueprint)] grid grid-cols-1 md:grid-cols-2 gap-3 text-xs">
          <div className="rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] p-3">
            <div className="flex items-center justify-between mb-1.5">
              <span className="font-semibold text-[var(--accent-vermilion)] flex items-center gap-1.5">
                <Sparkles className="w-3.5 h-3.5" />
                Exam Strategist Agent Rating
              </span>
              <span className="font-mono-tech font-bold text-[var(--ink-primary)]">
                {question.importance.score} / 100
              </span>
            </div>
            <div className="w-full h-1.5 rounded-full bg-[var(--bg-surface-alt)] overflow-hidden mb-2">
              <div
                className={`h-full rounded-full ${tierStyle.bar}`}
                style={{ width: `${Math.min(100, Math.max(5, question.importance.score))}%` }}
              />
            </div>
            <p className="text-[var(--ink-secondary)] leading-relaxed">
              <MathText text={question.importance.agentConsensus} />
            </p>
          </div>

          <div className="rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] p-3">
            <div className="flex items-center justify-between mb-1.5">
              <span className="font-semibold text-[var(--accent-emerald)] flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5" />
                Math Auditor Verification
              </span>
              <span className="font-mono-tech text-[11px] text-[var(--accent-emerald)] font-semibold">
                {question.verification.verified ? 'PASSED ✓' : 'PENDING'}
              </span>
            </div>
            <div className="text-[11px] font-mono-tech text-[var(--ink-muted)] mb-1">
              Method: {question.verification.method}
            </div>
            <p className="text-[var(--ink-secondary)] leading-relaxed">
              <MathText text={question.verification.auditNote} />
            </p>
          </div>
        </div>
      )}

      {/* Main Content */}
      <div className="p-5 space-y-4">
        {/* Question Statement */}
        <div className="text-[15.5px] leading-relaxed text-[var(--ink-primary)] font-medium">
          <MathText text={question.question} />
        </div>

        {/* Optional Table Data (Statistics, Partnership, etc.) */}
        {question.tableData && (
          <div className="overflow-x-auto rounded-xl border border-[var(--border-subtle)]">
            <table className="w-full text-xs sm:text-sm border-collapse">
              <thead>
                <tr className="bg-[var(--bg-surface-alt)] border-b border-[var(--border-subtle)]">
                  {question.tableData.headers.map((h, i) => (
                    <th
                      key={i}
                      className="px-3 py-2 text-left font-semibold text-[var(--ink-primary)] whitespace-nowrap"
                    >
                      <MathText text={h} />
                    </th>
                  ))}
                </tr>
              </thead>
              <tbody>
                {question.tableData.rows.map((row, rIdx) => (
                  <tr
                    key={rIdx}
                    className="border-b last:border-b-0 border-[var(--border-subtle)] hover:bg-[var(--bg-surface-alt)]/40"
                  >
                    {row.map((cell, cIdx) => (
                      <td
                        key={cIdx}
                        className="px-3 py-2 text-[var(--ink-secondary)] font-mono-tech text-xs whitespace-nowrap"
                      >
                        <MathText text={cell} />
                      </td>
                    ))}
                  </tr>
                ))}
              </tbody>
            </table>
            {question.tableData.caption && (
              <div className="px-3 py-1.5 text-[11px] text-[var(--ink-muted)] bg-[var(--bg-surface-alt)]/40 border-t border-[var(--border-subtle)]">
                <MathText text={question.tableData.caption} />
              </div>
            )}
          </div>
        )}

        {/* Diagram + Solution Responsive Grid */}
        <div className={question.diagram ? 'grid grid-cols-1 xl:grid-cols-12 gap-5 items-start' : ''}>
          {question.diagram && (
            <div className="xl:col-span-5">
              <MathDiagram spec={question.diagram} />
            </div>
          )}

          <div className={question.diagram ? 'xl:col-span-7 space-y-3' : 'space-y-3'}>
            {/* Practice Mode Hide/Show Toggle */}
            {hideSolutionsGlobal && (
              <button
                type="button"
                onClick={() => setLocalReveal((v) => !v)}
                className="inline-flex items-center gap-2 px-3.5 py-2 rounded-xl border border-[var(--accent-teal)]/35 bg-[var(--accent-teal)]/8 text-[var(--accent-teal)] text-xs font-semibold hover:bg-[var(--accent-teal)]/15 transition cursor-pointer"
              >
                {localReveal ? <EyeOff className="w-3.5 h-3.5" /> : <Eye className="w-3.5 h-3.5" />}
                {localReveal ? 'Hide Solution' : 'Reveal Step-by-Step Solution'}
              </button>
            )}

            {solutionVisible && (
              <div className="space-y-3">
                {/* Given & Formula Strip */}
                {(question.given || question.formulaUsed) && (
                  <div className="rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-surface-alt)]/50 px-4 py-2.5 text-xs space-y-1.5">
                    {question.given && (
                      <div className="text-[var(--ink-secondary)]">
                        <span className="font-semibold uppercase tracking-wider text-[10.5px] text-[var(--ink-muted)] mr-2">
                          Given:
                        </span>
                        <MathText text={question.given} />
                      </div>
                    )}
                    {question.formulaUsed && (
                      <div className="text-[var(--accent-teal)] font-medium">
                        <span className="font-semibold uppercase tracking-wider text-[10.5px] text-[var(--ink-muted)] mr-2">
                          Key Rule:
                        </span>
                        <MathText text={question.formulaUsed} />
                      </div>
                    )}
                  </div>
                )}

                {/* Step-by-Step Solution */}
                <ol className="space-y-2.5">
                  {question.steps.map((step, sIdx) => (
                    <li
                      key={sIdx}
                      className="flex gap-3 text-sm leading-relaxed text-[var(--ink-secondary)]"
                    >
                      <span className="shrink-0 w-5 h-5 mt-0.5 rounded-full bg-[var(--bg-surface-alt)] border border-[var(--border-subtle)] text-[11px] font-mono-tech font-semibold text-[var(--ink-muted)] flex items-center justify-center">
                        {sIdx + 1}
                      </span>
                      <div className="min-w-0 flex-1">
                        <MathText text={step} />
                      </div>
                    </li>
                  ))}
                </ol>

                {/* Final Answer Box */}
                <div className="rounded-xl border border-[var(--accent-emerald)]/35 bg-[var(--accent-emerald)]/8 px-4 py-3 flex items-start gap-2.5">
                  <CheckCircle2 className="w-4 h-4 text-[var(--accent-emerald)] shrink-0 mt-0.5" />
                  <div className="text-sm text-[var(--ink-primary)] font-medium leading-relaxed">
                    <span className="text-[11px] uppercase tracking-wider font-bold text-[var(--accent-emerald)] block mb-0.5">
                      Final Verified Answer
                    </span>
                    <MathText text={question.finalAnswer} />
                  </div>
                </div>
              </div>
            )}
          </div>
        </div>

        {/* Footer quick toggle for Agent Insight */}
        <div className="pt-2 border-t border-[var(--border-subtle)] flex items-center justify-between text-xs text-[var(--ink-muted)]">
          <button
            type="button"
            onClick={() => setShowAuditDrawer((v) => !v)}
            className="inline-flex items-center gap-1 hover:text-[var(--ink-primary)] font-medium cursor-pointer"
          >
            {showAuditDrawer ? <ChevronUp className="w-3.5 h-3.5" /> : <ChevronDown className="w-3.5 h-3.5" />}
            {showAuditDrawer ? 'Hide Agent Rating & Math Recheck' : 'Inspect Agent Exam Rating & Math Recheck'}
          </button>
          <span className="font-mono-tech text-[11px]">{question.id}</span>
        </div>
      </div>
    </article>
  );
};
