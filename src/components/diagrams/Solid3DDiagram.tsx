import React, { useState } from 'react';
import { Rotate3d } from 'lucide-react';
import type { Solid3DDiagramSpec } from '../../types/book';

interface Props {
  spec: Solid3DDiagramSpec;
}

const TEAL = 'var(--accent-teal)';
const VERM = 'var(--accent-vermilion)';
const GOLD = 'var(--accent-gold)';
const INK = 'var(--ink-primary)';

function renderSingleSolid(
  shape: string,
  dims: Record<string, string>,
  cx: number,
  cy: number,
  scale: number,
  tilt: number
): React.ReactNode {
  // tilt in range [0.22, 0.52] controls ellipse vertical squash / 3D elevation
  const ryRatio = tilt;
  const s = scale;

  switch (shape) {
    case 'cube':
    case 'cuboid': {
      const w = (shape === 'cube' ? 115 : 145) * s;
      const h = (shape === 'cube' ? 115 : 92) * s;
      const dx = 46 * s * (0.65 + tilt);
      const dy = -34 * s * (0.65 + tilt);
      const x0 = cx - w / 2 - dx / 2;
      const y0 = cy - h / 2 - dy / 2;

      return (
        <g>
          {/* Back hidden edges */}
          <line x1={x0 + dx} y1={y0 + dy} x2={x0 + dx} y2={y0 + h + dy} stroke={TEAL} strokeWidth="1.3" strokeDasharray="4 4" opacity="0.55" />
          <line x1={x0} y1={y0 + h} x2={x0 + dx} y2={y0 + h + dy} stroke={TEAL} strokeWidth="1.3" strokeDasharray="4 4" opacity="0.55" />
          <line x1={x0 + dx} y1={y0 + h + dy} x2={x0 + w + dx} y2={y0 + h + dy} stroke={TEAL} strokeWidth="1.3" strokeDasharray="4 4" opacity="0.55" />
          {/* Internal space diagonal if indicated */}
          {dims.d && (
            <line x1={x0} y1={y0 + h} x2={x0 + w + dx} y2={y0 + dy} stroke={VERM} strokeWidth="1.8" strokeDasharray="5 3" />
          )}
          {/* Top face */}
          <polygon
            points={`${x0},${y0} ${x0 + dx},${y0 + dy} ${x0 + w + dx},${y0 + dy} ${x0 + w},${y0}`}
            fill={TEAL}
            fillOpacity="0.16"
            stroke={TEAL}
            strokeWidth="1.8"
          />
          {/* Right face */}
          <polygon
            points={`${x0 + w},${y0} ${x0 + w + dx},${y0 + dy} ${x0 + w + dx},${y0 + h + dy} ${x0 + w},${y0 + h}`}
            fill={TEAL}
            fillOpacity="0.24"
            stroke={TEAL}
            strokeWidth="1.8"
          />
          {/* Front face */}
          <polygon
            points={`${x0},${y0} ${x0 + w},${y0} ${x0 + w},${y0 + h} ${x0},${y0 + h}`}
            fill={TEAL}
            fillOpacity="0.09"
            stroke={TEAL}
            strokeWidth="2"
          />
          {/* Dimension labels */}
          {(dims.l || dims.L || dims.a) && (
            <text x={x0 + w / 2} y={y0 + h + 19} textAnchor="middle" fill={INK} fontSize="12" fontWeight="700" className="font-mono-tech">
              {dims.a ? `a = ${dims.a}` : `l = ${dims.l || dims.L}`}
            </text>
          )}
          {(dims.b || dims.B) && (
            <text x={x0 + w + dx / 2 + 18} y={y0 + h + dy / 2 + 14} textAnchor="start" fill={INK} fontSize="11.5" fontWeight="700" className="font-mono-tech">
              b = {dims.b || dims.B}
            </text>
          )}
          {(dims.h || dims.H) && (
            <text x={x0 - 12} y={y0 + h / 2} textAnchor="end" fill={VERM} fontSize="11.5" fontWeight="700" className="font-mono-tech">
              h = {dims.h || dims.H}
            </text>
          )}
          {dims.d && (
            <text x={cx + 8} y={cy - 4} textAnchor="middle" fill={VERM} fontSize="11" fontWeight="700" className="font-mono-tech">
              d = {dims.d}
            </text>
          )}
        </g>
      );
    }

    case 'cylinder':
    case 'hollow-cylinder': {
      const rx = 62 * s;
      const ry = rx * ryRatio;
      const h = 132 * s;
      const topY = cy - h / 2;
      const botY = cy + h / 2;
      const innerRx = shape === 'hollow-cylinder' ? rx * 0.56 : 0;
      const innerRy = innerRx * ryRatio;

      return (
        <g>
          {/* Body shading */}
          <path
            d={`M ${cx - rx} ${topY} L ${cx - rx} ${botY} A ${rx} ${ry} 0 0 0 ${cx + rx} ${botY} L ${cx + rx} ${topY} Z`}
            fill={TEAL}
            fillOpacity="0.11"
            stroke="none"
          />
          {/* Back bottom arc dashed */}
          <path
            d={`M ${cx - rx} ${botY} A ${rx} ${ry} 0 0 1 ${cx + rx} ${botY}`}
            fill="none"
            stroke={TEAL}
            strokeWidth="1.5"
            strokeDasharray="4 4"
            opacity="0.6"
          />
          {/* Front bottom arc */}
          <path
            d={`M ${cx - rx} ${botY} A ${rx} ${ry} 0 0 0 ${cx + rx} ${botY}`}
            fill="none"
            stroke={TEAL}
            strokeWidth="2"
          />
          {/* Sides */}
          <line x1={cx - rx} y1={topY} x2={cx - rx} y2={botY} stroke={TEAL} strokeWidth="2" />
          <line x1={cx + rx} y1={topY} x2={cx + rx} y2={botY} stroke={TEAL} strokeWidth="2" />
          {/* Top ellipse */}
          <ellipse cx={cx} cy={topY} rx={rx} ry={ry} fill={TEAL} fillOpacity="0.2" stroke={TEAL} strokeWidth="2" />

          {/* Hollow inner bore */}
          {shape === 'hollow-cylinder' && (
            <>
              <ellipse cx={cx} cy={topY} rx={innerRx} ry={innerRy} fill="var(--bg-blueprint)" stroke={VERM} strokeWidth="1.7" />
              <line x1={cx - innerRx} y1={topY} x2={cx - innerRx} y2={botY} stroke={VERM} strokeWidth="1.4" strokeDasharray="4 3" />
              <line x1={cx + innerRx} y1={topY} x2={cx + innerRx} y2={botY} stroke={VERM} strokeWidth="1.4" strokeDasharray="4 3" />
              <ellipse cx={cx} cy={botY} rx={innerRx} ry={innerRy} fill="none" stroke={VERM} strokeWidth="1.3" strokeDasharray="4 3" />
            </>
          )}

          {/* Axis & radius */}
          <line x1={cx} y1={topY} x2={cx} y2={botY} stroke={GOLD} strokeWidth="1.4" strokeDasharray="4 3" />
          <line x1={cx} y1={topY} x2={cx + rx} y2={topY} stroke={VERM} strokeWidth="1.8" />
          <circle cx={cx} cy={topY} r="2.8" fill={VERM} />

          {/* Labels */}
          <text x={cx + rx / 2} y={topY - 8} textAnchor="middle" fill={VERM} fontSize="11.5" fontWeight="700" className="font-mono-tech">
            {dims.R ? `R = ${dims.R}` : `r = ${dims.r || 'r'}`}
          </text>
          {dims.r && dims.R && (
            <text x={cx} y={topY + ry + 14} textAnchor="middle" fill={GOLD} fontSize="11" fontWeight="700" className="font-mono-tech">
              r = {dims.r}
            </text>
          )}
          <text x={cx + rx + 14} y={cy} textAnchor="start" fill={INK} fontSize="11.5" fontWeight="700" className="font-mono-tech">
            h = {dims.h || 'h'}
          </text>
        </g>
      );
    }

    case 'sphere':
    case 'spherical-shell': {
      const r = 74 * s;
      const ry = r * ryRatio;
      const innerR = shape === 'spherical-shell' ? r * 0.62 : 0;
      return (
        <g>
          <defs>
            <radialGradient id={`sphereGrad-${cx}`} cx="35%" cy="30%" r="70%">
              <stop offset="0%" stopColor="#38b2c4" stopOpacity="0.34" />
              <stop offset="70%" stopColor="#0f5c6e" stopOpacity="0.14" />
              <stop offset="100%" stopColor="#0f5c6e" stopOpacity="0.04" />
            </radialGradient>
          </defs>
          <circle cx={cx} cy={cy} r={r} fill={`url(#sphereGrad-${cx})`} stroke={TEAL} strokeWidth="2.1" />
          {/* Equator front & back */}
          <path d={`M ${cx - r} ${cy} A ${r} ${ry} 0 0 1 ${cx + r} ${cy}`} fill="none" stroke={TEAL} strokeWidth="1.4" strokeDasharray="4 4" opacity="0.65" />
          <path d={`M ${cx - r} ${cy} A ${r} ${ry} 0 0 0 ${cx + r} ${cy}`} fill="none" stroke={TEAL} strokeWidth="1.6" />
          {/* Inner shell */}
          {shape === 'spherical-shell' && (
            <>
              <circle cx={cx} cy={cy} r={innerR} fill="var(--bg-blueprint)" fillOpacity="0.55" stroke={VERM} strokeWidth="1.6" strokeDasharray="5 3" />
              <line x1={cx} y1={cy} x2={cx - innerR * 0.72} y2={cy - innerR * 0.68} stroke={GOLD} strokeWidth="1.7" />
              <text x={cx - innerR * 0.55} y={cy - innerR * 0.55 - 8} textAnchor="middle" fill={GOLD} fontSize="11" fontWeight="700" className="font-mono-tech">
                r = {dims.r || 'r'}
              </text>
            </>
          )}
          {/* Center & radius */}
          <circle cx={cx} cy={cy} r="3.2" fill={VERM} />
          <line x1={cx} y1={cy} x2={cx + r * 0.85} y2={cy - r * 0.52} stroke={VERM} strokeWidth="1.9" />
          <text x={cx + r * 0.45} y={cy - r * 0.34 - 8} textAnchor="middle" fill={VERM} fontSize="12" fontWeight="700" className="font-mono-tech">
            {dims.R ? `R = ${dims.R}` : `r = ${dims.r || 'r'}`}
          </text>
        </g>
      );
    }

    case 'hemisphere': {
      const r = 76 * s;
      const ry = r * ryRatio;
      const baseY = cy - 12;
      return (
        <g>
          <path
            d={`M ${cx - r} ${baseY} A ${r} ${r} 0 0 0 ${cx + r} ${baseY} Z`}
            fill={TEAL}
            fillOpacity="0.16"
            stroke={TEAL}
            strokeWidth="2.1"
          />
          <ellipse cx={cx} cy={baseY} rx={r} ry={ry} fill={TEAL} fillOpacity="0.24" stroke={TEAL} strokeWidth="2" />
          <circle cx={cx} cy={baseY} r="3" fill={VERM} />
          <line x1={cx} y1={baseY} x2={cx + r} y2={baseY} stroke={VERM} strokeWidth="1.9" />
          <line x1={cx} y1={baseY} x2={cx} y2={baseY + r} stroke={GOLD} strokeWidth="1.4" strokeDasharray="4 3" />
          <text x={cx + r / 2} y={baseY - 9} textAnchor="middle" fill={VERM} fontSize="12" fontWeight="700" className="font-mono-tech">
            r = {dims.r || 'r'}
          </text>
        </g>
      );
    }

    case 'cone': {
      const rx = 68 * s;
      const ry = rx * ryRatio;
      const h = 136 * s;
      const apexY = cy - h / 2 - 6;
      const baseY = cy + h / 2 - 6;
      return (
        <g>
          <path
            d={`M ${cx} ${apexY} L ${cx - rx} ${baseY} A ${rx} ${ry} 0 0 0 ${cx + rx} ${baseY} Z`}
            fill={TEAL}
            fillOpacity="0.13"
            stroke="none"
          />
          <path d={`M ${cx - rx} ${baseY} A ${rx} ${ry} 0 0 1 ${cx + rx} ${baseY}`} fill="none" stroke={TEAL} strokeWidth="1.5" strokeDasharray="4 4" opacity="0.6" />
          <path d={`M ${cx - rx} ${baseY} A ${rx} ${ry} 0 0 0 ${cx + rx} ${baseY}`} fill="none" stroke={TEAL} strokeWidth="2" />
          <line x1={cx} y1={apexY} x2={cx - rx} y2={baseY} stroke={TEAL} strokeWidth="2.1" />
          <line x1={cx} y1={apexY} x2={cx + rx} y2={baseY} stroke={TEAL} strokeWidth="2.1" />
          {/* Height & radius & right angle */}
          <line x1={cx} y1={apexY} x2={cx} y2={baseY} stroke={VERM} strokeWidth="1.6" strokeDasharray="4 3" />
          <line x1={cx} y1={baseY} x2={cx + rx} y2={baseY} stroke={GOLD} strokeWidth="1.8" />
          <path d={`M ${cx} ${baseY - 10} L ${cx + 10} ${baseY - 10} L ${cx + 10} ${baseY}`} fill="none" stroke={VERM} strokeWidth="1.4" />
          <circle cx={cx} cy={baseY} r="2.8" fill={VERM} />
          <circle cx={cx} cy={apexY} r="2.8" fill={TEAL} />
          {/* Labels */}
          <text x={cx - 10} y={(apexY + baseY) / 2} textAnchor="end" fill={VERM} fontSize="11.5" fontWeight="700" className="font-mono-tech">
            h = {dims.h || 'h'}
          </text>
          <text x={cx + rx / 2} y={baseY + ry + 15} textAnchor="middle" fill={GOLD} fontSize="11.5" fontWeight="700" className="font-mono-tech">
            r = {dims.r || 'r'}
          </text>
          {dims.l && (
            <text x={cx + rx / 2 + 16} y={(apexY + baseY) / 2} textAnchor="start" fill={INK} fontSize="11.5" fontWeight="700" className="font-mono-tech">
              l = {dims.l}
            </text>
          )}
        </g>
      );
    }

    case 'cone-on-hemisphere': {
      const rx = 56 * s;
      const ry = rx * ryRatio;
      const coneH = 92 * s;
      const joinY = cy + 6;
      const apexY = joinY - coneH;
      return (
        <g>
          {/* Hemisphere bottom */}
          <path d={`M ${cx - rx} ${joinY} A ${rx} ${rx} 0 0 0 ${cx + rx} ${joinY}`} fill={GOLD} fillOpacity="0.16" stroke={GOLD} strokeWidth="2" />
          {/* Cone top */}
          <polygon points={`${cx},${apexY} ${cx - rx},${joinY} ${cx + rx},${joinY}`} fill={TEAL} fillOpacity="0.14" stroke={TEAL} strokeWidth="2" />
          <ellipse cx={cx} cy={joinY} rx={rx} ry={ry} fill="none" stroke={TEAL} strokeWidth="1.4" strokeDasharray="4 3" />
          <line x1={cx} y1={apexY} x2={cx} y2={joinY + rx} stroke={VERM} strokeWidth="1.4" strokeDasharray="4 3" />
          <line x1={cx} y1={joinY} x2={cx + rx} y2={joinY} stroke={VERM} strokeWidth="1.7" />
          <text x={cx + rx / 2} y={joinY - 7} textAnchor="middle" fill={VERM} fontSize="11" fontWeight="700" className="font-mono-tech">
            r = {dims.r || 'r'}
          </text>
          <text x={cx - rx - 10} y={(apexY + joinY) / 2} textAnchor="end" fill={TEAL} fontSize="11" fontWeight="700" className="font-mono-tech">
            h = {dims.h || 'h'}
          </text>
          {dims.H && (
            <text x={cx + rx + 14} y={cy} textAnchor="start" fill={INK} fontSize="11" fontWeight="700" className="font-mono-tech">
              Total = {dims.H}
            </text>
          )}
        </g>
      );
    }

    case 'cone-on-cylinder': {
      const rx = 56 * s;
      const ry = rx * ryRatio;
      const cylH = 74 * s;
      const coneH = 62 * s;
      const botY = cy + 68 * s;
      const joinY = botY - cylH;
      const apexY = joinY - coneH;
      return (
        <g>
          {/* Cylinder */}
          <path
            d={`M ${cx - rx} ${joinY} L ${cx - rx} ${botY} A ${rx} ${ry} 0 0 0 ${cx + rx} ${botY} L ${cx + rx} ${joinY} Z`}
            fill={TEAL}
            fillOpacity="0.13"
            stroke={TEAL}
            strokeWidth="2"
          />
          <path d={`M ${cx - rx} ${botY} A ${rx} ${ry} 0 0 1 ${cx + rx} ${botY}`} fill="none" stroke={TEAL} strokeWidth="1.3" strokeDasharray="4 3" opacity="0.6" />
          {/* Cone */}
          <polygon points={`${cx},${apexY} ${cx - rx},${joinY} ${cx + rx},${joinY}`} fill={GOLD} fillOpacity="0.18" stroke={GOLD} strokeWidth="2" />
          <ellipse cx={cx} cy={joinY} rx={rx} ry={ry} fill="none" stroke={TEAL} strokeWidth="1.4" strokeDasharray="4 3" />
          <line x1={cx} y1={apexY} x2={cx} y2={botY} stroke={VERM} strokeWidth="1.3" strokeDasharray="4 3" />
          <text x={cx + rx + 12} y={(joinY + botY) / 2} textAnchor="start" fill={TEAL} fontSize="11" fontWeight="700" className="font-mono-tech">
            h₁ = {dims.h1 || dims.h || 'h₁'}
          </text>
          <text x={cx + rx + 12} y={(apexY + joinY) / 2} textAnchor="start" fill={GOLD} fontSize="11" fontWeight="700" className="font-mono-tech">
            h₂ = {dims.h2 || dims.l || 'h₂'}
          </text>
          <text x={cx} y={botY + ry + 15} textAnchor="middle" fill={VERM} fontSize="11" fontWeight="700" className="font-mono-tech">
            r = {dims.r || 'r'}
          </text>
        </g>
      );
    }

    case 'cylinder-with-hemispheres': {
      const rx = 44 * s;
      const ry = rx * ryRatio;
      const cylH = 82 * s;
      const topY = cy - cylH / 2;
      const botY = cy + cylH / 2;
      return (
        <g>
          <path d={`M ${cx - rx} ${topY} A ${rx} ${rx} 0 0 1 ${cx + rx} ${topY}`} fill={GOLD} fillOpacity="0.17" stroke={GOLD} strokeWidth="2" />
          <path d={`M ${cx - rx} ${botY} A ${rx} ${rx} 0 0 0 ${cx + rx} ${botY}`} fill={GOLD} fillOpacity="0.17" stroke={GOLD} strokeWidth="2" />
          <rect x={cx - rx} y={topY} width={rx * 2} height={cylH} fill={TEAL} fillOpacity="0.13" stroke={TEAL} strokeWidth="2" />
          <ellipse cx={cx} cy={topY} rx={rx} ry={ry} fill="none" stroke={TEAL} strokeWidth="1.3" strokeDasharray="4 3" />
          <ellipse cx={cx} cy={botY} rx={rx} ry={ry} fill="none" stroke={TEAL} strokeWidth="1.3" strokeDasharray="4 3" />
          <text x={cx + rx + 12} y={cy} textAnchor="start" fill={INK} fontSize="11" fontWeight="700" className="font-mono-tech">
            L = {dims.L || dims.h || 'L'}
          </text>
          <text x={cx} y={topY + 14} textAnchor="middle" fill={VERM} fontSize="11" fontWeight="700" className="font-mono-tech">
            r = {dims.r || 'r'}
          </text>
        </g>
      );
    }

    default:
      return renderSingleSolid('cylinder', dims, cx, cy, scale, tilt);
  }
}

