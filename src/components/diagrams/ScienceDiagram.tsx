import React, { useState } from 'react';
import { Eye, EyeOff } from 'lucide-react';
import type { ScienceDiagramSpec } from '../../types/book';
import { useSettings } from '../../lib/settings';
import { fmtNum } from '../../data/i18n';

interface Callout {
  id: string;
  px: number;
  py: number;
  lx: number;
  ly: number;
  align?: 'start' | 'end' | 'middle';
  defaultBn: string;
  defaultEn: string;
}

function CalloutLayer({
  callouts,
  spec,
  hideLabels,
  lang,
}: {
  callouts: Callout[];
  spec: ScienceDiagramSpec;
  hideLabels: boolean;
  lang: 'bn' | 'en';
}) {
  const override = new Map((spec.labels ?? []).map((l) => [l.id, l]));
  return (
    <g>
      {callouts.map((c, idx) => {
        const ov = override.get(c.id);
        const text = ov ? (lang === 'bn' ? ov.bn : ov.en) : lang === 'bn' ? c.defaultBn : c.defaultEn;
        const align = c.align ?? (c.lx >= c.px ? 'start' : 'end');
        const num = fmtNum(idx + 1, lang);
        return (
          <g key={c.id}>
            <line x1={c.px} y1={c.py} x2={c.lx} y2={c.ly} stroke="var(--ink-secondary)" strokeWidth="1.15" strokeDasharray="2 2" />
            <circle cx={c.px} cy={c.py} r="3" fill="var(--accent-vermilion)" />
            <text
              x={align === 'start' ? c.lx + 5 : align === 'end' ? c.lx - 5 : c.lx}
              y={c.ly + 4}
              textAnchor={align}
              fontSize="11.5"
              fontWeight="600"
              fill={hideLabels ? 'var(--accent-vermilion)' : 'var(--ink-primary)'}
            >
              {hideLabels ? `(${num}) ?` : `(${num}) ${text}`}
            </text>
          </g>
        );
      })}
    </g>
  );
}

