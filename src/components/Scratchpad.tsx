import React, { useCallback, useEffect, useLayoutEffect, useRef, useState } from 'react';
import {
  X,
  Pen,
  Eraser,
  Hand,
  Undo2,
  Redo2,
  Trash2,
  Plus,
  ChevronDown,
  ChevronUp,
  Grid3x3,
  Rows3,
  Square,
  PenLine,
} from 'lucide-react';
import { idbDel, idbGet, idbSet } from '../lib/idb';
import { useSettings } from '../lib/settings';

type Tool = 'pen' | 'eraser' | 'hand';
type InkColor = 'ink' | 'blue' | 'red' | 'green';
type Background = 'blank' | 'lines' | 'grid';

interface Stroke {
  tool: 'pen' | 'eraser';
  color: InkColor;
  w: number; // width normalised by canvas CSS width
  pts: number[]; // x, y, pressure triples; x & y normalised by canvas CSS width
}

interface ScratchData {
  v: 1;
  pages: number;
  bg: Background;
  strokes: Stroke[];
}

const WIDTHS = [2, 3.5, 6];

function inkColor(c: InkColor, dark: boolean): string {
  switch (c) {
    case 'blue':
      return dark ? '#60a5fa' : '#1d4ed8';
    case 'red':
      return dark ? '#f87171' : '#c2412d';
    case 'green':
      return dark ? '#4ade80' : '#15803d';
    default:
      return dark ? '#e5e7eb' : '#111827';
  }
}

function pressureFactor(p: number) {
  return 0.35 + p * 1.3;
}

function drawSegment(ctx: CanvasRenderingContext2D, s: Stroke, i: number, W: number, dark: boolean) {
  const P = s.pts;
  const n = P.length / 3;
  ctx.globalCompositeOperation = s.tool === 'eraser' ? 'destination-out' : 'source-over';
  ctx.strokeStyle = inkColor(s.color, dark);
  ctx.fillStyle = ctx.strokeStyle;
  ctx.lineCap = 'round';
  ctx.lineJoin = 'round';
  const x = (k: number) => P[k * 3] * W;
  const y = (k: number) => P[k * 3 + 1] * W;
  const pr = (k: number) => (s.tool === 'eraser' ? 1 : pressureFactor(P[k * 3 + 2]));

  if (n === 1 && i === 0) {
    ctx.beginPath();
    ctx.arc(x(0), y(0), (s.w * W * pr(0)) / 2, 0, Math.PI * 2);
    ctx.fill();
    return;
  }
  if (i < 1 || i >= n) return;
  ctx.lineWidth = s.w * W * pr(i - 1);
  ctx.beginPath();
  if (i === 1) {
    ctx.moveTo(x(0), y(0));
    ctx.lineTo((x(0) + x(1)) / 2, (y(0) + y(1)) / 2);
  } else {
    ctx.moveTo((x(i - 2) + x(i - 1)) / 2, (y(i - 2) + y(i - 1)) / 2);
    ctx.quadraticCurveTo(x(i - 1), y(i - 1), (x(i - 1) + x(i)) / 2, (y(i - 1) + y(i)) / 2);
  }
  ctx.stroke();
}

function drawTail(ctx: CanvasRenderingContext2D, s: Stroke, W: number, dark: boolean) {
  const n = s.pts.length / 3;
  if (n < 2) return;
  const P = s.pts;
  ctx.globalCompositeOperation = s.tool === 'eraser' ? 'destination-out' : 'source-over';
  ctx.strokeStyle = inkColor(s.color, dark);
  ctx.lineCap = 'round';
  ctx.lineWidth = s.w * W * (s.tool === 'eraser' ? 1 : pressureFactor(P[(n - 1) * 3 + 2]));
  ctx.beginPath();
  ctx.moveTo(((P[(n - 2) * 3] + P[(n - 1) * 3]) / 2) * W, ((P[(n - 2) * 3 + 1] + P[(n - 1) * 3 + 1]) / 2) * W);
  ctx.lineTo(P[(n - 1) * 3] * W, P[(n - 1) * 3 + 1] * W);
  ctx.stroke();
}

