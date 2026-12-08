export type AppView = 'home' | 'chapter' | 'practice' | 'mock' | 'revision' | 'radar' | 'diagrams' | 'vault' | 'settings';

export interface DeckSpec {
  title: string;
  ids: string[]; // question ids and/or "th-<n>" theorem ids
}

export interface Nav {
  go: (view: AppView) => void;
  openChapter: (chapterId: number, exerciseId?: string) => void;
  openQuestion: (chapterId: number, exerciseId: string, questionId: string) => void;
  openTheorem: (chapterId: number, theoremNumber: number) => void;
  startPractice: (deck: DeckSpec | 'formulas') => void;
}
