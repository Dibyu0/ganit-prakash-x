import React, { createContext, useContext, useMemo } from 'react';
import { CHAPTERS } from '../data';
import { localizeChapter } from '../data/i18n';
import type { ChapterData, Question, TheoremEntry, MathBranch } from '../types/book';
import { useSettings } from './settings';

export interface QRef {
  q: Question;
  chapter: ChapterData;
  exerciseId: string;
  exerciseTitle: string;
}

export interface ThRef {
  theorem: TheoremEntry;
  chapter: ChapterData;
}

interface BookCtx {
  chapters: ChapterData[];
  qIndex: Map<string, QRef>;
  allQ: QRef[];
  thIndex: Map<number, ThRef>;
  allTh: ThRef[];
  chapterTotals: Map<number, number>;
}

const Ctx = createContext<BookCtx | null>(null);

/** Blueprint branch used for scoring breakdowns (constructions count under geometry). */
export function blueprintBranch(b: MathBranch): MathBranch {
  return b === 'Construction' ? 'Geometry' : b;
}

export const BookProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const { settings } = useSettings();

  const value = useMemo<BookCtx>(() => {
    const chapters = CHAPTERS.map((c) => localizeChapter(c, settings.lang));
    const qIndex = new Map<string, QRef>();
    const allQ: QRef[] = [];
    const thIndex = new Map<number, ThRef>();
    const allTh: ThRef[] = [];
    const chapterTotals = new Map<number, number>();
    for (const chapter of chapters) {
      let n = 0;
      for (const ex of chapter.exercises) {
        for (const q of ex.questions) {
          const ref = { q, chapter, exerciseId: ex.id, exerciseTitle: ex.title };
          qIndex.set(q.id, ref);
          allQ.push(ref);
          n++;
        }
      }
      chapterTotals.set(chapter.id, n);
      for (const theorem of chapter.theorems ?? []) {
        const ref = { theorem, chapter };
        thIndex.set(theorem.number, ref);
        allTh.push(ref);
      }
    }
    return { chapters, qIndex, allQ, thIndex, allTh, chapterTotals };
  }, [settings.lang]);

  return <Ctx.Provider value={value}>{children}</Ctx.Provider>;
};

export function useBook(): BookCtx {
  const ctx = useContext(Ctx);
  if (!ctx) throw new Error('useBook must be used inside BookProvider');
  return ctx;
}
