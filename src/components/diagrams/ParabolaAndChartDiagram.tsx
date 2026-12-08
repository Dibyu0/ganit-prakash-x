import React from 'react';
import type { ParabolaDiagramSpec, ChartDiagramSpec } from '../../types/book';

const TEAL = 'var(--accent-teal)';
const VERM = 'var(--accent-vermilion)';
const GOLD = 'var(--accent-gold)';
const EMER = 'var(--accent-emerald)';
const INDIGO = 'var(--accent-indigo)';
const INK = 'var(--ink-primary)';
const MUTED = 'var(--ink-muted)';

const PALETTE = [TEAL, VERM, GOLD, EMER, INDIGO];

export const ParabolaDiagram: React.FC<{ spec: ParabolaDiagramSpec }> = ({ spec }) => {
  const { a, b, c, equationLabel } = spec;
  const safeA = a === 0 ? 1 : a;
  const vx = -b / (2 * safeA);
  const vy = safeA * vx * vx + b * vx + c;
  const disc = b * b - 4 * safeA * c;

  const computedRoots =
    spec.roots ??
    (disc > 0
      ? [(-b - Math.sqrt(disc)) / (2 * safeA), (-b + Math.sqrt(disc)) / (2 * safeA)]
      : disc === 0
        ? [vx]
        : []);

  const spreadX = Math.max(
    4,
    ...computedRoots.map((r) => Math.abs(r - vx) * 1.6),
    Math.abs(vx) * 1.35 + 2
  );
  const minX = vx - spreadX;
  const maxX = vx + spreadX;

  const samplePts: { x: number; y: number }[] = [];
  const N = 80;
  for (let i = 0; i <= N; i++) {
    const x = minX + ((maxX - minX) * i) / N;
    const y = safeA * x * x + b * x + c;
    samplePts.push({ x, y });
  }

  const ys = samplePts.map((p) => p.y).concat([0, vy]);
  const rawMinY = Math.min(...ys);
  const rawMaxY = Math.max(...ys);
  const padYRange = (rawMaxY - rawMinY || 10) * 0.14;
  const minY = rawMinY - padYRange;
  const maxY = rawMaxY + padYRange;

  const W = 440;
  const H = 260;
  const pad = 34;
  const sx = (x: number) => pad + ((x - minX) / (maxX - minX || 1)) * (W - 2 * pad);
  const sy = (y: number) => H - pad - ((y - minY) / (maxY - minY || 1)) * (H - 2 * pad);

  const pathD = samplePts
    .map((p, idx) => `${idx === 0 ? 'M' : 'L'} ${sx(p.x).toFixed(1)} ${sy(p.y).toFixed(1)}`)
    .join(' ');

  const xAxisY = Math.min(H - pad, Math.max(pad, sy(0)));
  const yAxisX = Math.min(W - pad, Math.max(pad, sx(0)));

  return (
    <div className="rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-blueprint)] drafting-grid-fine overflow-hidden">
      <svg viewBox={`0 0 ${W} ${H}`} className="w-full h-auto max-h-[280px] block select-none" role="img" aria-label={spec.title}>
        {/* Axes */}
        <line x1={pad} y1={xAxisY} x2={W - pad} y2={xAxisY} stroke={MUTED} strokeWidth="1.5" />
        <line x1={yAxisX} y1={pad} x2={yAxisX} y2={H - pad} stroke={MUTED} strokeWidth="1.5" />
        <text x={W - pad + 8} y={xAxisY + 4} fill={MUTED} fontSize="11" fontWeight="700" className="font-mono-tech">x</text>
        <text x={yAxisX} y={pad - 10} textAnchor="middle" fill={MUTED} fontSize="11" fontWeight="700" className="font-mono-tech">y</text>

        {/* Axis of symmetry */}
        <line x1={sx(vx)} y1={pad} x2={sx(vx)} y2={H - pad} stroke={GOLD} strokeWidth="1.2" strokeDasharray="4 4" />

        {/* Curve */}
        <path d={pathD} fill="none" stroke={TEAL} strokeWidth="2.6" strokeLinecap="round" />

        {/* Vertex */}
        <circle cx={sx(vx)} cy={sy(vy)} r="4" fill={GOLD} stroke="var(--bg-surface)" strokeWidth="1.5" />

        {/* Roots */}
        {computedRoots.map((r, idx) => (
          <g key={idx}>
            <circle cx={sx(r)} cy={sy(0)} r="5" fill={VERM} stroke="var(--bg-surface)" strokeWidth="1.6" />
            <text
              x={sx(r)}
              y={sy(0) + (safeA > 0 ? 18 : -12)}
              textAnchor="middle"
              fill={VERM}
              fontSize="11"
              fontWeight="700"
              className="font-mono-tech"
            >
              x = {Number.isInteger(r) ? r : r.toFixed(2)}
            </text>
          </g>
        ))}

        {/* Equation Pill */}
        <rect x="14" y="12" width="195" height="24" rx="8" fill="var(--bg-surface)" fillOpacity="0.92" stroke="var(--border-subtle)" />
        <text x="24" y="28" fill={INK} fontSize="11" fontWeight="700" className="font-mono-tech">
          {equationLabel}
        </text>
        <text x={W - 14} y="27" textAnchor="end" fill={TEAL} fontSize="10.5" fontWeight="700" className="font-mono-tech">
          Δ = {Number.isInteger(disc) ? disc : disc.toFixed(2)}
        </text>
      </svg>
    </div>
  );
};

