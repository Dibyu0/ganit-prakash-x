import type { DiagramSpec, Question } from '../types/book';

const toAscii = (s: string) => s.replace(/[০-৯]/g, (d) => String('০১২৩৪৫৬৭৮৯'.indexOf(d)));

function numbers(s: string | undefined): Set<string> {
  const out = new Set<string>();
  if (!s) return out;
  for (const m of toAscii(s).matchAll(/\d+(?:\.\d+)?/g)) {
    out.add(String(Number(m[0])));
  }
  return out;
}

/**
 * Removes answer-revealing text from a figure before the student attempts the question:
 * - title/caption are replaced by a neutral title
 * - any label containing a number that appears in the final answer but NOT in the question becomes "?"
 *   (exactly how textbook figures mark the unknown).
 */
export function concealDiagram(spec: DiagramSpec, q: Question, neutralTitle: string): DiagramSpec {
  const given = numbers(q.question);
  const answer = numbers(`${q.finalAnswer} ${q.steps[q.steps.length - 1] ?? ''}`);
  const spoils = (label?: string) => {
    if (!label) return false;
    for (const n of numbers(label)) if (answer.has(n) && !given.has(n)) return true;
    return false;
  };
  const mask = (label?: string) => (spoils(label) ? '?' : label);

  const base = { ...spec, title: neutralTitle, caption: undefined };
  switch (spec.type) {
    case 'geometry':
      return {
        ...base,
        type: 'geometry',
        points: spec.points.map((p) => ({ ...p, label: mask(p.label) })),
        segments: spec.segments?.map((s) => ({ ...s, label: mask(s.label) })),
        angleMarkers: spec.angleMarkers?.map((a) => ({ ...a, label: mask(a.label) })),
        arcs: spec.arcs?.map((a) => ({ ...a, label: mask(a.label) })),
        circles: spec.circles?.map((c) => ({ ...c, label: mask(c.label) })),
        // Free-text annotations are usually worked conclusions ("⇒ parallelogram", "(ii) False …") — drop them all.
        annotations: [],
      } as DiagramSpec;
    case 'solid3d':
      return {
        ...base,
        type: 'solid3d',
        accentNote: undefined,
        dimensions: Object.fromEntries(Object.entries(spec.dimensions).map(([k, v]) => [k, mask(v) ?? v])),
        secondaryDimensions: spec.secondaryDimensions
          ? Object.fromEntries(Object.entries(spec.secondaryDimensions).map(([k, v]) => [k, mask(v) ?? v]))
          : undefined,
      } as DiagramSpec;
    case 'heights':
      return {
        ...base,
        type: 'heights',
        labels: Object.fromEntries(Object.entries(spec.labels).map(([k, v]) => [k, mask(v) ?? v])),
      } as DiagramSpec;
    case 'map-india':
      return {
        ...base,
        type: 'map-india',
        concealed: true,
      } as DiagramSpec;
    case 'science':
      return {
        ...base,
        type: 'science',
        concealed: true,
      } as DiagramSpec;
    default:
      return base as DiagramSpec;
  }
}

/**
 * Most tables were authored as worked-solution tables (class marks, fᵢxᵢ, cf, partner totals) while the
 * given data already sits in the question text. Pure 2-column frequency tables and the chapter-13
 * "values of A and B" tables are genuine given data and stay visible.
 */
export function isWorkedTable(q: Question): boolean {
  if (!q.tableData) return false;
  if (q.tableData.headers.length <= 2) return false;
  if (q.id.startsWith('ch13-')) return false;
  return true;
}
