import fs from 'node:fs';
import path from 'node:path';
import katex from 'katex';

const chaptersDir = path.resolve('src/data/chapters');
const files = fs.readdirSync(chaptersDir).filter((f) => f.endsWith('.json')).sort();

function extractMathTokens(input) {
  const tokens = [];
  let i = 0;
  while (i < input.length) {
    if (input[i] === '\\' && input[i + 1] === '$') {
      i += 2;
      continue;
    }
    if (input[i] === '$' && input[i + 1] === '$') {
      const end = input.indexOf('$$', i + 2);
      if (end !== -1) {
        tokens.push({ display: true, latex: input.slice(i + 2, end).trim() });
        i = end + 2;
        continue;
      }
    }
    if (input[i] === '$') {
      let j = i + 1;
      while (j < input.length) {
        if (input[j] === '\\' && input[j + 1] === '$') {
          j += 2;
          continue;
        }
        if (input[j] === '$') break;
        j++;
      }
      if (j < input.length && input[j] === '$' && j > i + 1) {
        tokens.push({ display: false, latex: input.slice(i + 1, j).trim() });
        i = j + 1;
        continue;
      }
    }
    i++;
  }
  return tokens;
}

let totalTokens = 0;
let totalGeomDiagrams = 0;
const katexErrors = [];
const geomWarnings = [];

function checkText(text, ctx) {
  if (typeof text !== 'string' || !text) return;
  for (const tok of extractMathTokens(text)) {
    totalTokens++;
    try {
      katex.renderToString(tok.latex, { displayMode: tok.display, throwOnError: true, strict: false });
    } catch (err) {
      katexErrors.push({ ctx, latex: tok.latex.slice(0, 120), error: err.message });
    }
  }
}

function checkGeometryBounds(diag, ctx) {
  if (!diag || diag.type !== 'geometry') return;
  totalGeomDiagrams++;
  const [vx, vy, vw, vh] = diag.viewBox ?? [0, 0, 440, 300];
  for (const p of diag.points || []) {
    if (p.x < vx - 5 || p.x > vx + vw + 5 || p.y < vy - 5 || p.y > vy + vh + 5) {
      geomWarnings.push(`${ctx}: point ${p.id} (${p.x},${p.y}) outside viewBox`);
    }
  }
  for (const c of diag.circles || []) {
    if (c.cx - c.r < vx - 12 || c.cx + c.r > vx + vw + 12 || c.cy - c.r < vy - 12 || c.cy + c.r > vy + vh + 12) {
      geomWarnings.push(`${ctx}: circle (${c.cx},${c.cy},r=${c.r}) clipped by viewBox`);
    }
  }
}

for (const file of files) {
  const ch = JSON.parse(fs.readFileSync(path.join(chaptersDir, file), 'utf8'));
  for (const f of ch.keyFormulas || []) {
    const raw = f.latex.includes('$') ? f.latex : `$${f.latex}$`;
    checkText(raw, `${file}#formula:${f.label}`);
  }
  for (const th of ch.theorems || []) {
    const ctx = `${file}#Th${th.number}`;
    checkText(th.statement, ctx);
    checkText(th.given, ctx);
    checkText(th.toProve, ctx);
    checkText(th.construction, ctx);
    for (const st of th.proofSteps || []) checkText(st, ctx);
    checkGeometryBounds(th.diagram, ctx);
  }
  for (const ex of ch.exercises || []) {
    for (const q of ex.questions || []) {
      const ctx = `${file}#${q.id}`;
      checkText(q.question, ctx);
      checkText(q.given, ctx);
      checkText(q.formulaUsed, ctx);
      checkText(q.finalAnswer, ctx);
      for (const st of q.steps || []) checkText(st, ctx);
      if (q.tableData) {
        for (const h of q.tableData.headers || []) checkText(h, ctx);
        for (const row of q.tableData.rows || []) {
          for (const cell of row) checkText(cell, ctx);
        }
      }
      if (q.diagram?.caption) checkText(q.diagram.caption, ctx);
      checkGeometryBounds(q.diagram, ctx);
    }
  }
}

console.log(
  JSON.stringify(
    {
      filesChecked: files.length,
      totalKatexExpressions: totalTokens,
      katexErrorCount: katexErrors.length,
      katexErrors: katexErrors.slice(0, 30),
      totalGeometryDiagrams: totalGeomDiagrams,
      geomWarningCount: geomWarnings.length,
      geomWarnings: geomWarnings.slice(0, 30),
    },
    null,
    2
  )
);

process.exit(katexErrors.length > 0 ? 1 : 0);
