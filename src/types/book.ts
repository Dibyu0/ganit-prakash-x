export type MathBranch =
  | 'Arithmetic'
  | 'Algebra'
  | 'Geometry'
  | 'Construction'
  | 'Mensuration'
  | 'Trigonometry'
  | 'Statistics';

export type ImportanceTier =
  | 'Must-Do Board Classic'
  | 'High Priority'
  | 'Important'
  | 'Standard Practice';

export type QuestionCategory =
  | 'Standard'
  | 'Word Problem'
  | 'Proof'
  | 'Construction'
  | 'Theorem Application'
  | 'MCQ'
  | 'True/False'
  | 'Fill in Blanks'
  | 'Short Answer (VSA)';

export interface ExamRating {
  score: number; // 0 to 100
  tier: ImportanceTier;
  predictedMarks: 1 | 2 | 3 | 4 | 5;
  boardSlot: string;
  pyqYears: string[];
  agentConsensus: string;
}

export interface VerificationRecord {
  verified: boolean;
  method: string;
  auditNote: string;
}

export interface GeoPoint {
  id: string;
  x: number;
  y: number;
  label?: string;
  dx?: number;
  dy?: number;
  style?: 'dot' | 'center' | 'vertex' | 'none';
  step?: number;
}

export interface GeoCircle {
  cx: number;
  cy: number;
  r: number;
  label?: string;
  dashed?: boolean;
  fill?: string;
  color?: string;
  step?: number;
}

export interface GeoArc {
  cx: number;
  cy: number;
  r: number;
  /** Standard mathematical degrees: 0 = right (+x), 90 = up (-y in SVG), CCW */
  startAngle: number;
  endAngle: number;
  color?: string;
  fill?: string;
  dashed?: boolean;
  label?: string;
  step?: number;
}

export interface GeoSegment {
  from: string;
  to: string;
  color?: string;
  dashed?: boolean;
  label?: string;
  labelOffset?: [number, number];
  ticks?: 1 | 2 | 3;
  arrows?: boolean;
  thick?: boolean;
  step?: number;
}

export interface GeoPolygon {
  points: string[];
  fill?: string;
  stroke?: string;
  dashed?: boolean;
  step?: number;
}

export interface GeoRightAngle {
  vertex: string;
  p1: string;
  p2: string;
  size?: number;
  step?: number;
}

export interface GeoAngleMarker {
  vertex: string;
  p1: string;
  p2: string;
  radius?: number;
  label?: string;
  color?: string;
  doubleArc?: boolean;
  step?: number;
}

export interface GeoAnnotation {
  x: number;
  y: number;
  text: string;
  color?: string;
  step?: number;
}

export interface ConstructionStep {
  step: number;
  title: string;
  description: string;
}

export interface GeometryDiagramSpec {
  type: 'geometry';
  title: string;
  caption?: string;
  viewBox?: [number, number, number, number];
  points: GeoPoint[];
  circles?: GeoCircle[];
  arcs?: GeoArc[];
  segments?: GeoSegment[];
  polygons?: GeoPolygon[];
  rightAngles?: GeoRightAngle[];
  angleMarkers?: GeoAngleMarker[];
  annotations?: GeoAnnotation[];
  constructionSteps?: ConstructionStep[];
}

export type SolidShapeType =
  | 'cuboid'
  | 'cube'
  | 'cylinder'
  | 'hollow-cylinder'
  | 'sphere'
  | 'hemisphere'
  | 'spherical-shell'
  | 'cone'
  | 'cone-on-hemisphere'
  | 'cone-on-cylinder'
  | 'cylinder-with-hemispheres'
  | 'melt-recast'
  | 'submerged-solid';

export interface Solid3DDiagramSpec {
  type: 'solid3d';
  title: string;
  caption?: string;
  shape: SolidShapeType;
  dimensions: Record<string, string>;
  secondaryShape?: 'sphere' | 'cone' | 'cylinder' | 'cuboid' | 'hemisphere';
  secondaryDimensions?: Record<string, string>;
  accentNote?: string;
}

export type HeightsSceneType =
  | 'single-tower'
  | 'two-points-same-side'
  | 'two-points-opposite'
  | 'two-towers'
  | 'depression-two-objects'
  | 'broken-tree'
  | 'flying-object'
  | 'tower-with-flagstaff'
  | 'observer-eye-height'
  | 'right-triangle';

export interface HeightsDiagramSpec {
  type: 'heights';
  title: string;
  caption?: string;
  scene: HeightsSceneType;
  labels: Record<string, string>;
}

export interface StatisticsDiagramSpec {
  type: 'statistics';
  title: string;
  caption?: string;
  chartType:
    | 'less-than-ogive'
    | 'more-than-ogive'
    | 'dual-ogive'
    | 'histogram-mode'
    | 'frequency-bar';
  xLabel: string;
  yLabel: string;
  points?: { x: number; y: number }[];
  secondaryPoints?: { x: number; y: number }[];
  bars?: { label: string; x0: number; x1: number; y: number; isModal?: boolean }[];
  medianMarker?: { x: number; y: number; label?: string };
  modeMarker?: { x: number; label?: string };
}