function drawStroke(ctx: CanvasRenderingContext2D, s: Stroke, W: number, dark: boolean) {
  const n = s.pts.length / 3;
  if (n === 1) {
    drawSegment(ctx, s, 0, W, dark);
    return;
  }
  for (let i = 1; i < n; i++) drawSegment(ctx, s, i, W, dark);
  drawTail(ctx, s, W, dark);
}

interface Props {
  storageKey: string;
  title: string;
  onClose: () => void;
  preview?: React.ReactNode;
}

export const Scratchpad: React.FC<Props> = ({ storageKey, title, onClose, preview }) => {
  const { settings, update, tr } = useSettings();
  const dark = settings.dark;
  const stylusOnly = settings.stylusOnly;

  const scrollRef = useRef<HTMLDivElement>(null);
  const canvasRef = useRef<HTMLCanvasElement>(null);
  const strokesRef = useRef<Stroke[]>([]);
  const redoRef = useRef<Stroke[]>([]);
  const currentRef = useRef<Stroke | null>(null);
  const activePointer = useRef<number | null>(null);
  const panRef = useRef<{ y: number; top: number } | null>(null);

  const [tool, setTool] = useState<Tool>('pen');
  const [color, setColor] = useState<InkColor>('ink');
  const [widthIdx, setWidthIdx] = useState(1);
  const [pages, setPages] = useState(2);
  const [bg, setBg] = useState<Background>('lines');
  const [size, setSize] = useState({ w: 800, pageH: 900 });
  const [version, setVersion] = useState(0);
  const [loaded, setLoaded] = useState(false);
  const [showPreview, setShowPreview] = useState(true);

  const redraw = useCallback(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = canvas.getContext('2d');
    if (!ctx) return;
    const dpr = window.devicePixelRatio || 1;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    for (const s of strokesRef.current) drawStroke(ctx, s, size.w, dark);
    ctx.globalCompositeOperation = 'source-over';
  }, [size.w, dark]);

  // Load saved ink
  useEffect(() => {
    let alive = true;
    idbGet<ScratchData>(storageKey).then((data) => {
      if (!alive) return;
      if (data && data.v === 1) {
        strokesRef.current = data.strokes ?? [];
        setPages(Math.max(1, data.pages ?? 2));
        setBg(data.bg ?? 'lines');
      }
      setLoaded(true);
      setVersion((v) => v + 1);
    });
    return () => {
      alive = false;
    };
  }, [storageKey]);

  // Lock page scroll while the pad is open
  useEffect(() => {
    const prev = document.body.style.overflow;
    document.body.style.overflow = 'hidden';
    return () => {
      document.body.style.overflow = prev;
    };
  }, []);

  // Measure container
  useLayoutEffect(() => {
    const el = scrollRef.current;
    if (!el) return;
    const measure = () => setSize({ w: el.clientWidth, pageH: Math.max(560, el.clientHeight) });
    measure();
    const ro = new ResizeObserver(measure);
    ro.observe(el);
    return () => ro.disconnect();
  }, [showPreview]);

  // Resize backing store + redraw
  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const dpr = window.devicePixelRatio || 1;
    const h = pages * size.pageH;
    canvas.width = Math.round(size.w * dpr);
    canvas.height = Math.round(h * dpr);
    canvas.style.width = `${size.w}px`;
    canvas.style.height = `${h}px`;
    redraw();
  }, [size, pages, redraw, version]);

  const persist = useCallback(async () => {
    if (!loaded) return;
    if (strokesRef.current.length === 0) {
      await idbDel(storageKey);
      return;
    }
    const data: ScratchData = { v: 1, pages, bg, strokes: strokesRef.current };
    await idbSet(storageKey, data);
  }, [loaded, storageKey, pages, bg]);

  // Debounced autosave
  useEffect(() => {
    if (!loaded) return;
    const t = window.setTimeout(() => {
      void persist();
    }, 600);
    return () => window.clearTimeout(t);
  }, [version, pages, bg, loaded, persist]);

  const close = async () => {
    await persist();
    onClose();
  };

  const addPoint = (ev: PointerEvent | React.PointerEvent) => {
    const canvas = canvasRef.current;
    const s = currentRef.current;
    if (!canvas || !s) return;
    const rect = canvas.getBoundingClientRect();
    const W = size.w;
    const p = ev.pointerType === 'pen' ? (ev.pressure > 0 ? ev.pressure : 0.5) : 0.5;
    s.pts.push((ev.clientX - rect.left) / W, (ev.clientY - rect.top) / W, p);
    const ctx = canvas.getContext('2d');
    if (!ctx) return;
    const dpr = window.devicePixelRatio || 1;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    const n = s.pts.length / 3;
    drawSegment(ctx, s, n === 1 ? 0 : n - 1, W, dark);
  };

  const onPointerDown = (e: React.PointerEvent<HTMLCanvasElement>) => {
    if (activePointer.current !== null) return;
    if (e.pointerType === 'mouse' && e.button !== 0) return;
    const canvas = canvasRef.current;
    if (!canvas) return;
    canvas.setPointerCapture(e.pointerId);
    activePointer.current = e.pointerId;

    const shouldPan = tool === 'hand' || (stylusOnly && e.pointerType === 'touch');
    if (shouldPan) {
      panRef.current = { y: e.clientY, top: scrollRef.current?.scrollTop ?? 0 };
      return;
    }
    // Stylus "barrel/eraser" button (buttons bit 32) switches to eraser
    const erasing = tool === 'eraser' || (e.buttons & 32) === 32;
    currentRef.current = {
      tool: erasing ? 'eraser' : 'pen',
      color,
      w: (erasing ? 26 : WIDTHS[widthIdx]) / size.w,
      pts: [],
    };
    addPoint(e);
  };

  const onPointerMove = (e: React.PointerEvent<HTMLCanvasElement>) => {
    if (e.pointerId !== activePointer.current) return;
    if (panRef.current && scrollRef.current) {
      scrollRef.current.scrollTop = panRef.current.top - (e.clientY - panRef.current.y);
      return;
    }
    if (!currentRef.current) return;
    const native = e.nativeEvent as PointerEvent & { getCoalescedEvents?: () => PointerEvent[] };
    const events = native.getCoalescedEvents ? native.getCoalescedEvents() : [];
    if (events.length > 0) events.forEach(addPoint);
    else addPoint(e);
  };

  const endStroke = (e: React.PointerEvent<HTMLCanvasElement>) => {
    if (e.pointerId !== activePointer.current) return;
    activePointer.current = null;
    if (panRef.current) {
      panRef.current = null;
      return;
    }
    const s = currentRef.current;
    currentRef.current = null;
    if (!s || s.pts.length === 0) return;
    const canvas = canvasRef.current;
    const ctx = canvas?.getContext('2d');
    if (ctx) {
      const dpr = window.devicePixelRatio || 1;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      drawTail(ctx, s, size.w, dark);
      ctx.globalCompositeOperation = 'source-over';
    }
    strokesRef.current = [...strokesRef.current, s];
    redoRef.current = [];
    // Auto-extend paper when writing near the bottom
    const lastY = s.pts[s.pts.length - 2] * size.w;
    if (lastY > pages * size.pageH - size.pageH * 0.25) setPages((p) => p + 1);
    setVersion((v) => v + 1);
  };

  const undo = () => {
    const s = strokesRef.current.pop();
    if (s) {
      redoRef.current.push(s);
      strokesRef.current = [...strokesRef.current];
      setVersion((v) => v + 1);
    }
  };
  const redo = () => {
    const s = redoRef.current.pop();
    if (s) {
      strokesRef.current = [...strokesRef.current, s];
      setVersion((v) => v + 1);
    }
  };
  const clearAll = () => {
    if (strokesRef.current.length === 0) return;
    if (!window.confirm(tr('পুরো পাতা মুছে ফেলবে?', 'Clear the whole page?'))) return;
    redoRef.current = [...strokesRef.current].reverse();
    strokesRef.current = [];
    setVersion((v) => v + 1);
  };

  const bgStyle: React.CSSProperties =
    bg === 'lines'
      ? {
          backgroundImage: `repeating-linear-gradient(to bottom, transparent 0, transparent 35px, var(--grid-line-strong) 35px, var(--grid-line-strong) 36px)`,
        }
      : bg === 'grid'
        ? {
            backgroundImage:
              'linear-gradient(to right, var(--grid-line-strong) 1px, transparent 1px), linear-gradient(to bottom, var(--grid-line-strong) 1px, transparent 1px)',
            backgroundSize: '28px 28px',
          }
        : {};

  const ToolBtn: React.FC<{ active?: boolean; onClick: () => void; label: string; children: React.ReactNode; disabled?: boolean }> = ({
    active,
    onClick,
    label,
    children,
    disabled,
  }) => (
    <button
      type="button"
      onClick={onClick}
      disabled={disabled}
      aria-label={label}
      title={label}
      className={`h-11 min-w-11 px-2.5 rounded-xl flex items-center justify-center gap-1 text-xs font-semibold transition cursor-pointer disabled:opacity-35 ${
        active
          ? 'bg-[var(--accent-teal)] text-white'
          : 'bg-[var(--bg-surface-alt)] text-[var(--ink-primary)] hover:bg-[var(--border-subtle)]'
      }`}
    >
      {children}
    </button>
  );

  return (
    <div className="fixed inset-0 z-[70] flex flex-col bg-[var(--bg-surface)] safe-pad" role="dialog" aria-label={title}>
      {/* Toolbar */}
      <div className="shrink-0 border-b border-[var(--border-subtle)] px-2 sm:px-3 py-2 flex flex-wrap items-center gap-1.5">
        <button
          type="button"
          onClick={close}
          className="h-11 px-3 rounded-xl bg-[var(--accent-teal)] text-white text-sm font-semibold flex items-center gap-1.5 cursor-pointer"
        >
          <X className="w-4 h-4" />
          {tr('বন্ধ', 'Done')}
        </button>
        <div className="hidden md:block text-xs font-semibold text-[var(--ink-secondary)] truncate max-w-[220px] px-1">{title}</div>
        <div className="w-px h-8 bg-[var(--border-subtle)] mx-1" />

        <ToolBtn active={tool === 'pen'} onClick={() => setTool('pen')} label={tr('কলম', 'Pen')}>
          <Pen className="w-4 h-4" />
        </ToolBtn>
        <ToolBtn active={tool === 'eraser'} onClick={() => setTool('eraser')} label={tr('রাবার', 'Eraser')}>
          <Eraser className="w-4 h-4" />
        </ToolBtn>
        <ToolBtn active={tool === 'hand'} onClick={() => setTool('hand')} label={tr('স্ক্রল', 'Scroll')}>
          <Hand className="w-4 h-4" />
        </ToolBtn>

        <div className="flex items-center gap-1 px-1">
          {(['ink', 'blue', 'red', 'green'] as InkColor[]).map((c) => (
            <button
              key={c}
              type="button"
              onClick={() => {
                setColor(c);
                setTool('pen');
              }}
              aria-label={c}
              className={`w-11 h-11 rounded-full border-2 cursor-pointer transition ${
                color === c && tool === 'pen' ? 'border-[var(--accent-teal)] scale-110' : 'border-transparent'
              }`}
            >
              <span className="block w-6 h-6 mx-auto rounded-full" style={{ background: inkColor(c, dark) }} />
            </button>
          ))}
        </div>

        <div className="flex items-center gap-1">
          {WIDTHS.map((w, i) => (
            <button
              key={w}
              type="button"
              onClick={() => setWidthIdx(i)}
              aria-label={`width ${w}`}
              className={`w-11 h-11 rounded-lg flex items-center justify-center cursor-pointer ${
                widthIdx === i ? 'bg-[var(--accent-teal)]/15 ring-1 ring-[var(--accent-teal)]' : ''
              }`}
            >
              <span className="block rounded-full bg-[var(--ink-primary)]" style={{ width: w * 2 + 2, height: w * 2 + 2 }} />
            </button>
          ))}
        </div>

        <div className="w-px h-8 bg-[var(--border-subtle)] mx-1" />
        <ToolBtn onClick={undo} label={tr('আগের অবস্থায়', 'Undo')} disabled={strokesRef.current.length === 0}>
          <Undo2 className="w-4 h-4" />
        </ToolBtn>
        <ToolBtn onClick={redo} label={tr('পুনরায়', 'Redo')} disabled={redoRef.current.length === 0}>
          <Redo2 className="w-4 h-4" />
        </ToolBtn>
        <ToolBtn onClick={clearAll} label={tr('সব মুছুন', 'Clear')}>
          <Trash2 className="w-4 h-4" />
        </ToolBtn>

        <div className="ml-auto flex items-center gap-1.5">
          <ToolBtn
            onClick={() => setBg(bg === 'lines' ? 'grid' : bg === 'grid' ? 'blank' : 'lines')}
            label={tr('পাতার ধরন', 'Paper style')}
          >
            {bg === 'lines' ? <Rows3 className="w-4 h-4" /> : bg === 'grid' ? <Grid3x3 className="w-4 h-4" /> : <Square className="w-4 h-4" />}
          </ToolBtn>
          <ToolBtn
            active={stylusOnly}
            onClick={() => update({ stylusOnly: !stylusOnly })}
            label={tr('শুধু স্টাইলাস (আঙুলে স্ক্রল)', 'Stylus only (finger scrolls)')}
          >
            <PenLine className="w-4 h-4" />
            <span className="hidden sm:inline">{tr('স্টাইলাস', 'Stylus')}</span>
          </ToolBtn>
          {preview && (
            <ToolBtn onClick={() => setShowPreview((v) => !v)} label={tr('প্রশ্ন দেখাও/লুকাও', 'Toggle question')}>
              {showPreview ? <ChevronUp className="w-4 h-4" /> : <ChevronDown className="w-4 h-4" />}
              <span className="hidden sm:inline">{tr('প্রশ্ন', 'Question')}</span>
            </ToolBtn>
          )}
        </div>
      </div>

      {/* Question preview */}
      {preview && showPreview && (
        <div className="shrink-0 max-h-[32vh] overflow-y-auto border-b border-[var(--border-subtle)] bg-[var(--bg-surface-alt)]/60 px-4 py-3 text-[15px] leading-relaxed">
          {preview}
        </div>
      )}

      {/* Paper */}
      <div ref={scrollRef} className="flex-1 overflow-y-auto overscroll-contain relative">
        <div className="relative" style={{ height: pages * size.pageH, ...bgStyle }}>
          <canvas
            ref={canvasRef}
            className="absolute inset-0 select-none"
            style={{ touchAction: 'none', WebkitUserSelect: 'none', WebkitTouchCallout: 'none' } as React.CSSProperties}
            onPointerDown={onPointerDown}
            onPointerMove={onPointerMove}
            onPointerUp={endStroke}
            onPointerCancel={endStroke}
            onContextMenu={(e) => e.preventDefault()}
          />
        </div>
        <div className="flex justify-center py-4">
          <button
            type="button"
            onClick={() => setPages((p) => p + 1)}
            className="h-11 px-4 rounded-xl border border-dashed border-[var(--border-strong)] text-xs font-semibold text-[var(--ink-secondary)] flex items-center gap-1.5 cursor-pointer"
          >
            <Plus className="w-4 h-4" />
            {tr('আরও পাতা', 'More paper')}
          </button>
        </div>
      </div>
    </div>
  );
};
