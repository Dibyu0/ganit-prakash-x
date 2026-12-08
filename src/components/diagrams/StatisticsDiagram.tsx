import React, { useState } from 'react';
import type { StatisticsDiagramSpec } from '../../types/book';

interface Props {
  spec: StatisticsDiagramSpec;
}

const TEAL = 'var(--accent-teal)';
const VERM = 'var(--accent-vermilion)';
const GOLD = 'var(--accent-gold)';
const INK = 'var(--ink-primary)';
const MUTED = 'var(--ink-muted)';

export const StatisticsDiagram: React.FC<Props> = ({ spec }) => {
  const [hoveredIdx, setHoveredIdx] = useState<number | null>(null);

  const W = 460;
  const H = 290;
  const padL = 56;
  const padR = 24;
  const padT = 24;
  const padB = 46;
  const plotW = W - padL - padR;
  const plotH = H - padT - padB;

  const allPts = [...(spec.points || []), ...(spec.secondaryPoints || [])];

  if (spec.chartType === 'histogram-mode' || spec.chartType === 'frequency-bar') {
    const bars = spec.bars || [];
    if (bars.length === 0) return null;
    const minX = Math.min(...bars.map((b) => b.x0));
    const maxX = Math.max(...bars.map((b) => b.x1));
    const maxY = Math.max(...bars.map((b) => b.y)) * 1.18 || 10;

    const sx = (x: number) => padL + ((x - minX) / (maxX - minX || 1)) * plotW;
    const sy = (y: number) => padT + plotH - (y / maxY) * plotH;

    // Find modal bar for classical graphical Mode X-construction
    const modalIdx = bars.findIndex((b) => b.isModal);
    const modalBar = modalIdx >= 0 ? bars[modalIdx] : null;
    const prevBar = modalIdx > 0 ? bars[modalIdx - 1] : null;
    const nextBar = modalIdx >= 0 && modalIdx < bars.length - 1 ? bars[modalIdx + 1] : null;

    return (
      <div className="rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-blueprint)] drafting-grid-fine overflow-hidden">
        <svg viewBox={`0 0 ${W} ${H}`} className="w-full h-auto max-h-[310px] block select-none" role="img" aria-label={spec.title}>
          {/* Horizontal grid lines */}
          {[0, 0.25, 0.5, 0.75, 1].map((t, i) => {
            const yVal = Math.round(maxY * t);
            const yy = sy(yVal);
            return (
              <g key={i}>
                <line x1={padL} y1={yy} x2={W - padR} y2={yy} stroke="var(--border-subtle)" strokeWidth="1" />
                <text x={padL - 8} y={yy + 3.5} textAnchor="end" fill={MUTED} fontSize="10" className="font-mono-tech">
                  {yVal}
                </text>
              </g>
            );
          })}

          {/* Axes */}
          <line x1={padL} y1={padT} x2={padL} y2={padT + plotH} stroke={INK} strokeWidth="1.8" />
          <line x1={padL} y1={padT + plotH} x2={W - padR} y2={padT + plotH} stroke={INK} strokeWidth="1.8" />

          {/* Bars */}
          {bars.map((b, i) => {
            const x = sx(b.x0);
            const w = Math.max(4, sx(b.x1) - sx(b.x0));
            const y = sy(b.y);
            const h = padT + plotH - y;
            return (
              <g key={i}>
                <rect
                  x={x}
                  y={y}
                  width={w}
                  height={h}
                  fill={b.isModal ? VERM : TEAL}
                  fillOpacity={b.isModal ? 0.26 : 0.16}
                  stroke={b.isModal ? VERM : TEAL}
                  strokeWidth={b.isModal ? 2 : 1.5}
                />
                <text x={x + w / 2} y={y - 6} textAnchor="middle" fill={b.isModal ? VERM : INK} fontSize="10.5" fontWeight="700" className="font-mono-tech">
                  {b.y}
                </text>
                <text x={x + w / 2} y={padT + plotH + 15} textAnchor="middle" fill={MUTED} fontSize="9.5" className="font-mono-tech">
                  {b.label}
                </text>
              </g>
            );
          })}

          {/* Classical graphical Mode diagonal lines */}
          {spec.chartType === 'histogram-mode' && modalBar && (
            <g>
              <line
                x1={sx(modalBar.x0)}
                y1={sy(modalBar.y)}
                x2={sx(modalBar.x1)}
                y2={sy(nextBar ? nextBar.y : 0)}
                stroke={VERM}
                strokeWidth="1.5"
                strokeDasharray="4 3"
              />
              <line
                x1={sx(modalBar.x1)}
                y1={sy(modalBar.y)}
                x2={sx(modalBar.x0)}
                y2={sy(prevBar ? prevBar.y : 0)}
                stroke={VERM}
                strokeWidth="1.5"
                strokeDasharray="4 3"
              />
              {spec.modeMarker && (
                <>
                  <line
                    x1={sx(spec.modeMarker.x)}
                    y1={sy(modalBar.y * 0.72)}
                    x2={sx(spec.modeMarker.x)}
                    y2={padT + plotH}
                    stroke={VERM}
                    strokeWidth="2"
                    strokeDasharray="3 3"
                  />
                  <circle cx={sx(spec.modeMarker.x)} cy={padT + plotH} r="4" fill={VERM} />
                  <text
                    x={sx(spec.modeMarker.x)}
                    y={padT + 12}
                    textAnchor="middle"
                    fill={VERM}
                    fontSize="11"
                    fontWeight="700"
                    className="font-mono-tech"
                  >
                    {spec.modeMarker.label || `Mode = ${spec.modeMarker.x}`}
                  </text>
                </>
              )}
            </g>
          )}

          {/* Axis labels */}
          <text x={padL + plotW / 2} y={H - 8} textAnchor="middle" fill={INK} fontSize="11" fontWeight="600">
            {spec.xLabel}
          </text>
          <text
            x={16}
            y={padT + plotH / 2}
            textAnchor="middle"
            fill={INK}
            fontSize="11"
            fontWeight="600"
            transform={`rotate(-90 16 ${padT + plotH / 2})`}
          >
            {spec.yLabel}
          </text>
        </svg>
      </div>
    );
  }

  // Ogive curves (less-than, more-than, dual-ogive)
  if (allPts.length === 0) return null;
  const minX = Math.min(...allPts.map((p) => p.x));
  const maxX = Math.max(...allPts.map((p) => p.x));
  const maxY = Math.max(...allPts.map((p) => p.y)) * 1.1 || 10;

  const sx = (x: number) => padL + ((x - minX) / (maxX - minX || 1)) * plotW;
  const sy = (y: number) => padT + plotH - (y / maxY) * plotH;

  const primaryPath = (spec.points || [])
    .map((p, i) => `${i === 0 ? 'M' : 'L'} ${sx(p.x).toFixed(1)} ${sy(p.y).toFixed(1)}`)
    .join(' ');
  const secondaryPath = (spec.secondaryPoints || [])
    .map((p, i) => `${i === 0 ? 'M' : 'L'} ${sx(p.x).toFixed(1)} ${sy(p.y).toFixed(1)}`)
    .join(' ');

  const uniqueXs = Array.from(new Set((spec.points || []).map((p) => p.x))).sort((a, b) => a - b);

  return (
    <div className="rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-blueprint)] drafting-grid-fine overflow-hidden">
      <svg viewBox={`0 0 ${W} ${H}`} className="w-full h-auto max-h-[310px] block select-none" role="img" aria-label={spec.title}>
        {/* Y Grid */}
        {[0, 0.25, 0.5, 0.75, 1].map((t, i) => {
          const yVal = Math.round(maxY * t);
          const yy = sy(yVal);
          return (
            <g key={`yg-${i}`}>
              <line x1={padL} y1={yy} x2={W - padR} y2={yy} stroke="var(--border-subtle)" strokeWidth="1" />
              <text x={padL - 8} y={yy + 3.5} textAnchor="end" fill={MUTED} fontSize="10" className="font-mono-tech">
                {yVal}
              </text>
            </g>
          );
        })}

        {/* X Grid & ticks */}
        {uniqueXs.map((xv, i) => {
          const xx = sx(xv);
          return (
            <g key={`xg-${i}`}>
              <line x1={xx} y1={padT} x2={xx} y2={padT + plotH} stroke="var(--border-subtle)" strokeWidth="1" />
              <text x={xx} y={padT + plotH + 15} textAnchor="middle" fill={MUTED} fontSize="10" className="font-mono-tech">
                {xv}
              </text>
            </g>
          );
        })}

        {/* Axes */}
        <line x1={padL} y1={padT} x2={padL} y2={padT + plotH} stroke={INK} strokeWidth="1.9" />
        <line x1={padL} y1={padT + plotH} x2={W - padR} y2={padT + plotH} stroke={INK} strokeWidth="1.9" />

        {/* Secondary Ogive (More-Than) */}
        {secondaryPath && (
          <g>
            <path d={secondaryPath} fill="none" stroke={GOLD} strokeWidth="2.4" strokeLinecap="round" strokeLinejoin="round" />
            {spec.secondaryPoints?.map((p, i) => (
              <circle key={`sp-${i}`} cx={sx(p.x)} cy={sy(p.y)} r="3.5" fill={GOLD} stroke="var(--bg-surface)" strokeWidth="1.4" />
            ))}
          </g>
        )}

        {/* Primary Ogive (Less-Than or More-Than) */}
        {primaryPath && (
          <g>
            <path d={primaryPath} fill="none" stroke={TEAL} strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round" />
            {spec.points?.map((p, i) => (
              <g
                key={`pp-${i}`}
                onMouseEnter={() => setHoveredIdx(i)}
                onMouseLeave={() => setHoveredIdx(null)}
                className="cursor-pointer"
              >
                <circle
                  cx={sx(p.x)}
                  cy={sy(p.y)}
                  r={hoveredIdx === i ? 6 : 3.8}
                  fill={hoveredIdx === i ? VERM : TEAL}
                  stroke="var(--bg-surface)"
                  strokeWidth="1.5"
                />
                {hoveredIdx === i && (
                  <g>
                    <rect x={sx(p.x) - 34} y={sy(p.y) - 27} width="68" height="20" rx="5" fill={INK} />
                    <text x={sx(p.x)} y={sy(p.y) - 14} textAnchor="middle" fill="var(--bg-surface)" fontSize="10" fontWeight="600" className="font-mono-tech">
                      ({p.x}, {p.y})
                    </text>
                  </g>
                )}
              </g>
            ))}
          </g>
        )}

        {/* Median Marker & Drop-lines */}
        {spec.medianMarker && (
          <g>
            <line
              x1={padL}
              y1={sy(spec.medianMarker.y)}
              x2={sx(spec.medianMarker.x)}
              y2={sy(spec.medianMarker.y)}
              stroke={VERM}
              strokeWidth="1.7"
              strokeDasharray="5 3"
            />
            <line
              x1={sx(spec.medianMarker.x)}
              y1={sy(spec.medianMarker.y)}
              x2={sx(spec.medianMarker.x)}
              y2={padT + plotH}
              stroke={VERM}
              strokeWidth="1.7"
              strokeDasharray="5 3"
            />
            <circle cx={sx(spec.medianMarker.x)} cy={sy(spec.medianMarker.y)} r="4.8" fill={VERM} stroke="var(--bg-surface)" strokeWidth="1.5" />
            <text
              x={sx(spec.medianMarker.x) + 8}
              y={sy(spec.medianMarker.y) - 8}
              fill={VERM}
              fontSize="11"
              fontWeight="700"
              className="font-mono-tech"
            >
              {spec.medianMarker.label || `Median ≈ ${spec.medianMarker.x}`}
            </text>
          </g>
        )}

        {/* Legend for dual ogive */}
        {spec.chartType === 'dual-ogive' && (
          <g transform={`translate(${W - 155}, ${padT + 4})`}>
            <rect x="0" y="0" width="130" height="36" rx="6" fill="var(--bg-surface)" fillOpacity="0.92" stroke="var(--border-subtle)" />
            <line x1="8" y1="12" x2="24" y2="12" stroke={TEAL} strokeWidth="2.5" />
            <text x="30" y="15" fill={INK} fontSize="9.5" fontWeight="600">Less-than Ogive</text>
            <line x1="8" y1="26" x2="24" y2="26" stroke={GOLD} strokeWidth="2.5" />
            <text x="30" y="29" fill={INK} fontSize="9.5" fontWeight="600">More-than Ogive</text>
          </g>
        )}

        {/* Axis Titles */}
        <text x={padL + plotW / 2} y={H - 8} textAnchor="middle" fill={INK} fontSize="11" fontWeight="600">
          {spec.xLabel}
        </text>
        <text
          x={16}
          y={padT + plotH / 2}
          textAnchor="middle"
          fill={INK}
          fontSize="11"
          fontWeight="600"
          transform={`rotate(-90 16 ${padT + plotH / 2})`}
        >
          {spec.yLabel}
        </text>
      </svg>
    </div>
  );
};
