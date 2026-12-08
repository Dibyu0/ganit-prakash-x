import React from 'react';
import { Star, Circle, RotateCcw, CheckCircle2 } from 'lucide-react';
import { useProgress, type QStatus, type Grade } from '../lib/progress';
import { useSettings } from '../lib/settings';

export const StarButton: React.FC<{ id: string; size?: 'sm' | 'md' }> = ({ id, size = 'md' }) => {
  const { get, toggleStar } = useProgress();
  const { tr } = useSettings();
  const on = Boolean(get(id)?.star);
  return (
    <button
      type="button"
      onClick={() => toggleStar(id)}
      aria-pressed={on}
      aria-label={tr('বুকমার্ক', 'Bookmark')}
      title={tr('বুকমার্ক', 'Bookmark')}
      className={`${size === 'sm' ? 'w-10 h-10' : 'w-11 h-11'} rounded-xl border flex items-center justify-center transition cursor-pointer ${
        on
          ? 'border-[var(--accent-gold)] bg-[var(--accent-gold)]/15 text-[var(--accent-gold)]'
          : 'border-[var(--border-subtle)] bg-[var(--bg-surface)] text-[var(--ink-muted)]'
      }`}
    >
      <Star className="w-4 h-4" fill={on ? 'currentColor' : 'none'} />
    </button>
  );
};

/** Three-state segmented control: New / Needs revision / Mastered */
export const StatusControl: React.FC<{ id: string; compact?: boolean }> = ({ id, compact = false }) => {
  const { get, setStatus } = useProgress();
  const { tr } = useSettings();
  const s: QStatus = get(id)?.s ?? 'new';
  const opts: { v: QStatus; label: string; icon: React.ReactNode; on: string }[] = [
    { v: 'new', label: tr('নতুন', 'New'), icon: <Circle className="w-3.5 h-3.5" />, on: 'bg-[var(--ink-secondary)] text-white' },
    {
      v: 'learning',
      label: tr('রিভিশন', 'Revise'),
      icon: <RotateCcw className="w-3.5 h-3.5" />,
      on: 'bg-[var(--accent-gold)] text-white',
    },
    {
      v: 'mastered',
      label: tr('আয়ত্ত', 'Mastered'),
      icon: <CheckCircle2 className="w-3.5 h-3.5" />,
      on: 'bg-[var(--accent-emerald)] text-white',
    },
  ];
  return (
    <div className="inline-flex rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] p-0.5" role="radiogroup">
      {opts.map((o) => (
        <button
          key={o.v}
          type="button"
          role="radio"
          aria-checked={s === o.v}
          onClick={() => setStatus(id, o.v)}
          className={`h-10 px-2.5 rounded-lg text-xs font-semibold flex items-center gap-1 transition cursor-pointer ${
            s === o.v ? o.on : 'text-[var(--ink-secondary)]'
          }`}
        >
          {o.icon}
          {!compact && <span>{o.label}</span>}
        </button>
      ))}
    </div>
  );
};

/** Self-assessment after revealing an answer — feeds spaced repetition. */
export const GradeBar: React.FC<{ onGrade: (g: Grade) => void; large?: boolean }> = ({ onGrade, large = false }) => {
  const { tr } = useSettings();
  const h = large ? 'h-14 text-base' : 'h-11 text-sm';
  return (
    <div className="grid grid-cols-3 gap-2">
      <button
        type="button"
        onClick={() => onGrade('again')}
        className={`${h} rounded-xl font-semibold bg-[var(--accent-vermilion)]/12 text-[var(--accent-vermilion)] border border-[var(--accent-vermilion)]/30 cursor-pointer active:scale-[0.98] transition`}
      >
        {tr('পারিনি', "Couldn't")}
      </button>
      <button
        type="button"
        onClick={() => onGrade('hard')}
        className={`${h} rounded-xl font-semibold bg-[var(--accent-gold)]/14 text-[var(--accent-gold)] border border-[var(--accent-gold)]/30 cursor-pointer active:scale-[0.98] transition`}
      >
        {tr('কিছুটা', 'Partly')}
      </button>
      <button
        type="button"
        onClick={() => onGrade('good')}
        className={`${h} rounded-xl font-semibold bg-[var(--accent-emerald)]/12 text-[var(--accent-emerald)] border border-[var(--accent-emerald)]/30 cursor-pointer active:scale-[0.98] transition`}
      >
        {tr('পেরেছি', 'Got it')}
      </button>
    </div>
  );
};

export const ProgressRing: React.FC<{ value: number; size?: number; stroke?: number; color?: string; children?: React.ReactNode }> = ({
  value,
  size = 44,
  stroke = 5,
  color = 'var(--accent-emerald)',
  children,
}) => {
  const r = (size - stroke) / 2;
  const c = 2 * Math.PI * r;
  const v = Math.max(0, Math.min(1, value));
  return (
    <div className="relative shrink-0" style={{ width: size, height: size }}>
      <svg width={size} height={size} className="-rotate-90">
        <circle cx={size / 2} cy={size / 2} r={r} fill="none" stroke="var(--border-subtle)" strokeWidth={stroke} />
        <circle
          cx={size / 2}
          cy={size / 2}
          r={r}
          fill="none"
          stroke={color}
          strokeWidth={stroke}
          strokeLinecap="round"
          strokeDasharray={c}
          strokeDashoffset={c * (1 - v)}
          style={{ transition: 'stroke-dashoffset 400ms ease' }}
        />
      </svg>
      <div className="absolute inset-0 flex items-center justify-center text-[10px] font-bold text-[var(--ink-primary)]">{children}</div>
    </div>
  );
};
