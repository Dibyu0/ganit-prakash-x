import type { DiagramSpec, ImportanceTier, TableData } from './book';

export type SubjectId =
  | 'math'
  | 'physical-science'
  | 'life-science'
  | 'history'
  | 'geography'
  | 'bengali'
  | 'english';

export type PyqYear = 2017 | 2018 | 2019 | 2020 | 2022 | 2023 | 2024 | 2025 | 2026;

export const PYQ_YEARS: PyqYear[] = [2026, 2025, 2024, 2023, 2022, 2020, 2019, 2018, 2017];
export const CANCELLED_YEAR = 2021;

export type PyqQuestionType =
  | 'mcq'
  | 'vsa'
  | 'tf'
  | 'fill'
  | 'match'
  | 'short'
  | 'long'
  | 'numerical'
  | 'diagram'
  | 'map'
  | 'grammar'
  | 'writing'
  | 'comprehension';

export interface SubjectMeta {
  id: SubjectId;
  nameBn: string;
  nameEn: string;
  shortBn: string;
  shortEn: string;
  badgeChar: string;
  accentColor: string;
  accentSoft: string;
  fullMarks: number;
  durationBn: string;
  durationEn: string;
  paperPatternBn: string;
  paperPatternEn: string;
  hasFullTextbook?: boolean;
  /** Primary medium of the official WBBSE question paper */
  paperMedium: 'bilingual' | 'bn-primary' | 'en-primary';
}

export interface PyqSection {
  id: string;
  titleBn: string;
  titleEn: string;
  instructionBn?: string;
  instructionEn?: string;
  marksInfoBn?: string;
  marksInfoEn?: string;
}

export interface PyqQuestion {
  id: string;
  qNo: string;
  group: string;
  groupTitleBn: string;
  groupTitleEn: string;
  marks: number;
  type: PyqQuestionType;
  topicBn: string;
  topicEn: string;
  /** Optional reading passage (English Seen/Unseen or Bengali prose/poem excerpt) */
  passage?: string;
  questionBn: string;
  questionEn: string;
  /** For MCQ questions: 4 choices & zero-based answer index */
  optionsBn?: string[];
  optionsEn?: string[];
  correctOptionIndex?: number;
  answerBn: string;
  answerEn: string;
  stepsBn?: string[];
  stepsEn?: string[];
  examinerTipBn?: string;
  examinerTipEn?: string;
  importanceScore: number;
  importanceTier: ImportanceTier;
  repeatedYears?: number[];
  tableData?: TableData;
  diagram?: DiagramSpec;
}

export interface PyqPaper {
  subjectId: SubjectId;
  year: PyqYear;
  titleBn: string;
  titleEn: string;
  fullMarks: number;
  durationBn: string;
  durationEn: string;
  boardNoteBn?: string;
  boardNoteEn?: string;
  sections: PyqSection[];
  questions: PyqQuestion[];
}

export interface PyqIndexEntry {
  id: string;
  subjectId: SubjectId;
  year: PyqYear;
  qNo: string;
  group: string;
  marks: number;
  type: PyqQuestionType;
  topicBn: string;
  topicEn: string;
  qSnippetBn: string;
  qSnippetEn: string;
  importanceScore: number;
  importanceTier: ImportanceTier;
  repeatedYears?: number[];
  tags?: string;
}

export interface PyqPaperSummary {
  subjectId: SubjectId;
  year: PyqYear;
  questionCount: number;
  totalMarksCovered: number;
  diagramCount: number;
  mcqCount: number;
  sections: { id: string; titleBn: string; titleEn: string; count: number }[];
}

export interface PyqManifest {
  generatedAt: string;
  totalPapers: number;
  totalQuestions: number;
  papers: PyqPaperSummary[];
}
