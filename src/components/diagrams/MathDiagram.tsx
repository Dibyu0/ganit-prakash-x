import React, { useState } from 'react';
import { Maximize2, X, Compass, Box, Triangle, BarChart3, TrendingUp, MapPin, FlaskConical } from 'lucide-react';
import type { DiagramSpec } from '../../types/book';
import { GeometryDiagram } from './GeometryDiagram';
import { Solid3DDiagram } from './Solid3DDiagram';
import { HeightsDiagram } from './HeightsDiagram';
import { StatisticsDiagram } from './StatisticsDiagram';
import { ParabolaDiagram, ChartDiagram } from './ParabolaAndChartDiagram';
import { IndiaMapDiagram } from './IndiaMapDiagram';
import { ScienceDiagram } from './ScienceDiagram';
import { MathText } from '../MathText';

interface Props {
  spec: DiagramSpec;
  compact?: boolean;
}

function getDiagramBadge(type: DiagramSpec['type']) {
  switch (type) {
    case 'geometry':
      return { label: 'Euclidean Figure', icon: Compass };
    case 'solid3d':
      return { label: 'Interactive 3D Solid', icon: Box };
    case 'heights':
      return { label: 'Trig Elevation', icon: Triangle };
    case 'statistics':
      return { label: 'Statistical Plot', icon: BarChart3 };
    case 'parabola':
      return { label: 'Quadratic Curve', icon: TrendingUp };
    case 'chart':
      return { label: 'Visual Model', icon: BarChart3 };
    case 'map-india':
      return { label: 'India Map Pointing', icon: MapPin };
    case 'science':
      return { label: 'Labeled Science Figure', icon: FlaskConical };
  }
}

export const MathDiagram: React.FC<Props> = ({ spec, compact = false }) => {
  const [expanded, setExpanded] = useState(false);
  const badge = getDiagramBadge(spec.type);
  const Icon = badge.icon;

  const renderInner = () => {
    switch (spec.type) {
      case 'geometry':
        return <GeometryDiagram spec={spec} />;
      case 'solid3d':
        return <Solid3DDiagram spec={spec} />;
      case 'heights':
        return <HeightsDiagram spec={spec} />;
      case 'statistics':
        return <StatisticsDiagram spec={spec} />;
      case 'parabola':
        return <ParabolaDiagram spec={spec} />;
      case 'chart':
        return <ChartDiagram spec={spec} />;
      case 'map-india':
        return <IndiaMapDiagram spec={spec} />;
      case 'science':
        return <ScienceDiagram spec={spec} />;
    }
  };

  return (
    <>
      <figure
        className={`rounded-2xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] ${
          compact ? 'p-3' : 'p-4'
        } shadow-xs`}
      >
        <div className="flex items-center justify-between gap-2 mb-2.5">
          <div className="flex items-center gap-2 min-w-0">
            <span className="inline-flex items-center gap-1 px-2 py-0.5 rounded-full text-[11px] font-semibold bg-[var(--accent-teal)]/10 text-[var(--accent-teal)] shrink-0">
              <Icon className="w-3 h-3" />
              {badge.label}
            </span>
            <h4 className="text-xs font-semibold text-[var(--ink-primary)] truncate">{spec.title}</h4>
          </div>
          <button
            type="button"
            onClick={() => setExpanded(true)}
            className="w-10 h-10 rounded-xl text-[var(--ink-muted)] hover:text-[var(--ink-primary)] hover:bg-[var(--bg-surface-alt)] flex items-center justify-center transition shrink-0 cursor-pointer"
            title="Inspect diagram fullscreen"
            aria-label="Expand diagram"
          >
            <Maximize2 className="w-4 h-4" />
          </button>
        </div>

        {renderInner()}

        {spec.caption && (
          <figcaption className="mt-2.5 text-xs text-[var(--ink-secondary)] leading-relaxed">
            <MathText text={spec.caption} />
          </figcaption>
        )}
      </figure>

      {/* Lightbox Modal */}
      {expanded && (
        <div
          className="fixed inset-0 z-50 flex items-center justify-center bg-black/65 backdrop-blur-xs p-4"
          onClick={() => setExpanded(false)}
        >
          <div
            className="w-full max-w-4xl max-h-[92vh] overflow-y-auto rounded-2xl border border-[var(--border-strong)] bg-[var(--bg-surface)] p-5 shadow-2xl"
            onClick={(e) => e.stopPropagation()}
          >
            <div className="flex items-center justify-between gap-3 mb-3">
              <div>
                <span className="inline-flex items-center gap-1 px-2 py-0.5 rounded-full text-[11px] font-semibold bg-[var(--accent-teal)]/10 text-[var(--accent-teal)] mb-1">
                  <Icon className="w-3 h-3" />
                  {badge.label}
                </span>
                <h3 className="text-base font-serif-editorial font-bold text-[var(--ink-primary)]">
                  {spec.title}
                </h3>
              </div>
              <button
                type="button"
                onClick={() => setExpanded(false)}
                className="p-2 rounded-xl border border-[var(--border-subtle)] text-[var(--ink-secondary)] hover:text-[var(--ink-primary)] cursor-pointer"
                aria-label="Close diagram preview"
              >
                <X className="w-4 h-4" />
              </button>
            </div>
            {renderInner()}
            {spec.caption && (
              <p className="mt-3 text-sm text-[var(--ink-secondary)]">
                <MathText text={spec.caption} />
              </p>
            )}
          </div>
        </div>
      )}
    </>
  );
};
