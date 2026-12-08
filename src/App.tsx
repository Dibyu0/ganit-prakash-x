import React, { useCallback, useEffect, useMemo, useState } from 'react';
import {
  Search,
  Sun,
  Moon,
  Settings as SettingsIcon,
  X,
  Home,
  BookOpen,
  Brain,
  ClipboardCheck,
  RotateCcw,
  Flame,
  Sigma,
  Compass,
  FileStack,
} from 'lucide-react';
import { SettingsProvider, useSettings } from './lib/settings';
import { ProgressProvider } from './lib/progress';
import { BookProvider, useBook } from './lib/book';
import { PyqProvider } from './lib/pyq';
import { readJSON, writeJSON } from './lib/storage';
import type { AppView, DeckSpec, Nav } from './lib/nav';
import type { PyqYear, SubjectId } from './types/pyq';
import { HomeView } from './components/HomeView';
import { PyqView } from './components/PyqView';
import { ChapterView, THEOREMS_TAB } from './components/ChapterView';
import { ChapterList } from './components/ChapterList';
import { PracticeView } from './components/PracticeView';
import { MockTestView } from './components/MockTestView';
import { RevisionView } from './components/RevisionView';
import { SettingsView } from './components/SettingsView';
import { SearchOverlay } from './components/SearchOverlay';
import { BottomNav } from './components/BottomNav';
import { ExamRadarView } from './components/ExamRadarView';
import { DiagramStudioView } from './components/DiagramStudioView';
import { FormulaVaultView } from './components/FormulaVaultView';

interface UiState {
  view: AppView;
  chapterId: number;
  exerciseId: string;
  pyqSubject: SubjectId;
  pyqYear: PyqYear;
}

const UI_KEY = 'gp10-ui';

