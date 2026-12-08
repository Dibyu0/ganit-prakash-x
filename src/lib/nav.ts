import type { PyqYear, SubjectId } from '../types/pyq';

export type AppView = 'home' | 'pyq' | 'chapter' | 'practice' | 'mock' | 'revision' | 'radar' | 'diagrams' | 'vault' | 'settings';

export interface DeckSpec {
  title: string;
  ids: string[]; // question ids, "th-<n>" theorem ids, or "pyq-*" ids
}

export interface Nav {
  go: (view: AppView) => void;
  openChapter: (chapterId: number, exerciseId?: string) => void;
  openQuestion: (chapterId: number, exerciseId: string, questionId: string) => void;
  openTheorem: (chapterId: number, theoremNumber: number) => void;
  openPyq: (subjectId?: SubjectId, year?: PyqYear, questionId?: string) => void;
  startPractice: (deck: DeckSpec | 'formulas') => void;
}
