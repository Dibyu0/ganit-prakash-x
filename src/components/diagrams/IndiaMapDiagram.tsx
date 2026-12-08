import React, { useState } from 'react';
import type { MapPointingDiagramSpec } from '../../types/book';
import { useSettings } from '../../lib/settings';
import { fmtNum } from '../../data/i18n';

/**
 * Clean geographic outline of India (lon, lat) in degrees East / North.
 * Projection: linear equirectangular scaled for mid-India cos(22°) aspect accuracy.
 */
const INDIA_OUTLINE: [number, number][] = [
  [73.8, 37.0], [75.0, 36.8], [76.2, 35.9], [77.8, 35.5], [79.1, 34.4],
  [78.9, 32.8], [79.0, 31.4], [80.4, 30.2], [80.1, 28.9], [81.2, 28.1],
  [83.5, 27.4], [85.6, 26.8], [88.1, 26.7], [88.2, 27.9], [88.9, 27.4],
  [89.8, 26.8], [91.7, 26.9], [91.9, 27.8], [93.6, 28.4], [95.4, 29.2],
  [97.2, 28.2], [96.1, 27.1], [95.0, 26.3], [94.7, 24.7], [93.2, 23.6],
  [92.8, 22.0], [92.3, 23.7], [91.3, 23.2], [91.4, 24.4], [92.1, 25.1],
  [90.0, 25.2], [89.8, 26.1], [88.9, 26.2], [88.2, 25.2], [88.8, 24.0],
  [89.0, 22.0], [88.1, 21.6], [87.0, 21.4], [86.8, 20.4], [85.6, 19.7],
  [84.5, 18.8], [83.3, 17.7], [82.2, 16.5], [80.9, 15.8], [80.1, 14.4],
  [80.3, 13.0], [79.8, 11.4], [79.8, 10.2], [79.1, 9.3], [78.2, 8.8],
  [77.5, 8.08], [76.8, 8.7], [76.2, 10.0], [75.5, 11.8], [74.8, 13.0],
  [74.3, 14.8], [73.7, 15.8], [73.2, 17.5], [72.8, 19.1], [72.9, 20.5],
  [72.6, 21.6], [71.9, 21.1], [70.8, 20.7], [69.4, 21.8], [68.9, 22.5],
  [70.2, 22.9], [68.5, 23.6], [69.0, 24.2], [70.8, 24.6], [70.2, 25.8],
  [69.5, 26.9], [70.6, 27.9], [72.2, 28.8], [73.9, 30.0], [74.6, 31.2],
  [74.9, 32.3], [73.9, 33.4], [73.8, 34.7], [74.3, 35.7], [73.8, 37.0],
];

const SRI_LANKA: [number, number][] = [
  [80.0, 9.8], [80.8, 9.0], [81.8, 7.6], [81.6, 6.4], [80.5, 5.9], [79.8, 6.8], [79.8, 8.4], [80.0, 9.8],
];

const ANDAMAN: [number, number][] = [
  [92.8, 13.5], [93.0, 12.6], [92.7, 11.5], [92.5, 10.6], [92.8, 9.2], [93.8, 6.9],
];

const WEST_BENGAL: [number, number][] = [
  [88.0, 27.1], [88.9, 27.0], [89.8, 26.6], [89.5, 26.0], [88.8, 25.5],
  [88.2, 25.0], [88.7, 24.1], [88.9, 22.5], [88.8, 21.7], [87.6, 21.6],
  [86.7, 22.2], [86.0, 23.1], [86.8, 23.9], [87.8, 24.8], [87.9, 25.9], [88.0, 27.1],
];

const LON_MIN = 67.2;
const LON_MAX = 98.2;
const LAT_MIN = 5.6;
const LAT_MAX = 37.8;

const W = 440;
const H = 480;

function proj(lon: number, lat: number): [number, number] {
  const x = ((lon - LON_MIN) / (LON_MAX - LON_MIN)) * (W - 36) + 18;
  const y = ((LAT_MAX - lat) / (LAT_MAX - LAT_MIN)) * (H - 36) + 18;
  return [Number(x.toFixed(1)), Number(y.toFixed(1))];
}

