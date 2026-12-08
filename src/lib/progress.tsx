import React, { createContext, useCallback, useContext, useEffect, useMemo, useRef, useState } from 'react';
import { dayNumber, readJSON, todayKey, writeJSON } from './storage';

export type QStatus = 'new' | 'learning' | 'mastered';
export type Grade = 'again' | 'hard' | 'good';

/** Per-question study record (Leitner-box spaced repetition). */
export interface QProgress {
  s: QStatus;
  box: number; // 0..5
  due: number; // local day number when it should be reviewed again
  seen: number;
  ok: number;
  star?: boolean;
  note?: string;
  t: number; // last touched (ms)
}

export interface ActivityDay {
  r: number; // reviews / graded actions
  m: number; // minutes actively studying
}

export interface LastPosition {
  view: 'chapter';
  chapterId: number;
  exerciseId: string;
  questionId?: string;
  t: number;
}

export interface MockResult {
  id: string;
  date: number;
  score: number;
  total: number;
  minutesUsed: number;
  byBranch: Record<string, { got: number; max: number }>;
}

interface ProgressState {
  v: 1;
  q: Record<string, QProgress>;
  act: Record<string, ActivityDay>;
  last?: LastPosition;
  mocks: MockResult[];
}

const KEY = 'gp10-progress';
const INTERVALS = [0, 1, 3, 7, 14, 30]; // days per Leitner box

function loadState(): ProgressState {
  const s = readJSON<ProgressState | null>(KEY, null);
  if (s && s.v === 1) return { ...s, mocks: s.mocks ?? [], act: s.act ?? {}, q: s.q ?? {} };
  // Migrate legacy "mastered" bookmarks
  const legacy = readJSON<string[]>('gp10-mastered', []);
  const q: Record<string, QProgress> = {};
  const today = dayNumber();
  for (const id of legacy) {
    q[id] = { s: 'mastered', box: 4, due: today + 14, seen: 1, ok: 1, t: Date.now() };
  }
  return { v: 1, q, act: {}, mocks: [] };
}

function blank(): QProgress {
  return { s: 'new', box: 0, due: 0, seen: 0, ok: 0, t: Date.now() };
}

function prune(p: QProgress): QProgress | null {
  if (p.s === 'new' && !p.star && !p.note && p.seen === 0) return null;
  return p;
}

interface ProgressCtx {
  state: ProgressState;
  get: (id: string) => QProgress | undefined;
  setStatus: (id: string, s: QStatus) => void;
  grade: (id: string, g: Grade) => void;
  toggleStar: (id: string) => void;
  setNote: (id: string, note: string) => void;
  setLast: (pos: Omit<LastPosition, 't' | 'view'>) => void;
  addMock: (r: MockResult) => void;
  exportData: () => string;
  importData: (json: string) => boolean;
  resetAll: () => void;
  today: { reviews: number; minutes: number };
  streak: number;
  dueIds: string[];
}

const Ctx = createContext<ProgressCtx | null>(null);

