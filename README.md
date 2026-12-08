# Ganit Prakash X — গণিত প্রকাশ (WBBSE Class 10 Mathematics 1.1–26.4)

Complete, 2-stage audited interactive web compendium covering **all 26 chapters** and **all 48 Kose Dekhi exercises (`1.1` through `26.4`)** of the official West Bengal Board of Secondary Education (WBBSE) Class 10 Mathematics textbook (*Ganit Prakash*), built with React 19, TypeScript, Tailwind CSS v4, KaTeX, and a custom precision SVG diagram engine.

## Coverage & Verification Highlights

- **26 / 26 Chapters** (`Ch 1` – `Ch 26`) & **48 / 48 Kose Dekhi Exercises** (`1.1` – `26.4`)
- **497 Solved Questions** with complete step-by-step KaTeX derivations + **14 Official WBBSE Theorems (Theorems 32–50)** with 5-mark board proofs
- **2-Stage Independent Mathematical Audit**:
  - **497 / 497** executable Python verification assertions passing (`scripts/validate_book.py`)
  - **12,676 / 12,676** strict KaTeX expressions verified (`scripts/verify_katex_and_diagrams.mjs`)
  - **153** subtle domain, rounding, SVG label, LaTeX, and blueprint issues caught and resolved by 6 independent Math Auditor panels
- **284 Interactive Vector Diagrams**:
  - **140** Euclidean Geometry proofs & riders with Python-computed sub-pixel coordinates
  - **32** Animated 5-step Compass Constructions (`Ch 11`, `Ch 17`, `Ch 21`) with interactive Step/Play controls
  - **49** Interactive 3D Mensuration Solids (`Ch 4`, `Ch 8`, `Ch 12`, `Ch 16`, `Ch 19`) with live 3D elevation tilt slider
  - **26** Trigonometry & Heights/Distances elevation blueprints (`Ch 20`, `Ch 23`–`25`)
  - **14** Interactive Statistics Ogives (Less-Than, More-Than, Dual Ogive Median intersections) & Graphical Mode Histograms (`Ch 26`)
  - **23** Quadratic Parabola Root Plots & Arithmetic Financial/Partnership/Variation Charts
- **Multi-Agent Madhyamik Exam Importance Matrix**:
  - Every question rated (`0–100`) against the official 90-mark WBBSE blueprint (`Q1`–`Q15`), calibrated into **111 Must-Do Board Classics**, High Priority, Important, and Standard Practice tiers with PYQ tags and exam-trap warnings.

## Run Locally

```bash
npm install
npm run build
npm run preview
```

Verify all 26 chapters & KaTeX expressions:

```bash
python scripts/validate_book.py
node scripts/verify_katex_and_diagrams.mjs
```
