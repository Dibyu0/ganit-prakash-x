import type {
  ChapterData,
  ImportanceTier,
  MathBranch,
  QuestionCategory,
} from '../types/book';
import type { ChapterBnOverlay, Language } from '../types/i18n';

const bnModules = import.meta.glob<{ default: ChapterBnOverlay }>('./bn/ch*.bn.json', {
  eager: true,
});

export const BN_OVERLAYS: Record<number, ChapterBnOverlay> = {};
for (const mod of Object.values(bnModules)) {
  if (mod?.default && typeof mod.default.chapterId === 'number') {
    BN_OVERLAYS[mod.default.chapterId] = mod.default;
  }
}

export const BRANCH_LABELS: Record<Language, Record<MathBranch, string>> = {
  en: {
    Arithmetic: 'Arithmetic',
    Algebra: 'Algebra',
    Geometry: 'Geometry',
    Construction: 'Construction',
    Mensuration: 'Mensuration',
    Trigonometry: 'Trigonometry',
    Statistics: 'Statistics',
  },
  bn: {
    Arithmetic: 'পাটিগণিত',
    Algebra: 'বীজগণিত',
    Geometry: 'জ্যামিতি',
    Construction: 'সম্পাদ্য',
    Mensuration: 'পরিমিতি',
    Trigonometry: 'ত্রিকোণমিতি',
    Statistics: 'রাশিবিজ্ঞান',
  },
};

export const TIER_LABELS: Record<Language, Record<ImportanceTier, string>> = {
  en: {
    'Must-Do Board Classic': 'Must-Do Board Classic',
    'High Priority': 'High Priority',
    Important: 'Important',
    'Standard Practice': 'Standard Practice',
  },
  bn: {
    'Must-Do Board Classic': 'মাধ্যমিক অবশ্যপাঠ্য',
    'High Priority': 'অতি গুরুত্বপূর্ণ',
    Important: 'গুরুত্বপূর্ণ',
    'Standard Practice': 'অনুশীলনী',
  },
};

export const CATEGORY_LABELS: Record<Language, Record<QuestionCategory, string>> = {
  en: {
    Standard: 'Standard',
    'Word Problem': 'Word Problem',
    Proof: 'Proof',
    Construction: 'Construction',
    'Theorem Application': 'Theorem Application',
    MCQ: 'MCQ',
    'True/False': 'True/False',
    'Fill in Blanks': 'Fill in Blanks',
    'Short Answer (VSA)': 'Short Answer (VSA)',
  },
  bn: {
    Standard: 'আদর্শ প্রশ্ন',
    'Word Problem': 'বাস্তব সমস্যা',
    Proof: 'প্রমাণমূলক',
    Construction: 'সম্পাদ্য অঙ্কন',
    'Theorem Application': 'উপপাদ্য প্রয়োগ',
    MCQ: 'বহুবিকল্পীয় (MCQ)',
    'True/False': 'সত্য / মিথ্যা',
    'Fill in Blanks': 'শূন্যস্থান পূরণ',
    'Short Answer (VSA)': 'সংক্ষিপ্ত উত্তর (২ নম্বর)',
  },
};

export function toBengaliDigits(input: string | number): string {
  const digits = ['০', '১', '২', '৩', '৪', '৫', '৬', '৭', '৮', '৯'];
  return String(input).replace(/\d/g, (d) => digits[Number(d)]);
}

export function fmtNum(n: string | number, lang: Language): string {
  return lang === 'bn' ? toBengaliDigits(n) : String(n);
}

/**
 * Merges the authentic WBBSE Bengali overlay into a ChapterData object cleanly when lang === 'bn'.
 */
