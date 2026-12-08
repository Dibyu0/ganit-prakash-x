import React, { useEffect, useMemo, useState } from 'react';
import {
  CheckCircle2,
  XCircle,
  Flame,
  Eye,
  EyeOff,
  PenLine,
  StickyNote,
  Sparkles,
  BookOpen,
  Repeat,
  Languages,
  ChevronDown,
  ChevronUp,
} from 'lucide-react';
import type { PyqQuestion, SubjectMeta } from '../types/pyq';
import type { DiagramSpec } from '../types/book';
import { TIER_LABELS, fmtNum } from '../data/i18n';
import { useSettings } from '../lib/settings';
import { useProgress, type Grade } from '../lib/progress';
import { MathText } from './MathText';
import { MathDiagram } from './diagrams/MathDiagram';
import { Scratchpad } from './Scratchpad';
import { GradeBar, StarButton, StatusControl } from './StudyControls';
import { getTierStyles } from './QuestionCard';

const OPT_LABELS_BN = ['ক', 'খ', 'গ', 'ঘ'];
const OPT_LABELS_EN = ['a', 'b', 'c', 'd'];

const TYPE_LABELS: Record<string, { bn: string; en: string }> = {
  mcq: { bn: 'MCQ', en: 'MCQ' },
  vsa: { bn: 'অতি সংক্ষিপ্ত', en: 'VSA' },
  tf: { bn: 'সত্য / মিথ্যা', en: 'True / False' },
  fill: { bn: 'শূন্যস্থান পূরণ', en: 'Fill in Blank' },
  match: { bn: 'স্তম্ভ মেলানো', en: 'Match Columns' },
  short: { bn: 'সংক্ষিপ্ত উত্তর', en: 'Short Answer' },
  long: { bn: 'দীর্ঘ উত্তর', en: 'Long Answer' },
  numerical: { bn: 'গাণিতিক সমস্যা', en: 'Numerical' },
  diagram: { bn: 'চিহ্নিত চিত্র', en: 'Diagram' },
  map: { bn: 'মানচিত্র চিহ্নিতকরণ', en: 'Map Pointing' },
  grammar: { bn: 'ব্যাকরণ', en: 'Grammar' },
  writing: { bn: 'রচনা / লিখন', en: 'Writing Skill' },
  comprehension: { bn: 'বোধপরীক্ষণ', en: 'Comprehension' },
};

function concealPyqDiagram(spec: DiagramSpec, neutralTitle: string): DiagramSpec {
  if (spec.type === 'map-india') return { ...spec, title: neutralTitle, caption: undefined, concealed: true };
  if (spec.type === 'science') return { ...spec, title: neutralTitle, caption: undefined, concealed: true };
  return { ...spec, title: neutralTitle, caption: undefined };
}

interface Props {
  q: PyqQuestion;
  subject: SubjectMeta;
  year: number;
  highlight?: boolean;
  onMcqAttempt?: (id: string, correct: boolean) => void;
}