export const ChartDiagram: React.FC<{ spec: ChartDiagramSpec }> = ({ spec }) => {
  const W = 440;
  const H = 250;

  if (spec.variant === 'partnership-pie') {
    const total = spec.series.reduce((sum, s) => sum + Math.max(0, s.value), 0) || 1;
    const cx = 128;
    const cy = 128;
    const R = 78;
    const rIn = 42;
    let startAngle = -Math.PI / 2;

    return (
      <div className="rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-blueprint)] drafting-grid-fine overflow-hidden">
        <svg viewBox={`0 0 ${W} ${H}`} className="w-full h-auto max-h-[260px] block select-none" role="img" aria-label={spec.title}>
          {spec.series.map((item, i) => {
            const frac = item.value / total;
            const angle = frac * 2 * Math.PI;
            const endAngle = startAngle + angle;
            const large = angle > Math.PI ? 1 : 0;

            const x1 = cx + R * Math.cos(startAngle);
            const y1 = cy + R * Math.sin(startAngle);
            const x2 = cx + R * Math.cos(endAngle);
            const y2 = cy + R * Math.sin(endAngle);
            const ix1 = cx + rIn * Math.cos(endAngle);
            const iy1 = cy + rIn * Math.sin(endAngle);
            const ix2 = cx + rIn * Math.cos(startAngle);
            const iy2 = cy + rIn * Math.sin(startAngle);

            const d = `M ${x1} ${y1} A ${R} ${R} 0 ${large} 1 ${x2} ${y2} L ${ix1} ${iy1} A ${rIn} ${rIn} 0 ${large} 0 ${ix2} ${iy2} Z`;
            startAngle = endAngle;
            const col = item.color || PALETTE[i % PALETTE.length];

            return (
              <g key={i}>
                <path d={d} fill={col} fillOpacity="0.85" stroke="var(--bg-surface)" strokeWidth="2" />
                <g transform={`translate(238, ${54 + i * 38})`}>
                  <rect x="0" y="0" width="12" height="12" rx="3" fill={col} />
                  <text x="19" y="10" fill={INK} fontSize="12" fontWeight="700">{item.label}</text>
                  <text x="19" y="24" fill={MUTED} fontSize="10.5" className="font-mono-tech">
                    {item.sublabel || `${Math.round(frac * 100)}%`}
                  </text>
                </g>
              </g>
            );
          })}
          <text x={cx} y={cy - 3} textAnchor="middle" fill={MUTED} fontSize="9.5" fontWeight="600">PROFIT</text>
          <text x={cx} y={cy + 12} textAnchor="middle" fill={INK} fontSize="11.5" fontWeight="700" className="font-mono-tech">
            {spec.meta?.total || 'Share'}
          </text>
        </svg>
      </div>
    );
  }

  // Bar comparison for interest-growth / ratio-bars / variation-curve
  const maxVal = Math.max(...spec.series.map((s) => s.value), 1) * 1.18;
  const padL = 52;
  const padR = 24;
  const padT = 28;
  const padB = 46;
  const plotW = W - padL - padR;
  const plotH = H - padT - padB;
  const barW = Math.min(54, (plotW / Math.max(spec.series.length, 1)) * 0.62);
  const gap = plotW / Math.max(spec.series.length, 1);

  return (
    <div className="rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-blueprint)] drafting-grid-fine overflow-hidden">
      <svg viewBox={`0 0 ${W} ${H}`} className="w-full h-auto max-h-[260px] block select-none" role="img" aria-label={spec.title}>
        <line x1={padL} y1={padT} x2={padL} y2={padT + plotH} stroke={INK} strokeWidth="1.6" />
        <line x1={padL} y1={padT + plotH} x2={W - padR} y2={padT + plotH} stroke={INK} strokeWidth="1.6" />
        {spec.series.map((item, i) => {
          const cx = padL + gap * i + gap / 2;
          const h = (item.value / maxVal) * plotH;
          const y = padT + plotH - h;
          const col = item.color || PALETTE[i % PALETTE.length];
          return (
            <g key={i}>
              <rect x={cx - barW / 2} y={y} width={barW} height={h} rx="5" fill={col} fillOpacity="0.22" stroke={col} strokeWidth="2" />
              <text x={cx} y={y - 7} textAnchor="middle" fill={col} fontSize="11" fontWeight="700" className="font-mono-tech">
                {item.sublabel || item.value}
              </text>
              <text x={cx} y={padT + plotH + 17} textAnchor="middle" fill={INK} fontSize="10.5" fontWeight="600">
                {item.label}
              </text>
            </g>
          );
        })}
      </svg>
    </div>
  );
};
