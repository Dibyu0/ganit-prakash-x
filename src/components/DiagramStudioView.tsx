import React, { useMemo, useState } from 'react';
import { Compass, ArrowUpRight } from 'lucide-react';
import type { ChapterData, DiagramSpec } from '../types/book';
import { MathDiagram } from './diagrams/MathDiagram';

interface Props {
  chapters: ChapterData[];
  onNavigateToQuestion: (chapterId: number, exerciseId: string, questionId: string) => void;
}

interface GalleryEntry {
  id: string;
  chapterId: number;
  chapterTitle: string;
  exerciseId?: string;
  questionId?: string;
  sourceLabel: string;
  spec: DiagramSpec;
  isConstruction: boolean;
}

export const DiagramStudioView: React.FC<Props> = ({ chapters, onNavigateToQuestion }) => {
  const [filter, setFilter] = useState<'all' | 'geometry' | 'construction' | 'solid3d' | 'heights' | 'statistics' | 'algebra'>('all');
  const [visibleCount, setVisibleCount] = useState(24);

  const entries = useMemo(() => {
    const list: GalleryEntry[] = [];
    for (const ch of chapters) {
      for (const th of ch.theorems || []) {
        list.push({
          id: `th-${th.number}`,
          chapterId: ch.id,
          chapterTitle: ch.title,
          sourceLabel: `Ch ${ch.id} · Theorem ${th.number}`,
          spec: th.diagram,
          isConstruction: false,
        });
      }
      for (const ex of ch.exercises) {
        for (const q of ex.questions) {
          if (q.diagram) {
            list.push({
              id: q.id,
              chapterId: ch.id,
              chapterTitle: ch.title,
              exerciseId: ex.id,
              questionId: q.id,
              sourceLabel: `Ch ${ch.id} · ${ex.title} · Q${q.number}`,
              spec: q.diagram,
              isConstruction:
                q.diagram.type === 'geometry' &&
                Boolean(q.diagram.constructionSteps && q.diagram.constructionSteps.length > 0),
            });
          }
        }
      }
    }
    return list;
  }, [chapters]);

  const filtered = useMemo(() => {
    return entries.filter((e) => {
      if (filter === 'all') return true;
      if (filter === 'construction') return e.isConstruction;
      if (filter === 'geometry') return e.spec.type === 'geometry' && !e.isConstruction;
      if (filter === 'algebra') return e.spec.type === 'parabola' || e.spec.type === 'chart';
      return e.spec.type === filter;
    });
  }, [entries, filter]);

  const pills: { id: typeof filter; label: string }[] = [
    { id: 'all', label: `All Diagrams (${entries.length})` },
    { id: 'geometry', label: 'Euclidean Geometry' },
    { id: 'construction', label: 'Animated Constructions' },
    { id: 'solid3d', label: 'Interactive 3D Solids' },
    { id: 'heights', label: 'Trig & Heights' },
    { id: 'statistics', label: 'Ogives & Histograms' },
    { id: 'algebra', label: 'Parabolas & Finance' },
  ];

  return (
    <div className="space-y-6">
      <div className="rounded-2xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] p-6 drafting-grid">
        <span className="inline-flex items-center gap-1.5 px-2.5 py-1 rounded-full bg-[var(--accent-teal)]/12 text-[var(--accent-teal)] text-xs font-semibold mb-2">
          <Compass className="w-3.5 h-3.5" />
          Interactive Vector Atelier
        </span>
        <h2 className="font-serif-editorial text-2xl sm:text-3xl font-bold text-[var(--ink-primary)]">
          Precision Diagram Gallery &amp; Geometry Lab
        </h2>
        <p className="text-sm text-[var(--ink-secondary)] mt-1 max-w-2xl">
          Every theorem, geometric rider, step-by-step compass construction, interactive 3D solid,
          heights-and-distances blueprint, ogive curve, and quadratic parabola across the entire textbook.
        </p>

        <div className="flex flex-wrap gap-2 mt-4">
          {pills.map((p) => (
            <button
              key={p.id}
              type="button"
              onClick={() => {
                setFilter(p.id);
                setVisibleCount(24);
              }}
              className={`px-3 py-1.5 rounded-full text-xs font-semibold transition cursor-pointer ${
                filter === p.id
                  ? 'bg-[var(--accent-teal)] text-white'
                  : 'bg-[var(--bg-surface)] border border-[var(--border-subtle)] text-[var(--ink-secondary)] hover:text-[var(--ink-primary)]'
              }`}
            >
              {p.label}
            </button>
          ))}
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-5">
        {filtered.slice(0, visibleCount).map((entry) => (
          <div key={entry.id} className="space-y-1.5">
            <div className="flex items-center justify-between px-1">
              <span className="font-mono-tech text-xs font-semibold text-[var(--ink-secondary)]">
                {entry.sourceLabel}
              </span>
              {entry.exerciseId && entry.questionId && (
                <button
                  type="button"
                  onClick={() => onNavigateToQuestion(entry.chapterId, entry.exerciseId!, entry.questionId!)}
                  className="inline-flex items-center gap-0.5 text-xs font-semibold text-[var(--accent-teal)] hover:underline cursor-pointer"
                >
                  Open Solution <ArrowUpRight className="w-3.5 h-3.5" />
                </button>
              )}
            </div>
            <MathDiagram spec={entry.spec} />
          </div>
        ))}
      </div>

      {visibleCount < filtered.length && (
        <div className="flex items-center justify-center gap-3 pt-2">
          <button
            type="button"
            onClick={() => setVisibleCount((c) => c + 24)}
            className="px-5 py-2.5 rounded-xl bg-[var(--accent-teal)] text-white text-xs font-semibold hover:opacity-90 transition cursor-pointer"
          >
            Load 24 More Diagrams ({filtered.length - visibleCount} remaining)
          </button>
          <button
            type="button"
            onClick={() => setVisibleCount(filtered.length)}
            className="px-4 py-2.5 rounded-xl border border-[var(--border-strong)] bg-[var(--bg-surface)] text-xs font-semibold text-[var(--ink-secondary)] hover:text-[var(--ink-primary)] cursor-pointer"
          >
            Show All {filtered.length}
          </button>
        </div>
      )}
    </div>
  );
};