export interface ParabolaDiagramSpec {
  type: 'parabola';
  title: string;
  caption?: string;
  a: number;
  b: number;
  c: number;
  equationLabel: string;
  roots?: number[];
}

export interface ChartDiagramSpec {
  type: 'chart';
  title: string;
  caption?: string;
  variant: 'interest-growth' | 'partnership-pie' | 'variation-curve' | 'ratio-bars';
  series: { label: string; value: number; color?: string; sublabel?: string }[];
  meta?: Record<string, string>;
}

export interface MapPointMarker {
  id: string;
  /** Real longitude in degrees East (India: ~68 to 97.5) */
  lon: number;
  /** Real latitude in degrees North (India: ~6.5 to 37.5) */
  lat: number;
  labelBn: string;
  labelEn: string;
  kind?: 'peak' | 'city' | 'port' | 'industry' | 'revolt' | 'site' | 'pass' | 'lake';
  color?: string;
  dx?: number;
  dy?: number;
}

export interface MapPathFeature {
  id: string;
  /** Array of [lon, lat] coordinates */
  coords: [number, number][];
  labelBn: string;
  labelEn: string;
  kind?: 'river' | 'range' | 'coast' | 'tropic' | 'boundary';
  color?: string;
}

export interface MapRegionFeature {
  id: string;
  /** Polygon vertices as [lon, lat] */
  coords: [number, number][];
  labelBn: string;
  labelEn: string;
  fill?: string;
  color?: string;
}

export interface MapPointingDiagramSpec {
  type: 'map-india';
  title: string;
  caption?: string;
  /** Optional focus zoom region */
  focus?: 'india' | 'bengal';
  /** High-res pre-rendered atlas plate slug, e.g. "geography-2026" or "history-2025" */
  imageSlug?: string;
  points?: MapPointMarker[];
  paths?: MapPathFeature[];
  regions?: MapRegionFeature[];
  /** When true (set by concealDiagram in Quiz Mode), hides plotted solutions */
  concealed?: boolean;
}

export type ScienceDiagramScene =
  | 'human-eye'
  | 'reflex-arc'
  | 'neuron'
  | 'mitosis-metaphase'
  | 'mitosis-anaphase'
  | 'chromosome'
  | 'fern-lifecycle'
  | 'flower-fertilization'
  | 'concave-mirror-ray'
  | 'convex-lens-ray'
  | 'prism-dispersion'
  | 'ohm-circuit'
  | 'gas-law-graph'
  | 'electrolysis'
  | 'lewis-dot';

export interface ScienceDiagramLabel {
  id: string;
  bn: string;
  en: string;
  note?: string;
}

export interface ScienceDiagramSpec {
  type: 'science';
  title: string;
  caption?: string;
  scene: ScienceDiagramScene;
  /** Optional variant (e.g., 'boyle-pv', 'charles-vt', 'object-between-f-2f', 'series', 'parallel', 'nacl', 'h2o', etc.) */
  variant?: string;
  /** Numbered/keyed board labels to highlight (e.g., the 4 required labels in Life Science Q4.1) */
  labels?: ScienceDiagramLabel[];
  /** When true (Quiz Mode), masks label texts with "?" */
  concealed?: boolean;
}

export type DiagramSpec =
  | GeometryDiagramSpec
  | Solid3DDiagramSpec
  | HeightsDiagramSpec
  | StatisticsDiagramSpec
  | ParabolaDiagramSpec
  | ChartDiagramSpec
  | MapPointingDiagramSpec
  | ScienceDiagramSpec;

export interface TableData {
  headers: string[];
  rows: string[][];
  caption?: string;
}

export interface TheoremEntry {
  number: number;
  title: string;
  bengaliTitle?: string;
  statement: string;
  given: string;
  toProve: string;
  construction?: string;
  proofSteps: string[];
  diagram: DiagramSpec;
  importance: ExamRating;
  verification: VerificationRecord;
}

export interface Question {
  id: string;
  number: string;
  category: QuestionCategory;
  question: string;
  given?: string;
  formulaUsed?: string;
  steps: string[];
  finalAnswer: string;
  diagram?: DiagramSpec;
  tableData?: TableData;
  pythonCheck?: string;
  importance: ExamRating;
  verification: VerificationRecord;
}

export interface Exercise {
  id: string;
  title: string;
  bengaliTitle: string;
  topic: string;
  questions: Question[];
}

export interface FormulaItem {
  label: string;
  latex: string;
  note?: string;
}

export interface ChapterData {
  id: number;
  slug: string;
  title: string;
  bengaliTitle: string;
  branch: MathBranch;
  madhyamikWeightage: string;
  overview: string;
  keyFormulas: FormulaItem[];
  theorems?: TheoremEntry[];
  exercises: Exercise[];
}
