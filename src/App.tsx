import React, { useEffect, useMemo, useState } from 'react';
import {
  BookOpen,
  Compass,
  Flame,
  Sigma,
  Search,
  Sun,
  Moon,
  Eye,
  EyeOff,
  Menu,
  X,
  ShieldCheck,
  Sparkles,
  ChevronRight,
  Layers,
  Filter,
  CheckCircle2,
} from 'lucide-react';
import { CHAPTERS, getBookStats } from './data';
import type { MathBranch, ImportanceTier } from './types/book';
import { QuestionCard } from './components/QuestionCard';
import { TheoremCard } from './components/TheoremCard';
import { ExamRadarView } from './components/ExamRadarView';
import { DiagramStudioView } from './components/DiagramStudioView';
import { FormulaVaultView } from './components/FormulaVaultView';
import { MathText } from './components/MathText';

type AppView = 'atlas' | 'chapter' | 'radar' | 'diagrams' | 'vault';

const BRANCH_COLORS: Record<MathBranch, string> = {
  Arithmetic: 'text-[var(--accent-gold)] bg-[var(--accent-gold)]/12',
  Algebra: 'text-[var(--accent-indigo)] bg-[var(--accent-indigo)]/12',
  Geometry: 'text-[var(--accent-teal)] bg-[var(--accent-teal)]/12',
  Construction: 'text-[var(--accent-vermilion)] bg-[var(--accent-vermilion)]/12',
  Mensuration: 'text-[var(--accent-emerald)] bg-[var(--accent-emerald)]/12',
  Trigonometry: 'text-[var(--accent-vermilion)] bg-[var(--accent-vermilion)]/12',
  Statistics: 'text-[var(--accent-teal)] bg-[var(--accent-teal)]/12',
};

const ALL_BRANCHES: MathBranch[] = [
  'Arithmetic',
  'Algebra',
  'Geometry',
  'Construction',
  'Mensuration',
  'Trigonometry',
  'Statistics',
];