export const ScienceDiagram: React.FC<{ spec: ScienceDiagramSpec }> = ({ spec }) => {
  const { settings, tr } = useSettings();
  const lang = settings.lang;
  const [quizLabels, setQuizLabels] = useState(false);
  const hideLabels = Boolean(spec.concealed) || quizLabels;

  const renderScene = () => {
    switch (spec.scene) {
      case 'human-eye': {
        const callouts: Callout[] = [
          { id: 'cornea', px: 132, py: 145, lx: 85, ly: 76, defaultBn: 'কর্নিয়া', defaultEn: 'Cornea' },
          { id: 'iris', px: 158, py: 112, lx: 85, ly: 112, defaultBn: 'আইরিস', defaultEn: 'Iris' },
          { id: 'pupil', px: 162, py: 145, lx: 85, ly: 148, defaultBn: 'তারারন্ধ্র', defaultEn: 'Pupil' },
          { id: 'lens', px: 185, py: 145, lx: 85, ly: 188, defaultBn: 'লেন্স', defaultEn: 'Lens' },
          { id: 'aqueous', px: 148, py: 168, lx: 85, ly: 224, defaultBn: 'অ্যাকুয়াস হিউমর', defaultEn: 'Aqueous humour' },
          { id: 'sclera', px: 268, py: 66, lx: 382, ly: 60, defaultBn: 'স্ক্লেরা', defaultEn: 'Sclera' },
          { id: 'choroid', px: 295, py: 82, lx: 382, ly: 92, defaultBn: 'কোরয়েড', defaultEn: 'Choroid' },
          { id: 'retina', px: 318, py: 112, lx: 382, ly: 124, defaultBn: 'রেটিনা', defaultEn: 'Retina' },
          { id: 'fovea', px: 325, py: 145, lx: 382, ly: 156, defaultBn: 'পীতবিন্দু (ফোভিয়া)', defaultEn: 'Yellow spot (Fovea)' },
          { id: 'blindspot', px: 324, py: 170, lx: 382, ly: 188, defaultBn: 'অন্ধবিন্দু', defaultEn: 'Blind spot' },
          { id: 'optic-nerve', px: 356, py: 182, lx: 382, ly: 220, defaultBn: 'অপটিক স্নায়ু', defaultEn: 'Optic nerve' },
          { id: 'vitreous', px: 255, py: 168, lx: 255, ly: 262, align: 'middle', defaultBn: 'ভিট্রিয়াস হিউমর', defaultEn: 'Vitreous humour' },
        ];
        return (
          <svg viewBox="0 0 500 280" className="w-full h-auto block">
            {/* Outer Sclera */}
            <path d="M 155 88 A 92 92 0 1 1 155 202 C 122 184 122 106 155 88 Z" fill="#fef3c7" fillOpacity="0.25" stroke="var(--ink-primary)" strokeWidth="2.8" />
            {/* Choroid */}
            <path d="M 164 95 A 84 84 0 1 1 164 195" fill="none" stroke="#92400e" strokeWidth="3.2" />
            {/* Retina */}
            <path d="M 171 101 A 77 77 0 1 1 171 189" fill="#fde68a" fillOpacity="0.28" stroke="#c2412d" strokeWidth="2" />
            {/* Optic nerve exit */}
            <path d="M 326 164 L 368 176 L 364 196 L 319 182" fill="#fed7aa" stroke="var(--ink-primary)" strokeWidth="1.8" />
            {/* Iris & Ciliary body */}
            <path d="M 155 88 L 166 125" stroke="#0f766e" strokeWidth="5.5" strokeLinecap="round" />
            <path d="M 155 202 L 166 165" stroke="#0f766e" strokeWidth="5.5" strokeLinecap="round" />
            {/* Biconvex Lens */}
            <ellipse cx="184" cy="145" rx="14" ry="34" fill="#bae6fd" fillOpacity="0.7" stroke="#0284c7" strokeWidth="2" />
            {/* Suspensory ligaments */}
            <line x1="162" y1="100" x2="184" y2="111" stroke="var(--ink-muted)" strokeWidth="1.2" />
            <line x1="162" y1="190" x2="184" y2="179" stroke="var(--ink-muted)" strokeWidth="1.2" />
            {/* Yellow spot dip */}
            <circle cx="325" cy="145" r="4" fill="#f59e0b" />
            <CalloutLayer callouts={callouts} spec={spec} hideLabels={hideLabels} lang={lang} />
          </svg>
        );
      }

      case 'reflex-arc': {
        const callouts: Callout[] = [
          { id: 'receptor', px: 64, py: 72, lx: 64, ly: 32, align: 'middle', defaultBn: 'গ্রাহক (ত্বক)', defaultEn: 'Receptor (Skin)' },
          { id: 'sensory', px: 165, py: 66, lx: 175, ly: 32, align: 'middle', defaultBn: 'সংজ্ঞাবহ স্নায়ু', defaultEn: 'Sensory neuron' },
          { id: 'ganglion', px: 258, py: 68, lx: 272, ly: 32, align: 'middle', defaultBn: 'পৃষ্ঠীয় মূল গ্যাংগ্লিয়ন', defaultEn: 'Dorsal root ganglion' },
          { id: 'grey-matter', px: 342, py: 136, lx: 432, ly: 78, defaultBn: 'ধূসর বস্তু (সুষুম্নাকাণ্ড)', defaultEn: 'Grey matter (Spinal cord)' },
          { id: 'interneuron', px: 332, py: 144, lx: 432, ly: 145, defaultBn: 'সহযোগী নিউরোন', defaultEn: 'Interneuron' },
          { id: 'motor', px: 215, py: 216, lx: 215, ly: 254, align: 'middle', defaultBn: 'আজ্ঞাবহ স্নায়ু', defaultEn: 'Motor neuron' },
          { id: 'effector', px: 68, py: 216, lx: 68, ly: 254, align: 'middle', defaultBn: 'কারক (পেশি)', defaultEn: 'Effector (Muscle)' },
        ];
        return (
          <svg viewBox="0 0 510 275" className="w-full h-auto block">
            {/* Spinal Cord TS */}
            <ellipse cx="342" cy="142" rx="74" ry="62" fill="#f8fafc" stroke="var(--ink-primary)" strokeWidth="2.2" />
            {/* H-shaped grey matter */}
            <path
              d="M 314 108 C 325 112 329 126 334 134 L 350 134 C 355 126 359 112 370 108 C 378 122 374 136 364 144 C 376 154 380 170 368 178 C 356 174 354 158 348 152 L 336 152 C 330 158 328 174 316 178 C 304 170 308 154 320 144 C 310 136 306 122 314 108 Z"
              fill="#cbd5e1"
              stroke="#475569"
              strokeWidth="1.6"
            />
            {/* Central canal */}
            <circle cx="342" cy="143" r="3" fill="#ffffff" stroke="#475569" strokeWidth="1" />
            {/* Receptor box */}
            <rect x="26" y="56" width="76" height="36" rx="8" fill="#fee2e2" stroke="#c2412d" strokeWidth="1.8" />
            {/* Effector muscle */}
            <path d="M 26 216 Q 66 192 106 216 Q 66 240 26 216 Z" fill="#dcfce7" stroke="#047857" strokeWidth="1.8" />
            {/* Sensory pathway (dorsal) */}
            <path d="M 102 74 C 170 64 230 62 280 78 C 304 86 318 106 326 122" fill="none" stroke="#c2412d" strokeWidth="2.8" />
            {/* Dorsal root ganglion */}
            <ellipse cx="258" cy="70" rx="14" ry="9" fill="#fecaca" stroke="#c2412d" strokeWidth="1.8" />
            {/* Interneuron */}
            <path d="M 326 126 L 332 158" stroke="#7c3aed" strokeWidth="2.8" />
            {/* Motor pathway (ventral) */}
            <path d="M 326 164 C 296 206 238 220 106 216" fill="none" stroke="#047857" strokeWidth="2.8" />
            {/* Direction arrows */}
            <polygon points="186,66 176,61 177,71" fill="#c2412d" />
            <polygon points="186,216 196,211 196,221" fill="#047857" />
            <CalloutLayer callouts={callouts} spec={spec} hideLabels={hideLabels} lang={lang} />
          </svg>
        );
      }

      case 'neuron': {
        const callouts: Callout[] = [
          { id: 'dendron', px: 68, py: 82, lx: 52, ly: 40, align: 'start', defaultBn: 'ডেনড্রন / ডেনড্রাইট', defaultEn: 'Dendron / Dendrite' },
          { id: 'cyton', px: 112, py: 130, lx: 52, ly: 222, align: 'start', defaultBn: 'কোশদেহ (সাইটন)', defaultEn: 'Cell body (Cyton)' },
          { id: 'nucleus', px: 114, py: 136, lx: 158, ly: 52, align: 'middle', defaultBn: 'নিউক্লিয়াস', defaultEn: 'Nucleus' },
          { id: 'axon', px: 238, py: 136, lx: 238, ly: 52, align: 'middle', defaultBn: 'অ্যাক্সন', defaultEn: 'Axon' },
          { id: 'myelin', px: 280, py: 122, lx: 318, ly: 52, align: 'middle', defaultBn: 'মায়েলিন আবরণী', defaultEn: 'Myelin sheath' },
          { id: 'ranvier', px: 256, py: 136, lx: 256, ly: 222, align: 'middle', defaultBn: 'র‍্যানভিয়ারের পর্ব', defaultEn: 'Node of Ranvier' },
          { id: 'schwann', px: 325, py: 122, lx: 375, ly: 222, align: 'middle', defaultBn: 'সোয়ান কোশ', defaultEn: 'Schwann cell' },
          { id: 'terminal', px: 432, py: 122, lx: 446, ly: 66, align: 'end', defaultBn: 'প্রান্তবুরুশ', defaultEn: 'Axon terminal' },
        ];
        return (
          <svg viewBox="0 0 490 250" className="w-full h-auto block">
            {/* Dendrites */}
            <path d="M 92 114 L 58 82 M 72 95 L 50 100 M 90 136 L 44 136 M 92 158 L 58 188 M 74 173 L 48 168 M 112 104 L 106 68 M 112 168 L 104 202" stroke="#0f766e" strokeWidth="2.4" strokeLinecap="round" />
            {/* Cyton star */}
            <path d="M 90 112 Q 112 100 136 116 Q 154 136 136 156 Q 112 172 90 160 Q 78 136 90 112 Z" fill="#ccfbf1" stroke="#0f766e" strokeWidth="2.2" />
            {/* Nucleus */}
            <circle cx="114" cy="136" r="14" fill="#0f766e" fillOpacity="0.28" stroke="#0f766e" strokeWidth="1.8" />
            <circle cx="116" cy="134" r="4.5" fill="#0f766e" />
            {/* Nissl dots */}
            {[[98, 126], [102, 148], [130, 128], [128, 146]].map(([x, y], i) => (
              <circle key={i} cx={x} cy={y} r="2" fill="#0f766e" />
            ))}
            {/* Axon core */}
            <line x1="146" y1="136" x2="405" y2="136" stroke="#0f766e" strokeWidth="4" />
            {/* Myelin segments */}
            {[170, 224, 278, 332].map((x) => (
              <g key={x}>
                <rect x={x} y={120} width="44" height="32" rx="12" fill="#fef3c7" stroke="#b45309" strokeWidth="1.8" />
                <ellipse cx={x + 22} cy={125} rx="5" ry="2.5" fill="#b45309" />
              </g>
            ))}
            {/* Axon terminal branches */}
            <path d="M 405 136 L 438 106 M 405 136 L 446 136 M 405 136 L 438 166 M 422 120 L 444 120 M 422 152 L 444 152" stroke="#0f766e" strokeWidth="2.2" strokeLinecap="round" />
            {[[438, 106], [446, 136], [438, 166], [444, 120], [444, 152]].map(([x, y], i) => (
              <circle key={i} cx={x} cy={y} r="3.5" fill="#c2412d" />
            ))}
            <CalloutLayer callouts={callouts} spec={spec} hideLabels={hideLabels} lang={lang} />
          </svg>
        );
      }

      case 'mitosis-metaphase':
      case 'mitosis-anaphase': {
        const isAnaphase = spec.scene === 'mitosis-anaphase';
        const callouts: Callout[] = isAnaphase
          ? [
              { id: 'centriole', px: 240, py: 36, lx: 380, ly: 36, defaultBn: 'সেন্ট্রিওল ও অ্যাস্ট্রাল রশ্মি', defaultEn: 'Centriole & Aster' },
              { id: 'spindle', px: 192, py: 100, lx: 90, ly: 74, defaultBn: 'বেমতন্তু (স্পিন্ডল)', defaultEn: 'Spindle fibres' },
              { id: 'chromatids', px: 222, py: 94, lx: 380, ly: 96, defaultBn: 'অপত্য ক্রোমোজোম', defaultEn: 'Daughter chromosomes' },
              { id: 'interzonal', px: 240, py: 138, lx: 90, ly: 142, defaultBn: 'ইন্টারজোনাল তন্তু', defaultEn: 'Interzonal fibres' },
              { id: 'pole', px: 240, py: 240, lx: 380, ly: 224, defaultBn: 'মেরু অঞ্চল', defaultEn: 'Polar region' },
            ]
          : [
              { id: 'centriole', px: 240, py: 38, lx: 380, ly: 40, defaultBn: 'সেন্ট্রিওল ও অ্যাস্ট্রাল রশ্মি', defaultEn: 'Centriole & Aster' },
              { id: 'spindle', px: 184, py: 96, lx: 88, ly: 82, defaultBn: 'বেমতন্তু (ক্রোমোজোমাল)', defaultEn: 'Spindle fibres' },
              { id: 'equator', px: 168, py: 138, lx: 88, ly: 142, defaultBn: 'নিরক্ষীয় তল (মেটাফেজ প্লেট)', defaultEn: 'Equatorial plate' },
              { id: 'centromere', px: 256, py: 138, lx: 380, ly: 138, defaultBn: 'সেন্ট্রোমিয়ার', defaultEn: 'Centromere' },
              { id: 'chromatid', px: 286, py: 152, lx: 380, ly: 196, defaultBn: 'সিস্টার ক্রোমাটিড', defaultEn: 'Sister chromatids' },
            ];
        return (
          <svg viewBox="0 0 490 272" className="w-full h-auto block">
            {/* Cell outline */}
            <ellipse cx="240" cy="138" rx="115" ry="116" fill="#f0fdf4" fillOpacity="0.4" stroke="var(--ink-primary)" strokeWidth="2.2" />
            {/* Spindle fibres */}
            {[-60, -30, 0, 30, 60].map((dx) => (
              <path key={dx} d={`M 240 40 Q ${240 + dx * 1.4} 138 240 236`} fill="none" stroke="#94a3b8" strokeWidth="1.2" strokeDasharray="3 2" />
            ))}
            {/* Centrioles & asters */}
            {[40, 236].map((cy) => (
              <g key={cy}>
                <circle cx="240" cy={cy} r="5" fill="#b45309" />
                {[0, 45, 90, 135, 180, 225, 270, 315].map((a) => {
                  const rad = (a * Math.PI) / 180;
                  return <line key={a} x1={240 + Math.cos(rad) * 6} y1={cy + Math.sin(rad) * 6} x2={240 + Math.cos(rad) * 14} y2={cy + Math.sin(rad) * 14} stroke="#b45309" strokeWidth="1.2" />;
                })}
              </g>
            ))}
            {isAnaphase ? (
              <>
                {/* Upper V/J chromatids moving north */}
                {[200, 226, 254, 280].map((x) => (
                  <path key={`u-${x}`} d={`M ${x - 8} 106 L ${x} 86 L ${x + 8} 106`} fill="none" stroke="#c2412d" strokeWidth="3.5" strokeLinecap="round" strokeLinejoin="round" />
                ))}
                {/* Lower V/J chromatids moving south */}
                {[200, 226, 254, 280].map((x) => (
                  <path key={`d-${x}`} d={`M ${x - 8} 170 L ${x} 190 L ${x + 8} 170`} fill="none" stroke="#0f766e" strokeWidth="3.5" strokeLinecap="round" strokeLinejoin="round" />
                ))}
              </>
            ) : (
              <>
                {/* Equatorial dashed line */}
                <line x1="150" y1="138" x2="330" y2="138" stroke="#0f766e" strokeOpacity="0.45" strokeDasharray="4 4" strokeWidth="1.4" />
                {/* 4 X-shaped chromosomes on equatorial plate */}
                {[192, 224, 256, 288].map((x) => (
                  <g key={x}>
                    <path d={`M ${x - 7} 122 Q ${x} 138 ${x - 7} 154`} fill="none" stroke="#c2412d" strokeWidth="3.5" strokeLinecap="round" />
                    <path d={`M ${x + 7} 122 Q ${x} 138 ${x + 7} 154`} fill="none" stroke="#c2412d" strokeWidth="3.5" strokeLinecap="round" />
                    <circle cx={x} cy="138" r="3.5" fill="#f59e0b" stroke="#78350f" strokeWidth="1" />
                  </g>
                ))}
              </>
            )}
            <CalloutLayer callouts={callouts} spec={spec} hideLabels={hideLabels} lang={lang} />
          </svg>
        );
      }

      case 'chromosome': {
        const callouts: Callout[] = [
          { id: 'satellite', px: 238, py: 32, lx: 356, ly: 34, defaultBn: 'স্যাটেলাইট (SAT)', defaultEn: 'Satellite' },
          { id: 'secondary', px: 238, py: 52, lx: 356, ly: 66, defaultBn: 'গৌণ খাঁজ (NOR)', defaultEn: 'Secondary constriction (NOR)' },
          { id: 'chromatid', px: 222, py: 95, lx: 118, ly: 86, defaultBn: 'ক্রোমাটিড', defaultEn: 'Chromatid' },
          { id: 'centromere', px: 238, py: 132, lx: 356, ly: 132, defaultBn: 'সেন্ট্রোমিয়ার (মুখ্য খাঁজ)', defaultEn: 'Centromere (Primary constriction)' },
          { id: 'chromonema', px: 252, py: 180, lx: 118, ly: 176, defaultBn: 'ক্রোমোনিমা', defaultEn: 'Chromonema' },
          { id: 'telomere', px: 238, py: 238, lx: 356, ly: 232, defaultBn: 'টেলোমিয়ার', defaultEn: 'Telomere' },
        ];
        return (
          <svg viewBox="0 0 480 264" className="w-full h-auto block">
            {/* Satellite knob */}
            <ellipse cx="238" cy="30" rx="14" ry="11" fill="#fde68a" stroke="#b45309" strokeWidth="2" />
            {/* Secondary constriction */}
            <rect x="231" y="41" width="14" height="14" rx="4" fill="#fef3c7" stroke="#b45309" strokeWidth="1.5" />
            {/* Upper chromatids */}
            <rect x="218" y="55" width="17" height="72" rx="8" fill="#ccfbf1" stroke="#0f766e" strokeWidth="2" />
            <rect x="241" y="55" width="17" height="72" rx="8" fill="#ccfbf1" stroke="#0f766e" strokeWidth="2" />
            {/* Centromere */}
            <circle cx="238" cy="132" r="10" fill="#c2412d" stroke="#7f1d1d" strokeWidth="1.8" />
            {/* Lower chromatids */}
            <rect x="218" y="140" width="17" height="98" rx="8" fill="#ccfbf1" stroke="#0f766e" strokeWidth="2" />
            <rect x="241" y="140" width="17" height="98" rx="8" fill="#ccfbf1" stroke="#0f766e" strokeWidth="2" />
            {/* Spiral chromonema */}
            <path d="M 226 146 Q 232 156 226 166 Q 220 176 226 186 Q 232 196 226 206 Q 220 216 226 226" fill="none" stroke="#047857" strokeWidth="1.6" />
            <path d="M 250 146 Q 256 156 250 166 Q 244 176 250 186 Q 256 196 250 206 Q 244 216 250 226" fill="none" stroke="#047857" strokeWidth="1.6" />
            <CalloutLayer callouts={callouts} spec={spec} hideLabels={hideLabels} lang={lang} />
          </svg>
        );
      }

      case 'fern-lifecycle': {
        const nodes = [
          { x: 240, y: 38, bn: 'রেণুধর উদ্ভিদ (2n)', en: 'Sporophyte (2n)', fill: '#dcfce7', stroke: '#047857' },
          { x: 405, y: 118, bn: 'মিয়োসিস → রেণু (n)', en: 'Meiosis → Spores (n)', fill: '#fef3c7', stroke: '#b45309' },
          { x: 240, y: 214, bn: 'লিঙ্গধর প্রোথ্যালাস (n)', en: 'Gametophyte Prothallus (n)', fill: '#e0f2fe', stroke: '#0284c7' },
          { x: 75, y: 118, bn: 'নিষেক → জাইগোট (2n)', en: 'Fertilization → Zygote (2n)', fill: '#fee2e2', stroke: '#c2412d' },
        ];
        return (
          <svg viewBox="0 0 480 256" className="w-full h-auto block">
            <line x1="28" y1="126" x2="452" y2="126" stroke="var(--border-strong)" strokeDasharray="5 4" />
            <text x="240" y="114" textAnchor="middle" fontSize="11" fontWeight="700" fill="#047857">{tr('ডিপ্লয়েড দশা (2n)', 'Diploid Phase (2n)')}</text>
            <text x="240" y="144" textAnchor="middle" fontSize="11" fontWeight="700" fill="#0284c7">{tr('হ্যাপ্লয়েড দশা (n)', 'Haploid Phase (n)')}</text>
            {/* Circular arrows */}
            <path d="M 320 46 Q 392 58 404 94" fill="none" stroke="var(--ink-secondary)" strokeWidth="2" markerEnd="url(#arr)" />
            <path d="M 404 146 Q 388 198 328 212" fill="none" stroke="var(--ink-secondary)" strokeWidth="2" markerEnd="url(#arr)" />
            <path d="M 152 212 Q 86 198 76 146" fill="none" stroke="var(--ink-secondary)" strokeWidth="2" markerEnd="url(#arr)" />
            <path d="M 76 94 Q 88 54 156 44" fill="none" stroke="var(--ink-secondary)" strokeWidth="2" markerEnd="url(#arr)" />
            <defs>
              <marker id="arr" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
                <path d="M 0 1 L 8 5 L 0 9 z" fill="var(--ink-secondary)" />
              </marker>
            </defs>
            {nodes.map((nd, i) => (
              <g key={i}>
                <rect x={nd.x - 84} y={nd.y - 20} width="168" height="40" rx="12" fill={nd.fill} stroke={nd.stroke} strokeWidth="2" />
                <text x={nd.x} y={nd.y + 4} textAnchor="middle" fontSize="11.5" fontWeight="700" fill="#0f172a">
                  {hideLabels ? `(${fmtNum(i + 1, lang)}) ?` : lang === 'bn' ? nd.bn : nd.en}
                </text>
              </g>
            ))}
          </svg>
        );
      }

      case 'flower-fertilization': {
        const callouts: Callout[] = [
          { id: 'stigma', px: 226, py: 38, lx: 356, ly: 36, defaultBn: 'গর্ভমুণ্ড ও পরাগরেণু', defaultEn: 'Stigma & Pollen grain' },
          { id: 'tube', px: 236, py: 92, lx: 356, ly: 86, defaultBn: 'পরাগনালী', defaultEn: 'Pollen tube' },
          { id: 'ovary', px: 194, py: 178, lx: 92, ly: 158, defaultBn: 'ডিম্বাশয়', defaultEn: 'Ovary' },
          { id: 'polar', px: 236, py: 184, lx: 356, ly: 158, defaultBn: 'নির্ণীত নিউক্লিয়াস (2n)', defaultEn: 'Secondary / Polar nuclei' },
          { id: 'egg', px: 236, py: 214, lx: 356, ly: 204, defaultBn: 'ডিম্বাণু (n)', defaultEn: 'Egg cell (Ovum)' },
          { id: 'micropyle', px: 236, py: 234, lx: 112, ly: 234, defaultBn: 'ডিম্বকরন্ধ্র (মাইক্রোপাইল)', defaultEn: 'Micropyle' },
        ];
        return (
          <svg viewBox="0 0 480 264" className="w-full h-auto block">
            {/* Carpel / Pistil */}
            <path d="M 206 38 Q 236 22 266 38 Q 252 54 248 64 L 248 134 C 288 152 292 222 236 246 C 180 222 184 152 224 134 L 224 64 Q 220 54 206 38 Z" fill="#fef9c3" fillOpacity="0.45" stroke="#047857" strokeWidth="2.2" />
            {/* Ovule & Embryo sac */}
            <ellipse cx="236" cy="192" rx="32" ry="40" fill="#dcfce7" stroke="#047857" strokeWidth="1.6" />
            <ellipse cx="236" cy="194" rx="20" ry="28" fill="#ffffff" stroke="#0f766e" strokeWidth="1.3" />
            {/* Pollen grain & tube */}
            <circle cx="228" cy="34" r="6" fill="#f59e0b" stroke="#b45309" strokeWidth="1.4" />
            <path d="M 230 40 L 236 124 C 254 148 264 218 236 234 L 236 218" fill="none" stroke="#c2412d" strokeWidth="2.2" />
            {/* Nuclei inside embryo sac */}
            <circle cx="236" cy="184" r="5" fill="#7c3aed" />
            <circle cx="236" cy="212" r="5.5" fill="#c2412d" />
            <circle cx="226" cy="170" r="3" fill="#64748b" />
            <circle cx="236" cy="168" r="3" fill="#64748b" />
            <circle cx="246" cy="170" r="3" fill="#64748b" />
            <CalloutLayer callouts={callouts} spec={spec} hideLabels={hideLabels} lang={lang} />
          </svg>
        );
      }

      case 'convex-lens-ray':
      case 'concave-mirror-ray': {
        const isMirror = spec.scene === 'concave-mirror-ray';
        const v = (spec.variant || '').toLowerCase();
        const isVirtual = v.includes('within') || v.includes('virtual') || v.includes('magnifying');
        return (
          <svg viewBox="0 0 480 230" className="w-full h-auto block">
            {/* Principal axis */}
            <line x1="20" y1="125" x2="460" y2="125" stroke="var(--ink-secondary)" strokeWidth="1.4" />
            {isMirror ? (
              <>
                <path d="M 355 32 Q 382 125 355 218" fill="none" stroke="#0284c7" strokeWidth="3.2" />
                {[44, 64, 84, 104, 124, 144, 164, 184, 204].map((y) => (
                  <line key={y} x1="366" y1={y} x2="375" y2={y - 6} stroke="var(--ink-muted)" strokeWidth="1.2" />
                ))}
                {/* C, F, P */}
                {[['C', 155], ['F', 260], ['P', 368]].map(([lbl, x]) => (
                  <g key={String(lbl)}>
                    <circle cx={Number(x)} cy="125" r="3.2" fill="var(--ink-primary)" />
                    <text x={Number(x)} y="143" textAnchor="middle" fontSize="12" fontWeight="700" fill="var(--ink-primary)">{lbl}</text>
                  </g>
                ))}
                {/* Object beyond C */}
                <line x1="100" y1="125" x2="100" y2="68" stroke="#c2412d" strokeWidth="3" />
                <polygon points="100,62 95,73 105,73" fill="#c2412d" />
                <text x="100" y="54" textAnchor="middle" fontSize="11" fontWeight="700" fill="#c2412d">{tr('বস্তু (AB)', 'Object (AB)')}</text>
                {/* Rays */}
                <line x1="100" y1="68" x2="364" y2="68" stroke="#f59e0b" strokeWidth="1.8" />
                <line x1="364" y1="68" x2="180" y2="186" stroke="#f59e0b" strokeWidth="1.8" />
                <line x1="100" y1="68" x2="361" y2="178" stroke="#0f766e" strokeWidth="1.6" strokeDasharray="4 3" />
                {/* Real inverted image between C and F */}
                <line x1="216" y1="125" x2="216" y2="162" stroke="#047857" strokeWidth="3" />
                <polygon points="216,168 211,157 221,157" fill="#047857" />
                <text x="216" y="186" textAnchor="middle" fontSize="11" fontWeight="700" fill="#047857">
                  {hideLabels ? '?' : tr('সদ ও অবশীর্ষ প্রতিবিম্ব', 'Real, inverted image')}
                </text>
              </>
            ) : (
              <>
                {/* Convex Lens */}
                <path d="M 240 28 Q 262 125 240 222 Q 218 125 240 28 Z" fill="#bae6fd" fillOpacity="0.45" stroke="#0284c7" strokeWidth="2.4" />
                <line x1="240" y1="22" x2="240" y2="226" stroke="#0284c7" strokeOpacity="0.4" strokeDasharray="3 3" />
                {[['2F₁', 80], ['F₁', 160], ['O', 240], ['F₂', 320], ['2F₂', 400]].map(([lbl, x]) => (
                  <g key={String(lbl)}>
                    <circle cx={Number(x)} cy="125" r="3" fill="var(--ink-primary)" />
                    <text x={Number(x)} y="143" textAnchor="middle" fontSize="11.5" fontWeight="700" fill="var(--ink-primary)">{lbl}</text>
                  </g>
                ))}
                {isVirtual ? (
                  <>
                    {/* Object within F1 -> Virtual magnified erect image */}
                    <line x1="196" y1="125" x2="196" y2="85" stroke="#c2412d" strokeWidth="3" />
                    <polygon points="196,80 191,90 201,90" fill="#c2412d" />
                    <line x1="196" y1="85" x2="240" y2="85" stroke="#f59e0b" strokeWidth="1.8" />
                    <line x1="240" y1="85" x2="365" y2="148" stroke="#f59e0b" strokeWidth="1.8" />
                    <line x1="240" y1="85" x2="112" y2="21" stroke="#f59e0b" strokeWidth="1.4" strokeDasharray="4 3" />
                    <line x1="196" y1="85" x2="295" y2="175" stroke="#0f766e" strokeWidth="1.8" />
                    <line x1="196" y1="85" x2="124" y2="20" stroke="#0f766e" strokeWidth="1.4" strokeDasharray="4 3" />
                    <line x1="138" y1="125" x2="138" y2="38" stroke="#047857" strokeWidth="3" strokeDasharray="5 3" />
                    <text x="112" y="18" fontSize="11" fontWeight="700" fill="#047857">
                      {hideLabels ? '?' : tr('অসদ, সমশীর্ষ ও বিবর্ধিত', 'Virtual, erect, magnified')}
                    </text>
                  </>
                ) : (
                  <>
                    {/* Object between F1 and 2F1 -> Real magnified beyond 2F2 */}
                    <line x1="124" y1="125" x2="124" y2="78" stroke="#c2412d" strokeWidth="3" />
                    <polygon points="124,72 119,83 129,83" fill="#c2412d" />
                    <line x1="124" y1="78" x2="240" y2="78" stroke="#f59e0b" strokeWidth="1.8" />
                    <line x1="240" y1="78" x2="432" y2="190" stroke="#f59e0b" strokeWidth="1.8" />
                    <line x1="124" y1="78" x2="432" y2="202" stroke="#0f766e" strokeWidth="1.8" />
                    <line x1="420" y1="125" x2="420" y2="195" stroke="#047857" strokeWidth="3" />
                    <polygon points="420,201 415,190 425,190" fill="#047857" />
                    <text x="395" y="218" textAnchor="middle" fontSize="11" fontWeight="700" fill="#047857">
                      {hideLabels ? '?' : tr('সদ, অবশীর্ষ ও বিবর্ধিত', 'Real, inverted, magnified')}
                    </text>
                  </>
                )}
              </>
            )}
          </svg>
        );
      }

      case 'prism-dispersion': {
        const bands = [
          { y: 102, color: '#dc2626', bn: 'লাল (R)', en: 'Red' },
          { y: 114, color: '#ea580c', bn: 'কমলা (O)', en: 'Orange' },
          { y: 126, color: '#eab308', bn: 'হলুদ (Y)', en: 'Yellow' },
          { y: 138, color: '#16a34a', bn: 'সবুজ (G)', en: 'Green' },
          { y: 150, color: '#2563eb', bn: 'নীল (B)', en: 'Blue' },
          { y: 162, color: '#4f46e5', bn: 'আসমানি (I)', en: 'Indigo' },
          { y: 174, color: '#7c3aed', bn: 'বেগুনি (V)', en: 'Violet' },
        ];
        return (
          <svg viewBox="0 0 480 230" className="w-full h-auto block">
            {/* Glass Prism */}
            <polygon points="220,34 134,196 306,196" fill="#e0f2fe" fillOpacity="0.55" stroke="#0284c7" strokeWidth="2.4" />
            <text x="220" y="26" textAnchor="middle" fontSize="12" fontWeight="700" fill="var(--ink-primary)">A</text>
            {/* White incident ray */}
            <line x1="36" y1="158" x2="176" y2="116" stroke="var(--ink-primary)" strokeWidth="3" />
            <text x="34" y="144" fontSize="11.5" fontWeight="700" fill="var(--ink-primary)">{tr('সাদা আলো', 'White light')}</text>
            {/* Dispersed rays */}
            {bands.map((b, i) => (
              <g key={b.en}>
                <line x1="176" y1="116" x2={256 + i * 2} y2={102 + i * 8} stroke={b.color} strokeWidth="2" />
                <line x1={256 + i * 2} y1={102 + i * 8} x2="392" y2={b.y} stroke={b.color} strokeWidth="2.2" />
                {!hideLabels && (i === 0 || i === 3 || i === 6) && (
                  <text x="398" y={b.y + 4} fontSize="11" fontWeight="700" fill={b.color}>
                    {lang === 'bn' ? b.bn : b.en}
                  </text>
                )}
              </g>
            ))}
            <text x="220" y="216" textAnchor="middle" fontSize="11" fontWeight="600" fill="var(--ink-secondary)">
              {hideLabels ? '?' : tr('চ্যুতিকোণ δ = i₁ + i₂ − A (বেগুনির চ্যুতি সর্বাধিক)', 'Deviation δ = i₁ + i₂ − A (Violet deviates most)')}
            </text>
          </svg>
        );
      }

      case 'ohm-circuit': {
        const isParallel = (spec.variant || '').toLowerCase().includes('parallel');
        return (
          <svg viewBox="0 0 460 220" className="w-full h-auto block">
            {/* Outer loop */}
            <path d="M 76 170 L 76 62 L 150 62 M 310 62 L 384 62 L 384 170 L 258 170 M 214 170 L 76 170" fill="none" stroke="var(--ink-primary)" strokeWidth="2.2" />
            {/* Battery */}
            <line x1="214" y1="154" x2="214" y2="186" stroke="var(--accent-vermilion)" strokeWidth="2.6" />
            <line x1="226" y1="162" x2="226" y2="178" stroke="var(--ink-primary)" strokeWidth="4" />
            <line x1="238" y1="154" x2="238" y2="186" stroke="var(--accent-vermilion)" strokeWidth="2.6" />
            <line x1="250" y1="162" x2="250" y2="178" stroke="var(--ink-primary)" strokeWidth="4" />
            <text x="232" y="204" textAnchor="middle" fontSize="11.5" fontWeight="700" fill="var(--ink-primary)">{tr('তড়িৎকোশ (V)', 'Cell (V)')}</text>
            {/* Ammeter */}
            <circle cx="76" cy="116" r="16" fill="var(--bg-surface)" stroke="#0f766e" strokeWidth="2" />
            <text x="76" y="121" textAnchor="middle" fontSize="13" fontWeight="700" fill="#0f766e">A</text>
            {isParallel ? (
              <>
                <line x1="150" y1="62" x2="150" y2="38" stroke="var(--ink-primary)" strokeWidth="2" />
                <line x1="150" y1="62" x2="150" y2="86" stroke="var(--ink-primary)" strokeWidth="2" />
                <line x1="310" y1="38" x2="310" y2="86" stroke="var(--ink-primary)" strokeWidth="2" />
                <path d="M 150 38 L 180 38 L 188 28 L 200 48 L 212 28 L 224 48 L 236 28 L 248 48 L 256 38 L 310 38" fill="none" stroke="#c2412d" strokeWidth="2.4" />
                <path d="M 150 86 L 180 86 L 188 76 L 200 96 L 212 76 L 224 96 L 236 76 L 248 96 L 256 86 L 310 86" fill="none" stroke="#3730a3" strokeWidth="2.4" />
                <text x="230" y="22" textAnchor="middle" fontSize="11.5" fontWeight="700" fill="#c2412d">R₁</text>
                <text x="230" y="112" textAnchor="middle" fontSize="11.5" fontWeight="700" fill="#3730a3">R₂</text>
                <text x="230" y="136" textAnchor="middle" fontSize="11" fontWeight="600" fill="var(--ink-secondary)">
                  {hideLabels ? '?' : '1/Rₚ = 1/R₁ + 1/R₂'}
                </text>
              </>
            ) : (
              <>
                <path d="M 150 62 L 166 62 L 172 52 L 182 72 L 192 52 L 202 72 L 212 52 L 218 62 L 242 62 L 248 52 L 258 72 L 268 52 L 278 72 L 288 52 L 294 62 L 310 62" fill="none" stroke="#c2412d" strokeWidth="2.4" />
                <text x="192" y="42" textAnchor="middle" fontSize="11.5" fontWeight="700" fill="#c2412d">R₁</text>
                <text x="268" y="42" textAnchor="middle" fontSize="11.5" fontWeight="700" fill="#c2412d">R₂</text>
                {/* Voltmeter across */}
                <path d="M 156 62 L 156 112 L 214 112 M 246 112 L 304 112 L 304 62" fill="none" stroke="#3730a3" strokeWidth="1.6" strokeDasharray="3 2" />
                <circle cx="230" cy="112" r="15" fill="var(--bg-surface)" stroke="#3730a3" strokeWidth="2" />
                <text x="230" y="117" textAnchor="middle" fontSize="13" fontWeight="700" fill="#3730a3">V</text>
                <text x="230" y="142" textAnchor="middle" fontSize="11" fontWeight="600" fill="var(--ink-secondary)">
                  {hideLabels ? '?' : 'Rₛ = R₁ + R₂ · V = I·R'}
                </text>
              </>
            )}
          </svg>
        );
      }

      case 'gas-law-graph': {
        const v = (spec.variant || 'boyle-pv').toLowerCase();
        const isCharles = v.includes('charles');
        const isPvP = v.includes('pvp');
        return (
          <svg viewBox="0 0 420 225" className="w-full h-auto block">
            {/* Axes */}
            <line x1={isCharles ? 160 : 60} y1="185" x2={isCharles ? 160 : 60} y2="24" stroke="var(--ink-primary)" strokeWidth="2" />
            <line x1="40" y1="185" x2="390" y2="185" stroke="var(--ink-primary)" strokeWidth="2" />
            {isCharles ? (
              <>
                {/* V vs t(°C) intersecting -273°C */}
                <line x1="56" y1="185" x2="160" y2="112" stroke="#c2412d" strokeWidth="2.5" strokeDasharray="5 4" />
                <line x1="160" y1="112" x2="345" y2="34" stroke="#c2412d" strokeWidth="2.8" />
                <circle cx="56" cy="185" r="4" fill="#c2412d" />
                <text x="56" y="205" textAnchor="middle" fontSize="11.5" fontWeight="700" fill="#c2412d">{hideLabels ? '?' : '-273°C (0 K)'}</text>
                <text x="160" y="205" textAnchor="middle" fontSize="11" fill="var(--ink-secondary)">0°C</text>
                <text x="372" y="205" textAnchor="end" fontSize="11.5" fontWeight="700" fill="var(--ink-primary)">t (°C) →</text>
                <text x="150" y="34" textAnchor="end" fontSize="11.5" fontWeight="700" fill="var(--ink-primary)">V ↑</text>
                <text x="275" y="102" fontSize="11.5" fontWeight="600" fill="#0f766e">Vₜ = V₀(1 + t/273)</text>
              </>
            ) : isPvP ? (
              <>
                {/* PV vs P straight horizontal line */}
                <line x1="70" y1="92" x2="355" y2="92" stroke="#0f766e" strokeWidth="3" />
                <text x="380" y="204" textAnchor="end" fontSize="12" fontWeight="700" fill="var(--ink-primary)">P →</text>
                <text x="52" y="34" textAnchor="end" fontSize="12" fontWeight="700" fill="var(--ink-primary)">PV ↑</text>
                <text x="220" y="78" textAnchor="middle" fontSize="12" fontWeight="700" fill="#0f766e">{hideLabels ? '?' : 'PV = ধ্রুবক (T স্থির)'}</text>
              </>
            ) : (
              <>
                {/* Boyle P vs V rectangular hyperbola */}
                <path d="M 88 34 Q 112 146 355 168" fill="none" stroke="#c2412d" strokeWidth="3" />
                <path d="M 118 34 Q 146 128 355 148" fill="none" stroke="#0f766e" strokeWidth="2.2" strokeDasharray="5 3" />
                <text x="380" y="204" textAnchor="end" fontSize="12" fontWeight="700" fill="var(--ink-primary)">V →</text>
                <text x="52" y="34" textAnchor="end" fontSize="12" fontWeight="700" fill="var(--ink-primary)">P ↑</text>
                <text x="270" y="96" fontSize="11.5" fontWeight="700" fill="#c2412d">{hideLabels ? '?' : tr('সমপরাবৃত্ত (PV = K)', 'Rectangular hyperbola (PV = K)')}</text>
                <text x="210" y="54" fontSize="11" fontWeight="700" fill="#0f766e">T₂ &gt; T₁</text>
              </>
            )}
          </svg>
        );
      }

      case 'electrolysis': {
        const callouts: Callout[] = [
          { id: 'anode', px: 162, py: 112, lx: 82, ly: 82, defaultBn: 'অ্যানোড (+)', defaultEn: 'Anode (+)' },
          { id: 'cathode', px: 318, py: 112, lx: 398, ly: 82, defaultBn: 'ক্যাথোড (−)', defaultEn: 'Cathode (−)' },
          { id: 'electrolyte', px: 240, py: 174, lx: 240, ly: 232, align: 'middle', defaultBn: 'তড়িৎবিশ্লেষ্য দ্রবণ', defaultEn: 'Electrolyte solution' },
        ];
        return (
          <svg viewBox="0 0 480 248" className="w-full h-auto block">
            {/* Tank */}
            <path d="M 118 78 L 118 202 L 362 202 L 362 78" fill="none" stroke="var(--ink-primary)" strokeWidth="2.6" />
            <rect x="120" y="114" width="240" height="86" fill="#bae6fd" fillOpacity="0.4" />
            {/* Electrodes */}
            <rect x="152" y="72" width="20" height="104" rx="3" fill="#fca5a5" stroke="#c2412d" strokeWidth="2" />
            <rect x="308" y="72" width="20" height="104" rx="3" fill="#a7f3d0" stroke="#047857" strokeWidth="2" />
            {/* Battery & wires */}
            <path d="M 162 72 L 162 34 L 222 34 M 258 34 L 318 34 L 318 72" fill="none" stroke="var(--ink-primary)" strokeWidth="2" />
            <line x1="222" y1="20" x2="222" y2="48" stroke="#c2412d" strokeWidth="2.6" />
            <line x1="234" y1="27" x2="234" y2="41" stroke="var(--ink-primary)" strokeWidth="4" />
            <line x1="246" y1="20" x2="246" y2="48" stroke="#c2412d" strokeWidth="2.6" />
            <line x1="258" y1="27" x2="258" y2="41" stroke="var(--ink-primary)" strokeWidth="4" />
            {/* Ion migration */}
            <text x="240" y="142" textAnchor="middle" fontSize="11.5" fontWeight="700" fill="#c2412d">← {tr('অ্যানায়ন (−)', 'Anions (−)')}</text>
            <text x="240" y="164" textAnchor="middle" fontSize="11.5" fontWeight="700" fill="#047857">{tr('ক্যাটায়ন (+)', 'Cations (+)')} →</text>
            <CalloutLayer callouts={callouts} spec={spec} hideLabels={hideLabels} lang={lang} />
          </svg>
        );
      }

      case 'lewis-dot': {
        const v = (spec.variant || 'nacl').toLowerCase();
        const isIonic = v.includes('nacl') || v.includes('cao') || v.includes('mgcl');
        return (
          <svg viewBox="0 0 460 170" className="w-full h-auto block">
            {isIonic ? (
              <>
                <circle cx="95" cy="85" r="32" fill="#fee2e2" stroke="#c2412d" strokeWidth="2" />
                <text x="95" y="90" textAnchor="middle" fontSize="18" fontWeight="700" fill="#7f1d1d">{v.includes('cao') ? 'Ca' : 'Na'}</text>
                <circle cx="136" cy="85" r="4" fill="#c2412d" />
                <path d="M 142 75 Q 178 44 212 72" fill="none" stroke="#c2412d" strokeWidth="2" strokeDasharray="3 2" />
                <text x="178" y="42" textAnchor="middle" fontSize="11" fontWeight="700" fill="#c2412d">{tr('ইলেকট্রন স্থানান্তর', 'e⁻ transfer')}</text>
                <circle cx="248" cy="85" r="32" fill="#dcfce7" stroke="#047857" strokeWidth="2" />
                <text x="248" y="90" textAnchor="middle" fontSize="18" fontWeight="700" fill="#064e3b">{v.includes('cao') ? 'O' : 'Cl'}</text>
                <text x="368" y="90" textAnchor="middle" fontSize="16" fontWeight="700" fill="var(--ink-primary)">
                  {hideLabels ? '?' : v.includes('cao') ? '[Ca]²⁺ [O]²⁻' : '[Na]⁺ [Cl]⁻'}
                </text>
              </>
            ) : (
              <>
                <circle cx="185" cy="85" r="42" fill="#e0f2fe" fillOpacity="0.45" stroke="#0284c7" strokeWidth="2" />
                <circle cx="245" cy="85" r="42" fill="#ccfbf1" fillOpacity="0.45" stroke="#0f766e" strokeWidth="2" />
                <text x="165" y="90" textAnchor="middle" fontSize="16" fontWeight="700" fill="#0369a1">{v.includes('n2') ? 'N' : v.includes('c2h2') ? 'C' : 'H'}</text>
                <text x="265" y="90" textAnchor="middle" fontSize="16" fontWeight="700" fill="#0f766e">{v.includes('n2') ? 'N' : v.includes('c2h2') ? 'C' : 'O'}</text>
                <circle cx="215" cy="77" r="3.5" fill="#c2412d" />
                <circle cx="215" cy="93" r="3.5" fill="#0f766e" />
                <text x="215" y="150" textAnchor="middle" fontSize="11.5" fontWeight="700" fill="var(--ink-secondary)">
                  {hideLabels ? '?' : tr('সমযোজী ইলেকট্রন জোড় বন্ধন', 'Shared covalent electron pair(s)')}
                </text>
              </>
            )}
          </svg>
        );
      }
    }
  };

  return (
    <div className="space-y-2.5">
      <div className="rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-blueprint)] p-2 overflow-hidden">{renderScene()}</div>
      {!spec.concealed && (
        <div className="flex items-center justify-end">
          <button
            type="button"
            onClick={() => setQuizLabels((v) => !v)}
            className="h-9 px-3 rounded-lg border border-[var(--border-subtle)] bg-[var(--bg-surface-alt)] text-xs font-semibold text-[var(--ink-secondary)] flex items-center gap-1.5 cursor-pointer"
          >
            {quizLabels ? <Eye className="w-3.5 h-3.5 text-[var(--accent-teal)]" /> : <EyeOff className="w-3.5 h-3.5 text-[var(--accent-vermilion)]" />}
            {quizLabels ? tr('চিহ্নিতকরণ দেখাও', 'Show labels') : tr('চিহ্নিতকরণ লুকিয়ে পরীক্ষা দাও', 'Hide labels to test')}
          </button>
        </div>
      )}
    </div>
  );
};
