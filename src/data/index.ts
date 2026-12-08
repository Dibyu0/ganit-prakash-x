import type { ChapterData } from '../types/book';

const modules = import.meta.glob<{ default: ChapterData }>('./chapters/ch*.json', {
  eager: true,
});

export const CHAPTERS: ChapterData[] = Object.values(modules)
  .map((mod) => mod.default)
  .filter((ch): ch is ChapterData => Boolean(ch && typeof ch.id === 'number'))
  .sort((a, b) => a.id - b.id);

export function getBookStats(chapters: ChapterData[]) {
  let totalExercises = 0;
  let totalQuestions = 0;
  let totalVerified = 0;
  let totalDiagrams = 0;
  let totalTheorems = 0;
  let mustDoCount = 0;

  for (const ch of chapters) {
    totalExercises += ch.exercises.length;
    totalTheorems += ch.theorems?.length ?? 0;
    totalDiagrams += ch.theorems?.length ?? 0;
    for (const ex of ch.exercises) {
      for (const q of ex.questions) {
        totalQuestions += 1;
        if (q.verification?.verified) totalVerified += 1;
        if (q.diagram) totalDiagrams += 1;
        if (q.importance?.tier === 'Must-Do Board Classic') mustDoCount += 1;
      }
    }
  }

  return {
    totalChapters: chapters.length,
    totalExercises,
    totalQuestions,
    totalVerified,
    totalDiagrams,
    totalTheorems,
    mustDoCount,
  };
}