export function localizeChapter(chapter: ChapterData, lang: Language): ChapterData {
  if (lang === 'en') return chapter;
  const ov = BN_OVERLAYS[chapter.id];
  if (!ov) return chapter;

  return {
    ...chapter,
    madhyamikWeightage: ov.madhyamikWeightage ?? chapter.madhyamikWeightage,
    overview: ov.overview || chapter.overview,
    keyFormulas: chapter.keyFormulas.map((f, idx) => {
      const bf = ov.keyFormulas?.[idx];
      return bf
        ? { ...f, label: bf.label || f.label, note: bf.note ?? f.note }
        : f;
    }),
    theorems: chapter.theorems?.map((th) => {
      const bth = ov.theorems?.[String(th.number)];
      if (!bth) return th;
      return {
        ...th,
        title: bth.title || th.title,
        statement: bth.statement || th.statement,
        given: bth.given || th.given,
        toProve: bth.toProve || th.toProve,
        construction: bth.construction ?? th.construction,
        proofSteps: bth.proofSteps?.length ? bth.proofSteps : th.proofSteps,
        diagram: {
          ...th.diagram,
          title: bth.diagramTitle || th.diagram.title,
          caption: bth.diagramCaption ?? th.diagram.caption,
        },
        importance: {
          ...th.importance,
          agentConsensus: bth.agentConsensus || th.importance.agentConsensus,
        },
        verification: {
          ...th.verification,
          method: 'দ্বি-স্তরীয় স্বাধীন যাচাইকরণ (Python গণনা + গণিত নিরীক্ষক)',
          auditNote: bth.auditNote || th.verification.auditNote,
        },
      };
    }),
    exercises: chapter.exercises.map((ex) => {
      const bex = ov.exercises?.[ex.id];
      return {
        ...ex,
        title: bex?.title || ex.bengaliTitle || ex.title,
        topic: bex?.topic || ex.topic,
        questions: ex.questions.map((q) => {
          const bq = ov.questions?.[q.id];
          if (!bq) return q;
          let localizedDiagram = q.diagram;
          if (q.diagram) {
            localizedDiagram = {
              ...q.diagram,
              title: bq.diagramTitle || q.diagram.title,
              caption: bq.diagramCaption ?? q.diagram.caption,
            };
            if (
              localizedDiagram.type === 'geometry' &&
              bq.constructionSteps?.length
            ) {
              localizedDiagram = {
                ...localizedDiagram,
                constructionSteps: bq.constructionSteps,
              };
            }
          }
          return {
            ...q,
            question: bq.question || q.question,
            given: bq.given ?? q.given,
            formulaUsed: bq.formulaUsed ?? q.formulaUsed,
            steps: bq.steps?.length ? bq.steps : q.steps,
            finalAnswer: bq.finalAnswer || q.finalAnswer,
            tableData: q.tableData
              ? {
                  ...q.tableData,
                  headers: bq.tableHeaders?.length
                    ? bq.tableHeaders
                    : q.tableData.headers,
                  caption: bq.tableCaption ?? q.tableData.caption,
                }
              : undefined,
            diagram: localizedDiagram,
            importance: {
              ...q.importance,
              agentConsensus: bq.agentConsensus || q.importance.agentConsensus,
            },
            verification: {
              ...q.verification,
              method: 'দ্বি-স্তরীয় স্বাধীন যাচাইকরণ (Python গণনা + গণিত নিরীক্ষক)',
              auditNote: bq.auditNote || q.verification.auditNote,
            },
          };
        }),
      };
    }),
  };
}