export const PyqQuestionCard: React.FC<Props> = ({ q, subject, year, highlight = false, onMcqAttempt }) => {
  const { settings, tr } = useSettings();
  const { grade, get, setNote } = useProgress();
  const appLang = settings.lang;
  const quiz = settings.quizMode;

  // Smart default language for language subjects while still letting the user toggle
  const [flipLang, setFlipLang] = useState(false);
  const effectiveLang: 'bn' | 'en' = useMemo(() => {
    let base: 'bn' | 'en' = appLang;
    if (subject.paperMedium === 'en-primary') base = 'en';
    else if (subject.paperMedium === 'bn-primary') base = 'bn';
    return flipLang ? (base === 'bn' ? 'en' : 'bn') : base;
  }, [appLang, subject.paperMedium, flipLang]);

  const [revealed, setRevealed] = useState(!quiz);
  const [pickedOpt, setPickedOpt] = useState<number | null>(null);
  const [graded, setGraded] = useState<Grade | null>(null);
  const [passageOpen, setPassageOpen] = useState(true);
  const [showTip, setShowTip] = useState(false);
  const [scratchOpen, setScratchOpen] = useState(false);

  const saved = get(q.id);
  const [noteOpen, setNoteOpen] = useState(Boolean(saved?.note));
  const [noteDraft, setNoteDraft] = useState(saved?.note ?? '');

  useEffect(() => {
    setRevealed(!quiz);
    setPickedOpt(null);
  }, [quiz, q.id]);

  useEffect(() => {
    if ((saved?.note ?? '') === noteDraft) return;
    const tm = window.setTimeout(() => setNote(q.id, noteDraft), 700);
    return () => window.clearTimeout(tm);
  }, [noteDraft]); // eslint-disable-line react-hooks/exhaustive-deps

  const questionText = effectiveLang === 'bn' ? q.questionBn : q.questionEn;
  const answerText = effectiveLang === 'bn' ? q.answerBn : q.answerEn;
  const steps = (effectiveLang === 'bn' ? q.stepsBn : q.stepsEn) ?? [];
  const options = (effectiveLang === 'bn' ? q.optionsBn : q.optionsEn) ?? [];
  const topicLabel = appLang === 'bn' ? q.topicBn : q.topicEn;
  const examinerTip = appLang === 'bn' ? q.examinerTipBn : q.examinerTipEn;

  // For English paper when appLang === 'bn', show helpful Bengali companion hint/explanation
  const showBnCompanion = subject.paperMedium === 'en-primary' && appLang === 'bn' && !flipLang && q.questionBn && q.questionBn !== q.questionEn;

  const isMcq = q.type === 'mcq' && options.length === 4 && typeof q.correctOptionIndex === 'number';
  const concealed = quiz && !revealed;
  const tierStyle = getTierStyles(q.importanceTier);
  const typeMeta = TYPE_LABELS[q.type] ?? { bn: q.type, en: q.type };
  const n = (v: number | string) => fmtNum(v, appLang);

  const diagramSpec = useMemo(() => {
    if (!q.diagram) return undefined;
    const baseSpec: DiagramSpec =
      q.diagram.type === 'map-india' && !q.diagram.imageSlug
        ? { ...q.diagram, imageSlug: `${subject.id}-${year}` }
        : q.diagram;
    if (!concealed) return baseSpec;
    return concealPyqDiagram(baseSpec, tr('চিত্র / মানচিত্র', 'Figure / Map'));
  }, [q.diagram, subject.id, year, concealed, tr]);

  const handleOptionTap = (idx: number) => {
    if (!isMcq) return;
    setPickedOpt(idx);
    const isCorrect = idx === q.correctOptionIndex;
    onMcqAttempt?.(q.id, isCorrect);
    if (!revealed) setRevealed(true);
  };

  const handleGrade = (g: Grade) => {
    grade(q.id, g);
    setGraded(g);
  };

  const hideDiagramBeforeReveal =
    concealed && q.diagram && !['map-india', 'science', 'geometry', 'heights', 'solid3d'].includes(q.diagram.type);

  return (
    <article
      className={`rounded-2xl border transition-all bg-[var(--bg-surface)] shadow-xs overflow-hidden ${
        highlight
          ? 'ring-2 ring-[var(--accent-vermilion)] border-[var(--accent-vermilion)]'
          : saved?.s === 'mastered'
            ? 'border-[var(--accent-emerald)]/45'
            : 'border-[var(--border-subtle)]'
      }`}
    >
      {/* Header Meta Bar */}
      <div className="px-4 sm:px-5 py-3 border-b border-[var(--border-subtle)] bg-[var(--bg-surface-alt)]/55 flex flex-wrap items-center justify-between gap-2">
        <div className="flex flex-wrap items-center gap-1.5 min-w-0">
          <span
            className="px-2.5 py-1 rounded-lg text-white text-xs font-bold shrink-0"
            style={{ backgroundColor: subject.accentColor }}
          >
            {n(year)} · {tr('প্রশ্ন', 'Q')} {fmtNum(q.qNo, appLang)}
          </span>
          <span className="px-2 py-0.5 rounded-md border border-[var(--border-subtle)] bg-[var(--bg-surface)] text-[11px] font-semibold text-[var(--ink-secondary)]">
            {appLang === 'bn' ? typeMeta.bn : typeMeta.en}
          </span>
          <span className="px-2 py-0.5 rounded-md bg-[var(--accent-indigo)]/10 text-[var(--accent-indigo)] text-[11px] font-bold">
            {n(q.marks)} {tr('নম্বর', 'M')}
          </span>
          <span className="px-2 py-0.5 rounded-md bg-[var(--bg-surface)] border border-[var(--border-subtle)] text-[11px] text-[var(--ink-muted)] truncate max-w-[200px]">
            {topicLabel}
          </span>
          {q.repeatedYears && q.repeatedYears.length > 1 && (
            <span className="inline-flex items-center gap-1 px-2 py-0.5 rounded-md bg-[var(--accent-gold)]/15 text-[var(--accent-gold)] text-[11px] font-semibold">
              <Repeat className="w-3 h-3" />
              {q.repeatedYears.map((y) => n(y)).join(', ')}
            </span>
          )}
          <span
            className={`inline-flex items-center gap-1 px-2 py-0.5 rounded-full border text-[11px] font-semibold ${tierStyle.bg} ${tierStyle.text} ${tierStyle.border}`}
          >
            <Flame className="w-3 h-3" />
            {n(q.importanceScore)} · {TIER_LABELS[appLang][q.importanceTier]}
          </span>
        </div>

        <div className="flex items-center gap-1.5">
          <StarButton id={q.id} size="sm" />
          <StatusControl id={q.id} compact />
        </div>
      </div>

      <div className="p-4 sm:p-5 space-y-4">
        {/* Optional Reading Passage (Seen/Unseen/Translation) */}
        {q.passage && (
          <div className="rounded-xl border border-[var(--border-strong)] bg-[var(--bg-canvas)] overflow-hidden">
            <button
              type="button"
              aria-expanded={passageOpen}
              onClick={() => setPassageOpen((v) => !v)}
              className="w-full min-h-11 px-3.5 py-2.5 flex items-center justify-between text-xs font-bold text-[var(--accent-teal)] bg-[var(--bg-surface-alt)]/60 cursor-pointer"
            >
              <span className="flex items-center gap-1.5">
                <BookOpen className="w-3.5 h-3.5" />
                {passageOpen
                  ? tr('পাঠ্যাংশ / অনুচ্ছেদ (লুকাতে ট্যাপ করো)', 'Reading Passage (tap to collapse)')
                  : tr('পাঠ্যাংশ / অনুচ্ছেদ (পড়তে ট্যাপ করো)', 'Reading Passage (tap to expand)')}
              </span>
              {passageOpen ? <ChevronUp className="w-4 h-4" /> : <ChevronDown className="w-4 h-4" />}
            </button>
            {passageOpen && (
              <div className="px-4 py-3 text-sm leading-relaxed text-[var(--ink-secondary)] whitespace-pre-line border-t border-[var(--border-subtle)] max-h-72 overflow-y-auto">
                <MathText text={q.passage} />
              </div>
            )}
          </div>
        )}

        {/* Question Statement */}
        <div className="space-y-1.5">
          <div className="text-[15.5px] leading-relaxed text-[var(--ink-primary)] font-semibold whitespace-pre-line">
            <MathText text={questionText} />
          </div>
          {showBnCompanion && (
            <div className="text-xs text-[var(--ink-muted)] leading-relaxed bg-[var(--bg-surface-alt)]/50 rounded-lg px-3 py-1.5">
              <span className="font-bold text-[var(--accent-teal)] mr-1.5">বাংলা অর্থ:</span>
              <MathText text={q.questionBn} />
            </div>
          )}
        </div>

        {/* Interactive MCQ Options */}
        {isMcq && (
          <div className="grid grid-cols-1 sm:grid-cols-2 gap-2">
            {options.map((opt, idx) => {
              const isCorrect = idx === q.correctOptionIndex;
              const isPicked = pickedOpt === idx;
              const showResult = revealed || pickedOpt !== null;
              let cls =
                'border-[var(--border-subtle)] bg-[var(--bg-canvas)] text-[var(--ink-primary)] hover:border-[var(--accent-teal)]';
              if (showResult) {
                if (isCorrect) {
                  cls = 'border-[var(--accent-emerald)] bg-[var(--accent-emerald)]/12 text-[var(--ink-primary)] font-semibold';
                } else if (isPicked && !isCorrect) {
                  cls = 'border-[var(--accent-vermilion)] bg-[var(--accent-vermilion)]/12 text-[var(--accent-vermilion)]';
                } else {
                  cls = 'border-[var(--border-subtle)] bg-[var(--bg-surface-alt)]/40 text-[var(--ink-muted)]';
                }
              }
              return (
                <button
                  key={idx}
                  type="button"
                  onClick={() => handleOptionTap(idx)}
                  className={`min-h-12 px-3.5 py-2.5 rounded-xl border text-left text-sm flex items-center gap-2.5 cursor-pointer transition ${cls}`}
                >
                  <span
                    className={`w-7 h-7 rounded-lg text-xs font-bold flex items-center justify-center shrink-0 ${
                      showResult && isCorrect
                        ? 'bg-[var(--accent-emerald)] text-white'
                        : showResult && isPicked && !isCorrect
                          ? 'bg-[var(--accent-vermilion)] text-white'
                          : 'bg-[var(--bg-surface-alt)] text-[var(--ink-secondary)]'
                    }`}
                  >
                    {effectiveLang === 'bn' ? OPT_LABELS_BN[idx] : OPT_LABELS_EN[idx]}
                  </span>
                  <span className="flex-1 leading-snug">
                    <MathText text={opt} />
                  </span>
                  {showResult && isCorrect && <CheckCircle2 className="w-4 h-4 text-[var(--accent-emerald)] shrink-0" />}
                  {showResult && isPicked && !isCorrect && <XCircle className="w-4 h-4 text-[var(--accent-vermilion)] shrink-0" />}
                </button>
              );
            })}
          </div>
        )}

        {/* Optional Data Table (for Match A-B or comparison tables — hide comparison/solution tables in Quiz Mode until revealed!) */}
        {q.tableData && (!concealed || q.type === 'match') && (
          <div className="overflow-x-auto rounded-xl border border-[var(--border-subtle)]">
            <table className="w-full text-xs sm:text-sm border-collapse">
              <thead>
                <tr className="bg-[var(--bg-surface-alt)] border-b border-[var(--border-subtle)]">
                  {q.tableData.headers.map((h, i) => (
                    <th key={i} className="px-3 py-2 text-left font-bold text-[var(--ink-primary)]">
                      <MathText text={h} />
                    </th>
                  ))}
                </tr>
              </thead>
              <tbody>
                {q.tableData.rows.map((row, r) => (
                  <tr key={r} className="border-b last:border-b-0 border-[var(--border-subtle)]">
                    {row.map((cell, c) => (
                      <td key={c} className="px-3 py-2 text-[var(--ink-secondary)] align-top">
                        <MathText text={cell} />
                      </td>
                    ))}
                  </tr>
                ))}
              </tbody>
            </table>
            {q.tableData.caption && (
              <div className="px-3 py-1.5 text-[11px] text-[var(--ink-muted)] bg-[var(--bg-surface-alt)]/40 border-t border-[var(--border-subtle)]">
                <MathText text={q.tableData.caption} />
              </div>
            )}
          </div>
        )}

        {/* Diagram + Solution Layout */}
        <div className={diagramSpec && !hideDiagramBeforeReveal ? 'grid grid-cols-1 xl:grid-cols-12 gap-5 items-start' : ''}>
          {diagramSpec && !hideDiagramBeforeReveal && (
            <div className="xl:col-span-5">
              <MathDiagram spec={diagramSpec} />
            </div>
          )}

          <div className={diagramSpec && !hideDiagramBeforeReveal ? 'xl:col-span-7 space-y-3' : 'space-y-3'}>
            {/* Quiz Mode Concealed Gate */}
            {concealed ? (
              <div className="rounded-2xl border border-dashed border-[var(--accent-teal)]/45 bg-[var(--accent-teal)]/5 p-4 flex flex-wrap items-center justify-between gap-3">
                <p className="text-sm text-[var(--ink-secondary)]">
                  {isMcq
                    ? tr('উপরের চারটি বিকল্প থেকে সঠিক উত্তরটি ট্যাপ করো।', 'Tap one of the 4 choices above to check your answer.')
                    : tr('আগে নিজে উত্তর ভাবো বা খাতায় লেখো, তারপর মিলিয়ে নাও।', 'Think or sketch your answer first, then check.')}
                </p>
                <div className="flex flex-wrap gap-2">
                  <button
                    type="button"
                    onClick={() => setScratchOpen(true)}
                    className="h-11 px-4 rounded-xl bg-[var(--ink-primary)] text-[var(--bg-surface)] text-sm font-semibold flex items-center gap-2 cursor-pointer"
                  >
                    <PenLine className="w-4 h-4" />
                    {tr('খাতায় লেখো', 'Scratchpad')}
                  </button>
                  <button
                    type="button"
                    onClick={() => setRevealed(true)}
                    className="h-11 px-4 rounded-xl bg-[var(--accent-teal)] text-white text-sm font-semibold flex items-center gap-2 cursor-pointer"
                  >
                    <Eye className="w-4 h-4" />
                    {tr('উত্তর দেখো', 'Reveal answer')}
                  </button>
                </div>
              </div>
            ) : (
              <div className="space-y-3 animate-fade-in">
                {/* Verified Answer Box */}
                <div className="rounded-xl border border-[var(--accent-emerald)]/35 bg-[var(--accent-emerald)]/8 px-4 py-3 flex items-start gap-2.5">
                  <CheckCircle2 className="w-4 h-4 text-[var(--accent-emerald)] shrink-0 mt-1" />
                  <div className="min-w-0 flex-1 space-y-1">
                    <span className="text-[11px] font-bold text-[var(--accent-emerald)] block">
                      {tr('মাধ্যমিক পর্ষদ মানের যাচাইকৃত উত্তর', 'Verified WBBSE Board Answer')}
                    </span>
                    <div className="text-[15px] text-[var(--ink-primary)] font-medium leading-[1.8] space-y-2.5">
                      {answerText.split(/\n{2,}/).map((para, pIdx) => (
                        <p key={pIdx} className="whitespace-pre-line">
                          <MathText text={para.trim()} />
                        </p>
                      ))}
                    </div>
                    {subject.paperMedium === 'en-primary' && appLang === 'bn' && !flipLang && q.answerBn && q.answerBn !== q.answerEn && (
                      <div className="pt-1.5 mt-1.5 border-t border-[var(--accent-emerald)]/20 text-xs text-[var(--ink-secondary)] leading-relaxed whitespace-pre-line">
                        <span className="font-bold text-[var(--accent-teal)] mr-1">বাংলা ব্যাখ্যা:</span>
                        <MathText text={q.answerBn} />
                      </div>
                    )}
                  </div>
                </div>

                {/* Detailed Steps / Points */}
                {steps.length > 0 && (
                  <ol className="space-y-2.5">
                    {steps.map((step, i) => (
                      <li
                        key={i}
                        className="flex gap-3 text-[14.5px] leading-[1.78] text-[var(--ink-secondary)] rounded-xl bg-[var(--bg-surface-alt)]/35 border border-[var(--border-subtle)]/70 px-3.5 py-2.5"
                      >
                        <span className="shrink-0 w-6 h-6 mt-0.5 rounded-full bg-[var(--bg-surface)] border border-[var(--border-strong)] text-[11px] font-bold text-[var(--ink-muted)] flex items-center justify-center">
                          {n(i + 1)}
                        </span>
                        <div className="min-w-0 flex-1 whitespace-pre-line">
                          <MathText text={step} />
                        </div>
                      </li>
                    ))}
                  </ol>
                )}

                {/* Spaced Repetition Self-Grading in Quiz Mode */}
                {quiz && (
                  <div className="rounded-2xl border border-[var(--border-subtle)] bg-[var(--bg-surface-alt)]/50 p-3 space-y-2">
                    {graded ? (
                      <div className="text-sm font-semibold text-[var(--accent-emerald)] flex items-center gap-2">
                        <CheckCircle2 className="w-4 h-4" />
                        {graded === 'good'
                          ? tr('দারুণ! রিভিশন শিডিউলে আপডেট হলো।', 'Great! Updated in your spaced repetition schedule.')
                          : tr('রিভিশন তালিকায় রাখা হলো — শীঘ্রই আবার দেখাবে।', 'Added to revision — will return soon.')}
                      </div>
                    ) : (
                      <>
                        <div className="text-xs font-semibold text-[var(--ink-secondary)]">{tr('তুমি কেমন পেরেছিলে?', 'How did you do?')}</div>
                        <GradeBar onGrade={handleGrade} />
                      </>
                    )}
                  </div>
                )}
              </div>
            )}
          </div>
        </div>

        {/* Examiner Tip Box */}
        {showTip && examinerTip && (
          <div className="rounded-xl border border-[var(--accent-gold)]/35 bg-[var(--accent-gold)]/8 px-3.5 py-2.5 text-xs text-[var(--ink-secondary)] leading-relaxed flex items-start gap-2">
            <Sparkles className="w-4 h-4 text-[var(--accent-gold)] shrink-0 mt-0.5" />
            <div>
              <span className="font-bold text-[var(--accent-gold)] mr-1">{tr('পরীক্ষকের টিপস:', 'Examiner Tip:')}</span>
              <MathText text={examinerTip} />
            </div>
          </div>
        )}

        {/* Tool Row */}
        <div className="pt-3 border-t border-[var(--border-subtle)] flex flex-wrap items-center gap-2">
          <button
            type="button"
            onClick={() => setScratchOpen(true)}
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
            onClick={() => setFlipLang((v) => !v)}
            className="h-10 px-3 rounded-xl bg-[var(--bg-surface-alt)] text-[var(--ink-secondary)] text-xs font-semibold flex items-center gap-1.5 cursor-pointer"
          >
            <Languages className="w-4 h-4" />
            {effectiveLang === 'bn' ? 'EN' : 'বাংলা'}
          </button>
          {examinerTip && (
            <button
              type="button"
              onClick={() => setShowTip((v) => !v)}
              className="h-10 px-3 rounded-xl bg-[var(--bg-surface-alt)] text-[var(--accent-gold)] text-xs font-semibold flex items-center gap-1.5 cursor-pointer"
            >
              <Sparkles className="w-3.5 h-3.5" />
              {tr('টিপস', 'Tip')}
            </button>
          )}
          {quiz && revealed && (
            <button
              type="button"
              onClick={() => {
                setRevealed(false);
                setPickedOpt(null);
              }}
              className="h-10 px-3 rounded-xl text-xs font-semibold text-[var(--ink-muted)] flex items-center gap-1.5 cursor-pointer ml-auto"
            >
              <EyeOff className="w-3.5 h-3.5" />
              {tr('আবার লুকাও', 'Hide')}
            </button>
          )}
        </div>

        {noteOpen && (
          <textarea
            value={noteDraft}
            onChange={(e) => setNoteDraft(e.target.value)}
            onBlur={() => setNote(q.id, noteDraft)}
            rows={3}
            placeholder={tr('নিজের নোট লেখো — তারিখ, সূত্র বা মূল পয়েন্ট…', 'Your note — key date, formula, or examiner point…')}
            className="w-full rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-canvas)] px-3 py-2 text-sm text-[var(--ink-primary)] focus:outline-none focus:border-[var(--accent-gold)]"
          />
        )}
      </div>

      {scratchOpen && (
        <Scratchpad
          storageKey={`scratch:${q.id}`}
          title={`${appLang === 'bn' ? subject.shortBn : subject.shortEn} ${n(year)} · ${tr('প্রশ্ন', 'Q')} ${fmtNum(q.qNo, appLang)}`}
          onClose={() => setScratchOpen(false)}
          preview={
            <div className="text-sm font-medium text-[var(--ink-primary)] whitespace-pre-line">
              <MathText text={questionText} />
            </div>
          }
        />
      )}
    </article>
  );
};
