import React, { createContext, useCallback, useContext, useEffect, useMemo, useState } from 'react';
import type { Language } from '../types/i18n';
import { readJSON, writeJSON } from './storage';

export interface Settings {
  lang: Language;
  dark: boolean;
  fontScale: number; // 0.9 – 1.3
  dailyGoal: number; // questions reviewed per day
  examDate: string; // YYYY-MM-DD
  stylusOnly: boolean; // scratchpad ignores finger touches (palm rejection)
  quizMode: boolean; // hide solutions until revealed
}

const KEY = 'gp10-settings';

function initialSettings(): Settings {
  const legacyLang = (() => {
    try {
      return localStorage.getItem('gp10-lang');
    } catch {
      return null;
    }
  })();
  const legacyDark = (() => {
    try {
      return localStorage.getItem('gp10-theme') === 'dark';
    } catch {
      return false;
    }
  })();
  const defaults: Settings = {
    lang: legacyLang === 'en' ? 'en' : 'bn',
    dark: legacyDark,
    fontScale: 1,
    dailyGoal: 20,
    examDate: '2027-03-12',
    stylusOnly: false,
    quizMode: false,
  };
  return { ...defaults, ...readJSON<Partial<Settings>>(KEY, {}) };
}

interface SettingsCtx {
  settings: Settings;
  update: (patch: Partial<Settings>) => void;
  /** Pick the Bengali or English string for the current language */
  tr: (bn: string, en: string) => string;
}

const Ctx = createContext<SettingsCtx | null>(null);

export const SettingsProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [settings, setSettings] = useState<Settings>(initialSettings);

  useEffect(() => {
    writeJSON(KEY, settings);
    const root = document.documentElement;
    root.classList.toggle('dark', settings.dark);
    root.lang = settings.lang;
    root.style.fontSize = `${Math.round(16 * settings.fontScale * 10) / 10}px`;
    const meta = document.querySelector('meta[name="theme-color"]');
    if (meta) meta.setAttribute('content', settings.dark ? '#0b1118' : '#faf7f2');
  }, [settings]);

  const update = useCallback((patch: Partial<Settings>) => {
    setSettings((prev) => ({ ...prev, ...patch }));
  }, []);

  const tr = useCallback((bn: string, en: string) => (settings.lang === 'bn' ? bn : en), [settings.lang]);

  const value = useMemo(() => ({ settings, update, tr }), [settings, update, tr]);
  return <Ctx.Provider value={value}>{children}</Ctx.Provider>;
};

export function useSettings(): SettingsCtx {
  const ctx = useContext(Ctx);
  if (!ctx) throw new Error('useSettings must be used inside SettingsProvider');
  return ctx;
}
