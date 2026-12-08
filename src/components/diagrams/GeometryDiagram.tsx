import React, { useState, useEffect, useMemo } from 'react';
import { Play, Pause, SkipBack, SkipForward, Layers } from 'lucide-react';
import type { GeometryDiagramSpec, GeoPoint } from '../../types/book';
import { MathText } from '../MathText';

interface Props {
  spec: GeometryDiagramSpec;
}

const DEFAULT_STROKE = 'var(--ink-primary)';
const ACCENT_TEAL = 'var(--accent-teal)';
const ACCENT_VERMILION = 'var(--accent-vermilion)';
const ACCENT_GOLD = 'var(--accent-gold)';

function resolveColor(color?: string, fallback = DEFAULT_STROKE): string {
  if (!color) return fallback;
  const map: Record<string, string> = {
    primary: 'var(--ink-primary)',
    ink: 'var(--ink-primary)',
    muted: 'var(--ink-muted)',
    teal: 'var(--accent-teal)',
    blue: 'var(--accent-teal)',
    red: 'var(--accent-vermilion)',
    vermilion: 'var(--accent-vermilion)',
    gold: 'var(--accent-gold)',
    amber: 'var(--accent-gold)',
    emerald: 'var(--accent-emerald)',
    green: 'var(--accent-emerald)',
    indigo: 'var(--accent-indigo)',
  };
  return map[color.toLowerCase()] ?? color;
}

function buildArcPath(cx: number, cy: number, r: number, startDeg: number, endDeg: number): string {
  // Standard math degrees: 0 = +x, 90 = up (-y in SVG)
  const rad = (d: number) => (d * Math.PI) / 180;
  let sweep = endDeg - startDeg;
  while (sweep < 0) sweep += 360;
  if (sweep >= 359.99) sweep = 359.9;
  const x1 = cx + r * Math.cos(rad(startDeg));
  const y1 = cy - r * Math.sin(rad(startDeg));
  const x2 = cx + r * Math.cos(rad(startDeg + sweep));
  const y2 = cy - r * Math.sin(rad(startDeg + sweep));
  const largeArc = sweep > 180 ? 1 : 0;
  // CCW in math coords corresponds to sweep-flag = 0 in SVG (y downwards)
  return `M ${x1.toFixed(2)} ${y1.toFixed(2)} A ${r.toFixed(2)} ${r.toFixed(2)} 0 ${largeArc} 0 ${x2.toFixed(2)} ${y2.toFixed(2)}`;
}

function buildAngleMarkerData(
  vertex: GeoPoint,
  p1: GeoPoint,
  p2: GeoPoint,
  radius: number
): { path: string; fillPath: string; labelX: number; labelY: number; path2?: string } {
  const a1 = Math.atan2(-(p1.y - vertex.y), p1.x - vertex.x);
  const a2 = Math.atan2(-(p2.y - vertex.y), p2.x - vertex.x);

  // Choose the smaller angle sweep between a1 and a2
  let diff = a2 - a1;
  while (diff <= -Math.PI) diff += 2 * Math.PI;
  while (diff > Math.PI) diff -= 2 * Math.PI;

  const start = diff >= 0 ? a1 : a2;
  const sweep = Math.abs(diff);
  const end = start + sweep;

  const sx = vertex.x + radius * Math.cos(start);
  const sy = vertex.y - radius * Math.sin(start);
  const ex = vertex.x + radius * Math.cos(end);
  const ey = vertex.y - radius * Math.sin(end);
  const largeArc = sweep > Math.PI ? 1 : 0;

  const path = `M ${sx.toFixed(2)} ${sy.toFixed(2)} A ${radius} ${radius} 0 ${largeArc} 0 ${ex.toFixed(2)} ${ey.toFixed(2)}`;
  const fillPath = `M ${vertex.x.toFixed(2)} ${vertex.y.toFixed(2)} L ${sx.toFixed(2)} ${sy.toFixed(2)} A ${radius} ${radius} 0 ${largeArc} 0 ${ex.toFixed(2)} ${ey.toFixed(2)} Z`;

  const r2 = radius + 4.5;
  const sx2 = vertex.x + r2 * Math.cos(start);
  const sy2 = vertex.y - r2 * Math.sin(start);
  const ex2 = vertex.x + r2 * Math.cos(end);
  const ey2 = vertex.y - r2 * Math.sin(end);
  const path2 = `M ${sx2.toFixed(2)} ${sy2.toFixed(2)} A ${r2} ${r2} 0 ${largeArc} 0 ${ex2.toFixed(2)} ${ey2.toFixed(2)}`;

  const mid = start + sweep / 2;
  const labelR = radius + 16;
  const labelX = vertex.x + labelR * Math.cos(mid);
  const labelY = vertex.y - labelR * Math.sin(mid);

  return { path, fillPath, labelX, labelY, path2 };
}

