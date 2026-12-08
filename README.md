# গণিত প্রকাশ X — Ganit Prakash X (WBBSE Class 10 Mathematics 1.1–26.4 · বাংলা + English)

Complete **bilingual (বাংলা + English)** interactive web compendium solving **100% of every single printed question and sub-part** across **all 26 chapters** and **all 48 Kose Dekhi exercises (`1.1` through `26.4`)** of the official 408-page West Bengal Board of Secondary Education (WBBSE) Class 10 Mathematics textbook (*গণিত প্রকাশ — Ganit Prakash*), verified verbatim against the official back-of-book Answer Key (**`মিলিয়ে দেখি`**) and executable Python assertions.

## Full-Book Coverage & Verification

- **Language Support:** Instant **`বাংলা | EN`** toggle (defaulting to authentic WBBSE **বাংলা**), with verbatim Bengali questions, step-by-step solutions, proofs, animated construction procedures, tables, formulas, and exam strategy notes.
- **26 / 26 Chapters** (`অধ্যায় ১` – `২৬`) & **48 / 48 Kose Dekhi Exercises** (`কষে দেখি ১.১` – `২৬.৪`)
- **904 Complete Bilingual Question Cards** covering 100% of every printed textbook question & sub-part (including all word problems, proofs/riders, constructions, mensuration/trig/statistics problems, MCQs, True/False, Fill in Blanks, and 2-mark VSA)
- **14 Official WBBSE Theorems (উপপাদ্য ৩২–৫০)** with complete 5-mark Madhyamik proofs (`প্রদত্ত`, `প্রামাণ্য বিষয়`, `অঙ্কন`, `প্রমাণ`)
- **472 Interactive Vector Diagrams**:
  - **271** Python-computed Euclidean Geometry & Construction figures (`0` viewBox clipping warnings), including **54** animated 5-step **Compass Constructions** (`Ch 11`, `Ch 17`, `Ch 21`)
  - Interactive **3D Mensuration Solids** (`Ch 4`, `Ch 8`, `Ch 12`, `Ch 16`, `Ch 19`) with live 3D tilt slider
  - Complete **Heights & Distances** elevation/depression blueprints for all 31 Chapter 25 cards
  - Interactive **Statistics Ogives** (Less-Than, More-Than, Dual Ogive Median intersections) & **Graphical Mode Histograms** (`Ch 26`)
  - **Quadratic Parabolas** & **Arithmetic Interest/Partnership/Ratio Charts**
- **Automated Verification Suite (0 Errors):**
  - `python scripts/validate_book.py`: **904 / 904** executable Python math assertions passing (`0` errors)
  - `python scripts/validate_bn.py`: **26 / 26** chapters, **904 / 904** Bengali questions, **14 / 14** theorems, **54 / 54** animated Bengali constructions (`0` errors)
  - `node scripts/verify_katex_and_diagrams.mjs` + `node scripts/verify_katex_bn.mjs`: **49,268 / 49,268** strict KaTeX expressions (`23,346` EN + `25,922` BN) passing with `0` errors
- **Multi-Agent Madhyamik Exam Radar:** Every question carries a calibrated `0–100` importance rating, official 90-mark WBBSE blueprint slot (`Q1`–`Q15`), PYQ tags, and exam-trap guidance.

## Run Locally (`0.0.0.0:5175`)

```bash
npm install
npm run build
npm run preview
```
