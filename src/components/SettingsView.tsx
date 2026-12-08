import React, { useEffect, useRef, useState } from 'react';
import { Languages, Moon, Sun, Type, Target, CalendarClock, PenLine, EyeOff, Download, Upload, Trash2, Smartphone, ShieldCheck } from 'lucide-react';
import { useSettings } from '../lib/settings';
import { useProgress } from '../lib/progress';
import { useBook } from '../lib/book';
import { idbKeys, idbDel } from '../lib/idb';
import { fmtNum } from '../data/i18n';

interface BeforeInstallPromptEvent extends Event {
  prompt: () => Promise<void>;
}

const Row: React.FC<{ icon: React.ReactNode; title: string; sub?: string; children: React.ReactNode }> = ({ icon, title, sub, children }) => (
  <div className="flex flex-wrap items-center gap-3 py-4 border-b last:border-b-0 border-[var(--border-subtle)]">
    <div className="w-10 h-10 rounded-xl bg-[var(--bg-surface-alt)] flex items-center justify-center text-[var(--accent-teal)] shrink-0">{icon}</div>
    <div className="flex-1 min-w-[160px]">
      <div className="font-semibold text-[var(--ink-primary)]">{title}</div>
      {sub && <div className="text-xs text-[var(--ink-muted)]">{sub}</div>}
    </div>
    <div className="flex flex-wrap items-center gap-1.5">{children}</div>
  </div>
);

const Seg: React.FC<{ active: boolean; onClick: () => void; children: React.ReactNode }> = ({ active, onClick, children }) => (
  <button
    type="button"
    onClick={onClick}
    className={`h-11 min-w-11 px-3 rounded-xl text-sm font-semibold cursor-pointer transition border ${
      active
        ? 'bg-[var(--accent-teal)] border-[var(--accent-teal)] text-white'
        : 'bg-[var(--bg-surface)] border-[var(--border-strong)] text-[var(--ink-primary)]'
    }`}
  >
    {children}
  </button>
);

