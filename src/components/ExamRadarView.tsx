import React, { useMemo, useState } from 'react';
import { Flame, Award, Target, ArrowUpRight, Sparkles } from 'lucide-react';
import type { ChapterData, ImportanceTier, Question } from '../types/book';
import { MathText } from './MathText';
import { getTierStyles } from './QuestionCard';

interface Props {
  chapters: ChapterData[];
  onNavigateToQuestion: (chapterId: number, exerciseId: string, questionId: string) => void;
}

const MADHYAMIK_BLUEPRINT = [
  { slot: 'Q1', section: 'Multiple Choice Questions (MCQ)', marks: '1 × 6 = 6', scope: 'All 6 Branches' },
  { slot: 'Q2', section: 'Fill in the Blanks (any 5 of 6)', marks: '1 × 5 = 5', scope: 'All 6 Branches' },
  { slot: 'Q3', section: 'True or False (any 5 of 6)', marks: '1 × 5 = 5', scope: 'All 6 Branches' },
  { slot: 'Q4', section: 'Short Answer Questions (any 10 of 12)', marks: '2 × 10 = 20', scope: 'All Chapters (Ch 1–26)' },
  { slot: 'Q5', section: 'Arithmetic Long Answer (1 of 2)', marks: '5 × 1 = 5', scope: 'Ch 2 (SI), Ch 6 (CI), Ch 14 (Partnership)' },
  { slot: 'Q6', section: 'Quadratic Equations (1 of 2)', marks: '3 × 1 = 3', scope: 'Ch 1 (Kose Dekhi 1.2–1.5)' },
  { slot: 'Q7', section: 'Surds / Variation (1 of 2)', marks: '3 × 1 = 3', scope: 'Ch 9 (Surds) & Ch 13 (Variation)' },
  { slot: 'Q8', section: 'Ratio & Proportion (1 of 2)', marks: '3 × 1 = 3', scope: 'Ch 5 (Kose Dekhi 5.3)' },
  { slot: 'Q9', section: 'Geometry Theorem Proof (1 of 2)', marks: '5 × 1 = 5', scope: 'Theorems 32, 33, 34, 35, 37, 38, 40–42, 48–50' },
  { slot: 'Q10', section: 'Geometry Rider / Application (1 of 2)', marks: '3 × 1 = 3', scope: 'Ch 3, 7, 10, 15, 18, 22' },
  { slot: 'Q11', section: 'Geometric Construction (1 of 2)', marks: '5 × 1 = 5', scope: 'Ch 11 (Circum/Incircle), Ch 17 (Tangent), Ch 21 (Mean Prop.)' },
  { slot: 'Q12', section: 'Trigonometry Ratios & Identities (2 of 3)', marks: '3 × 2 = 6', scope: 'Ch 20, 23, 24' },
  { slot: 'Q13', section: 'Heights & Distances (1 of 2)', marks: '5 × 1 = 5', scope: 'Ch 25 (Kose Dekhi 25)' },
  { slot: 'Q14', section: 'Mensuration / Solid Geometry (2 of 3)', marks: '4 × 2 = 8', scope: 'Ch 4, 8, 12, 16, 19' },
  { slot: 'Q15', section: 'Statistics (2 of 3)', marks: '4 × 2 = 8', scope: 'Ch 26 (Mean, Median, Ogive, Mode)' },
];

