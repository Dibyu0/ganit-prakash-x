import React, { useEffect, useMemo, useState } from 'react';
import {
  CheckCircle2,
  Flame,
  ShieldCheck,
  Sparkles,
  Eye,
  Award,
  PenLine,
  StickyNote,
  ListOrdered,
  ChevronDown,
  ChevronUp,
} from 'lucide-react';
import type { Question, ImportanceTier } from '../types/book';
import { CATEGORY_LABELS, TIER_LABELS, UI_TEXT, fmtNum } from '../data/i18n';
import { useSettings } from '../lib/settings';
import { useProgress, type Grade } from '../lib/progress';
import { MathText } from './MathText';
import { MathDiagram } from './diagrams/MathDiagram';
import { Scratchpad } from './Scratchpad';
import { GradeBar, StarButton, StatusControl } from './StudyControls';
import { concealDiagram, isWorkedTable } from '../lib/spoilers';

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

/** Figures that ARE the answer (constructions, ogives, parabolas, charts) — hide them until the solution is revealed. */
export const diagramRevealsAnswer = (q: Question) =>
  !!q.diagram && (q.category === 'Construction' || ['statistics', 'parabola', 'chart'].includes(q.diagram.type));

/** Figure for a question; when `conceal` is set, answer-revealing captions and labels are masked. */
export const QuestionFigure: React.FC<{ question: Question; conceal?: boolean; compact?: boolean }> = ({ question, conceal = false, compact }) => {
  const { tr } = useSettings();
  const neutral = tr('চিত্র', 'Figure');
  const spec = useMemo(
    () => (question.diagram && conceal ? concealDiagram(question.diagram, question, neutral) : question.diagram),
    [question, conceal, neutral]
  );
  if (!spec) return null;
  return <MathDiagram spec={spec} compact={compact} />;
};

