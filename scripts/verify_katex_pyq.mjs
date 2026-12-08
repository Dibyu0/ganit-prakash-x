#!/usr/bin/env node
/**
 * Strict KaTeX verifier across all PYQ JSON files in src/data/pyq/<subject>/<year>.json.
 * Usage:
 *   node scripts/verify_katex_pyq.mjs               # verify all subjects
 *   node scripts/verify_katex_pyq.mjs history       # verify one subject
 */
import fs from 'node:fs';
import path from 'node:path';
import katex from 'katex';

const root = path.resolve(import.meta.dirname, '..');
const pyqRoot = path.join(root, 'src', 'data', 'pyq');
const onlySubject = process.argv[2] || null;

let totalExpr = 0;
const errors = [];

function checkString(str, loc) {
  if (typeof str !== 'string' || !str.includes('$')) return;
  const cleaned = str.replace(/\\\$/g, '');
  const regex = /(\$\$[\s\S]+?\$\$|\$(?!\$)(?:\\.|[^$\\])+\$)/g;
  let m;
  while ((m = regex.exec(cleaned)) !== null) {
    const raw = m[0];
    const displayMode = raw.startsWith('$$');
    const expr = displayMode ? raw.slice(2, -2) : raw.slice(1, -1);
    totalExpr++;
    try {
      katex.renderToString(expr, { displayMode, throwOnError: true, strict: 'error' });
    } catch (e) {
      errors.push(`${loc}: ${e.message} | expr=${expr.slice(0, 80)}`);
    }
  }
}

function walk(val, loc) {
  if (typeof val === 'string') checkString(val, loc);
  else if (Array.isArray(val)) val.forEach((v, i) => walk(v, `${loc}[${i}]`));
  else if (val && typeof val === 'object') {
    for (const [k, v] of Object.entries(val)) walk(v, `${loc}.${k}`);
  }
}

if (!fs.existsSync(pyqRoot)) {
  console.error('PYQ directory does not exist:', pyqRoot);
  process.exit(1);
}

const subjects = onlySubject
  ? [onlySubject]
  : fs.readdirSync(pyqRoot).filter((d) => fs.statSync(path.join(pyqRoot, d)).isDirectory());

let fileCount = 0;
for (const subj of subjects) {
  const sdir = path.join(pyqRoot, subj);
  if (!fs.existsSync(sdir)) continue;
  for (const fn of fs.readdirSync(sdir).sort()) {
    if (!fn.endsWith('.json')) continue;
    fileCount++;
    const full = path.join(sdir, fn);
    const data = JSON.parse(fs.readFileSync(full, 'utf8'));
    walk(data, `${subj}/${fn}`);
  }
}

console.log(`Checked ${fileCount} PYQ files, ${totalExpr} KaTeX expressions -> ${errors.length} errors.`);
if (errors.length > 0) {
  for (const e of errors.slice(0, 40)) console.error('  -', e);
  process.exit(1);
}