function buildRightAnglePath(vertex: GeoPoint, p1: GeoPoint, p2: GeoPoint, size = 12): string {
  const v1x = p1.x - vertex.x;
  const v1y = p1.y - vertex.y;
  const len1 = Math.hypot(v1x, v1y) || 1;
  const u1x = (v1x / len1) * size;
  const u1y = (v1y / len1) * size;

  const v2x = p2.x - vertex.x;
  const v2y = p2.y - vertex.y;
  const len2 = Math.hypot(v2x, v2y) || 1;
  const u2x = (v2x / len2) * size;
  const u2y = (v2y / len2) * size;

  const ax = vertex.x + u1x;
  const ay = vertex.y + u1y;
  const bx = vertex.x + u1x + u2x;
  const by = vertex.y + u1y + u2y;
  const cx = vertex.x + u2x;
  const cy = vertex.y + u2y;

  return `M ${ax.toFixed(2)} ${ay.toFixed(2)} L ${bx.toFixed(2)} ${by.toFixed(2)} L ${cx.toFixed(2)} ${cy.toFixed(2)}`;
}

export const GeometryDiagram: React.FC<Props> = ({ spec }) => {
  const hasSteps = Boolean(spec.constructionSteps && spec.constructionSteps.length > 0);
  const totalSteps = spec.constructionSteps?.length ?? 0;
  const [activeStep, setActiveStep] = useState<number>(totalSteps || 999);
  const [playing, setPlaying] = useState(false);

  useEffect(() => {
    setActiveStep(totalSteps || 999);
    setPlaying(false);
  }, [spec.title, totalSteps]);

  useEffect(() => {
    if (!playing || !hasSteps) return;
    const timer = window.setInterval(() => {
      setActiveStep((prev) => {
        if (prev >= totalSteps) {
          setPlaying(false);
          return totalSteps;
        }
        return prev + 1;
      });
    }, 1500);
    return () => window.clearInterval(timer);
  }, [playing, hasSteps, totalSteps]);

  const pointMap = useMemo(() => {
    const map = new Map<string, GeoPoint>();
    for (const p of spec.points || []) {
      map.set(p.id, p);
    }
    return map;
  }, [spec.points]);

  const [vx, vy, vw, vh] = spec.viewBox ?? [0, 0, 440, 300];

  const isVisible = (step?: number) => {
    if (!hasSteps || step === undefined) return true;
    return step <= activeStep;
  };

  const isHighlighted = (step?: number) => {
    if (!hasSteps || step === undefined) return false;
    return step === activeStep && activeStep <= totalSteps;
  };

  const currentStepInfo = hasSteps
    ? spec.constructionSteps?.find((s) => s.step === activeStep)
    : undefined;

  return (
    <div className="flex flex-col gap-3">
      <div className="relative rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-blueprint)] drafting-grid-fine overflow-hidden">
        <svg
          viewBox={`${vx} ${vy} ${vw} ${vh}`}
          className="w-full h-auto max-h-[340px] select-none block"
          role="img"
          aria-label={spec.title}
        >
          {/* Polygons */}
          {spec.polygons?.map((poly, idx) => {
            if (!isVisible(poly.step)) return null;
            const coords = poly.points
              .map((id) => pointMap.get(id))
              .filter(Boolean)
              .map((p) => `${p!.x},${p!.y}`)
              .join(' ');
            if (!coords) return null;
            return (
              <polygon
                key={`poly-${idx}`}
                points={coords}
                fill={poly.fill ?? 'rgba(15, 92, 110, 0.08)'}
                stroke={poly.stroke ? resolveColor(poly.stroke) : 'none'}
                strokeWidth={poly.stroke ? 1.5 : 0}
                strokeDasharray={poly.dashed ? '5 4' : undefined}
              />
            );
          })}

          {/* Circles */}
          {spec.circles?.map((c, idx) => {
            if (!isVisible(c.step)) return null;
            const active = isHighlighted(c.step);
            return (
              <g key={`circle-${idx}`}>
                <circle
                  cx={c.cx}
                  cy={c.cy}
                  r={c.r}
                  fill={c.fill ?? 'rgba(15, 92, 110, 0.035)'}
                  stroke={active ? ACCENT_VERMILION : resolveColor(c.color, ACCENT_TEAL)}
                  strokeWidth={active ? 2.6 : 2}
                  strokeDasharray={c.dashed ? '6 4' : undefined}
                />
                {c.label && (
                  <text
                    x={c.cx}
                    y={c.cy - c.r - 8}
                    textAnchor="middle"
                    fill={resolveColor(c.color, 'var(--ink-secondary)')}
                    fontSize="11.5"
                    fontWeight="600"
                    className="font-mono-tech"
                  >
                    {c.label}
                  </text>
                )}
              </g>
            );
          })}

          {/* Compass & Geometric Arcs */}
          {spec.arcs?.map((arc, idx) => {
            if (!isVisible(arc.step)) return null;
            const active = isHighlighted(arc.step);
            const d = buildArcPath(arc.cx, arc.cy, arc.r, arc.startAngle, arc.endAngle);
            const midDeg = (arc.startAngle + arc.endAngle) / 2;
            const midRad = (midDeg * Math.PI) / 180;
            const lx = arc.cx + (arc.r + 14) * Math.cos(midRad);
            const ly = arc.cy - (arc.r + 14) * Math.sin(midRad);
            return (
              <g key={`arc-${idx}`}>
                <path
                  d={d}
                  fill={arc.fill ?? 'none'}
                  stroke={active ? ACCENT_VERMILION : resolveColor(arc.color, ACCENT_GOLD)}
                  strokeWidth={active ? 2.4 : 1.7}
                  strokeDasharray={arc.dashed ? '4 3' : undefined}
                  strokeLinecap="round"
                />
                {arc.label && (
                  <text
                    x={lx}
                    y={ly}
                    textAnchor="middle"
                    dominantBaseline="middle"
                    fill={resolveColor(arc.color, 'var(--ink-secondary)')}
                    fontSize="11"
                    fontWeight="600"
                  >
                    {arc.label}
                  </text>
                )}
              </g>
            );
          })}

          {/* Angle Markers */}
          {spec.angleMarkers?.map((am, idx) => {
            if (!isVisible(am.step)) return null;
            const v = pointMap.get(am.vertex);
            const p1 = pointMap.get(am.p1);
            const p2 = pointMap.get(am.p2);
            if (!v || !p1 || !p2) return null;
            const data = buildAngleMarkerData(v, p1, p2, am.radius ?? 24);
            const col = resolveColor(am.color, ACCENT_VERMILION);
            return (
              <g key={`ang-${idx}`}>
                <path d={data.fillPath} fill={col} fillOpacity="0.13" />
                <path d={data.path} fill="none" stroke={col} strokeWidth="1.75" />
                {am.doubleArc && data.path2 && (
                  <path d={data.path2} fill="none" stroke={col} strokeWidth="1.5" />
                )}
                {am.label && (
                  <text
                    x={data.labelX}
                    y={data.labelY}
                    textAnchor="middle"
                    dominantBaseline="middle"
                    fill={col}
                    fontSize="12"
                    fontWeight="700"
                    className="font-mono-tech"
                  >
                    {am.label}
                  </text>
                )}
              </g>
            );
          })}

          {/* Right Angle Markers */}
          {spec.rightAngles?.map((ra, idx) => {
            if (!isVisible(ra.step)) return null;
            const v = pointMap.get(ra.vertex);
            const p1 = pointMap.get(ra.p1);
            const p2 = pointMap.get(ra.p2);
            if (!v || !p1 || !p2) return null;
            const d = buildRightAnglePath(v, p1, p2, ra.size ?? 12);
            return (
              <path
                key={`ra-${idx}`}
                d={d}
                fill="none"
                stroke={ACCENT_VERMILION}
                strokeWidth="1.7"
              />
            );
          })}

          {/* Segments */}
          {spec.segments?.map((seg, idx) => {
            if (!isVisible(seg.step)) return null;
            const p1 = pointMap.get(seg.from);
            const p2 = pointMap.get(seg.to);
            if (!p1 || !p2) return null;
            const active = isHighlighted(seg.step);
            const col = active ? ACCENT_VERMILION : resolveColor(seg.color, DEFAULT_STROKE);
            const mx = (p1.x + p2.x) / 2;
            const my = (p1.y + p2.y) / 2;
            const dx = p2.x - p1.x;
            const dy = p2.y - p1.y;
            const len = Math.hypot(dx, dy) || 1;
            const nx = -dy / len;
            const ny = dx / len;
            const [ox, oy] = seg.labelOffset ?? [nx * 14, ny * 14];

            // Equal length tick marks
            const ticks: React.ReactNode[] = [];
            if (seg.ticks) {
              const spacing = 5;
              const startOffset = -((seg.ticks - 1) * spacing) / 2;
              for (let t = 0; t < seg.ticks; t++) {
                const along = startOffset + t * spacing;
                const cx = mx + (dx / len) * along;
                const cy = my + (dy / len) * along;
                ticks.push(
                  <line
                    key={`t-${t}`}
                    x1={cx - nx * 5}
                    y1={cy - ny * 5}
                    x2={cx + nx * 5}
                    y2={cy + ny * 5}
                    stroke={col}
                    strokeWidth="1.6"
                  />
                );
              }
            }

            // Parallel arrow chevron at midpoint
            let arrowEl: React.ReactNode = null;
            if (seg.arrows) {
              const ux = dx / len;
              const uy = dy / len;
              const tipX = mx + ux * 5;
              const tipY = my + uy * 5;
              const w1x = mx - ux * 4 + nx * 4.5;
              const w1y = my - uy * 4 + ny * 4.5;
              const w2x = mx - ux * 4 - nx * 4.5;
              const w2y = my - uy * 4 - ny * 4.5;
              arrowEl = (
                <path
                  d={`M ${w1x} ${w1y} L ${tipX} ${tipY} L ${w2x} ${w2y}`}
                  fill="none"
                  stroke={col}
                  strokeWidth="1.7"
                  strokeLinecap="round"
                  strokeLinejoin="round"
                />
              );
            }

            return (
              <g key={`seg-${idx}`}>
                <line
                  x1={p1.x}
                  y1={p1.y}
                  x2={p2.x}
                  y2={p2.y}
                  stroke={col}
                  strokeWidth={active ? 2.8 : seg.thick ? 2.4 : 1.85}
                  strokeDasharray={seg.dashed ? '6 4' : undefined}
                  strokeLinecap="round"
                />
                {ticks}
                {arrowEl}
                {seg.label && (
                  <text
                    x={mx + ox}
                    y={my + oy}
                    textAnchor="middle"
                    dominantBaseline="middle"
                    fill={active ? ACCENT_VERMILION : resolveColor(seg.color, 'var(--ink-primary)')}
                    fontSize="11.5"
                    fontWeight="600"
                    className="font-mono-tech"
                  >
                    {seg.label}
                  </text>
                )}
              </g>
            );
          })}

          {/* Points & Vertex Labels */}
          {spec.points?.map((p) => {
            if (!isVisible(p.step)) return null;
            const active = isHighlighted(p.step);
            const r = p.style === 'none' ? 0 : p.style === 'center' ? 4 : 3.4;
            const fill =
              p.style === 'center'
                ? ACCENT_VERMILION
                : active
                  ? ACCENT_VERMILION
                  : 'var(--ink-primary)';
            return (
              <g key={`pt-${p.id}`}>
                {r > 0 && (
                  <circle
                    cx={p.x}
                    cy={p.y}
                    r={r}
                    fill={fill}
                    stroke="var(--bg-surface)"
                    strokeWidth="1.5"
                  />
                )}
                {p.label && (
                  <text
                    x={p.x + (p.dx ?? 0)}
                    y={p.y + (p.dy ?? -12)}
                    textAnchor="middle"
                    dominantBaseline="middle"
                    fill="var(--ink-primary)"
                    fontSize="13.5"
                    fontWeight="700"
                    className="font-serif-editorial"
                  >
                    {p.label}
                  </text>
                )}
              </g>
            );
          })}

          {/* Annotations */}
          {spec.annotations?.map((ann, idx) => {
            if (!isVisible(ann.step)) return null;
            return (
              <text
                key={`ann-${idx}`}
                x={ann.x}
                y={ann.y}
                textAnchor="middle"
                dominantBaseline="middle"
                fill={resolveColor(ann.color, 'var(--ink-secondary)')}
                fontSize="11.5"
                fontWeight="600"
                className="font-mono-tech"
              >
                {ann.text}
              </text>
            );
          })}
        </svg>
      </div>

      {/* Interactive Compass Construction Step Player */}
      {hasSteps && spec.constructionSteps && (
        <div className="rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-surface-alt)] p-3">
          <div className="flex flex-wrap items-center justify-between gap-2 mb-2">
            <div className="flex items-center gap-1.5 text-xs font-semibold uppercase tracking-wider text-[var(--accent-teal)]">
              <Layers className="w-3.5 h-3.5" />
              <span>
                Compass Construction Player ({Math.min(activeStep, totalSteps)} / {totalSteps})
              </span>
            </div>
            <div className="flex items-center gap-1">
              <button
                type="button"
                onClick={() => {
                  setPlaying(false);
                  setActiveStep((s) => Math.max(1, s - 1));
                }}
                disabled={activeStep <= 1}
                className="p-1.5 rounded-lg border border-[var(--border-subtle)] bg-[var(--bg-surface)] text-[var(--ink-primary)] disabled:opacity-40 hover:border-[var(--accent-teal)] cursor-pointer"
                title="Previous step"
              >
                <SkipBack className="w-3.5 h-3.5" />
              </button>
              <button
                type="button"
                onClick={() => {
                  if (playing) {
                    setPlaying(false);
                  } else {
                    if (activeStep >= totalSteps) setActiveStep(1);
                    setPlaying(true);
                  }
                }}
                className="px-2.5 py-1.5 rounded-lg bg-[var(--accent-vermilion)] text-white text-xs font-semibold flex items-center gap-1 hover:opacity-90 cursor-pointer"
              >
                {playing ? <Pause className="w-3.5 h-3.5" /> : <Play className="w-3.5 h-3.5" />}
                {playing ? 'Pause' : 'Animate'}
              </button>
              <button
                type="button"
                onClick={() => {
                  setPlaying(false);
                  setActiveStep((s) => Math.min(totalSteps, s + 1));
                }}
                disabled={activeStep >= totalSteps}
                className="p-1.5 rounded-lg border border-[var(--border-subtle)] bg-[var(--bg-surface)] text-[var(--ink-primary)] disabled:opacity-40 hover:border-[var(--accent-teal)] cursor-pointer"
                title="Next step"
              >
                <SkipForward className="w-3.5 h-3.5" />
              </button>
              <button
                type="button"
                onClick={() => {
                  setPlaying(false);
                  setActiveStep(totalSteps);
                }}
                className="px-2 py-1.5 rounded-lg border border-[var(--border-subtle)] bg-[var(--bg-surface)] text-xs font-medium text-[var(--ink-secondary)] hover:text-[var(--ink-primary)] cursor-pointer"
              >
                All
              </button>
            </div>
          </div>

          {/* Step pills */}
          <div className="flex flex-wrap gap-1 mb-2">
            {spec.constructionSteps.map((st) => (
              <button
                key={st.step}
                type="button"
                onClick={() => {
                  setPlaying(false);
                  setActiveStep(st.step);
                }}
                className={`px-2 py-0.5 rounded text-xs font-mono-tech transition cursor-pointer ${
                  st.step === activeStep
                    ? 'bg-[var(--accent-vermilion)] text-white font-semibold'
                    : st.step < activeStep
                      ? 'bg-[var(--accent-teal)]/15 text-[var(--accent-teal)]'
                      : 'bg-[var(--bg-surface)] text-[var(--ink-muted)] border border-[var(--border-subtle)]'
                }`}
              >
                Step {st.step}
              </button>
            ))}
          </div>

          {currentStepInfo && (
            <div className="text-xs text-[var(--ink-secondary)] leading-relaxed">
              <span className="font-semibold text-[var(--ink-primary)]">
                Step {currentStepInfo.step} — {currentStepInfo.title}:{' '}
              </span>
              <MathText text={currentStepInfo.description} />
            </div>
          )}
        </div>
      )}
    </div>
  );
};