export const ExamRadarView: React.FC<Props> = ({ chapters, onNavigateToQuestion }) => {
  const [tierFilter, setTierFilter] = useState<'ALL' | ImportanceTier>('Must-Do Board Classic');
  const [marksFilter, setMarksFilter] = useState<number | 'ALL'>('ALL');

  const rankedQuestions = useMemo(() => {
    const items: {
      chapterId: number;
      chapterTitle: string;
      exerciseId: string;
      exerciseTitle: string;
      question: Question;
    }[] = [];
    for (const ch of chapters) {
      for (const ex of ch.exercises) {
        for (const q of ex.questions) {
          items.push({
            chapterId: ch.id,
            chapterTitle: ch.title,
            exerciseId: ex.id,
            exerciseTitle: ex.title,
            question: q,
          });
        }
      }
    }
    return items.sort((a, b) => b.question.importance.score - a.question.importance.score);
  }, [chapters]);

  const filtered = useMemo(() => {
    return rankedQuestions.filter((item) => {
      if (tierFilter !== 'ALL' && item.question.importance.tier !== tierFilter) return false;
      if (marksFilter !== 'ALL' && item.question.importance.predictedMarks !== marksFilter) return false;
      return true;
    });
  }, [rankedQuestions, tierFilter, marksFilter]);

  const mustDoCount = rankedQuestions.filter((i) => i.question.importance.tier === 'Must-Do Board Classic').length;
  const highCount = rankedQuestions.filter((i) => i.question.importance.tier === 'High Priority').length;

  return (
    <div className="space-y-8">
      {/* Header Banner */}
      <div className="rounded-2xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] p-6 drafting-grid">
        <div className="flex flex-col lg:flex-row lg:items-center justify-between gap-4">
          <div>
            <span className="inline-flex items-center gap-1.5 px-2.5 py-1 rounded-full bg-[var(--accent-vermilion)]/12 text-[var(--accent-vermilion)] text-xs font-semibold mb-2">
              <Sparkles className="w-3.5 h-3.5" />
              Multi-Agent Madhyamik Board Intelligence
            </span>
            <h2 className="font-serif-editorial text-2xl sm:text-3xl font-bold text-[var(--ink-primary)]">
              Madhyamik Exam Radar &amp; Question Importance Matrix
            </h2>
            <p className="text-sm text-[var(--ink-secondary)] mt-1 max-w-2xl">
              Every single question from Kose Dekhi 1.1 to 26.4 has been rated by specialized Madhyamik Exam
              Strategist Agents against the official 90-mark WBBSE blueprint and 2017–2026 board trends.
            </p>
          </div>

          <div className="grid grid-cols-2 gap-3 shrink-0">
            <div className="rounded-xl border border-[var(--accent-vermilion)]/25 bg-[var(--bg-surface)] px-4 py-3 text-center">
              <div className="font-mono-tech text-2xl font-bold text-[var(--accent-vermilion)]">{mustDoCount}</div>
              <div className="text-[11px] font-semibold text-[var(--ink-muted)] uppercase">Must-Do Classics</div>
            </div>
            <div className="rounded-xl border border-[var(--accent-gold)]/25 bg-[var(--bg-surface)] px-4 py-3 text-center">
              <div className="font-mono-tech text-2xl font-bold text-[var(--accent-gold)]">{highCount}</div>
              <div className="text-[11px] font-semibold text-[var(--ink-muted)] uppercase">High Priority</div>
            </div>
          </div>
        </div>
      </div>

      {/* Official 90-Mark Blueprint Table */}
      <section className="rounded-2xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] overflow-hidden">
        <div className="px-5 py-3.5 border-b border-[var(--border-subtle)] bg-[var(--bg-surface-alt)]/60 flex items-center justify-between">
          <h3 className="font-serif-editorial font-bold text-base text-[var(--ink-primary)] flex items-center gap-2">
            <Target className="w-4 h-4 text-[var(--accent-teal)]" />
            Official WBBSE Madhyamik 90-Mark Question Paper Blueprint
          </h3>
          <span className="font-mono-tech text-xs font-bold text-[var(--accent-teal)]">TOTAL: 90 MARKS + 10 INTERNAL</span>
        </div>
        <div className="overflow-x-auto">
          <table className="w-full text-xs sm:text-sm border-collapse">
            <thead>
              <tr className="border-b border-[var(--border-subtle)] text-[var(--ink-muted)] text-[11px] uppercase tracking-wider">
                <th className="px-4 py-2.5 text-left">Slot</th>
                <th className="px-4 py-2.5 text-left">Question Paper Section</th>
                <th className="px-4 py-2.5 text-left">Marks</th>
                <th className="px-4 py-2.5 text-left">Textbook Source Chapters</th>
              </tr>
            </thead>
            <tbody>
              {MADHYAMIK_BLUEPRINT.map((row) => (
                <tr key={row.slot} className="border-b last:border-b-0 border-[var(--border-subtle)] hover:bg-[var(--bg-surface-alt)]/35">
                  <td className="px-4 py-2 font-mono-tech font-bold text-[var(--accent-vermilion)]">{row.slot}</td>
                  <td className="px-4 py-2 font-medium text-[var(--ink-primary)]">{row.section}</td>
                  <td className="px-4 py-2 font-mono-tech text-[var(--accent-teal)] font-semibold">{row.marks}</td>
                  <td className="px-4 py-2 text-[var(--ink-secondary)]">{row.scope}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </section>

      {/* Agent Importance Leaderboard */}
      <section className="space-y-4">
        <div className="flex flex-wrap items-center justify-between gap-3">
          <h3 className="font-serif-editorial text-xl font-bold text-[var(--ink-primary)] flex items-center gap-2">
            <Flame className="w-5 h-5 text-[var(--accent-vermilion)]" />
            Agent-Ranked Question Leaderboard ({filtered.length})
          </h3>

          <div className="flex flex-wrap items-center gap-2">
            {(['ALL', 'Must-Do Board Classic', 'High Priority', 'Important', 'Standard Practice'] as const).map((tier) => (
              <button
                key={tier}
                type="button"
                onClick={() => setTierFilter(tier)}
                className={`px-3 py-1.5 rounded-full text-xs font-semibold transition cursor-pointer ${
                  tierFilter === tier
                    ? 'bg-[var(--ink-primary)] text-[var(--bg-surface)]'
                    : 'bg-[var(--bg-surface)] border border-[var(--border-subtle)] text-[var(--ink-secondary)] hover:text-[var(--ink-primary)]'
                }`}
              >
                {tier === 'ALL' ? 'All Tiers' : tier}
              </button>
            ))}

            <select
              value={marksFilter}
              onChange={(e) => setMarksFilter(e.target.value === 'ALL' ? 'ALL' : Number(e.target.value))}
              className="px-3 py-1.5 rounded-full text-xs font-semibold bg-[var(--bg-surface)] border border-[var(--border-subtle)] text-[var(--ink-primary)] cursor-pointer"
              aria-label="Filter by predicted marks"
            >
              <option value="ALL">All Marks</option>
              <option value="5">5 Marks (Long)</option>
              <option value="4">4 Marks (Mens/Stats)</option>
              <option value="3">3 Marks (Alg/Trig/Rider)</option>
              <option value="2">2 Marks (VSA)</option>
              <option value="1">1 Mark (Obj)</option>
            </select>
          </div>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-3.5">
          {filtered.slice(0, 80).map((item) => {
            const st = getTierStyles(item.question.importance.tier);
            return (
              <button
                key={item.question.id}
                type="button"
                onClick={() => onNavigateToQuestion(item.chapterId, item.exerciseId, item.question.id)}
                className="text-left rounded-2xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] p-4 hover:border-[var(--accent-teal)] transition group cursor-pointer flex flex-col justify-between gap-3"
              >
                <div className="space-y-2">
                  <div className="flex flex-wrap items-center justify-between gap-2">
                    <span className="font-mono-tech text-xs font-bold text-[var(--accent-teal)]">
                      Ch {item.chapterId} · {item.exerciseTitle} · Q{item.question.number}
                    </span>
                    <div className="flex items-center gap-1.5">
                      <span className={`px-2 py-0.5 rounded-full text-[11px] font-mono-tech font-bold ${st.bg} ${st.text}`}>
                        {item.question.importance.score}/100
                      </span>
                      <span className="px-2 py-0.5 rounded-full bg-[var(--bg-surface-alt)] text-[11px] font-mono-tech text-[var(--ink-secondary)]">
                        {item.question.importance.predictedMarks}M
                      </span>
                    </div>
                  </div>
                  <div className="text-sm text-[var(--ink-primary)] line-clamp-2 leading-relaxed">
                    <MathText text={item.question.question} />
                  </div>
                  <div className="text-xs text-[var(--ink-secondary)] line-clamp-2">
                    <span className="font-semibold text-[var(--accent-vermilion)]">Agent Note: </span>
                    <MathText text={item.question.importance.agentConsensus} />
                  </div>
                </div>

                <div className="flex items-center justify-between pt-2 border-t border-[var(--border-subtle)] text-[11px] text-[var(--ink-muted)]">
                  <div className="flex items-center gap-1.5">
                    <span>{item.question.importance.boardSlot}</span>
                    {item.question.importance.pyqYears?.length > 0 && (
                      <span className="inline-flex items-center gap-0.5 text-[var(--accent-gold)] font-semibold">
                        <Award className="w-3 h-3" />
                        {item.question.importance.pyqYears.join(', ')}
                      </span>
                    )}
                  </div>
                  <span className="inline-flex items-center gap-0.5 text-[var(--accent-teal)] font-semibold group-hover:translate-x-0.5 transition">
                    Open Solution <ArrowUpRight className="w-3.5 h-3.5" />
                  </span>
                </div>
              </button>
            );
          })}
        </div>
      </section>
    </div>
  );
};