export const SettingsView: React.FC = () => {
  const { settings, update, tr } = useSettings();
  const { exportData, importData, resetAll, state } = useProgress();
  const { allQ, allTh } = useBook();
  const n = (v: number | string) => fmtNum(v, settings.lang);
  const fileRef = useRef<HTMLInputElement>(null);
  const [installEvt, setInstallEvt] = useState<BeforeInstallPromptEvent | null>(null);
  const [scratchCount, setScratchCount] = useState(0);

  useEffect(() => {
    const handler = (e: Event) => {
      e.preventDefault();
      setInstallEvt(e as BeforeInstallPromptEvent);
    };
    window.addEventListener('beforeinstallprompt', handler);
    idbKeys().then((k) => setScratchCount(k.filter((x) => x.startsWith('scratch:') || x.startsWith('mock:')).length));
    return () => window.removeEventListener('beforeinstallprompt', handler);
  }, []);

  const doExport = () => {
    const blob = new Blob([exportData()], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `ganit-prakash-progress-${new Date().toISOString().slice(0, 10)}.json`;
    a.click();
    URL.revokeObjectURL(url);
  };

  const doImport = (file: File) => {
    file.text().then((txt) => {
      const ok = importData(txt);
      window.alert(ok ? tr('অগ্রগতি ফিরিয়ে আনা হয়েছে ✓', 'Progress restored ✓') : tr('ফাইলটি সঠিক নয়।', 'That file is not a valid backup.'));
      if (ok) window.location.reload();
    });
  };

  const fontSteps = [0.9, 1, 1.12, 1.25];
  const tracked = Object.keys(state.q).length;

  return (
    <div className="max-w-3xl mx-auto space-y-5 pb-6">
      <h1 className="text-2xl font-bold text-[var(--ink-primary)]">{tr('সেটিংস', 'Settings')}</h1>

      <section className="rounded-2xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] px-5">
        <Row icon={<Languages className="w-5 h-5" />} title={tr('ভাষা', 'Language')}>
          <Seg active={settings.lang === 'bn'} onClick={() => update({ lang: 'bn' })}>
            বাংলা
          </Seg>
          <Seg active={settings.lang === 'en'} onClick={() => update({ lang: 'en' })}>
            English
          </Seg>
        </Row>
        <Row icon={settings.dark ? <Moon className="w-5 h-5" /> : <Sun className="w-5 h-5" />} title={tr('থিম', 'Theme')} sub={tr('রাতে পড়ার জন্য ডার্ক', 'Dark is easier at night')}>
          <Seg active={!settings.dark} onClick={() => update({ dark: false })}>
            {tr('হালকা', 'Light')}
          </Seg>
          <Seg active={settings.dark} onClick={() => update({ dark: true })}>
            {tr('ডার্ক', 'Dark')}
          </Seg>
        </Row>
        <Row icon={<Type className="w-5 h-5" />} title={tr('লেখার আকার', 'Text size')} sub={tr('পুরো অ্যাপের লেখা বড়/ছোট হবে', 'Scales the whole app')}>
          {fontSteps.map((s, i) => (
            <Seg key={s} active={Math.abs(settings.fontScale - s) < 0.01} onClick={() => update({ fontScale: s })}>
              <span style={{ fontSize: 12 + i * 2.5 }}>{settings.lang === 'bn' ? 'অ' : 'A'}</span>
            </Seg>
          ))}
        </Row>
      </section>

      <section className="rounded-2xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] px-5">
        <Row icon={<CalendarClock className="w-5 h-5" />} title={tr('পরীক্ষার তারিখ', 'Exam date')} sub={tr('প্রস্তাবিত: ১২ মার্চ ২০২৭ (গণিত)', 'Proposed: 12 March 2027 (Maths)')}>
          <input
            type="date"
            value={settings.examDate}
            onChange={(e) => e.target.value && update({ examDate: e.target.value })}
            className="h-11 px-3 rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-canvas)] text-[var(--ink-primary)]"
          />
        </Row>
        <Row icon={<Target className="w-5 h-5" />} title={tr('দৈনিক লক্ষ্য', 'Daily goal')} sub={tr('প্রতিদিন কতগুলো প্রশ্ন অনুশীলন', 'Questions to practise per day')}>
          {[10, 20, 30, 50].map((g) => (
            <Seg key={g} active={settings.dailyGoal === g} onClick={() => update({ dailyGoal: g })}>
              {n(g)}
            </Seg>
          ))}
        </Row>
        <Row
          icon={<EyeOff className="w-5 h-5" />}
          title={tr('অনুশীলন মোড', 'Quiz mode')}
          sub={tr('সমাধান লুকানো থাকবে; আগে নিজে করে তারপর দেখবে', 'Solutions stay hidden until you reveal them')}
        >
          <Seg active={settings.quizMode} onClick={() => update({ quizMode: true })}>
            {tr('চালু', 'On')}
          </Seg>
          <Seg active={!settings.quizMode} onClick={() => update({ quizMode: false })}>
            {tr('বন্ধ', 'Off')}
          </Seg>
        </Row>
        <Row
          icon={<PenLine className="w-5 h-5" />}
          title={tr('খাতায় শুধু স্টাইলাস', 'Scratchpad: stylus only')}
          sub={tr('চালু থাকলে আঙুল দিয়ে স্ক্রল, পেন দিয়ে লেখা — হাতের তালু লাগলে দাগ পড়বে না', 'Finger scrolls, pen writes — no palm marks')}
        >
          <Seg active={settings.stylusOnly} onClick={() => update({ stylusOnly: true })}>
            {tr('চালু', 'On')}
          </Seg>
          <Seg active={!settings.stylusOnly} onClick={() => update({ stylusOnly: false })}>
            {tr('বন্ধ', 'Off')}
          </Seg>
        </Row>
      </section>

      <section className="rounded-2xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] px-5">
        <Row
          icon={<Download className="w-5 h-5" />}
          title={tr('অগ্রগতির ব্যাকআপ', 'Back up progress')}
          sub={tr(
            `${n(tracked)}টি প্রশ্নের অগ্রগতি, নোট ও মক টেস্ট এই ট্যাবলেটের ব্রাউজারে আছে — মাঝে মাঝে ব্যাকআপ রাখো।`,
            `${tracked} tracked questions, notes & mock tests live in this browser — back them up now and then.`
          )}
        >
          <Seg active={false} onClick={doExport}>
            {tr('ডাউনলোড', 'Download')}
          </Seg>
          <Seg active={false} onClick={() => fileRef.current?.click()}>
            <span className="inline-flex items-center gap-1">
              <Upload className="w-4 h-4" />
              {tr('ফিরিয়ে আনো', 'Restore')}
            </span>
          </Seg>
          <input
            ref={fileRef}
            type="file"
            accept="application/json,.json"
            className="hidden"
            onChange={(e) => {
              const f = e.target.files?.[0];
              if (f) doImport(f);
              e.target.value = '';
            }}
          />
        </Row>
        <Row icon={<Trash2 className="w-5 h-5" />} title={tr('সব মুছে নতুন করে শুরু', 'Reset everything')} sub={tr(`খাতার পাতা: ${n(scratchCount)}টি`, `Scratchpad pages: ${scratchCount}`)}>
          <button
            type="button"
            onClick={async () => {
              if (!window.confirm(tr('সব অগ্রগতি, নোট ও খাতা মুছে যাবে। নিশ্চিত?', 'All progress, notes and scratchpads will be deleted. Sure?'))) return;
              resetAll();
              const keys = await idbKeys();
              await Promise.all(keys.map((k) => idbDel(k)));
              localStorage.removeItem('gp10-mock-active');
              setScratchCount(0);
            }}
            className="h-11 px-4 rounded-xl border border-[var(--accent-vermilion)] text-[var(--accent-vermilion)] text-sm font-semibold cursor-pointer"
          >
            {tr('মুছে ফেলো', 'Reset')}
          </button>
        </Row>
      </section>

      <section className="rounded-2xl border border-[var(--border-subtle)] bg-[var(--bg-surface)] px-5">
        <Row
          icon={<Smartphone className="w-5 h-5" />}
          title={tr('হোম স্ক্রিনে অ্যাপ হিসেবে রাখো', 'Add to home screen')}
          sub={tr(
            'ব্রাউজারের মেনু (⋮ বা শেয়ার ⬆) → "Add to Home screen" — তাহলে পুরো স্ক্রিনে অ্যাপের মতো খুলবে।',
            'Browser menu (⋮ or Share ⬆) → "Add to Home screen" to open full-screen like an app.'
          )}
        >
          {installEvt && (
            <Seg active onClick={() => installEvt.prompt()}>
              {tr('ইনস্টল', 'Install')}
            </Seg>
          )}
        </Row>
        <Row
          icon={<ShieldCheck className="w-5 h-5" />}
          title={tr('বইয়ের তথ্য', 'About the content')}
          sub={tr(
            `${n(allQ.length)}টি প্রশ্ন ও ${n(allTh.length)}টি উপপাদ্য — পর্ষদের "মিলিয়ে দেখি" উত্তরমালা ও Python দিয়ে যাচাই করা।`,
            `${allQ.length} questions & ${allTh.length} theorems — checked against the official answer key and Python.`
          )}
        >
          <span />
        </Row>
      </section>
    </div>
  );
};