function Shell() {
  const { settings, update, tr } = useSettings();
  const { chapters } = useBook();
  const lang = settings.lang;

  const [ui, setUi] = useState<UiState>(() => {
    const saved = readJSON<Partial<UiState>>(UI_KEY, {});
    return {
      view: saved.view ?? 'home',
      chapterId: saved.chapterId ?? 1,
      exerciseId: saved.exerciseId ?? '1.1',
      pyqSubject: saved.pyqSubject ?? 'physical-science',
      pyqYear: saved.pyqYear ?? 2026,
    };
  });
  const [target, setTarget] = useState<string | null>(null);
  const [pendingDeck, setPendingDeck] = useState<DeckSpec | 'formulas' | null>(null);
  const [searchOpen, setSearchOpen] = useState(false);
  const [pickerOpen, setPickerOpen] = useState(false);

  useEffect(() => writeJSON(UI_KEY, ui), [ui]);

  // "/" opens search on tablets with keyboards
  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      const tag = (e.target as HTMLElement)?.tagName;
      if (e.key === '/' && tag !== 'INPUT' && tag !== 'TEXTAREA') {
        e.preventDefault();
        setSearchOpen(true);
      }
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, []);

  const firstExercise = useCallback(
    (chapterId: number) => chapters.find((c) => c.id === chapterId)?.exercises[0]?.id ?? 'ALL',
    [chapters]
  );

  const nav: Nav = useMemo(
    () => ({
      go: (view) => {
        setUi((u) => ({ ...u, view }));
        setPickerOpen(false);
        window.scrollTo({ top: 0 });
      },
      openChapter: (chapterId, exerciseId) => {
        setUi((u) => ({ ...u, view: 'chapter', chapterId, exerciseId: exerciseId ?? firstExercise(chapterId) }));
        setPickerOpen(false);
        window.scrollTo({ top: 0 });
      },
      openQuestion: (chapterId, exerciseId, questionId) => {
        setUi((u) => ({ ...u, view: 'chapter', chapterId, exerciseId }));
        setTarget(questionId);
        setPickerOpen(false);
      },
      openTheorem: (chapterId, num) => {
        setUi((u) => ({ ...u, view: 'chapter', chapterId, exerciseId: THEOREMS_TAB }));
        setTarget(`theorem-${num}`);
        setPickerOpen(false);
      },
      openPyq: (subjectId, year, questionId) => {
        setUi((u) => ({
          ...u,
          view: 'pyq',
          pyqSubject: subjectId ?? u.pyqSubject,
          pyqYear: year ?? u.pyqYear,
        }));
        if (questionId) setTarget(questionId);
        else window.scrollTo({ top: 0 });
        setPickerOpen(false);
      },
      startPractice: (deck) => {
        setPendingDeck(deck);
        setUi((u) => ({ ...u, view: 'practice' }));
        window.scrollTo({ top: 0 });
      },
    }),
    [firstExercise]
  );

  const clearTarget = useCallback(() => setTarget(null), []);
  const consumeDeck = useCallback(() => setPendingDeck(null), []);
  const closeSearch = useCallback(() => setSearchOpen(false), []);

  const desktopNav: { id: AppView; label: string; icon: React.ReactNode }[] = [
    { id: 'home', label: tr('হোম', 'Home'), icon: <Home className="w-4 h-4" /> },
    { id: 'pyq', label: tr('PYQ (১৭–২৬)', 'PYQs 17–26'), icon: <FileStack className="w-4 h-4" /> },
    { id: 'chapter', label: tr('গণিত বই', 'Math Book'), icon: <BookOpen className="w-4 h-4" /> },
    { id: 'practice', label: tr('অনুশীলন', 'Practice'), icon: <Brain className="w-4 h-4" /> },
    { id: 'mock', label: tr('মক টেস্ট', 'Mock'), icon: <ClipboardCheck className="w-4 h-4" /> },
    { id: 'revision', label: tr('রিভিশন', 'Revision'), icon: <RotateCcw className="w-4 h-4" /> },
    { id: 'radar', label: tr('সাজেশন', 'Radar'), icon: <Flame className="w-4 h-4" /> },
    { id: 'vault', label: tr('সূত্র', 'Formulas'), icon: <Sigma className="w-4 h-4" /> },
    { id: 'diagrams', label: tr('চিত্র', 'Diagrams'), icon: <Compass className="w-4 h-4" /> },
  ];

  const showSidebar = ui.view === 'chapter';

  return (
    <div className={`min-h-screen bg-[var(--bg-canvas)] text-[var(--ink-primary)] flex flex-col ${lang === 'bn' ? 'font-bengali' : ''}`}>
      {/* Header */}
      <header className="sticky top-0 z-40 border-b border-[var(--border-subtle)] bg-[var(--bg-surface)]/92 backdrop-blur-md pt-[env(safe-area-inset-top)]">
        <div className="max-w-[1600px] mx-auto px-3 sm:px-4 h-16 flex items-center gap-2">
          <button type="button" onClick={() => nav.go('home')} className="flex items-center gap-2.5 text-left cursor-pointer shrink-0">
            <div className="w-10 h-10 rounded-xl bg-[var(--accent-vermilion)] text-white flex items-center justify-center font-bengali font-bold text-lg shadow-xs">
              ম
            </div>
            <div className="leading-tight hidden sm:block">
              <div className="font-bold text-base font-bengali text-[var(--accent-vermilion)]">
                {tr('মাধ্যমিক X · গণিত প্রকাশ', 'Madhyamik X · Ganit Prakash')}
              </div>
              <div className="text-[11px] text-[var(--ink-muted)]">
                {tr('৭ বিষয় PYQ (২০১৭–২৬) + সম্পূর্ণ গণিত বই', '7 Subjects PYQs (2017–26) + Full Math Book')}
              </div>
            </div>
          </button>

          <nav className="hidden 2xl:flex items-center gap-0.5 p-1 rounded-xl bg-[var(--bg-surface-alt)] border border-[var(--border-subtle)] mx-auto shrink-0">
            {desktopNav.map((item) => {
              const active = ui.view === item.id;
              return (
                <button
                  key={item.id}
                  type="button"
                  onClick={() => nav.go(item.id)}
                  className={`h-9 px-2.5 rounded-lg text-xs font-semibold flex items-center gap-1.5 whitespace-nowrap shrink-0 transition cursor-pointer ${
                    active ? 'bg-[var(--bg-surface)] text-[var(--ink-primary)] shadow-xs' : 'text-[var(--ink-secondary)] hover:text-[var(--ink-primary)]'
                  }`}
                >
                  <span className={active ? 'text-[var(--accent-vermilion)]' : ''}>{item.icon}</span>
                  {item.label}
                </button>
              );
            })}
          </nav>

          <div className="flex items-center gap-1.5 ml-auto 2xl:ml-0 shrink-0">
            <button
              type="button"
              onClick={() => setSearchOpen(true)}
              className="h-11 md:w-52 px-3 rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-canvas)] text-sm text-[var(--ink-muted)] flex items-center gap-2 cursor-pointer"
              aria-label={tr('খোঁজো', 'Search')}
            >
              <Search className="w-4 h-4 shrink-0" />
              <span className="hidden md:inline truncate">{tr('৭ বিষয় PYQ বা গণিত খোঁজো…', 'Search PYQs or Math…')}</span>
            </button>
            <div className="inline-flex items-center rounded-xl border border-[var(--border-strong)] bg-[var(--bg-surface-alt)] p-0.5" role="group" aria-label="Language">
              <button
                type="button"
                onClick={() => update({ lang: 'bn' })}
                className={`h-10 min-w-11 px-3 rounded-lg text-xs font-bengali font-bold cursor-pointer ${lang === 'bn' ? 'bg-[var(--accent-vermilion)] text-white' : 'text-[var(--ink-secondary)]'}`}
              >
                বাংলা
              </button>
              <button
                type="button"
                onClick={() => update({ lang: 'en' })}
                className={`h-10 min-w-11 px-3 rounded-lg text-xs font-semibold cursor-pointer ${lang === 'en' ? 'bg-[var(--accent-teal)] text-white' : 'text-[var(--ink-secondary)]'}`}
              >
                EN
              </button>
            </div>
            <button
              type="button"
              onClick={() => update({ dark: !settings.dark })}
              className="w-11 h-11 rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] text-[var(--ink-secondary)] flex items-center justify-center cursor-pointer"
              aria-label="Theme"
            >
              {settings.dark ? <Sun className="w-5 h-5 text-[var(--accent-gold)]" /> : <Moon className="w-5 h-5" />}
            </button>
            <button
              type="button"
              onClick={() => nav.go('settings')}
              className="hidden 2xl:flex w-11 h-11 rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] text-[var(--ink-secondary)] items-center justify-center cursor-pointer"
              aria-label="Settings"
            >
              <SettingsIcon className="w-5 h-5" />
            </button>
          </div>
        </div>
      </header>

      <div className="flex-1 max-w-[1600px] w-full mx-auto flex">
        {showSidebar && (
          <aside className="hidden lg:block sticky top-16 h-[calc(100vh-4rem)] w-72 shrink-0 border-r border-[var(--border-subtle)] bg-[var(--bg-surface)] overflow-y-auto pb-28 2xl:pb-6">
            <ChapterList activeId={ui.chapterId} onPick={(id) => nav.openChapter(id)} />
          </aside>
        )}

        <main className="flex-1 min-w-0 px-4 sm:px-6 lg:px-8 py-5 pb-28 2xl:pb-10">
          {ui.view === 'home' && <HomeView nav={nav} />}
          {ui.view === 'pyq' && (
            <PyqView
              subjectId={ui.pyqSubject}
              year={ui.pyqYear}
              targetId={target}
              clearTarget={clearTarget}
              onSelectSubject={(pyqSubject) => setUi((u) => ({ ...u, pyqSubject }))}
              onSelectYear={(pyqYear) => setUi((u) => ({ ...u, pyqYear }))}
              nav={nav}
            />
          )}
          {ui.view === 'chapter' && (
            <ChapterView
              chapterId={ui.chapterId}
              exerciseId={ui.exerciseId}
              setExerciseId={(id) => setUi((u) => ({ ...u, exerciseId: id }))}
              targetId={target}
              clearTarget={clearTarget}
              nav={nav}
              onOpenPicker={() => setPickerOpen(true)}
            />
          )}
          {ui.view === 'practice' && <PracticeView nav={nav} deck={pendingDeck} onDeckConsumed={consumeDeck} />}
          {ui.view === 'mock' && <MockTestView nav={nav} />}
          {ui.view === 'revision' && <RevisionView nav={nav} />}
          {ui.view === 'settings' && <SettingsView />}
          {ui.view === 'radar' && <ExamRadarView chapters={chapters} lang={lang} onNavigateToQuestion={nav.openQuestion} />}
          {ui.view === 'diagrams' && <DiagramStudioView chapters={chapters} lang={lang} onNavigateToQuestion={nav.openQuestion} />}
          {ui.view === 'vault' && <FormulaVaultView chapters={chapters} lang={lang} onSelectChapter={(id) => nav.openChapter(id)} />}
        </main>
      </div>

      <BottomNav view={ui.view} go={nav.go} />

      {/* Chapter drawer for tablets / phones */}
      {pickerOpen && (
        <div className="lg:hidden fixed inset-0 z-50 bg-black/40 backdrop-blur-[2px]" onClick={() => setPickerOpen(false)}>
          <div
            className="absolute inset-y-0 left-0 w-[min(88vw,380px)] bg-[var(--bg-surface)] shadow-2xl overflow-y-auto overscroll-contain animate-slide-right pt-[env(safe-area-inset-top)]"
            onClick={(e) => e.stopPropagation()}
          >
            <div className="sticky top-0 bg-[var(--bg-surface)] border-b border-[var(--border-subtle)] px-4 h-14 flex items-center justify-between z-10">
              <span className="font-bold text-[var(--ink-primary)]">{tr('অধ্যায় বেছে নাও', 'Pick a chapter')}</span>
              <button type="button" onClick={() => setPickerOpen(false)} className="w-10 h-10 rounded-xl bg-[var(--bg-surface-alt)] flex items-center justify-center cursor-pointer" aria-label="Close">
                <X className="w-5 h-5" />
              </button>
            </div>
            <ChapterList activeId={ui.chapterId} onPick={(id) => nav.openChapter(id)} />
          </div>
        </div>
      )}

      {searchOpen && <SearchOverlay onClose={closeSearch} nav={nav} />}
    </div>
  );
}

export default function App() {
  return (
    <SettingsProvider>
      <ProgressProvider>
        <BookProvider>
          <PyqProvider>
            <Shell />
          </PyqProvider>
        </BookProvider>
      </ProgressProvider>
    </SettingsProvider>
  );
}
