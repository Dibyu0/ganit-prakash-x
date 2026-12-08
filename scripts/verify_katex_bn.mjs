import fs from 'node:fs';
import path from 'node:path';
import katex from 'katex';

const bnDir = path.resolve('src/data/bn');
if (!fs.existsSync(bnDir)) {
  console.log(JSON.stringify({ filesChecked: 0, totalKatexExpressions: 0, katexErrorCount: 0 }));
  process.exit(0);
}

const files = fs.readdirSync(bnDir).filter((f) => f.endsWith('.bn.json')).sort();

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
const katexErrors = [];

function walkStrings(obj, ctx) {
  if (typeof obj === 'string') {
    for (const tok of extractMathTokens(obj)) {
      totalTokens++;
      try {
        katex.renderToString(tok.latex, { displayMode: tok.display, throwOnError: true, strict: false });
      } catch (err) {
        katexErrors.push({ ctx, latex: tok.latex.slice(0, 120), error: err.message });
      }
    }
  } else if (Array.isArray(obj)) {
    obj.forEach((v, idx) => walkStrings(v, `${ctx}[${idx}]`));
  } else if (obj && typeof obj === 'object') {
    for (const [k, v] of Object.entries(obj)) {
      walkStrings(v, `${ctx}.${k}`);
    }
  }
}

for (const file of files) {
  const data = JSON.parse(fs.readFileSync(path.join(bnDir, file), 'utf8'));
  walkStrings(data, file);
}

console.log(
  JSON.stringify(
    {
      filesChecked: files.length,
      totalKatexExpressions: totalTokens,
      katexErrorCount: katexErrors.length,
      katexErrors: katexErrors.slice(0, 30),
    },
    null,
    2
  )
);

process.exit(katexErrors.length > 0 ? 1 : 0);