function toPath(coords: [number, number][], close = false): string {
  if (!coords.length) return '';
  return (
    coords
      .map(([lon, lat], i) => {
        const [x, y] = proj(lon, lat);
        return `${i === 0 ? 'M' : 'L'}${x},${y}`;
      })
      .join(' ') + (close ? ' Z' : '')
  );
}

const DEFAULT_KIND_COLOR: Record<string, string> = {
  peak: '#b45309',
  city: '#c2412d',
  port: '#1d4ed8',
  industry: '#7c3aed',
  revolt: '#be123c',
  site: '#9333ea',
  pass: '#a16207',
  lake: '#0284c7',
  river: '#0284c7',
  range: '#92400e',
  coast: '#0f766e',
  tropic: '#d97706',
  boundary: '#64748b',
};

export const IndiaMapDiagram: React.FC<{ spec: MapPointingDiagramSpec }> = ({ spec }) => {
  const { settings, tr } = useSettings();
  const lang = settings.lang;
  const [activeId, setActiveId] = useState<string | null>(null);
  const concealed = Boolean(spec.concealed);

  const regions = spec.regions ?? [];
  const paths = spec.paths ?? [];
  const points = spec.points ?? [];

  type LegendEntry = { id: string; num: number; label: string; color: string; tag: string };
  const legend: LegendEntry[] = [];
  let seq = 1;
  for (const r of regions) {
    legend.push({
      id: r.id,
      num: seq++,
      label: lang === 'bn' ? r.labelBn : r.labelEn,
      color: r.color || '#0f766e',
      tag: tr('অঞ্চল', 'Region'),
    });
  }
  for (const p of paths) {
    legend.push({
      id: p.id,
      num: seq++,
      label: lang === 'bn' ? p.labelBn : p.labelEn,
      color: p.color || DEFAULT_KIND_COLOR[p.kind || 'river'] || '#0284c7',
      tag: p.kind === 'range' ? tr('পর্বতশ্রেণি', 'Range') : p.kind === 'river' ? tr('নদী', 'River') : tr('রেখা', 'Line'),
    });
  }
  for (const pt of points) {
    legend.push({
      id: pt.id,
      num: seq++,
      label: lang === 'bn' ? pt.labelBn : pt.labelEn,
      color: pt.color || DEFAULT_KIND_COLOR[pt.kind || 'city'] || '#c2412d',
      tag: pt.kind === 'peak' ? tr('শৃঙ্গ', 'Peak') : pt.kind === 'revolt' ? tr('ঐতিহাসিক কেন্দ্র', 'Site') : tr('স্থান', 'Place'),
    });
  }
  const numOf = new Map(legend.map((l) => [l.id, l.num]));

  const [, tropicY] = proj(75, 23.5);

  return (
    <div className="space-y-3">
      <div className="rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-blueprint)] p-2 overflow-hidden">
        <svg viewBox={`0 0 ${W} ${H}`} className="w-full max-w-[440px] mx-auto h-auto block select-none" role="img" aria-label={spec.title}>
          {/* Subtle ocean & lat/lon grid */}
          <rect x="0" y="0" width={W} height={H} rx="12" fill="var(--bg-blueprint)" />
          {[72, 80, 88, 96].map((lon) => {
            const [x] = proj(lon, 20);
            return (
              <line key={`lon-${lon}`} x1={x} y1={14} x2={x} y2={H - 14} stroke="var(--border-subtle)" strokeWidth="0.6" strokeDasharray="3 4" />
            );
          })}
          {[10, 16, 22, 28, 34].map((lat) => {
            const [, y] = proj(75, lat);
            return (
              <line key={`lat-${lat}`} x1={14} y1={y} x2={W - 14} y2={y} stroke="var(--border-subtle)" strokeWidth="0.6" strokeDasharray="3 4" />
            );
          })}

          {/* Base India outline */}
          <path d={toPath(INDIA_OUTLINE, true)} fill="var(--bg-surface)" stroke="var(--ink-secondary)" strokeWidth="1.5" strokeLinejoin="round" />
          {/* Subtle West Bengal outline for History/Geography context */}
          <path d={toPath(WEST_BENGAL, true)} fill="var(--accent-teal)" fillOpacity="0.06" stroke="var(--ink-muted)" strokeWidth="0.8" strokeDasharray="2 2" />
          {/* Sri Lanka & Islands */}
          <path d={toPath(SRI_LANKA, true)} fill="var(--bg-surface-alt)" stroke="var(--ink-muted)" strokeWidth="1" />
          {ANDAMAN.map(([lon, lat], i) => {
            const [x, y] = proj(lon, lat);
            return <circle key={`an-${i}`} cx={x} cy={y} r="2.2" fill="var(--bg-surface-alt)" stroke="var(--ink-muted)" strokeWidth="0.8" />;
          })}

          {/* Tropic of Cancer reference line (drawn cleanly over landmass & labelled in left margin) */}
          <line x1={16} y1={tropicY} x2={W - 16} y2={tropicY} stroke="#d97706" strokeOpacity="0.45" strokeWidth="1" strokeDasharray="5 4" />
          <text x={18} y={tropicY + 12} textAnchor="start" fontSize="8.5" fontWeight="700" fill="#b45309">
            23.5°N
          </text>
          <text x={W - 18} y={tropicY + 12} textAnchor="end" fontSize="8" fontWeight="600" fill="#b45309">
            {tr('কর্কটক্রান্তি', 'Tropic of Cancer')}
          </text>

          {/* Ocean Labels */}
          <text x={proj(70.8, 14.5)[0]} y={proj(70.8, 14.5)[1]} textAnchor="middle" fontSize="9.5" fill="var(--ink-muted)" fontStyle="italic">
            {tr('আরব সাগর', 'Arabian Sea')}
          </text>
          <text x={proj(87.2, 14.5)[0]} y={proj(87.2, 14.5)[1]} textAnchor="middle" fontSize="9.5" fill="var(--ink-muted)" fontStyle="italic">
            {tr('বঙ্গোপসাগর', 'Bay of Bengal')}
          </text>
          <text x={proj(77.5, 6.4)[0]} y={proj(77.5, 6.4)[1]} textAnchor="middle" fontSize="9" fill="var(--ink-muted)" fontStyle="italic">
            {tr('ভারত মহাসাগর', 'Indian Ocean')}
          </text>

          {/* Plotted features (hidden when concealed in Quiz Mode) */}
          {!concealed && (
            <>
              {/* Regions */}
              {regions.map((r) => {
                const isActive = activeId === r.id;
                const c = r.color || '#0f766e';
                const cx = r.coords.reduce((s, v) => s + proj(v[0], v[1])[0], 0) / Math.max(1, r.coords.length);
                const cy = r.coords.reduce((s, v) => s + proj(v[0], v[1])[1], 0) / Math.max(1, r.coords.length);
                const num = numOf.get(r.id) ?? 0;
                return (
                  <g key={r.id} className="cursor-pointer" onClick={() => setActiveId(isActive ? null : r.id)}>
                    <path
                      d={toPath(r.coords, true)}
                      fill={r.fill || c}
                      fillOpacity={isActive ? 0.42 : 0.22}
                      stroke={c}
                      strokeWidth={isActive ? 2.2 : 1.3}
                      strokeDasharray="3 2"
                    />
                    <circle cx={cx} cy={cy} r="8.5" fill={c} stroke="#ffffff" strokeWidth="1.4" />
                    <text x={cx} y={cy + 3.2} textAnchor="middle" fontSize="9.5" fontWeight="700" fill="#ffffff">
                      {fmtNum(num, lang)}
                    </text>
                  </g>
                );
              })}

              {/* Rivers / Ranges / Coasts */}
              {paths.map((p) => {
                const isActive = activeId === p.id;
                const c = p.color || DEFAULT_KIND_COLOR[p.kind || 'river'] || '#0284c7';
                const mid = p.coords[Math.floor(p.coords.length / 2)] ?? p.coords[0];
                const [mx, my] = proj(mid[0], mid[1]);
                const num = numOf.get(p.id) ?? 0;
                return (
                  <g key={p.id} className="cursor-pointer" onClick={() => setActiveId(isActive ? null : p.id)}>
                    <path
                      d={toPath(p.coords, false)}
                      fill="none"
                      stroke={c}
                      strokeWidth={isActive ? 4 : p.kind === 'range' ? 3.2 : 2.5}
                      strokeLinecap="round"
                      strokeLinejoin="round"
                      strokeDasharray={p.kind === 'range' ? '6 3' : undefined}
                    />
                    <circle cx={mx} cy={my} r="8.5" fill={c} stroke="#ffffff" strokeWidth="1.4" />
                    <text x={mx} y={my + 3.2} textAnchor="middle" fontSize="9.5" fontWeight="700" fill="#ffffff">
                      {fmtNum(num, lang)}
                    </text>
                  </g>
                );
              })}

              {/* Point Markers */}
              {points.map((pt) => {
                const [x, y] = proj(pt.lon, pt.lat);
                const isActive = activeId === pt.id;
                const c = pt.color || DEFAULT_KIND_COLOR[pt.kind || 'city'] || '#c2412d';
                const num = numOf.get(pt.id) ?? 0;
                return (
                  <g key={pt.id} className="cursor-pointer" onClick={() => setActiveId(isActive ? null : pt.id)}>
                    {isActive && <circle cx={x} cy={y} r="14" fill={c} fillOpacity="0.22" />}
                    {pt.kind === 'peak' ? (
                      <polygon points={`${x},${y - 10} ${x - 9},${y + 7} ${x + 9},${y + 7}`} fill={c} stroke="#ffffff" strokeWidth="1.4" />
                    ) : (
                      <circle cx={x} cy={y} r={isActive ? 10 : 8.5} fill={c} stroke="#ffffff" strokeWidth="1.5" />
                    )}
                    <text x={x} y={pt.kind === 'peak' ? y + 4.5 : y + 3.2} textAnchor="middle" fontSize="9" fontWeight="700" fill="#ffffff">
                      {fmtNum(num, lang)}
                    </text>
                  </g>
                );
              })}
            </>
          )}

          {/* Compass Rose */}
          <g transform="translate(396, 48)">
            <circle cx="0" cy="0" r="14" fill="var(--bg-surface)" stroke="var(--border-strong)" strokeWidth="1" />
            <polygon points="0,-10 -3.5,2 0,-1 3.5,2" fill="var(--accent-vermilion)" />
            <polygon points="0,10 -3.5,-2 0,1 3.5,-2" fill="var(--ink-muted)" />
            <text x="0" y="-16" textAnchor="middle" fontSize="8.5" fontWeight="700" fill="var(--ink-primary)">
              N
            </text>
          </g>
        </svg>
      </div>

      {concealed ? (
        <div className="rounded-xl border border-dashed border-[var(--accent-teal)]/40 bg-[var(--accent-teal)]/5 px-3 py-2 text-xs text-[var(--ink-secondary)] text-center">
          {tr('আগে মনে মনে মানচিত্রে অবস্থান চিহ্নিত করো, তারপর সমাধান দেখো।', 'Locate the places mentally on the outline map first, then reveal the solution.')}
        </div>
      ) : (
        legend.length > 0 && (
          <div className="grid grid-cols-1 sm:grid-cols-2 gap-1.5">
            {legend.map((item) => {
              const isActive = activeId === item.id;
              return (
                <button
                  key={item.id}
                  type="button"
                  onClick={() => setActiveId(isActive ? null : item.id)}
                  className={`min-h-10 px-2.5 py-1.5 rounded-xl border text-left text-xs flex items-center gap-2 cursor-pointer transition ${
                    isActive
                      ? 'border-[var(--ink-primary)] bg-[var(--bg-surface-alt)] shadow-xs'
                      : 'border-[var(--border-subtle)] bg-[var(--bg-surface)] hover:border-[var(--border-strong)]'
                  }`}
                >
                  <span
                    className="w-6 h-6 rounded-full text-white text-[11px] font-bold flex items-center justify-center shrink-0"
                    style={{ backgroundColor: item.color }}
                  >
                    {fmtNum(item.num, lang)}
                  </span>
                  <span className="font-semibold text-[var(--ink-primary)] leading-snug flex-1">{item.label}</span>
                  <span className="text-[10px] text-[var(--ink-muted)] shrink-0">{item.tag}</span>
                </button>
              );
            })}
          </div>
        )
      )}
    </div>
  );
};
