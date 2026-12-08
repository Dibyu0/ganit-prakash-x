import React, { useDeferredValue, useEffect, useMemo, useRef, useState } from 'react';
import { Search, X, BookOpenCheck } from 'lucide-react';
import { useBook } from '../lib/book';
import { usePyq } from '../lib/pyq';
import { useSettings } from '../lib/settings';
import { normalizeSearch } from '../lib/storage';
import { CHAPTERS } from '../data';
import { SUBJECT_MAP } from '../data/subjects';
import type { Nav } from '../lib/nav';
import { fmtNum, UI_TEXT } from '../data/i18n';
import { MathText } from './MathText';

type Scope = 'all' | 'pyq' | 'book';

export const SearchOverlay: React.FC<{ onClose: () => void; nav: Nav }> = ({ onClose, nav }) => {
  const { allQ, allTh } = useBook();
  const { index, ensureIndex } = usePyq();
  const { settings, tr } = useSettings();

  useEffect(() => {
    ensureIndex();
  }, [ensureIndex]);
  const lang = settings.lang;
  const t = UI_TEXT[lang];
  const [query, setQuery] = useState('');
  const [scope, setScope] = useState<Scope>('all');
  const deferred = useDeferredValue(query);
  const inputRef = useRef<HTMLInputElement>(null);

  useEffect(() => {
    inputRef.current?.focus();
    const onKey = (e: KeyboardEvent) => e.key === 'Escape' && onClose();
    window.addEventListener('keydown', onKey);
    const prev = document.body.style.overflow;
    document.body.style.overflow = 'hidden';
    return () => {
      window.removeEventListener('keydown', onKey);
      document.body.style.overflow = prev;
    };
  }, [onClose]);

  const haystack = useMemo(() => {
    const en = new Map<string, string>();
    for (const ch of CHAPTERS) for (const ex of ch.exercises) for (const q of ex.questions) en.set(q.id, `${q.question} ${q.finalAnswer}`);
    return allQ.map((r) => ({
      r,
      text: normalizeSearch(
        `${r.chapter.title} ${r.chapter.bengaliTitle} ${r.exerciseId} ${r.exerciseTitle} q${r.q.number} ${r.q.question} ${r.q.finalAnswer} ${en.get(r.q.id) ?? ''}`
      ),
    }));
  }, [allQ]);

  const pyqHaystack = useMemo(() => {
    return index.map((item) => {
      const subj = SUBJECT_MAP[item.subjectId];
      return {
        item,
        text: normalizeSearch(
          `${subj.nameBn} ${subj.nameEn} ${subj.shortBn} ${subj.shortEn} ${item.year} ${item.qNo} ${item.topicBn} ${item.topicEn} ${item.qSnippetBn} ${item.qSnippetEn} ${item.tags ?? ''}`
        ),
      };
    });
  }, [index]);

  const results = useMemo(() => {
    const q = normalizeSearch(deferred.trim());
    if (q.length < 2) return { qs: [], ths: [], pyqs: [] };
    const terms = q.split(/\s+/).filter(Boolean);
    const qs = scope === 'pyq' ? [] : haystack.filter((h) => terms.every((tm) => h.text.includes(tm))).slice(0, 30);
    const ths =
      scope === 'pyq'
        ? []
        : allTh.filter((th) =>
            terms.every((tm) => normalizeSearch(`theorem ${th.theorem.number} উপপাদ্য ${th.theorem.title} ${th.theorem.statement}`).includes(tm))
          );
    const pyqs = scope === 'book' ? [] : pyqHaystack.filter((h) => terms.every((tm) => h.text.includes(tm))).slice(0, 40);
    return { qs, ths, pyqs };
  }, [deferred, scope, haystack, allTh, pyqHaystack]);

  return (
    <div className="fixed inset-0 z-[60] bg-[var(--bg-canvas)] flex flex-col safe-pad" role="dialog" aria-label="Search">
      <div className="shrink-0 border-b border-[var(--border-subtle)] bg-[var(--bg-surface)] px-4 py-3 space-y-2.5">
        <div className="flex items-center gap-2">
          <Search className="w-5 h-5 text-[var(--ink-muted)]" />
          <input
            ref={inputRef}
            type="search"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder={tr('যেমন: ২০২৫ ভৌতবিজ্ঞান, সিপাহি বিদ্রোহ, চিল্কা, উপপাদ্য ৪১, ১.২…', 'e.g. 2025 physics, revolt, Chilika, theorem 41, 1.2…')}
            className="flex-1 h-12 bg-transparent text-base sm:text-lg text-[var(--ink-primary)] placeholder:text-[var(--ink-muted)] focus:outline-none"
          />
          <button type="button" onClick={onClose} aria-label="Close" className="w-11 h-11 rounded-xl bg-[var(--bg-surface-alt)] flex items-center justify-center cursor-pointer">
            <X className="w-5 h-5" />
          </button>
        </div>
        <div className="flex gap-1.5">
          {(
            [
              { id: 'all', label: tr('সব', 'All') },
              { id: 'pyq', label: tr('PYQ (৭ বিষয়)', 'PYQs (7 Subjects)') },
              { id: 'book', label: tr('গণিত প্রকাশ বই', 'Math Book') },
            ] as const
          ).map((s) => (
            <button
              key={s.id}
              type="button"
              onClick={() => setScope(s.id)}
              className={`h-9 px-3 rounded-lg text-xs font-bold cursor-pointer transition ${
                scope === s.id
                  ? 'bg-[var(--ink-primary)] text-[var(--bg-surface)]'
                  : 'bg-[var(--bg-surface-alt)] text-[var(--ink-secondary)]'
              }`}
            >
              {s.label}
            </button>
          ))}
        </div>
      </div>

      <div className="flex-1 overflow-y-auto overscroll-contain px-4 py-3 space-y-2 max-w-3xl w-full mx-auto">
        {query.trim().length < 2 && (
          <p className="text-sm text-[var(--ink-muted)] text-center pt-10">{tr('অন্তত ২টি অক্ষর লেখো', 'Type at least 2 characters')}</p>
        )}

        {results.pyqs.map(({ item }) => {
          const subj = SUBJECT_MAP[item.subjectId];
          return (
            <button
              key={item.id}
              type="button"
              onClick={() => {
                onClose();
                nav.openPyq(item.subjectId, item.year, item.id);
              }}
              className="w-full text-left rounded-2xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] p-4 cursor-pointer hover:border-[var(--accent-teal)]"
            >
              <div className="flex flex-wrap items-center gap-1.5 text-xs mb-1">
                <span className="px-2 py-0.5 rounded-md font-bold text-white" style={{ backgroundColor: subj.accentColor }}>
                  {lang === 'bn' ? subj.shortBn : subj.shortEn} · {fmtNum(item.year, lang)}
                </span>
                <span className="font-bold text-[var(--ink-secondary)]">
                  {t.qPrefix}
                  {fmtNum(item.qNo, lang)} ({fmtNum(item.marks, lang)}{lang === 'bn' ? ' নম্বর' : 'M'})
                </span>
                <span className="text-[var(--ink-muted)] truncate">{lang === 'bn' ? item.topicBn : item.topicEn}</span>
              </div>
              <div className="text-sm text-[var(--ink-primary)] line-clamp-2">
                <MathText text={lang === 'bn' ? item.qSnippetBn : item.qSnippetEn} />
              </div>
            </button>
          );
        })}

        {results.ths.map((th) => (
          <button
            key={th.theorem.number}
            type="button"
            onClick={() => {
              onClose();
              nav.openTheorem(th.chapter.id, th.theorem.number);
            }}
            className="w-full text-left rounded-2xl border border-[var(--accent-teal)]/40 bg-[var(--accent-teal)]/8 p-4 flex items-center gap-3 cursor-pointer"
          >
            <BookOpenCheck className="w-5 h-5 text-[var(--accent-teal)] shrink-0" />
            <div>
              <div className="text-xs font-bold text-[var(--accent-teal)]">
                {t.theoremBadge} {fmtNum(th.theorem.number, lang)}
              </div>
              <div className="text-sm text-[var(--ink-primary)]">{th.theorem.title}</div>
            </div>
          </button>
        ))}

        {results.qs.map(({ r }) => (
          <button
            key={r.q.id}
            type="button"
            onClick={() => {
              onClose();
              nav.openQuestion(r.chapter.id, r.exerciseId, r.q.id);
            }}
            className="w-full text-left rounded-2xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] p-4 cursor-pointer hover:border-[var(--accent-teal)]"
          >
            <div className="text-xs font-bold text-[var(--accent-teal)] mb-1">
              {r.exerciseTitle} · {t.qPrefix}
              {fmtNum(r.q.number, lang)}
            </div>
            <div className="text-sm text-[var(--ink-primary)] line-clamp-2">
              <MathText text={r.q.question} />
            </div>
          </button>
        ))}

        {query.trim().length >= 2 && results.qs.length === 0 && results.ths.length === 0 && results.pyqs.length === 0 && (
          <p className="text-sm text-[var(--ink-muted)] text-center pt-10">{tr('কিছু পাওয়া যায়নি', 'No results')}</p>
        )}
      </div>
    </div>
  );
};
