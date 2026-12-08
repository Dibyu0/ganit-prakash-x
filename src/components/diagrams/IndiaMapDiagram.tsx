import React, { useState } from 'react';
import { Eye, EyeOff, Download } from 'lucide-react';
import type { MapPointingDiagramSpec } from '../../types/book';
import { useSettings } from '../../lib/settings';

function inferImageSlug(spec: MapPointingDiagramSpec): string | null {
  if (spec.imageSlug) return spec.imageSlug;
  const firstId =
    spec.regions?.[0]?.id ?? spec.paths?.[0]?.id ?? spec.points?.[0]?.id ?? '';
  const geoMatch = firstId.match(/^geo(\d{2})-/);
  if (geoMatch) return `geography-20${geoMatch[1]}`;
  const histMatch = firstId.match(/-(20\d{2})$/);
  if (histMatch) return `history-${histMatch[1]}`;
  return null;
}

export const IndiaMapDiagram: React.FC<{ spec: MapPointingDiagramSpec }> = ({ spec }) => {
  const { settings, tr } = useSettings();
  const lang = settings.lang;
  const [practiceBlank, setPracticeBlank] = useState(false);

  const concealed = Boolean(spec.concealed);
  const showBlank = concealed || practiceBlank;
  const slug = inferImageSlug(spec);
  const src = showBlank || !slug ? `./maps/india-blank-${lang}.png` : `./maps/${slug}-${lang}.png`;

  return (
    <div className="space-y-2.5">
      <div className="rounded-xl border border-[var(--border-subtle)] bg-[#faf6ee] overflow-hidden shadow-2xs">
        <img
          src={src}
          alt={spec.title}
          loading="lazy"
          decoding="async"
          className="w-full h-auto block select-none"
        />
      </div>

      {concealed ? (
        <div className="rounded-xl border border-dashed border-[var(--accent-teal)]/40 bg-[var(--accent-teal)]/5 px-3 py-2 text-xs text-[var(--ink-secondary)] text-center">
          {tr(
            'রাজ্য-সীমানাবিহীন ভারতের খালি মানচিত্রে আগে অবস্থান মনে করো, তারপর উত্তর দেখো।',
            'Locate each item mentally on the blank no-state-border outline map first, then reveal the solution.'
          )}
        </div>
      ) : (
        <div className="flex flex-wrap items-center justify-between gap-2">
          <button
            type="button"
            onClick={() => setPracticeBlank((v) => !v)}
            className="h-10 px-3 rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-surface-alt)] text-xs font-semibold text-[var(--ink-primary)] flex items-center gap-1.5 cursor-pointer"
          >
            {practiceBlank ? (
              <Eye className="w-4 h-4 text-[var(--accent-teal)]" />
            ) : (
              <EyeOff className="w-4 h-4 text-[var(--accent-vermilion)]" />
            )}
            {practiceBlank
              ? tr('চিহ্নিত মানচিত্র দেখো', 'Show solved map')
              : tr('খালি মানচিত্রে অনুশীলন', 'Blank practice map')}
          </button>

          {slug && !practiceBlank && (
            <a
              href={src}
              download={`${slug}-${lang}.png`}
              className="h-10 px-3 rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-surface-alt)] text-xs font-semibold text-[var(--ink-secondary)] hover:text-[var(--ink-primary)] flex items-center gap-1.5"
            >
              <Download className="w-4 h-4 text-[var(--accent-teal)]" />
              {tr('মানচিত্র সেভ করো', 'Save PNG')}
            </a>
          )}
        </div>
      )}
    </div>
  );
};
