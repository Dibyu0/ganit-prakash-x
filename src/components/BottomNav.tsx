import React, { useState } from 'react';
import {
  Home,
  BookOpen,
  Brain,
  RotateCcw,
  LayoutGrid,
  Flame,
  Compass,
  Sigma,
  Settings,
  ClipboardCheck,
  FileStack,
  X,
} from 'lucide-react';
import { useSettings } from '../lib/settings';
import { useProgress } from '../lib/progress';
import type { AppView } from '../lib/nav';
import { fmtNum } from '../data/i18n';

export const BottomNav: React.FC<{ view: AppView; go: (v: AppView) => void }> = ({ view, go }) => {
  const { settings, tr } = useSettings();
  const { dueIds } = useProgress();
  const [moreOpen, setMoreOpen] = useState(false);

  const isMore =
    view === 'practice' ||
    view === 'mock' ||
    view === 'radar' ||
    view === 'diagrams' ||
    view === 'vault' ||
    view === 'settings';

  const items: { id: AppView | 'more'; label: string; icon: React.ReactNode; active: boolean; badge?: number }[] = [
    { id: 'home', label: tr('হোম', 'Home'), icon: <Home className="w-6 h-6" />, active: view === 'home' },
    { id: 'pyq', label: tr('PYQ (১৭–২৬)', 'PYQs'), icon: <FileStack className="w-6 h-6" />, active: view === 'pyq' },
    { id: 'chapter', label: tr('গণিত বই', 'Math Book'), icon: <BookOpen className="w-6 h-6" />, active: view === 'chapter' },
    { id: 'revision', label: tr('রিভিশন', 'Revision'), icon: <RotateCcw className="w-6 h-6" />, active: view === 'revision', badge: dueIds.length },
    { id: 'more', label: tr('আরও', 'More'), icon: <LayoutGrid className="w-6 h-6" />, active: isMore },
  ];

  const more: { id: AppView; label: string; icon: React.ReactNode }[] = [
    { id: 'practice', label: tr('ফ্ল্যাশকার্ড অনুশীলন', 'Practice cards'), icon: <Brain className="w-6 h-6 text-[var(--accent-teal)]" /> },
    { id: 'mock', label: tr('মক টেস্ট', 'Mock test'), icon: <ClipboardCheck className="w-6 h-6 text-[var(--accent-vermilion)]" /> },
    { id: 'radar', label: tr('মাধ্যমিক সাজেশন', 'Exam radar'), icon: <Flame className="w-6 h-6 text-[var(--accent-vermilion)]" /> },
    { id: 'vault', label: tr('উপপাদ্য ও সূত্র', 'Theorems & formulas'), icon: <Sigma className="w-6 h-6 text-[var(--accent-gold)]" /> },
    { id: 'diagrams', label: tr('চিত্রশালা', 'Diagram lab'), icon: <Compass className="w-6 h-6 text-[var(--accent-teal)]" /> },
    { id: 'settings', label: tr('সেটিংস', 'Settings'), icon: <Settings className="w-6 h-6 text-[var(--ink-secondary)]" /> },
  ];

  return (
    <>
      <nav className="2xl:hidden fixed bottom-0 inset-x-0 z-40 border-t border-[var(--border-subtle)] bg-[var(--bg-surface)]/95 backdrop-blur-md pb-[env(safe-area-inset-bottom)]">
        <div className="max-w-3xl mx-auto grid grid-cols-5">
          {items.map((it) => (
            <button
              key={it.id}
              type="button"
              onClick={() => (it.id === 'more' ? setMoreOpen(true) : go(it.id))}
              className={`relative h-16 flex flex-col items-center justify-center gap-0.5 text-[11px] font-semibold cursor-pointer transition ${
                it.active ? 'text-[var(--accent-vermilion)]' : 'text-[var(--ink-muted)]'
              }`}
            >
              {it.active && <span className="absolute top-0 h-1 w-10 rounded-b-full bg-[var(--accent-vermilion)]" />}
              {it.icon}
              <span>{it.label}</span>
              {it.badge ? (
                <span className="absolute top-2 left-1/2 ml-2 min-w-5 h-5 px-1 rounded-full bg-[var(--accent-indigo)] text-white text-[10px] font-bold flex items-center justify-center">
                  {fmtNum(Math.min(99, it.badge), settings.lang)}
                </span>
              ) : null}
            </button>
          ))}
        </div>
      </nav>

      {moreOpen && (
        <div className="2xl:hidden fixed inset-0 z-50 bg-black/40 backdrop-blur-[2px] flex items-end" onClick={() => setMoreOpen(false)}>
          <div
            className="w-full rounded-t-3xl bg-[var(--bg-surface)] p-5 pb-[calc(1.25rem+env(safe-area-inset-bottom))] animate-slide-up"
            onClick={(e) => e.stopPropagation()}
          >
            <div className="flex items-center justify-between mb-4">
              <div className="w-10 h-1.5 rounded-full bg-[var(--border-strong)] mx-auto absolute left-1/2 -translate-x-1/2 -mt-2" />
              <h3 className="font-bold text-[var(--ink-primary)]">{tr('আরও', 'More')}</h3>
              <button type="button" onClick={() => setMoreOpen(false)} className="w-10 h-10 rounded-xl bg-[var(--bg-surface-alt)] flex items-center justify-center cursor-pointer" aria-label="Close">
                <X className="w-5 h-5" />
              </button>
            </div>
            <div className="grid grid-cols-3 sm:grid-cols-6 gap-3 max-w-3xl mx-auto">
              {more.map((m) => (
                <button
                  key={m.id}
                  type="button"
                  onClick={() => {
                    setMoreOpen(false);
                    go(m.id);
                  }}
                  className={`rounded-2xl p-4 flex flex-col items-center gap-2 text-center text-xs font-semibold cursor-pointer border transition ${
                    view === m.id ? 'border-[var(--accent-vermilion)] bg-[var(--accent-vermilion)]/8' : 'border-[var(--border-subtle)] bg-[var(--bg-surface-alt)]/50'
                  }`}
                >
                  {m.icon}
                  <span className="text-[var(--ink-primary)]">{m.label}</span>
                </button>
              ))}
            </div>
          </div>
        </div>
      )}
    </>
  );
};