/** Renders the question statement + data table (shared by cards, practice, mock tests, scratchpad preview). */
export const QuestionBody: React.FC<{ question: Question; conceal?: boolean }> = ({ question, conceal = false }) => (
  <>
    <div className="text-[15.5px] leading-relaxed text-[var(--ink-primary)] font-medium">
      <MathText text={question.question} />
    </div>
    {question.tableData && !(conceal && isWorkedTable(question)) && (
      <div className="overflow-x-auto rounded-xl border border-[var(--border-subtle)] mt-3">
        <table className="w-full text-xs sm:text-sm border-collapse">
          <thead>
            <tr className="bg-[var(--bg-surface-alt)] border-b border-[var(--border-subtle)]">
              {question.tableData.headers.map((h, i) => (
                <th key={i} className="px-3 py-2 text-left font-semibold text-[var(--ink-primary)] whitespace-nowrap">
                  <MathText text={h} />
                </th>
              ))}
            </tr>
          </thead>
          <tbody>
            {question.tableData.rows.map((row, r) => (
              <tr key={r} className="border-b last:border-b-0 border-[var(--border-subtle)]">
                {row.map((cell, c) => (
                  <td key={c} className="px-3 py-2 text-[var(--ink-secondary)] text-xs whitespace-nowrap">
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
  </>
);

/** Steps + final answer, optionally revealed one step at a time. */
export const SolutionSteps: React.FC<{ question: Question; shown?: number }> = ({ question, shown }) => {
  const { settings } = useSettings();
  const t = UI_TEXT[settings.lang];
  const count = shown ?? question.steps.length;
  const complete = count >= question.steps.length;
  return (
    <div className="space-y-3">
      {(question.given || question.formulaUsed) && (
        <div className="rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-surface-alt)]/50 px-4 py-2.5 text-xs space-y-1.5">
          {question.given && (
            <div className="text-[var(--ink-secondary)]">
              <span className="font-semibold text-[10.5px] text-[var(--ink-muted)] mr-2">{t.given}</span>
              <MathText text={question.given} />
            </div>
          )}
          {question.formulaUsed && (
            <div className="text-[var(--accent-teal)] font-medium">
              <span className="font-semibold text-[10.5px] text-[var(--ink-muted)] mr-2">{t.keyRule}</span>
              <MathText text={question.formulaUsed} />
            </div>
          )}
        </div>
      )}
      <ol className="space-y-2.5">
        {question.steps.slice(0, count).map((step, i) => (
          <li key={i} className="flex gap-3 text-[15px] leading-relaxed text-[var(--ink-secondary)] animate-fade-in">
            <span className="shrink-0 w-6 h-6 mt-0.5 rounded-full bg-[var(--bg-surface-alt)] border border-[var(--border-subtle)] text-[11px] font-semibold text-[var(--ink-muted)] flex items-center justify-center">
              {fmtNum(i + 1, settings.lang)}
            </span>
            <div className="min-w-0 flex-1">
              <MathText text={step} />
            </div>
          </li>
        ))}
      </ol>
      {complete && (
        <div className="rounded-xl border border-[var(--accent-emerald)]/35 bg-[var(--accent-emerald)]/8 px-4 py-3 flex items-start gap-2.5 animate-fade-in">
          <CheckCircle2 className="w-4 h-4 text-[var(--accent-emerald)] shrink-0 mt-0.5" />
          <div className="text-[15px] text-[var(--ink-primary)] font-medium leading-relaxed">
            <span className="text-[11px] font-bold text-[var(--accent-emerald)] block mb-0.5">{t.finalAnswer}</span>
            <MathText text={question.finalAnswer} />
          </div>
        </div>
      )}
    </div>
  );
};

interface Props {
  question: Question;
  exerciseTitle: string;
  chapterId: number;
  exerciseId: string;
}

export const QuestionCard: React.FC<Props> = ({ question, exerciseTitle, chapterId, exerciseId }) => {
  const { settings, tr } = useSettings();
  const { grade, get, setNote, setLast } = useProgress();
  const lang = settings.lang;
  const t = UI_TEXT[lang];
  const quiz = settings.quizMode;

  const [reveal, setReveal] = useState<'hidden' | 'steps' | 'full'>('hidden');
  const [stepsShown, setStepsShown] = useState(1);
  const [graded, setGraded] = useState<Grade | null>(null);
  const [showAudit, setShowAudit] = useState(false);
  const [scratchOpen, setScratchOpen] = useState(false);
  const saved = get(question.id);
  const [noteOpen, setNoteOpen] = useState(Boolean(saved?.note));
  const [noteDraft, setNoteDraft] = useState(saved?.note ?? '');

  useEffect(() => {
    if (!quiz) setReveal('hidden');
  }, [quiz]);

  // Debounced note save
  useEffect(() => {
    if ((saved?.note ?? '') === noteDraft) return;
    const tm = window.setTimeout(() => setNote(question.id, noteDraft), 700);
    return () => window.clearTimeout(tm);
  }, [noteDraft]); // eslint-disable-line react-hooks/exhaustive-deps

  const remember = () => setLast({ chapterId, exerciseId, questionId: question.id });

  const tierStyle = getTierStyles(question.importance.tier);
  const total = question.steps.length;
  const solutionVisible = !quiz || reveal !== 'hidden';
  const shownCount = !quiz || reveal === 'full' ? total : stepsShown;
  const answerShown = shownCount >= total;
  const concealed = quiz && reveal === 'hidden';
  const showDiagram = Boolean(question.diagram) && (!concealed || !diagramRevealsAnswer(question));

  const onGrade = (g: Grade) => {
    grade(question.id, g);
    setGraded(g);
    remember();
  };

  return (
    <article
      className={`rounded-2xl border transition-colors ${
        saved?.s === 'mastered' ? 'border-[var(--accent-emerald)]/40' : 'border-[var(--border-subtle)]'
      } bg-[var(--bg-surface)] shadow-xs overflow-hidden`}
    >
      {/* Meta bar */}
      <div className="px-4 sm:px-5 py-3 border-b border-[var(--border-subtle)] bg-[var(--bg-surface-alt)]/55 flex flex-wrap items-center justify-between gap-2">
        <div className="flex flex-wrap items-center gap-1.5 min-w-0">
          <span className="px-2.5 py-1 rounded-lg bg-[var(--ink-primary)] text-[var(--bg-surface)] text-xs font-semibold">
            {exerciseTitle} · {t.qPrefix}
            {fmtNum(question.number, lang)}
          </span>
          <span className="px-2 py-0.5 rounded-md border border-[var(--border-subtle)] bg-[var(--bg-surface)] text-[11px] font-medium text-[var(--ink-secondary)]">
            {CATEGORY_LABELS[lang][question.category]}
          </span>
          <span className="px-2 py-0.5 rounded-md bg-[var(--accent-indigo)]/10 text-[var(--accent-indigo)] text-[11px] font-semibold">
            {fmtNum(question.importance.predictedMarks, lang)}
            {lang === 'bn' ? ' নম্বর' : 'M'}
          </span>
          {question.importance.pyqYears?.length > 0 && (
            <span className="inline-flex items-center gap-1 px-2 py-0.5 rounded-md bg-[var(--accent-gold)]/15 text-[var(--accent-gold)] text-[11px] font-semibold">
              <Award className="w-3 h-3" />
              {question.importance.pyqYears.map((y) => fmtNum(y, lang)).join(', ')}
            </span>
          )}
          <button
            type="button"
            onClick={() => setShowAudit((v) => !v)}
            className={`inline-flex items-center gap-1 min-h-9 px-2.5 py-1 rounded-full border text-[11px] font-semibold cursor-pointer ${tierStyle.bg} ${tierStyle.text} ${tierStyle.border}`}
          >
            <Flame className="w-3 h-3" />
            {fmtNum(question.importance.score, lang)} · {TIER_LABELS[lang][question.importance.tier]}
          </button>
        </div>
        <div className="flex items-center gap-1.5">
          <StarButton id={question.id} size="sm" />
          <StatusControl id={question.id} />
        </div>
      </div>

      {showAudit && (
        <div className="px-4 sm:px-5 py-3 border-b border-[var(--border-subtle)] bg-[var(--bg-blueprint)] grid grid-cols-1 md:grid-cols-2 gap-3 text-xs">
          <div className="rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] p-3">
            <div className="font-semibold text-[var(--accent-vermilion)] flex items-center gap-1.5 mb-1.5">
              <Sparkles className="w-3.5 h-3.5" />
              {t.examAgentTitle} · {question.importance.boardSlot}
            </div>
            <p className="text-[var(--ink-secondary)] leading-relaxed">
              <MathText text={question.importance.agentConsensus} />
            </p>
          </div>
          <div className="rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] p-3">
            <div className="font-semibold text-[var(--accent-emerald)] flex items-center gap-1.5 mb-1.5">
              <ShieldCheck className="w-3.5 h-3.5" />
              {t.mathAuditTitle}
            </div>
            <p className="text-[var(--ink-secondary)] leading-relaxed">
              <MathText text={question.verification.auditNote} />
            </p>
          </div>
        </div>
      )}

      <div className="p-4 sm:p-5 space-y-4">
        <QuestionBody question={question} conceal={concealed} />

        <div className={showDiagram ? 'grid grid-cols-1 xl:grid-cols-12 gap-5 items-start' : ''}>
          {showDiagram && (
            <div className="xl:col-span-5">
              <QuestionFigure question={question} conceal={concealed} />
            </div>
          )}

          <div className={showDiagram ? 'xl:col-span-7 space-y-3' : 'space-y-3'}>
            {quiz && reveal === 'hidden' && (
              <div className="rounded-2xl border border-dashed border-[var(--accent-teal)]/40 bg-[var(--accent-teal)]/5 p-4 space-y-3">
                <p className="text-sm text-[var(--ink-secondary)]">
                  {tr('আগে নিজে খাতায় করে দেখো, তারপর মিলিয়ে নাও।', 'Try it yourself first, then check.')}
                </p>
                <div className="flex flex-wrap gap-2">
                  <button
                    type="button"
                    onClick={() => {
                      setScratchOpen(true);
                      remember();
                    }}
                    className="h-11 px-4 rounded-xl bg-[var(--ink-primary)] text-[var(--bg-surface)] text-sm font-semibold flex items-center gap-2 cursor-pointer"
                  >
                    <PenLine className="w-4 h-4" />
                    {tr('খাতায় করো', 'Work it out')}
                  </button>
                  <button
                    type="button"
                    onClick={() => {
                      setReveal('steps');
                      setStepsShown(1);
                      remember();
                    }}
                    className="h-11 px-4 rounded-xl border border-[var(--accent-teal)] text-[var(--accent-teal)] text-sm font-semibold flex items-center gap-2 cursor-pointer"
                  >
                    <ListOrdered className="w-4 h-4" />
                    {tr('ধাপে ধাপে সংকেত', 'Hint step by step')}
                  </button>
                  <button
                    type="button"
                    onClick={() => {
                      setReveal('full');
                      remember();
                    }}
                    className="h-11 px-4 rounded-xl border border-[var(--border-strong)] text-[var(--ink-primary)] text-sm font-semibold flex items-center gap-2 cursor-pointer"
                  >
                    <Eye className="w-4 h-4" />
                    {tr('পুরো সমাধান', 'Full solution')}
                  </button>
                </div>
              </div>
            )}

            {solutionVisible && <SolutionSteps question={question} shown={shownCount} />}

            {quiz && reveal === 'steps' && !answerShown && (
              <div className="flex flex-wrap gap-2">
                <button
                  type="button"
                  onClick={() => setStepsShown((n) => Math.min(total, n + 1))}
                  className="h-11 px-4 rounded-xl bg-[var(--accent-teal)] text-white text-sm font-semibold cursor-pointer"
                >
                  {tr('পরের ধাপ', 'Next step')} ({fmtNum(stepsShown, lang)}/{fmtNum(total, lang)})
                </button>
                <button
                  type="button"
                  onClick={() => setReveal('full')}
                  className="h-11 px-4 rounded-xl border border-[var(--border-strong)] text-sm font-semibold cursor-pointer"
                >
                  {tr('উত্তর দেখাও', 'Show answer')}
                </button>
              </div>
            )}

            {quiz && solutionVisible && answerShown && (
              <div className="rounded-2xl border border-[var(--border-subtle)] bg-[var(--bg-surface-alt)]/50 p-3 space-y-2">
                {graded ? (
                  <div className="text-sm font-semibold text-[var(--accent-emerald)] flex items-center gap-2">
                    <CheckCircle2 className="w-4 h-4" />
                    {graded === 'good'
                      ? tr('দারুণ! কিছুদিন পরে আবার দেখানো হবে।', 'Nice! It will come back in a few days.')
                      : tr('রিভিশন তালিকায় রাখা হলো — কাল আবার দেখানো হবে।', 'Added to revision — it will come back soon.')}
                  </div>
                ) : (
                  <>
                    <div className="text-xs font-semibold text-[var(--ink-secondary)]">{tr('তুমি কেমন পেরেছিলে?', 'How did you do?')}</div>
                    <GradeBar onGrade={onGrade} />
                  </>
                )}
              </div>
            )}
          </div>
        </div>

        {/* Tool row */}
        <div className="pt-3 border-t border-[var(--border-subtle)] flex flex-wrap items-center gap-2">
          <button
            type="button"
            onClick={() => {
              setScratchOpen(true);
              remember();
            }}
            className="h-10 px-3 rounded-xl bg-[var(--bg-surface-alt)] text-[var(--ink-primary)] text-xs font-semibold flex items-center gap-1.5 cursor-pointer"
          >
            <PenLine className="w-4 h-4 text-[var(--accent-teal)]" />
            {tr('খাতা', 'Scratchpad')}
          </button>
          <button
            type="button"
            onClick={() => setNoteOpen((v) => !v)}
            className={`h-10 px-3 rounded-xl text-xs font-semibold flex items-center gap-1.5 cursor-pointer ${
              saved?.note ? 'bg-[var(--accent-gold)]/15 text-[var(--accent-gold)]' : 'bg-[var(--bg-surface-alt)] text-[var(--ink-primary)]'
            }`}
          >
            <StickyNote className="w-4 h-4" />
            {tr('নোট', 'Note')}
          </button>
          <button
            type="button"
            onClick={() => setShowAudit((v) => !v)}
            className="h-10 px-3 rounded-xl text-xs font-medium text-[var(--ink-muted)] flex items-center gap-1 cursor-pointer ml-auto"
          >
            {showAudit ? <ChevronUp className="w-3.5 h-3.5" /> : <ChevronDown className="w-3.5 h-3.5" />}
            {tr('পরীক্ষক ও যাচাই', 'Exam & audit')}
          </button>
        </div>

        {noteOpen && (
          <textarea
            value={noteDraft}
            onChange={(e) => setNoteDraft(e.target.value)}
            onBlur={() => setNote(question.id, noteDraft)}
            rows={3}
            placeholder={tr('নিজের নোট লেখো — কোথায় ভুল হয়, কোন সূত্র মনে রাখতে হবে…', 'Your note — where you slip up, what to remember…')}
            className="w-full rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-canvas)] px-3 py-2 text-sm text-[var(--ink-primary)] focus:outline-none focus:border-[var(--accent-gold)]"
          />
        )}
      </div>

      {scratchOpen && (
        <Scratchpad
          storageKey={`scratch:${question.id}`}
          title={`${exerciseTitle} · ${t.qPrefix}${fmtNum(question.number, lang)}`}
          onClose={() => setScratchOpen(false)}
          preview={<QuestionBody question={question} conceal={quiz} />}
        />
      )}
    </article>
  );
};
