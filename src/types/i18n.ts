export type Language = 'bn' | 'en';

export interface BnFormulaTranslation {
  label: string;
  note?: string;
}

export interface BnTheoremTranslation {
  title: string;
  statement: string;
  given: string;
  toProve: string;
  construction?: string;
  proofSteps: string[];
  agentConsensus: string;
  auditNote: string;
  diagramTitle?: string;
  diagramCaption?: string;
}

export interface BnExerciseTranslation {
  title: string;
  topic: string;
}

export interface BnConstructionStep {
  step: number;
  title: string;
  description: string;
}

export interface BnQuestionTranslation {
  question: string;
  given?: string;
  formulaUsed?: string;
  steps: string[];
  finalAnswer: string;
  tableHeaders?: string[];
  tableCaption?: string;
  diagramTitle?: string;
  diagramCaption?: string;
  constructionSteps?: BnConstructionStep[];
  agentConsensus: string;
  auditNote: string;
}

export interface ChapterBnOverlay {
  chapterId: number;
  overview: string;
  madhyamikWeightage?: string;
  keyFormulas: BnFormulaTranslation[];
  theorems?: Record<string, BnTheoremTranslation>;
  exercises: Record<string, BnExerciseTranslation>;
  questions: Record<string, BnQuestionTranslation>;
}
