import React, { createContext, useCallback, useContext, useMemo, useRef, useState } from 'react';
import rawManifest from '../data/pyq/manifest.json';
import type { PyqIndexEntry, PyqManifest, PyqPaper, PyqPaperSummary, PyqYear, SubjectId } from '../types/pyq';

/**
 * Lazy per-paper dynamic imports — Vite code-splits every (subject, year) JSON into its own tiny chunk
 * so mobile/tablet startup stays instant and RAM usage stays low.
 */
const paperLoaders = import.meta.glob<{ default: PyqPaper }>('../data/pyq/*/*.json');

function loaderKey(subjectId: SubjectId, year: PyqYear): string {
  return `../data/pyq/${subjectId}/${year}.json`;
}

interface PyqCtx {
  manifest: PyqManifest;
  index: PyqIndexEntry[];
  indexMap: Map<string, PyqIndexEntry>;
  indexLoading: boolean;
  ensureIndex: () => Promise<PyqIndexEntry[]>;
  summaryMap: Map<string, PyqPaperSummary>;
  cache: Record<string, PyqPaper>;
  loadingKey: string | null;
  loadPaper: (subjectId: SubjectId, year: PyqYear) => Promise<PyqPaper | null>;
  getCachedPaper: (subjectId: SubjectId, year: PyqYear) => PyqPaper | undefined;
  subjectQuestionCount: (subjectId: SubjectId) => number;
  subjectPaperCount: (subjectId: SubjectId) => number;
}

const Ctx = createContext<PyqCtx | null>(null);

export const PyqProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const manifest = rawManifest as unknown as PyqManifest;
  const [cache, setCache] = useState<Record<string, PyqPaper>>({});
  const cacheRef = useRef<Record<string, PyqPaper>>({});
  const inflight = useRef<Record<string, Promise<PyqPaper | null>>>({});
  const [loadingKey, setLoadingKey] = useState<string | null>(null);

  const [index, setIndex] = useState<PyqIndexEntry[]>([]);
  const indexRef = useRef<PyqIndexEntry[] | null>(null);
  const indexPromise = useRef<Promise<PyqIndexEntry[]> | null>(null);
  const [indexLoading, setIndexLoading] = useState(false);

  const ensureIndex = useCallback(async (): Promise<PyqIndexEntry[]> => {
    if (indexRef.current) return indexRef.current;
    if (indexPromise.current) return indexPromise.current;
    setIndexLoading(true);
    const p = import('../data/pyq/search-index.json')
      .then((mod) => {
        const list = (mod.default ?? []) as unknown as PyqIndexEntry[];
        indexRef.current = list;
        setIndex(list);
        return list;
      })
      .catch(() => [] as PyqIndexEntry[])
      .finally(() => {
        setIndexLoading(false);
        indexPromise.current = null;
      });
    indexPromise.current = p;
    return p;
  }, []);

  const indexMap = useMemo(() => {
    const m = new Map<string, PyqIndexEntry>();
    for (const item of index) m.set(item.id, item);
    return m;
  }, [index]);

  const summaryMap = useMemo(() => {
    const m = new Map<string, PyqPaperSummary>();
    for (const p of manifest.papers ?? []) m.set(`${p.subjectId}:${p.year}`, p);
    return m;
  }, [manifest]);

  const loadPaper = useCallback(async (subjectId: SubjectId, year: PyqYear): Promise<PyqPaper | null> => {
    const k = `${subjectId}:${year}`;
    if (cacheRef.current[k]) return cacheRef.current[k];
    if (k in inflight.current) return inflight.current[k];

    const fn = paperLoaders[loaderKey(subjectId, year)];
    if (!fn) return null;

    setLoadingKey(k);
    const p = fn()
      .then((mod) => {
        const paper = mod.default;
        cacheRef.current[k] = paper;
        setCache((prev) => ({ ...prev, [k]: paper }));
        return paper;
      })
      .catch(() => null)
      .finally(() => {
        delete inflight.current[k];
        setLoadingKey((cur) => (cur === k ? null : cur));
      });
    inflight.current[k] = p;
    return p;
  }, []);

  const getCachedPaper = useCallback(
    (subjectId: SubjectId, year: PyqYear) => cache[`${subjectId}:${year}`],
    [cache]
  );

  const subjectTotals = useMemo(() => {
    const qCounts = new Map<SubjectId, number>();
    const pCounts = new Map<SubjectId, number>();
    for (const p of manifest.papers ?? []) {
      qCounts.set(p.subjectId, (qCounts.get(p.subjectId) ?? 0) + p.questionCount);
      pCounts.set(p.subjectId, (pCounts.get(p.subjectId) ?? 0) + 1);
    }
    return { qCounts, pCounts };
  }, [manifest]);

  const subjectQuestionCount = useCallback(
    (subjectId: SubjectId) => subjectTotals.qCounts.get(subjectId) ?? 0,
    [subjectTotals]
  );

  const subjectPaperCount = useCallback(
    (subjectId: SubjectId) => subjectTotals.pCounts.get(subjectId) ?? 0,
    [subjectTotals]
  );

  const value = useMemo<PyqCtx>(
    () => ({
      manifest,
      index,
      indexMap,
      indexLoading,
      ensureIndex,
      summaryMap,
      cache,
      loadingKey,
      loadPaper,
      getCachedPaper,
      subjectQuestionCount,
      subjectPaperCount,
    }),
    [manifest, index, indexMap, indexLoading, ensureIndex, summaryMap, cache, loadingKey, loadPaper, getCachedPaper, subjectQuestionCount, subjectPaperCount]
  );

  return <Ctx.Provider value={value}>{children}</Ctx.Provider>;
};

export function usePyq(): PyqCtx {
  const ctx = useContext(Ctx);
  if (!ctx) throw new Error('usePyq must be used inside PyqProvider');
  return ctx;
}