export const UI_TEXT = {
  en: {
    subtitle: 'WBBSE Class 10 · 100% Verified Solutions · Interactive Diagrams · Agent Exam Ratings',
    navAtlas: 'Book Atlas',
    navStudy: 'Chapter Study',
    navRadar: 'Exam Radar',
    navDiagrams: 'Diagram Lab',
    navVault: 'Theorems & Formulas',
    searchPlaceholder: 'Search 1.1–26.4, Theorem...',
    quizMode: 'Quiz Mode',
    solutionsOn: 'Solutions On',
    chaptersHeading: 'Chapters 1 – 26',
    doneLabel: 'done',
    allBranches: 'All 7 Branches (26 Chapters)',
    heroBadge1: 'Complete WBBSE Class 10 Madhyamik Compendium',
    heroBadge2: '100% Math Audited & Python Rechecked',
    heroSub: 'Every Kose Dekhi Exercise from 1.1 to 26.4 · Precision Interactive Diagrams · Multi-Agent Exam Importance',
    heroDesc:
      'Every chapter solved step-by-step in crisp LaTeX, verified independently by Math Auditor Agents, illustrated with interactive Euclidean figures, animated compass constructions, rotatable 3D mensuration solids, elevation blueprints, and ogives — and ranked for the 90-mark WBBSE Madhyamik exam.',
    startBtn: 'Start at Kose Dekhi 1.1',
    radarBtn: 'Exam Importance Radar',
    diagramsBtn: 'Explore Diagram Lab',
    indexHeading: 'Complete Textbook Index (Chapters 1 – 26)',
    allFilter: 'All',
    openBtn: 'Open',
    chapterOf: 'CHAPTER',
    ofTotal: 'OF 26',
    weightage: 'Madhyamik Weightage',
    theoremsSection: 'Official WBBSE Madhyamik Theorems (Question 9 · 5 Marks)',
    allExercises: 'All Exercises',
    allTiers: 'All Importance Tiers',
    diagramsOnly: 'Diagrams Only',
    solvedVerified: 'solved & verified',
    noMatch: 'No questions match the current filter. Reset filters above to view all.',
    given: 'Given:',
    keyRule: 'Key Rule:',
    finalAnswer: 'Final Verified Answer',
    rechecked: 'Rechecked',
    revealSol: 'Reveal Step-by-Step Solution',
    hideSol: 'Hide Solution',
    inspectAudit: 'Inspect Agent Exam Rating & Math Recheck',
    hideAudit: 'Hide Agent Rating & Math Recheck',
    examAgentTitle: 'Exam Strategist Agent Rating',
    mathAuditTitle: 'Math Auditor Verification',
    passed: 'PASSED ✓',
    methodLabel: 'Method:',
    toProve: 'To Prove:',
    construction: 'Construction:',
    boardProof: 'Complete Madhyamik Board Proof (5 Marks)',
    proofAudited: 'Proof Audited',
    examStrategist: 'Exam Strategist:',
    theoremBadge: 'WBBSE THEOREM',
    marksUnit: 'M',
    qPrefix: 'Q',
    kpiChapters: 'Chapters',
    kpiExercises: 'Exercises',
    kpiSolved: 'Solved Qs',
    kpiVerified: 'Verified',
    kpiDiagrams: 'Diagrams',
    kpiMustDo: 'Must-Do Gems',
  },
  bn: {
    subtitle: 'পশ্চিমবঙ্গ মধ্যশিক্ষা পর্ষদ · দশম শ্রেণি · ১০০% যাচাইকৃত সমাধান · ইন্টারেক্টিভ চিত্র · মাধ্যমিক সাজেশন',
    navAtlas: 'সূচিপত্র',
    navStudy: 'অধ্যায় পাঠ',
    navRadar: 'মাধ্যমিক সাজেশন',
    navDiagrams: 'চিত্রশালা',
    navVault: 'উপপাদ্য ও সূত্র',
    searchPlaceholder: '১.১–২৬.৪, উপপাদ্য বা প্রশ্ন খুঁজুন...',
    quizMode: 'অনুশীলন মোড',
    solutionsOn: 'সমাধান চালু',
    chaptersHeading: 'অধ্যায় ১ – ২৬',
    doneLabel: 'সম্পন্ন',
    allBranches: 'সকল ৭টি বিভাগ (২৬টি অধ্যায়)',
    heroBadge1: 'পশ্চিমবঙ্গ মধ্যশিক্ষা পর্ষদ — সম্পূর্ণ দশম শ্রেণি গণিত প্রকাশ',
    heroBadge2: '১০০% দ্বি-স্তরীয় গণিত ও Python যাচাইকৃত',
    heroSub: 'কষে দেখি ১.১ থেকে ২৬.৪ সম্পূর্ণ বাংলা সমাধান · নিখুঁত জ্যামিতিক চিত্র · এজেন্ট ভিত্তিক মাধ্যমিক গুরুত্ব রেটিং',
    heroDesc:
      'প্রতিটি অধ্যায়ের প্রতিটি প্রশ্ন ধাপে ধাপে বিশুদ্ধ বাংলায় ও নিখুঁত LaTeX সমীকরণে সমাধান করা হয়েছে, স্বাধীন গণিত নিরীক্ষক এজেন্ট দ্বারা পুনর্বিবেচিত এবং ইন্টারেক্টিভ জ্যামিতি, অ্যানিমেটেড কম্পাস সম্পাদ্য, ঘূর্ণায়মান ত্রিমাত্রিক ঘনবস্তু, ত্রিকোণমিতিক উচ্চতা-দূরত্ব ও ওজাইভ লেখচিত্রসহ ৯০ নম্বরের মাধ্যমিক পরীক্ষার জন্য সাজানো হয়েছে।',
    startBtn: 'কষে দেখি ১.১ দিয়ে শুরু করুন',
    radarBtn: 'মাধ্যমিক গুরুত্ব রাডার',
    diagramsBtn: 'জ্যামিতিক চিত্রশালা দেখুন',
    indexHeading: 'সম্পূর্ণ পাঠ্যবই সূচিপত্র (অধ্যায় ১ – ২৬)',
    allFilter: 'সব',
    openBtn: 'পড়ুন',
    chapterOf: 'অধ্যায়',
    ofTotal: '/ ২৬',
    weightage: 'মাধ্যমিক নম্বর বিভাজন',
    theoremsSection: 'পর্ষদের নির্ধারিত উপপাদ্যসমূহ (প্রশ্ন ৯ · ৫ নম্বর)',
    allExercises: 'সকল কষে দেখি',
    allTiers: 'সকল গুরুত্ব স্তর',
    diagramsOnly: 'শুধুমাত্র চিত্রসহ',
    solvedVerified: 'সমাধান ও যাচাইকৃত',
    noMatch: 'বর্তমান ফিল্টারে কোনো প্রশ্ন পাওয়া যায়নি। উপরের ফিল্টার রিসেট করুন।',
    given: 'প্রদত্ত:',
    keyRule: 'প্রয়োজনীয় সূত্র / উপপাদ্য:',
    finalAnswer: 'চূড়ান্ত যাচাইকৃত উত্তর',
    rechecked: 'যাচাইকৃত',
    revealSol: 'ধাপে ধাপে সমাধান দেখুন',
    hideSol: 'সমাধান লুকান',
    inspectAudit: 'মাধ্যমিক গুরুত্ব ও গণিত যাচাইকরণ প্রতিবেদন দেখুন',
    hideAudit: 'প্রতিবেদন লুকান',
    examAgentTitle: 'মাধ্যমিক পরীক্ষক এজেন্ট মূল্যায়ন',
    mathAuditTitle: 'গণিত নিরীক্ষক যাচাইকরণ',
    passed: 'উত্তীর্ণ ✓',
    methodLabel: 'পদ্ধতি:',
    toProve: 'প্রামাণ্য বিষয়:',
    construction: 'অঙ্কন:',
    boardProof: 'সম্পূর্ণ মাধ্যমিক প্রমাণ (৫ নম্বর)',
    proofAudited: 'প্রমাণ যাচাইকৃত',
    examStrategist: 'মাধ্যমিক বিশ্লেষক:',
    theoremBadge: 'উপপাদ্য',
    marksUnit: 'নম্বর',
    qPrefix: 'প্রশ্ন ',
    kpiChapters: 'অধ্যায়',
    kpiExercises: 'কষে দেখি',
    kpiSolved: 'সমাধানকৃত প্রশ্ন',
    kpiVerified: 'যাচাইকৃত',
    kpiDiagrams: 'জ্যামিতিক চিত্র',
    kpiMustDo: 'অবশ্যপাঠ্য রত্ন',
  },
};
