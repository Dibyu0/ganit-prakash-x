import React from 'react';
import type { HeightsDiagramSpec } from '../../types/book';

interface Props {
  spec: HeightsDiagramSpec;
}

const TEAL = 'var(--accent-teal)';
const VERM = 'var(--accent-vermilion)';
const GOLD = 'var(--accent-gold)';
const INK = 'var(--ink-primary)';
const MUTED = 'var(--ink-muted)';

export const HeightsDiagram: React.FC<Props> = ({ spec }) => {
  const L = spec.labels || {};

  const renderScene = () => {
    switch (spec.scene) {
      case 'single-tower':
      case 'right-triangle': {
        const A = L.topLabel || 'A';
        const B = L.footLabel || 'B';
        const C = L.p1Label || 'C';
        return (
          <g>
            {/* Ground */}
            <line x1="40" y1="225" x2="400" y2="225" stroke={MUTED} strokeWidth="2" />
            {/* Vertical Tower / Perpendicular */}
            <line x1="110" y1="55" x2="110" y2="225" stroke={TEAL} strokeWidth="3.2" strokeLinecap="round" />
            {/* Base */}
            <line x1="110" y1="225" x2="345" y2="225" stroke={INK} strokeWidth="2.2" />
            {/* Hypotenuse / Line of Sight */}
            <line x1="110" y1="55" x2="345" y2="225" stroke={VERM} strokeWidth="2" strokeDasharray={spec.scene === 'single-tower' ? '6 4' : undefined} />
            {/* Right Angle */}
            <path d="M 110 211 L 124 211 L 124 225" fill="none" stroke={VERM} strokeWidth="1.6" />
            {/* Angle at C */}
            <path d="M 307 225 A 38 38 0 0 1 314 203" fill="none" stroke={VERM} strokeWidth="2" />
            <text x="292" y="216" textAnchor="end" fill={VERM} fontSize="12.5" fontWeight="700" className="font-mono-tech">
              {L.angle1 || L.angle || 'θ'}
            </text>
            {/* Points */}
            <circle cx="110" cy="55" r="3.5" fill={TEAL} />
            <circle cx="110" cy="225" r="3.5" fill={INK} />
            <circle cx="345" cy="225" r="3.5" fill={VERM} />
            <text x="108" y="42" textAnchor="middle" fill={INK} fontSize="14" fontWeight="700" className="font-serif-editorial">{A}</text>
            <text x="100" y="244" textAnchor="middle" fill={INK} fontSize="14" fontWeight="700" className="font-serif-editorial">{B}</text>
            <text x="355" y="244" textAnchor="middle" fill={INK} fontSize="14" fontWeight="700" className="font-serif-editorial">{C}</text>
            {/* Measurements */}
            <text x="95" y="142" textAnchor="end" fill={TEAL} fontSize="12" fontWeight="700" className="font-mono-tech">
              {L.height || 'h'}
            </text>
            <text x="228" y="245" textAnchor="middle" fill={INK} fontSize="12" fontWeight="700" className="font-mono-tech">
              {L.base || 'x'}
            </text>
            {L.hypotenuse && (
              <text x="242" y="128" textAnchor="start" fill={VERM} fontSize="12" fontWeight="700" className="font-mono-tech">
                {L.hypotenuse}
              </text>
            )}
          </g>
        );
      }

      case 'two-points-same-side':
      case 'depression-two-objects': {
        const isDep = spec.scene === 'depression-two-objects';
        return (
          <g>
            <line x1="35" y1="225" x2="415" y2="225" stroke={MUTED} strokeWidth="2" />
            {/* Tower / Cliff */}
            <line x1="85" y1="55" x2="85" y2="225" stroke={TEAL} strokeWidth="3.5" strokeLinecap="round" />
            {isDep && (
              <>
                <line x1="85" y1="55" x2="395" y2="55" stroke={GOLD} strokeWidth="1.6" strokeDasharray="5 4" />
                <text x="395" y="47" textAnchor="end" fill={GOLD} fontSize="10.5" fontWeight="600" className="font-mono-tech">
                  Horizontal Eye-Level
                </text>
                {/* Depression arcs */}
                <path d="M 145 55 A 60 60 0 0 1 135 89" fill="none" stroke={GOLD} strokeWidth="1.7" />
                <text x="164" y="72" fill={GOLD} fontSize="11" fontWeight="700" className="font-mono-tech">{L.angle1 || '30°'}</text>
              </>
            )}
            {/* Sight lines */}
            <line x1="85" y1="55" x2="215" y2="225" stroke={VERM} strokeWidth="1.9" strokeDasharray="5 4" />
            <line x1="85" y1="55" x2="375" y2="225" stroke={GOLD} strokeWidth="1.9" strokeDasharray="5 4" />
            <path d="M 85 212 L 98 212 L 98 225" fill="none" stroke={VERM} strokeWidth="1.6" />
            {/* Angle at closer point C */}
            <path d="M 183 225 A 32 32 0 0 1 195 200" fill="none" stroke={VERM} strokeWidth="1.9" />
            <text x="176" y="213" textAnchor="end" fill={VERM} fontSize="11.5" fontWeight="700" className="font-mono-tech">{L.angle2 || '60°'}</text>
            {/* Angle at farther point D */}
            <path d="M 335 225 A 40 40 0 0 1 344 205" fill="none" stroke={GOLD} strokeWidth="1.9" />
            <text x="328" y="216" textAnchor="end" fill={GOLD} fontSize="11.5" fontWeight="700" className="font-mono-tech">{L.angle1 || '30°'}</text>
            {/* Labels */}
            <circle cx="85" cy="55" r="3.5" fill={TEAL} />
            <circle cx="85" cy="225" r="3.5" fill={INK} />
            <circle cx="215" cy="225" r="3.5" fill={VERM} />
            <circle cx="375" cy="225" r="3.5" fill={GOLD} />
            <text x="85" y="42" textAnchor="middle" fill={INK} fontSize="13.5" fontWeight="700" className="font-serif-editorial">{L.topLabel || 'A'}</text>
            <text x="85" y="244" textAnchor="middle" fill={INK} fontSize="13.5" fontWeight="700" className="font-serif-editorial">{L.footLabel || 'B'}</text>
            <text x="215" y="244" textAnchor="middle" fill={INK} fontSize="13.5" fontWeight="700" className="font-serif-editorial">{L.p1Label || 'C'}</text>
            <text x="375" y="244" textAnchor="middle" fill={INK} fontSize="13.5" fontWeight="700" className="font-serif-editorial">{L.p2Label || 'D'}</text>
            <text x="74" y="142" textAnchor="end" fill={TEAL} fontSize="12" fontWeight="700" className="font-mono-tech">{L.height || 'h'}</text>
            <text x="150" y="242" textAnchor="middle" fill={INK} fontSize="11.5" fontWeight="600" className="font-mono-tech">{L.base1 || 'x'}</text>
            <text x="295" y="242" textAnchor="middle" fill={VERM} fontSize="11.5" fontWeight="700" className="font-mono-tech">{L.distBetween || 'd'}</text>
          </g>
        );
      }

      case 'two-points-opposite': {
        return (
          <g>
            <line x1="30" y1="222" x2="410" y2="222" stroke={MUTED} strokeWidth="2" />
            <line x1="210" y1="58" x2="210" y2="222" stroke={TEAL} strokeWidth="3.2" strokeLinecap="round" />
            <line x1="210" y1="58" x2="65" y2="222" stroke={VERM} strokeWidth="1.9" strokeDasharray="5 4" />
            <line x1="210" y1="58" x2="375" y2="222" stroke={GOLD} strokeWidth="1.9" strokeDasharray="5 4" />
            <path d="M 210 209 L 223 209 L 223 222" fill="none" stroke={VERM} strokeWidth="1.5" />
            <path d="M 98 222 A 33 33 0 0 0 88 197" fill="none" stroke={VERM} strokeWidth="1.8" />
            <path d="M 338 222 A 37 37 0 0 1 348 196" fill="none" stroke={GOLD} strokeWidth="1.8" />
            <text x="116" y="212" fill={VERM} fontSize="11.5" fontWeight="700" className="font-mono-tech">{L.angle1 || '45°'}</text>
            <text x="330" y="212" textAnchor="end" fill={GOLD} fontSize="11.5" fontWeight="700" className="font-mono-tech">{L.angle2 || '30°'}</text>
            <text x="210" y="44" textAnchor="middle" fill={INK} fontSize="13.5" fontWeight="700" className="font-serif-editorial">{L.topLabel || 'A'}</text>
            <text x="210" y="241" textAnchor="middle" fill={INK} fontSize="13.5" fontWeight="700" className="font-serif-editorial">{L.footLabel || 'B'}</text>
            <text x="60" y="241" textAnchor="middle" fill={INK} fontSize="13.5" fontWeight="700" className="font-serif-editorial">{L.p1Label || 'C'}</text>
            <text x="378" y="241" textAnchor="middle" fill={INK} fontSize="13.5" fontWeight="700" className="font-serif-editorial">{L.p2Label || 'D'}</text>
            <text x="220" y="145" textAnchor="start" fill={TEAL} fontSize="12" fontWeight="700" className="font-mono-tech">{L.height || 'h'}</text>
            <text x="138" y="241" textAnchor="middle" fill={INK} fontSize="11" fontWeight="600" className="font-mono-tech">{L.base1 || 'x'}</text>
            <text x="292" y="241" textAnchor="middle" fill={INK} fontSize="11" fontWeight="600" className="font-mono-tech">{L.base2 || 'y'}</text>
          </g>
        );
      }

      case 'broken-tree': {
        return (
          <g>
            <line x1="35" y1="225" x2="405" y2="225" stroke={MUTED} strokeWidth="2" />
            {/* Original upper tree (ghosted) */}
            <line x1="120" y1="42" x2="120" y2="125" stroke={MUTED} strokeWidth="2" strokeDasharray="4 4" />
            <circle cx="120" cy="42" r="3" fill={MUTED} />
            {/* Standing trunk */}
            <line x1="120" y1="125" x2="120" y2="225" stroke={TEAL} strokeWidth="4" strokeLinecap="round" />
            {/* Broken falling part */}
            <line x1="120" y1="125" x2="325" y2="225" stroke={VERM} strokeWidth="3.2" strokeLinecap="round" />
            <path d="M 120 211 L 134 211 L 134 225" fill="none" stroke={VERM} strokeWidth="1.6" />
            <path d="M 288 225 A 37 37 0 0 1 292 208" fill="none" stroke={VERM} strokeWidth="1.9" />
            <text x="278" y="217" textAnchor="end" fill={VERM} fontSize="12" fontWeight="700" className="font-mono-tech">{L.angle1 || '30°'}</text>
            <text x="108" y="176" textAnchor="end" fill={TEAL} fontSize="12" fontWeight="700" className="font-mono-tech">{L.standing || 'h₁'}</text>
            <text x="235" y="164" textAnchor="start" fill={VERM} fontSize="12" fontWeight="700" className="font-mono-tech">{L.broken || 'h₂'}</text>
            <text x="222" y="244" textAnchor="middle" fill={INK} fontSize="12" fontWeight="700" className="font-mono-tech">{L.base || 'd'}</text>
            <text x="108" y="45" textAnchor="end" fill={MUTED} fontSize="11" className="font-mono-tech">Original top</text>
            <text x="108" y="128" textAnchor="end" fill={INK} fontSize="13" fontWeight="700" className="font-serif-editorial">B</text>
            <text x="108" y="242" textAnchor="end" fill={INK} fontSize="13" fontWeight="700" className="font-serif-editorial">C</text>
            <text x="335" y="242" textAnchor="start" fill={INK} fontSize="13" fontWeight="700" className="font-serif-editorial">D</text>
          </g>
        );
      }

      case 'two-towers':
      case 'observer-eye-height': {
        return (
          <g>
            <line x1="35" y1="225" x2="405" y2="225" stroke={MUTED} strokeWidth="2" />
            {/* Left shorter tower / observer */}
            <line x1="95" y1="150" x2="95" y2="225" stroke={GOLD} strokeWidth="3.5" strokeLinecap="round" />
            {/* Right taller tower */}
            <line x1="345" y1="52" x2="345" y2="225" stroke={TEAL} strokeWidth="3.5" strokeLinecap="round" />
            {/* Horizontal dashed eye-level */}
            <line x1="95" y1="150" x2="345" y2="150" stroke={MUTED} strokeWidth="1.5" strokeDasharray="5 4" />
            {/* Elevation ray */}
            <line x1="95" y1="150" x2="345" y2="52" stroke={VERM} strokeWidth="2" strokeDasharray="5 4" />
            {/* Optional depression ray */}
            {L.angle2 && <line x1="95" y1="150" x2="345" y2="225" stroke={GOLD} strokeWidth="1.7" strokeDasharray="5 4" />}
            <path d="M 135 150 A 40 40 0 0 0 132 135" fill="none" stroke={VERM} strokeWidth="1.8" />
            <text x="148" y="143" fill={VERM} fontSize="11.5" fontWeight="700" className="font-mono-tech">{L.angle1 || '30°'}</text>
            {L.angle2 && (
              <text x="148" y="168" fill={GOLD} fontSize="11.5" fontWeight="700" className="font-mono-tech">{L.angle2}</text>
            )}
            <text x="82" y="188" textAnchor="end" fill={GOLD} fontSize="11.5" fontWeight="700" className="font-mono-tech">{L.eyeHeight || L.height1 || 'h₁'}</text>
            <text x="357" y="102" textAnchor="start" fill={TEAL} fontSize="11.5" fontWeight="700" className="font-mono-tech">{L.height || L.height2 || 'H'}</text>
            <text x="220" y="244" textAnchor="middle" fill={INK} fontSize="12" fontWeight="700" className="font-mono-tech">{L.base || 'd'}</text>
          </g>
        );
      }

      case 'tower-with-flagstaff': {
        return (
          <g>
            <line x1="35" y1="225" x2="405" y2="225" stroke={MUTED} strokeWidth="2" />
            {/* Building */}
            <line x1="105" y1="115" x2="105" y2="225" stroke={TEAL} strokeWidth="4" />
            {/* Flagstaff on top */}
            <line x1="105" y1="48" x2="105" y2="115" stroke={VERM} strokeWidth="3" />
            {/* Sight lines from ground point */}
            <line x1="105" y1="48" x2="345" y2="225" stroke={VERM} strokeWidth="1.8" strokeDasharray="5 4" />
            <line x1="105" y1="115" x2="345" y2="225" stroke={GOLD} strokeWidth="1.8" strokeDasharray="5 4" />
            <path d="M 105 212 L 118 212 L 118 225" fill="none" stroke={VERM} strokeWidth="1.5" />
            <text x="92" y="84" textAnchor="end" fill={VERM} fontSize="11.5" fontWeight="700" className="font-mono-tech">{L.flagHeight || 'x'}</text>
            <text x="92" y="172" textAnchor="end" fill={TEAL} fontSize="11.5" fontWeight="700" className="font-mono-tech">{L.height || 'h'}</text>
            <text x="225" y="244" textAnchor="middle" fill={INK} fontSize="12" fontWeight="700" className="font-mono-tech">{L.base || 'd'}</text>
            <text x="285" y="216" textAnchor="end" fill={GOLD} fontSize="11" fontWeight="700" className="font-mono-tech">{L.angle1 || '45°'}</text>
            <text x="275" y="192" textAnchor="end" fill={VERM} fontSize="11" fontWeight="700" className="font-mono-tech">{L.angle2 || '60°'}</text>
          </g>
        );
      }

      default:
        // flying-object
        return (
          <g>
            <line x1="35" y1="225" x2="405" y2="225" stroke={MUTED} strokeWidth="2" />
            <line x1="190" y1="62" x2="345" y2="62" stroke={GOLD} strokeWidth="1.8" strokeDasharray="4 4" />
            <line x1="190" y1="62" x2="190" y2="225" stroke={TEAL} strokeWidth="1.7" strokeDasharray="4 3" />
            <line x1="345" y1="62" x2="345" y2="225" stroke={TEAL} strokeWidth="1.7" strokeDasharray="4 3" />
            <line x1="75" y1="225" x2="190" y2="62" stroke={VERM} strokeWidth="2" />
            <line x1="75" y1="225" x2="345" y2="62" stroke={GOLD} strokeWidth="2" />
            <circle cx="190" cy="62" r="4.5" fill={VERM} />
            <circle cx="345" cy="62" r="4.5" fill={GOLD} />
            <text x="268" y="50" textAnchor="middle" fill={INK} fontSize="11.5" fontWeight="700" className="font-mono-tech">{L.distBetween || 'd'}</text>
            <text x="357" y="148" textAnchor="start" fill={TEAL} fontSize="11.5" fontWeight="700" className="font-mono-tech">{L.height || 'h'}</text>
            <text x="122" y="213" fill={VERM} fontSize="11.5" fontWeight="700" className="font-mono-tech">{L.angle2 || '60°'}</text>
            <text x="155" y="218" fill={GOLD} fontSize="11.5" fontWeight="700" className="font-mono-tech">{L.angle1 || '30°'}</text>
          </g>
        );
    }
  };

  return (
    <div className="rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-blueprint)] drafting-grid-fine overflow-hidden">
      <svg viewBox="0 0 440 265" className="w-full h-auto max-h-[290px] block select-none" role="img" aria-label={spec.title}>
        {renderScene()}
      </svg>
    </div>
  );
};