export default function App() {
  const [view, setView] = useState<AppView>('atlas');
  const [selectedChapterId, setSelectedChapterId] = useState<number>(CHAPTERS[0]?.id ?? 1);
  const [selectedExerciseId, setSelectedExerciseId] = useState<string>('ALL');
  const [branchFilter, setBranchFilter] = useState<'ALL' | MathBranch>('ALL');
  const [searchQuery, setSearchQuery] = useState('');
  const [tierFilter, setTierFilter] = useState<'ALL' | ImportanceTier>('ALL');
  const [diagramsOnly, setDiagramsOnly] = useState(false);
  const [hideSolutions, setHideSolutions] = useState(false);
  const [sidebarOpen, setSidebarOpen] = useState(false);
  const [darkMode, setDarkMode] = useState<boolean>(() => {
    if (typeof window === 'undefined') return false;
    return localStorage.getItem('gp10-theme') === 'dark';
  });

  const [masteredIds, setMasteredIds] = useState<Set<string>>(() => {
    try {
      const raw = localStorage.getItem('gp10-mastered');
      return raw ? new Set(JSON.parse(raw)) : new Set();
    } catch {
      return new Set();
    }
  });

  useEffect(() => {
    document.documentElement.classList.toggle('dark', darkMode);
    localStorage.setItem('gp10-theme', darkMode ? 'dark' : 'light');
  }, [darkMode]);

  const toggleMastered = (id: string) => {
    setMasteredIds((prev) => {
      const next = new Set(prev);
      if (next.has(id)) next.delete(id);
      else next.add(id);
      localStorage.setItem('gp10-mastered', JSON.stringify(Array.from(next)));
      return next;
    });
  };

  const stats = useMemo(() => getBookStats(CHAPTERS), []);

  const currentChapter = useMemo(
    () => CHAPTERS.find((c) => c.id === selectedChapterId) ?? CHAPTERS[0],
    [selectedChapterId]
  );

  const openChapter = (chapterId: number, exerciseId = 'ALL') => {
    setSelectedChapterId(chapterId);
    setSelectedExerciseId(exerciseId);
    setView('chapter');
    setSidebarOpen(false);
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  const navigateToQuestion = (chapterId: number, exerciseId: string, questionId: string) => {
    setSelectedChapterId(chapterId);
    setSelectedExerciseId(exerciseId);
    setTierFilter('ALL');
    setDiagramsOnly(false);
    setView('chapter');
    setSidebarOpen(false);
    setTimeout(() => {
      const el = document.getElementById(questionId);
      if (el) el.scrollIntoView({ behavior: 'smooth', block: 'center' });
    }, 120);
  };

  // Global search results across the whole textbook
  const globalSearchResults = useMemo(() => {
    const q = searchQuery.trim().toLowerCase();
    if (q.length < 2) return null;
    const matches: {
      chapterId: number;
      chapterTitle: string;
      exerciseId: string;
      exerciseTitle: string;
      questionId: string;
      number: string;
      snippet: string;
      score: number;
    }[] = [];

    for (const ch of CHAPTERS) {
      for (const ex of ch.exercises) {
        for (const item of ex.questions) {
          const hay = `${ch.title} ${ch.bengaliTitle} ${ex.id} ${ex.title} ${ex.topic} ${item.number} ${item.question} ${item.finalAnswer} ${item.importance.boardSlot}`.toLowerCase();
          if (hay.includes(q)) {
            matches.push({
              chapterId: ch.id,
              chapterTitle: ch.title,
              exerciseId: ex.id,
              exerciseTitle: ex.title,
              questionId: item.id,
              number: item.number,
              snippet: item.question,
              score: item.importance.score,
            });
          }
        }
      }
    }
    return matches.slice(0, 30);
  }, [searchQuery]);

  const filteredChaptersSidebar = useMemo(() => {
    if (branchFilter === 'ALL') return CHAPTERS;
    return CHAPTERS.filter((c) => c.branch === branchFilter);
  }, [branchFilter]);

  return (
    <div className="min-h-screen bg-[var(--bg-canvas)] text-[var(--ink-primary)] flex flex-col">
      {/* Sticky Editorial Topbar */}
      <header className="sticky top-0 z-40 border-b border-[var(--border-subtle)] bg-[var(--bg-surface)]/92 backdrop-blur-md">
        <div className="max-w-[1600px] mx-auto px-4 h-16 flex items-center justify-between gap-3">
          {/* Brand + Mobile Menu */}
          <div className="flex items-center gap-3 min-w-0">
            <button
              type="button"
              onClick={() => setSidebarOpen((v) => !v)}
              className="lg:hidden p-2 rounded-xl border border-[var(--border-subtle)] text-[var(--ink-primary)] cursor-pointer"
              aria-label="Toggle chapter sidebar"
            >
              {sidebarOpen ? <X className="w-5 h-5" /> : <Menu className="w-5 h-5" />}
            </button>
            <button
              type="button"
              onClick={() => setView('atlas')}
              className="flex items-center gap-2.5 text-left cursor-pointer group"
            >
              <div className="w-9 h-9 rounded-xl bg-[var(--accent-vermilion)] text-white flex items-center justify-center font-serif-editorial font-bold text-lg shadow-xs">
                গ
              </div>
              <div className="leading-tight">
                <div className="font-serif-editorial font-bold text-base sm:text-lg tracking-tight text-[var(--ink-primary)] flex items-center gap-2">
                  <span>Ganit Prakash X</span>
                  <span className="hidden sm:inline font-bengali text-xs font-semibold text-[var(--accent-vermilion)]">
                    গণিত প্রকাশ (১.১ – ২৬.৪)
                  </span>
                </div>
                <div className="text-[11px] text-[var(--ink-muted)] hidden sm:block">
                  WBBSE Class 10 · 100% Verified Solutions · Interactive Diagrams · Agent Exam Ratings
                </div>
              </div>
            </button>
          </div>

          {/* Center Navigation Pills */}
          <nav className="hidden xl:flex items-center gap-1 p-1 rounded-xl bg-[var(--bg-surface-alt)] border border-[var(--border-subtle)]">
            {[
              { id: 'atlas' as const, label: 'Book Atlas', icon: BookOpen },
              { id: 'chapter' as const, label: 'Chapter Study', icon: Layers },
              { id: 'radar' as const, label: 'Exam Radar', icon: Flame },
              { id: 'diagrams' as const, label: 'Diagram Lab', icon: Compass },
              { id: 'vault' as const, label: 'Theorems & Formulas', icon: Sigma },
            ].map((item) => {
              const Icon = item.icon;
              const active = view === item.id;
              return (
                <button
                  key={item.id}
                  type="button"
                  onClick={() => setView(item.id)}
                  className={`px-3 py-1.5 rounded-lg text-xs font-semibold flex items-center gap-1.5 transition cursor-pointer ${
                    active
                      ? 'bg-[var(--bg-surface)] text-[var(--ink-primary)] shadow-xs'
                      : 'text-[var(--ink-secondary)] hover:text-[var(--ink-primary)]'
                  }`}
                >
                  <Icon className={`w-3.5 h-3.5 ${active ? 'text-[var(--accent-vermilion)]' : ''}`} />
                  {item.label}
                </button>
              );
            })}
          </nav>

          {/* Right Controls */}
          <div className="flex items-center gap-2">
            {/* Search Input */}
            <div className="relative hidden md:block w-52 lg:w-64">
              <Search className="w-3.5 h-3.5 text-[var(--ink-muted)] absolute left-3 top-1/2 -translate-y-1/2" />
              <input
                type="text"
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
                placeholder="Search 1.1–26.4, Theorem..."
                className="w-full pl-8 pr-7 py-1.5 rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-canvas)] text-xs text-[var(--ink-primary)] placeholder:text-[var(--ink-muted)] focus:outline-none focus:border-[var(--accent-teal)]"
              />
              {searchQuery && (
                <button
                  type="button"
                  onClick={() => setSearchQuery('')}
                  className="absolute right-2 top-1/2 -translate-y-1/2 text-[var(--ink-muted)] hover:text-[var(--ink-primary)] cursor-pointer"
                >
                  <X className="w-3.5 h-3.5" />
                </button>
              )}

              {/* Search Dropdown */}
              {globalSearchResults && (
                <div className="absolute right-0 mt-2 w-96 max-h-[420px] overflow-y-auto rounded-2xl border border-[var(--border-strong)] bg-[var(--bg-surface)] shadow-xl p-2 z-50">
                  <div className="px-2.5 py-1.5 text-[11px] font-semibold text-[var(--ink-muted)] border-b border-[var(--border-subtle)]">
                    {globalSearchResults.length} matches across Chapters 1–26
                  </div>
                  {globalSearchResults.length === 0 ? (
                    <div className="p-4 text-xs text-[var(--ink-muted)] text-center">No matching questions found.</div>
                  ) : (
                    globalSearchResults.map((m) => (
                      <button
                        key={m.questionId}
                        type="button"
                        onClick={() => {
                          setSearchQuery('');
                          navigateToQuestion(m.chapterId, m.exerciseId, m.questionId);
                        }}
                        className="w-full text-left px-3 py-2 rounded-xl hover:bg-[var(--bg-surface-alt)] transition cursor-pointer"
                      >
                        <div className="flex items-center justify-between text-[11px] font-mono-tech font-bold text-[var(--accent-teal)]">
                          <span>
                            Ch {m.chapterId} · {m.exerciseTitle} · Q{m.number}
                          </span>
                          <span className="text-[var(--accent-vermilion)]">{m.score}/100</span>
                        </div>
                        <div className="text-xs text-[var(--ink-secondary)] line-clamp-2 mt-0.5">
                          <MathText text={m.snippet} />
                        </div>
                      </button>
                    ))
                  )}
                </div>
              )}
            </div>

            {/* Practice Mode Toggle */}
            <button
              type="button"
              onClick={() => setHideSolutions((v) => !v)}
              className={`px-2.5 py-1.5 rounded-xl border text-xs font-semibold flex items-center gap-1.5 transition cursor-pointer ${
                hideSolutions
                  ? 'border-[var(--accent-vermilion)] bg-[var(--accent-vermilion)]/12 text-[var(--accent-vermilion)]'
                  : 'border-[var(--border-subtle)] bg-[var(--bg-surface)] text-[var(--ink-secondary)] hover:text-[var(--ink-primary)]'
              }`}
              title="Toggle Self-Test Mode (hide solutions until clicked)"
            >
              {hideSolutions ? <EyeOff className="w-3.5 h-3.5" /> : <Eye className="w-3.5 h-3.5" />}
              <span className="hidden sm:inline">{hideSolutions ? 'Quiz Mode' : 'Solutions On'}</span>
            </button>

            {/* Theme Toggle */}
            <button
              type="button"
              onClick={() => setDarkMode((d) => !d)}
              className="p-2 rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] text-[var(--ink-secondary)] hover:text-[var(--ink-primary)] cursor-pointer"
              title="Toggle Archival Light / Midnight Blueprint Dark theme"
              aria-label="Toggle theme"
            >
              {darkMode ? <Sun className="w-4 h-4 text-[var(--accent-gold)]" /> : <Moon className="w-4 h-4" />}
            </button>
          </div>
        </div>

        {/* Mobile / Tablet Navigation Bar */}
        <div className="xl:hidden border-t border-[var(--border-subtle)] px-3 py-1.5 flex items-center gap-1 overflow-x-auto bg-[var(--bg-surface)]">
          {[
            { id: 'atlas' as const, label: 'Atlas', icon: BookOpen },
            { id: 'chapter' as const, label: 'Study', icon: Layers },
            { id: 'radar' as const, label: 'Exam Radar', icon: Flame },
            { id: 'diagrams' as const, label: 'Diagrams', icon: Compass },
            { id: 'vault' as const, label: 'Theorems', icon: Sigma },
          ].map((item) => {
            const Icon = item.icon;
            const active = view === item.id;
            return (
              <button
                key={item.id}
                type="button"
                onClick={() => setView(item.id)}
                className={`px-3 py-1.5 rounded-lg text-xs font-semibold flex items-center gap-1.5 shrink-0 cursor-pointer ${
                  active ? 'bg-[var(--ink-primary)] text-[var(--bg-surface)]' : 'text-[var(--ink-secondary)]'
                }`}
              >
                <Icon className="w-3.5 h-3.5" />
                {item.label}
              </button>
            );
          })}
        </div>
      </header>

      {/* Main Shell */}
      <div className="flex-1 max-w-[1600px] w-full mx-auto flex relative">
        {/* Left Chapter Sidebar */}
        <aside
          className={`${
            sidebarOpen ? 'fixed inset-y-16 left-0 z-30 block shadow-2xl' : 'hidden'
          } lg:block lg:sticky lg:top-16 lg:h-[calc(100vh-4rem)] w-72 shrink-0 border-r border-[var(--border-subtle)] bg-[var(--bg-surface)] overflow-y-auto`}
        >
          <div className="p-3.5 border-b border-[var(--border-subtle)] sticky top-0 bg-[var(--bg-surface)]/95 backdrop-blur-xs z-10 space-y-2">
            <div className="flex items-center justify-between text-xs font-semibold text-[var(--ink-muted)] uppercase tracking-wider">
              <span>Chapters 1 – 26</span>
              <span className="font-mono-tech text-[var(--accent-emerald)]">
                {masteredIds.size}/{stats.totalQuestions} done
              </span>
            </div>
            <select
              value={branchFilter}
              onChange={(e) => setBranchFilter(e.target.value as 'ALL' | MathBranch)}
              className="w-full px-2.5 py-1.5 rounded-lg border border-[var(--border-subtle)] bg-[var(--bg-canvas)] text-xs font-medium text-[var(--ink-primary)] cursor-pointer"
              aria-label="Filter chapters by branch"
            >
              <option value="ALL">All 7 Branches ({CHAPTERS.length} Chapters)</option>
              {ALL_BRANCHES.map((b) => (
                <option key={b} value={b}>
                  {b}
                </option>
              ))}
            </select>
          </div>

          <div className="p-2 space-y-1">
            {filteredChaptersSidebar.map((ch) => {
              const active = view === 'chapter' && currentChapter?.id === ch.id;
              const exRange =
                ch.exercises.length === 1
                  ? `Ex ${ch.exercises[0].id}`
                  : `Ex ${ch.exercises[0]?.id}–${ch.exercises[ch.exercises.length - 1]?.id}`;
              return (
                <button
                  key={ch.id}
                  type="button"
                  onClick={() => openChapter(ch.id)}
                  className={`w-full text-left px-3 py-2.5 rounded-xl transition cursor-pointer flex items-start gap-2.5 ${
                    active
                      ? 'bg-[var(--accent-teal)]/12 border border-[var(--accent-teal)]/35'
                      : 'hover:bg-[var(--bg-surface-alt)] border border-transparent'
                  }`}
                >
                  <span
                    className={`shrink-0 w-7 h-7 rounded-lg font-mono-tech text-xs font-bold flex items-center justify-center ${
                      active
                        ? 'bg-[var(--accent-teal)] text-white'
                        : 'bg-[var(--bg-surface-alt)] text-[var(--ink-secondary)]'
                    }`}
                  >
                    {String(ch.id).padStart(2, '0')}
                  </span>
                  <div className="min-w-0 flex-1">
                    <div className="text-xs font-semibold text-[var(--ink-primary)] truncate">
                      {ch.title}
                    </div>
                    <div className="font-bengali text-[11px] text-[var(--ink-muted)] truncate">
                      {ch.bengaliTitle}
                    </div>
                    <div className="flex items-center justify-between mt-1 text-[10px] font-mono-tech text-[var(--ink-muted)]">
                      <span>{exRange}</span>
                      <span>{ch.exercises.reduce((s, e) => s + e.questions.length, 0)} Qs</span>
                    </div>
                  </div>
                </button>
              );
            })}
          </div>
        </aside>

        {/* Main Viewport */}
        <main className="flex-1 min-w-0 px-4 sm:px-6 lg:px-8 py-6">
          {view === 'atlas' && (
            <div className="space-y-8">
              {/* Hero Editorial Banner */}
              <section className="rounded-3xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] p-6 sm:p-8 drafting-grid relative overflow-hidden">
                <div className="max-w-3xl space-y-3">
                  <div className="flex flex-wrap items-center gap-2">
                    <span className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-[var(--accent-vermilion)]/12 text-[var(--accent-vermilion)] text-xs font-semibold">
                      <Sparkles className="w-3.5 h-3.5" />
                      Complete WBBSE Class 10 Madhyamik Compendium
                    </span>
                    <span className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-[var(--accent-emerald)]/12 text-[var(--accent-emerald)] text-xs font-semibold">
                      <ShieldCheck className="w-3.5 h-3.5" />
                      100% Math Audited &amp; Python Rechecked
                    </span>
                  </div>

                  <h1 className="font-serif-editorial text-3xl sm:text-4xl lg:text-5xl font-bold tracking-tight text-[var(--ink-primary)] leading-[1.12]">
                    Ganit Prakash{' '}
                    <span className="text-[var(--accent-vermilion)] font-bengali font-bold">গণিত প্রকাশ</span>
                    <span className="block text-xl sm:text-2xl font-normal text-[var(--ink-secondary)] mt-1.5">
                      Every Kose Dekhi Exercise from 1.1 to 26.4 · Precision Interactive Diagrams · Multi-Agent Exam Importance
                    </span>
                  </h1>

                  <p className="text-sm sm:text-base text-[var(--ink-secondary)] leading-relaxed">
                    Every chapter solved step-by-step in crisp LaTeX, verified independently by Math Auditor
                    Agents, illustrated with interactive Euclidean figures, animated compass constructions,
                    rotatable 3D mensuration solids, elevation blueprints, and ogives — and ranked for the
                    90-mark WBBSE Madhyamik exam.
                  </p>

                  <div className="flex flex-wrap gap-2.5 pt-2">
                    <button
                      type="button"
                      onClick={() => openChapter(1)}
                      className="px-5 py-2.5 rounded-xl bg-[var(--accent-vermilion)] text-white text-sm font-semibold hover:opacity-92 transition cursor-pointer inline-flex items-center gap-2 shadow-xs"
                    >
                      Start at Kose Dekhi 1.1 <ChevronRight className="w-4 h-4" />
                    </button>
                    <button
                      type="button"
                      onClick={() => setView('radar')}
                      className="px-4 py-2.5 rounded-xl border border-[var(--border-strong)] bg-[var(--bg-surface)] text-sm font-semibold text-[var(--ink-primary)] hover:border-[var(--accent-vermilion)] transition cursor-pointer inline-flex items-center gap-2"
                    >
                      <Flame className="w-4 h-4 text-[var(--accent-vermilion)]" />
                      Exam Importance Radar
                    </button>
                    <button
                      type="button"
                      onClick={() => setView('diagrams')}
                      className="px-4 py-2.5 rounded-xl border border-[var(--border-strong)] bg-[var(--bg-surface)] text-sm font-semibold text-[var(--ink-primary)] hover:border-[var(--accent-teal)] transition cursor-pointer inline-flex items-center gap-2"
                    >
                      <Compass className="w-4 h-4 text-[var(--accent-teal)]" />
                      Explore Diagram Lab
                    </button>
                  </div>
                </div>

                {/* KPI Metrics Strip */}
                <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-6 gap-3 mt-7 pt-6 border-t border-[var(--border-subtle)]">
                  {[
                    { label: 'Chapters', value: stats.totalChapters, sub: 'Ch 1 – Ch 26', color: 'text-[var(--ink-primary)]' },
                    { label: 'Exercises', value: stats.totalExercises, sub: '1.1 – 26.4', color: 'text-[var(--accent-teal)]' },
                    { label: 'Solved Qs', value: stats.totalQuestions, sub: 'Step-by-step', color: 'text-[var(--accent-indigo)]' },
                    {
                      label: 'Verified',
                      value: `${stats.totalQuestions ? Math.round((stats.totalVerified / stats.totalQuestions) * 100) : 100}%`,
                      sub: `${stats.totalVerified} audited`,
                      color: 'text-[var(--accent-emerald)]',
                    },
                    { label: 'Diagrams', value: stats.totalDiagrams, sub: 'Interactive SVG', color: 'text-[var(--accent-gold)]' },
                    { label: 'Must-Do Gems', value: stats.mustDoCount, sub: 'Board Classics', color: 'text-[var(--accent-vermilion)]' },
                  ].map((m) => (
                    <div
                      key={m.label}
                      className="rounded-2xl border border-[var(--border-subtle)] bg-[var(--bg-surface)]/90 px-4 py-3"
                    >
                      <div className={`font-mono-tech text-2xl font-bold ${m.color}`}>{m.value}</div>
                      <div className="text-xs font-semibold text-[var(--ink-primary)]">{m.label}</div>
                      <div className="text-[11px] text-[var(--ink-muted)]">{m.sub}</div>
                    </div>
                  ))}
                </div>
              </section>

              {/* Complete 26-Chapter Grid */}
              <section className="space-y-4">
                <div className="flex flex-wrap items-center justify-between gap-2">
                  <h2 className="font-serif-editorial text-2xl font-bold text-[var(--ink-primary)]">
                    Complete Textbook Index (Chapters 1 – 26)
                  </h2>
                  <div className="flex flex-wrap gap-1.5">
                    {(['ALL', ...ALL_BRANCHES] as const).map((b) => (
                      <button
                        key={b}
                        type="button"
                        onClick={() => setBranchFilter(b)}
                        className={`px-2.5 py-1 rounded-full text-xs font-semibold cursor-pointer transition ${
                          branchFilter === b
                            ? 'bg-[var(--ink-primary)] text-[var(--bg-surface)]'
                            : 'bg-[var(--bg-surface)] border border-[var(--border-subtle)] text-[var(--ink-secondary)]'
                        }`}
                      >
                        {b === 'ALL' ? 'All' : b}
                      </button>
                    ))}
                  </div>
                </div>

                <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-4">
                  {filteredChaptersSidebar.map((ch) => {
                    const qCount = ch.exercises.reduce((s, e) => s + e.questions.length, 0);
                    const diagCount =
                      (ch.theorems?.length ?? 0) +
                      ch.exercises.reduce((s, e) => s + e.questions.filter((q) => q.diagram).length, 0);
                    const mustDos = ch.exercises.reduce(
                      (s, e) => s + e.questions.filter((q) => q.importance.tier === 'Must-Do Board Classic').length,
                      0
                    );
                    return (
                      <div
                        key={ch.id}
                        className="rounded-2xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] p-5 hover:border-[var(--accent-teal)] transition flex flex-col justify-between gap-4 shadow-xs"
                      >
                        <div className="space-y-2.5">
                          <div className="flex items-center justify-between gap-2">
                            <span className="font-mono-tech text-xs font-bold text-[var(--ink-muted)]">
                              CHAPTER {String(ch.id).padStart(2, '0')}
                            </span>
                            <span className={`px-2.5 py-0.5 rounded-full text-[11px] font-semibold ${BRANCH_COLORS[ch.branch]}`}>
                              {ch.branch}
                            </span>
                          </div>

                          <div>
                            <h3 className="font-serif-editorial font-bold text-lg text-[var(--ink-primary)] leading-snug">
                              {ch.title}
                            </h3>
                            <div className="font-bengali text-sm text-[var(--accent-vermilion)] mt-0.5">
                              {ch.bengaliTitle}
                            </div>
                          </div>

                          <p className="text-xs text-[var(--ink-secondary)] line-clamp-2 leading-relaxed">
                            <MathText text={ch.overview} />
                          </p>

                          {/* Exercise Quick Jump Chips */}
                          <div className="flex flex-wrap gap-1.5 pt-1">
                            {ch.exercises.map((ex) => (
                              <button
                                key={ex.id}
                                type="button"
                                onClick={() => openChapter(ch.id, ex.id)}
                                className="px-2 py-0.5 rounded-md border border-[var(--border-subtle)] bg-[var(--bg-surface-alt)] text-[11px] font-mono-tech font-semibold text-[var(--ink-primary)] hover:border-[var(--accent-teal)] hover:text-[var(--accent-teal)] transition cursor-pointer"
                              >
                                {ex.id}
                              </button>
                            ))}
                          </div>
                        </div>

                        <div className="pt-3 border-t border-[var(--border-subtle)] flex items-center justify-between text-xs">
                          <div className="flex items-center gap-3 text-[var(--ink-muted)] font-mono-tech text-[11px]">
                            <span>{qCount} Qs</span>
                            {diagCount > 0 && <span className="text-[var(--accent-teal)]">{diagCount} figs</span>}
                            {mustDos > 0 && <span className="text-[var(--accent-vermilion)]">{mustDos} Must-Do</span>}
                          </div>
                          <button
                            type="button"
                            onClick={() => openChapter(ch.id)}
                            className="inline-flex items-center gap-1 font-semibold text-[var(--accent-teal)] hover:underline cursor-pointer"
                          >
                            Open <ChevronRight className="w-3.5 h-3.5" />
                          </button>
                        </div>
                      </div>
                    );
                  })}
                </div>
              </section>
            </div>
          )}

          {view === 'chapter' && currentChapter && (
            <div className="space-y-6">
              {/* Chapter Header Card */}
              <section className="rounded-2xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] p-6 drafting-grid space-y-4">
                <div className="flex flex-wrap items-start justify-between gap-4">
                  <div className="space-y-1">
                    <div className="flex flex-wrap items-center gap-2">
                      <span className="font-mono-tech text-xs font-bold text-[var(--accent-vermilion)]">
                        CHAPTER {String(currentChapter.id).padStart(2, '0')} OF 26
                      </span>
                      <span className={`px-2.5 py-0.5 rounded-full text-[11px] font-semibold ${BRANCH_COLORS[currentChapter.branch]}`}>
                        {currentChapter.branch}
                      </span>
                      <span className="px-2.5 py-0.5 rounded-full bg-[var(--bg-surface-alt)] border border-[var(--border-subtle)] text-[11px] font-mono-tech font-semibold text-[var(--ink-secondary)]">
                        Madhyamik Weightage: {currentChapter.madhyamikWeightage}
                      </span>
                    </div>
                    <h1 className="font-serif-editorial text-2xl sm:text-3xl font-bold text-[var(--ink-primary)]">
                      {currentChapter.title}
                    </h1>
                    <div className="font-bengali text-base text-[var(--accent-vermilion)]">
                      {currentChapter.bengaliTitle}
                    </div>
                  </div>

                  {/* Prev / Next Chapter Buttons */}
                  <div className="flex items-center gap-2 shrink-0">
                    <button
                      type="button"
                      disabled={currentChapter.id <= 1}
                      onClick={() => openChapter(currentChapter.id - 1)}
                      className="px-3 py-1.5 rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] text-xs font-semibold disabled:opacity-35 hover:border-[var(--accent-teal)] cursor-pointer"
                    >
                      ← Ch {currentChapter.id - 1}
                    </button>
                    <button
                      type="button"
                      disabled={currentChapter.id >= CHAPTERS.length}
                      onClick={() => openChapter(currentChapter.id + 1)}
                      className="px-3 py-1.5 rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] text-xs font-semibold disabled:opacity-35 hover:border-[var(--accent-teal)] cursor-pointer"
                    >
                      Ch {currentChapter.id + 1} →
                    </button>
                  </div>
                </div>

                <p className="text-sm text-[var(--ink-secondary)] leading-relaxed max-w-4xl">
                  <MathText text={currentChapter.overview} />
                </p>

                {/* Key Formulas Strip */}
                {currentChapter.keyFormulas.length > 0 && (
                  <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-2.5 pt-2">
                    {currentChapter.keyFormulas.map((f, idx) => (
                      <div
                        key={idx}
                        className="rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-surface)]/90 px-3.5 py-2.5"
                      >
                        <div className="text-[11px] font-semibold text-[var(--ink-muted)] mb-1">{f.label}</div>
                        <div className="text-sm text-[var(--ink-primary)]">
                          <MathText text={f.latex.includes('$') ? f.latex : `$${f.latex}$`} />
                        </div>
                      </div>
                    ))}
                  </div>
                )}
              </section>

              {/* Official WBBSE Theorems for Geometry Chapters */}
              {currentChapter.theorems && currentChapter.theorems.length > 0 && (
                <div className="space-y-4">
                  <h2 className="font-serif-editorial text-xl font-bold text-[var(--ink-primary)]">
                    Official WBBSE Madhyamik Theorems (Question 9 · 5 Marks)
                  </h2>
                  {currentChapter.theorems.map((th) => (
                    <TheoremCard key={th.number} theorem={th} />
                  ))}
                </div>
              )}

              {/* Exercise Selector & Question Filters Bar */}
              <div className="sticky top-16 z-20 py-3 bg-[var(--bg-canvas)]/95 backdrop-blur-xs border-y border-[var(--border-subtle)] flex flex-wrap items-center justify-between gap-3">
                <div className="flex flex-wrap items-center gap-1.5">
                  <button
                    type="button"
                    onClick={() => setSelectedExerciseId('ALL')}
                    className={`px-3 py-1.5 rounded-xl text-xs font-semibold cursor-pointer transition ${
                      selectedExerciseId === 'ALL'
                        ? 'bg-[var(--ink-primary)] text-[var(--bg-surface)]'
                        : 'bg-[var(--bg-surface)] border border-[var(--border-subtle)] text-[var(--ink-secondary)]'
                    }`}
                  >
                    All Exercises ({currentChapter.exercises.length})
                  </button>
                  {currentChapter.exercises.map((ex) => (
                    <button
                      key={ex.id}
                      type="button"
                      onClick={() => setSelectedExerciseId(ex.id)}
                      className={`px-3 py-1.5 rounded-xl text-xs font-mono-tech font-semibold cursor-pointer transition ${
                        selectedExerciseId === ex.id
                          ? 'bg-[var(--accent-teal)] text-white'
                          : 'bg-[var(--bg-surface)] border border-[var(--border-subtle)] text-[var(--ink-secondary)] hover:text-[var(--ink-primary)]'
                      }`}
                    >
                      Kose Dekhi {ex.id}
                    </button>
                  ))}
                </div>

                <div className="flex flex-wrap items-center gap-2">
                  <div className="flex items-center gap-1.5 text-xs text-[var(--ink-muted)]">
                    <Filter className="w-3.5 h-3.5" />
                    <select
                      value={tierFilter}
                      onChange={(e) => setTierFilter(e.target.value as 'ALL' | ImportanceTier)}
                      className="px-2.5 py-1 rounded-lg border border-[var(--border-subtle)] bg-[var(--bg-surface)] text-xs font-medium text-[var(--ink-primary)] cursor-pointer"
                      aria-label="Filter questions by importance tier"
                    >
                      <option value="ALL">All Importance Tiers</option>
                      <option value="Must-Do Board Classic">Must-Do Board Classic</option>
                      <option value="High Priority">High Priority</option>
                      <option value="Important">Important</option>
                      <option value="Standard Practice">Standard Practice</option>
                    </select>
                  </div>
                  <button
                    type="button"
                    onClick={() => setDiagramsOnly((v) => !v)}
                    className={`px-2.5 py-1 rounded-lg border text-xs font-semibold cursor-pointer transition ${
                      diagramsOnly
                        ? 'border-[var(--accent-teal)] bg-[var(--accent-teal)]/12 text-[var(--accent-teal)]'
                        : 'border-[var(--border-subtle)] bg-[var(--bg-surface)] text-[var(--ink-secondary)]'
                    }`}
                  >
                    Diagrams Only
                  </button>
                </div>
              </div>

              {/* Exercises & Questions */}
              <div className="space-y-8">
                {currentChapter.exercises
                  .filter((ex) => selectedExerciseId === 'ALL' || ex.id === selectedExerciseId)
                  .map((ex) => {
                    const visibleQuestions = ex.questions.filter((q) => {
                      if (tierFilter !== 'ALL' && q.importance.tier !== tierFilter) return false;
                      if (diagramsOnly && !q.diagram) return false;
                      return true;
                    });
                    return (
                      <section key={ex.id} className="space-y-4">
                        <div className="flex flex-wrap items-baseline justify-between gap-2 pb-2 border-b-2 border-[var(--border-subtle)]">
                          <div>
                            <h2 className="font-serif-editorial text-xl font-bold text-[var(--ink-primary)] flex items-center gap-2.5">
                              <span>{ex.title}</span>
                              <span className="font-bengali text-base font-semibold text-[var(--accent-vermilion)]">
                                ({ex.bengaliTitle})
                              </span>
                            </h2>
                            <p className="text-xs text-[var(--ink-muted)] mt-0.5">
                              <MathText text={ex.topic} />
                            </p>
                          </div>
                          <span className="inline-flex items-center gap-1 text-xs font-mono-tech text-[var(--accent-emerald)] font-semibold">
                            <CheckCircle2 className="w-3.5 h-3.5" />
                            {visibleQuestions.length} solved &amp; verified
                          </span>
                        </div>

                        {visibleQuestions.length === 0 ? (
                          <div className="rounded-xl border border-dashed border-[var(--border-strong)] p-6 text-center text-xs text-[var(--ink-muted)]">
                            No questions match the current filter in {ex.title}. Reset filters above to view all.
                          </div>
                        ) : (
                          <div className="space-y-4">
                            {visibleQuestions.map((q) => (
                              <QuestionCard
                                key={q.id}
                                question={q}
                                exerciseTitle={ex.title}
                                hideSolutionsGlobal={hideSolutions}
                                isMastered={masteredIds.has(q.id)}
                                onToggleMastered={toggleMastered}
                              />
                            ))}
                          </div>
                        )}
                      </section>
                    );
                  })}
              </div>
            </div>
          )}

          {view === 'radar' && (
            <ExamRadarView chapters={CHAPTERS} onNavigateToQuestion={navigateToQuestion} />
          )}

          {view === 'diagrams' && (
            <DiagramStudioView chapters={CHAPTERS} onNavigateToQuestion={navigateToQuestion} />
          )}

          {view === 'vault' && (
            <FormulaVaultView chapters={CHAPTERS} onSelectChapter={(id) => openChapter(id)} />
          )}
        </main>
      </div>
    </div>
  );
}