export const Solid3DDiagram: React.FC<Props> = ({ spec }) => {
  const [tilt, setTilt] = useState(0.32);
  const isDual = spec.shape === 'melt-recast' || spec.shape === 'submerged-solid';

  return (
    <div className="flex flex-col gap-2.5">
      <div className="relative rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-blueprint)] drafting-grid-fine overflow-hidden">
        <svg viewBox="0 0 460 270" className="w-full h-auto max-h-[300px] block select-none" role="img" aria-label={spec.title}>
          {isDual ? (
            <g>
              {renderSingleSolid(
                spec.dimensions.fromShape || (spec.shape === 'submerged-solid' ? 'cylinder' : 'sphere'),
                spec.dimensions,
                118,
                132,
                0.78,
                tilt
              )}
              {/* Transformation Arrow */}
              <g>
                <line x1="205" y1="132" x2="256" y2="132" stroke={VERM} strokeWidth="2.4" />
                <polygon points="262,132 251,126 251,138" fill={VERM} />
                <text x="232" y="118" textAnchor="middle" fill={VERM} fontSize="10.5" fontWeight="700" className="font-mono-tech">
                  {spec.shape === 'submerged-solid' ? 'DISPLACES' : 'RECAST'}
                </text>
              </g>
              {renderSingleSolid(
                spec.secondaryShape || 'cone',
                spec.secondaryDimensions || spec.dimensions,
                345,
                132,
                0.78,
                tilt
              )}
            </g>
          ) : (
            renderSingleSolid(spec.shape, spec.dimensions, 230, 134, 1.0, tilt)
          )}

          {spec.accentNote && (
            <g>
              <rect x="65" y="236" width="330" height="24" rx="12" fill="var(--bg-surface)" stroke="var(--border-subtle)" />
              <text x="230" y="252" textAnchor="middle" fill={TEAL} fontSize="11" fontWeight="700" className="font-mono-tech">
                {spec.accentNote}
              </text>
            </g>
          )}
        </svg>
      </div>

      {/* Interactive 3D Viewing Angle Slider */}
      <div className="flex items-center justify-between gap-3 px-3 py-1.5 rounded-lg border border-[var(--border-subtle)] bg-[var(--bg-surface-alt)] text-xs text-[var(--ink-secondary)]">
        <span className="flex items-center gap-1.5 font-medium">
          <Rotate3d className="w-3.5 h-3.5 text-[var(--accent-teal)]" />
          3D Elevation Tilt
        </span>
        <input
          type="range"
          min={0.18}
          max={0.52}
          step={0.01}
          value={tilt}
          onChange={(e) => setTilt(parseFloat(e.target.value))}
          className="w-36 accent-[var(--accent-teal)] cursor-pointer"
          aria-label="Adjust 3D projection tilt"
        />
        <span className="font-mono-tech text-[11px]">{Math.round(tilt * 100)}°</span>
      </div>
    </div>
  );
};