export const ProgressProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [state, setState] = useState<ProgressState>(loadState);
  const lastInteraction = useRef(Date.now());

  // Persist (lightly debounced)
  useEffect(() => {
    const t = window.setTimeout(() => writeJSON(KEY, state), 250);
    return () => window.clearTimeout(t);
  }, [state]);

  // Active study-minute tracker: counts a minute only if the tab is visible
  // and the student touched/scrolled within the last 2 minutes.
  useEffect(() => {
    const mark = () => {
      lastInteraction.current = Date.now();
    };
    const opts = { passive: true } as AddEventListenerOptions;
    window.addEventListener('pointerdown', mark, opts);
    window.addEventListener('keydown', mark, opts);
    window.addEventListener('scroll', mark, opts);
    window.addEventListener('wheel', mark, opts);
    const timer = window.setInterval(() => {
      if (document.visibilityState !== 'visible') return;
      if (Date.now() - lastInteraction.current > 120000) return;
      const k = todayKey();
      setState((prev) => {
        const day = prev.act[k] ?? { r: 0, m: 0 };
        return { ...prev, act: { ...prev.act, [k]: { ...day, m: day.m + 1 } } };
      });
    }, 60000);
    return () => {
      window.removeEventListener('pointerdown', mark);
      window.removeEventListener('keydown', mark);
      window.removeEventListener('scroll', mark);
      window.removeEventListener('wheel', mark);
      window.clearInterval(timer);
    };
  }, []);

  const bumpActivity = (prev: ProgressState): Record<string, ActivityDay> => {
    const k = todayKey();
    const day = prev.act[k] ?? { r: 0, m: 0 };
    return { ...prev.act, [k]: { ...day, r: day.r + 1 } };
  };

  const patchQ = useCallback((id: string, fn: (p: QProgress) => QProgress, countActivity = false) => {
    setState((prev) => {
      const next = prune(fn({ ...(prev.q[id] ?? blank()) }));
      const q = { ...prev.q };
      if (next) q[id] = next;
      else delete q[id];
      return { ...prev, q, act: countActivity ? bumpActivity(prev) : prev.act };
    });
  }, []);

  const setStatus = useCallback(
    (id: string, s: QStatus) => {
      const today = dayNumber();
      patchQ(
        id,
        (p) => {
          if (s === 'mastered') return { ...p, s, box: Math.max(p.box, 4), due: today + 14, seen: p.seen + 1, ok: p.ok + 1, t: Date.now() };
          if (s === 'learning') return { ...p, s, box: 1, due: today + 1, seen: p.seen + 1, t: Date.now() };
          return { ...p, s: 'new', box: 0, due: 0, seen: 0, ok: 0, t: Date.now() };
        },
        s !== 'new'
      );
    },
    [patchQ]
  );

  const grade = useCallback(
    (id: string, g: Grade) => {
      const today = dayNumber();
      patchQ(
        id,
        (p) => {
          let box = p.box;
          if (g === 'again') box = 0;
          else if (g === 'hard') box = Math.max(1, Math.min(box, 2));
          else box = Math.min(5, box + 1);
          const due = g === 'again' ? today : today + INTERVALS[box];
          return {
            ...p,
            box,
            due,
            s: box >= 3 ? 'mastered' : 'learning',
            seen: p.seen + 1,
            ok: p.ok + (g === 'good' ? 1 : 0),
            t: Date.now(),
          };
        },
        true
      );
    },
    [patchQ]
  );

  const toggleStar = useCallback((id: string) => patchQ(id, (p) => ({ ...p, star: !p.star, t: Date.now() })), [patchQ]);

  const setNote = useCallback(
    (id: string, note: string) => patchQ(id, (p) => ({ ...p, note: note.trim() ? note : undefined, t: Date.now() })),
    [patchQ]
  );

  const setLast = useCallback((pos: Omit<LastPosition, 't' | 'view'>) => {
    setState((prev) => {
      if (
        prev.last &&
        prev.last.chapterId === pos.chapterId &&
        prev.last.exerciseId === pos.exerciseId &&
        prev.last.questionId === pos.questionId
      )
        return prev;
      return { ...prev, last: { ...pos, view: 'chapter', t: Date.now() } };
    });
  }, []);

  const addMock = useCallback((r: MockResult) => {
    setState((prev) => ({ ...prev, mocks: [r, ...prev.mocks.filter((m) => m.id !== r.id)].slice(0, 50), act: bumpActivity(prev) }));
  }, []);

  const exportData = useCallback(() => {
    return JSON.stringify(
      {
        app: 'ganit-prakash-x',
        exportedAt: new Date().toISOString(),
        progress: state,
        settings: readJSON('gp10-settings', {}),
      },
      null,
      2
    );
  }, [state]);

  const importData = useCallback((json: string) => {
    try {
      const parsed = JSON.parse(json);
      const p = parsed.progress ?? parsed;
      if (!p || p.v !== 1 || typeof p.q !== 'object') return false;
      setState({ v: 1, q: p.q, act: p.act ?? {}, last: p.last, mocks: p.mocks ?? [] });
      if (parsed.settings) writeJSON('gp10-settings', parsed.settings);
      return true;
    } catch {
      return false;
    }
  }, []);

  const resetAll = useCallback(() => setState({ v: 1, q: {}, act: {}, mocks: [] }), []);

  const today = useMemo(() => {
    const d = state.act[todayKey()];
    return { reviews: d?.r ?? 0, minutes: d?.m ?? 0 };
  }, [state.act]);

  const streak = useMemo(() => {
    const active = (k: string) => {
      const d = state.act[k];
      return Boolean(d && (d.r > 0 || d.m >= 5));
    };
    const cursor = new Date();
    let count = 0;
    if (!active(todayKey(cursor))) cursor.setDate(cursor.getDate() - 1);
    while (active(todayKey(cursor))) {
      count++;
      cursor.setDate(cursor.getDate() - 1);
    }
    return count;
  }, [state.act]);

  const dueIds = useMemo(() => {
    const t = dayNumber();
    return Object.entries(state.q)
      .filter(([, p]) => p.s !== 'new' && p.due <= t)
      .sort((a, b) => a[1].due - b[1].due)
      .map(([id]) => id);
  }, [state.q]);

  const get = useCallback((id: string) => state.q[id], [state.q]);

  const value = useMemo<ProgressCtx>(
    () => ({
      state,
      get,
      setStatus,
      grade,
      toggleStar,
      setNote,
      setLast,
      addMock,
      exportData,
      importData,
      resetAll,
      today,
      streak,
      dueIds,
    }),
    [state, get, setStatus, grade, toggleStar, setNote, setLast, addMock, exportData, importData, resetAll, today, streak, dueIds]
  );

  return <Ctx.Provider value={value}>{children}</Ctx.Provider>;
};

export function useProgress(): ProgressCtx {
  const ctx = useContext(Ctx);
  if (!ctx) throw new Error('useProgress must be used inside ProgressProvider');
  return ctx;
}
