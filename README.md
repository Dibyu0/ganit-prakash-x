# মাধ্যমিক X · গণিত প্রকাশ (WBBSE Class 10 — All 7 Subjects PYQs 2017–2026 + Complete Ganit Prakash 1.1–26.4)

Tablet-first, **bilingual (`বাংলা` + `English`)** interactive WBBSE Class 10 Madhyamik study platform combining:
1. **All 7 WBBSE Madhyamik Subjects — Complete Solved PYQs (`2017–2026`)**: **63 authentic official board question papers** across **9 board exam years** (`2017, 2018, 2019, 2020, 2022, 2023, 2024, 2025, 2026` — noting `2021` was cancelled due to COVID-19), with **3,821 solved & audited questions** and **200 interactive diagrams & India Map Pointing SVGs**.
2. **Complete *Ganit Prakash* (গণিত প্রকাশ) Mathematics Textbook (`1.1–26.4`)**: **100% of every printed question and sub-part** across all **26 chapters**, **48 Kose Dekhi exercises**, **904 bilingual question cards**, **14 official WBBSE Theorems (উপপাদ্য ৩২–৫০)**, and **472 interactive vector diagrams**, verified against the official `মিলিয়ে দেখি` Answer Key.

## All 7 Subjects Solved PYQ Archive (`2017–2026`)

| Subject | Exam Years (`2017–2026`) | Solved Questions | Interactive Diagrams / Maps |
| --- | --- | ---: | ---: |
| **Mathematics (গণিত)** | 9 / 9 papers | 492 | 88 (Geometry, 3D Solids, Trig, Ogives) |
| **Physical Science (ভৌতবিজ্ঞান ও পরিবেশ)** | 9 / 9 papers | 638 | 68 (Ray Diagrams, Prism, Circuits, Gas Graphs, Electrolysis, Lewis Dot) |
| **Life Science (জীবনবিজ্ঞান ও পরিবেশ)** | 9 / 9 papers | 585 | 26 (Q4.1 Eyeball, Reflex Arc, Neuron, Mitosis, Chromosome, Fern, Fertilization) |
| **History & Environment (ইতিহাস ও পরিবেশ)** | 9 / 9 papers | 549 | 9 (Group B Historical India Map Pointing SVGs) |
| **Geography & Environment (ভূগোল ও পরিবেশ)** | 9 / 9 papers | 594 | 9 (Group F 10-Mark India Map Pointing SVGs — 90 plotted locations) |
| **Bengali — First Language (বাংলা)** | 9 / 9 papers | 567 | Prose, Poetry, Essay, *Sirajuddaula*, *Koni*, Grammar, Translation & Essays |
| **English — Second Language (ইংরেজি)** | 9 / 9 papers | 396 | Seen & Unseen Passages, Grammar & Phrasal Verbs, 27 Full Model Writings |
| **Total PYQ Archive** | **63 / 63 papers** | **3,821** | **200 interactive diagrams & maps** |

## Tablet-First Study Features

- **Instant `বাংলা | EN` Switcher & Smart Language Modes** (plus per-card language flip and Bengali comprehension helpers on English papers).
- **Interactive MCQ Self-Check & Active-Recall Quiz Mode**: Spoiler-safe hiding of solutions, diagram labels (`Hide labels to test`), and map pins until revealed.
- **Pressure-Sensitive Stylus Scratchpad (`খাতা`)**: Palm rejection mode, infinite paper, and per-question IndexedDB ink autosave across all Math textbook and PYQ questions.
- **Spaced-Repetition Revision (Leitner Boxes)**, Bookmarks, Personal Notes, Daily Study Goal & Streak Tracking, and JSON Backup/Restore.
- **Cross-Year Repeated Trends (`বারবার আসা প্রশ্ন ২০১৭–২৬`)** & **Unified Global Search** across all 7 subjects' PYQs + Math textbook.
- **Fast Lazy-Loaded Tablet Bundle**: All 63 PYQ papers are individually code-split (`22–55 KB` gzip per paper) with a lazy-loaded search index, Dark Mode, Font Scaling, and PWA offline support.

## Automated Verification Suite (`0` Errors)

- `python scripts/validate_pyq.py`: **63 / 63** papers, **3,821** questions, **200** diagrams, **918** MCQs aligned (`0` errors)
- `node scripts/verify_katex_pyq.mjs`: **20,738 / 20,738** PYQ KaTeX expressions (`0` errors)
- `python scripts/validate_book.py`: **904 / 904** Math textbook Python math assertions passing (`0` errors)
- `python scripts/validate_bn.py`: **26 / 26** chapters, **904 / 904** Bengali questions, **14 / 14** theorems, **54 / 54** constructions (`0` errors)
- `node scripts/verify_katex_and_diagrams.mjs` + `node scripts/verify_katex_bn.mjs`: **49,268 / 49,268** textbook KaTeX expressions (`0` errors) & **271 / 271** Euclidean diagrams (`0` clipping warnings)
- **Grand Total:** **70,006 / 70,006** strict KaTeX expressions passing with `0` errors.

## Run Locally (`0.0.0.0:5175`)

```bash
npm install
npm run build
npm run preview
```
