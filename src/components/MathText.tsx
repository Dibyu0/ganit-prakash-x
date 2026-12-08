import React, { useMemo } from 'react';
import katex from 'katex';

interface MathTextProps {
  text: string;
  className?: string;
  block?: boolean;
}

type Token =
  | { type: 'display'; content: string }
  | { type: 'inline'; content: string }
  | { type: 'text'; content: string; bold: boolean; italic: boolean }
  | { type: 'br' };

function renderKatexHtml(latex: string, displayMode: boolean): string {
  try {
    return katex.renderToString(latex, {
      displayMode,
      throwOnError: false,
      strict: false,
      trust: true,
    });
  } catch {
    return latex;
  }
}

/**
 * Tokenizes mixed Markdown (**bold**, *italic*, newlines) and LaTeX ($...$, $$...$$)
 * even when bold/italic spans wrap inline LaTeX expressions like **Step 1 ($x=2$):**
 */
function parseRichMath(input: string): Token[] {
  const tokens: Token[] = [];
  let i = 0;
  let bold = false;
  let italic = false;
  let buf = '';

  const flush = () => {
    if (buf) {
      tokens.push({ type: 'text', content: buf, bold, italic });
      buf = '';
    }
  };

  while (i < input.length) {
    // Escaped dollar \$
    if (input[i] === '\\' && input[i + 1] === '$') {
      buf += '$';
      i += 2;
      continue;
    }

    // Newline
    if (input[i] === '\n') {
      flush();
      tokens.push({ type: 'br' });
      i += 1;
      continue;
    }

    // Display math $$ ... $$
    if (input[i] === '$' && input[i + 1] === '$') {
      const end = input.indexOf('$$', i + 2);
      if (end !== -1) {
        flush();
        tokens.push({ type: 'display', content: input.slice(i + 2, end).trim() });
        i = end + 2;
        continue;
      }
    }

    // Inline math $ ... $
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
        flush();
        tokens.push({ type: 'inline', content: input.slice(i + 1, j).trim() });
        i = j + 1;
        continue;
      }
    }

    // Bold delimiter **
    if (input[i] === '*' && input[i + 1] === '*') {
      if (bold) {
        flush();
        bold = false;
        i += 2;
        continue;
      }
      // Only open bold if a closing ** exists ahead
      if (input.indexOf('**', i + 2) !== -1) {
        flush();
        bold = true;
        i += 2;
        continue;
      }
    }

    // Italic delimiter * (not preceded/followed in a multiplication like "2 * 3")
    if (input[i] === '*' && input[i + 1] !== '*') {
      if (italic) {
        flush();
        italic = false;
        i += 1;
        continue;
      }
      const nextChar = input[i + 1];
      if (nextChar && nextChar !== ' ' && nextChar !== '\n') {
        const closeIdx = input.indexOf('*', i + 1);
        if (closeIdx !== -1 && input[closeIdx - 1] !== ' ') {
          flush();
          italic = true;
          i += 1;
          continue;
        }
      }
    }

    buf += input[i];
    i++;
  }

  flush();
  return tokens;
}

export const MathText: React.FC<MathTextProps> = React.memo(({ text, className = '', block = false }) => {
  const rendered = useMemo(() => {
    if (!text) return null;
    if (block && !text.includes('$')) {
      return (
        <div
          className="overflow-x-auto"
          dangerouslySetInnerHTML={{ __html: renderKatexHtml(text, true) }}
        />
      );
    }
    const tokens = parseRichMath(text);
    return tokens.map((tok, idx) => {
      if (tok.type === 'br') return <br key={idx} />;
      if (tok.type === 'display') {
        return (
          <div
            key={idx}
            className="my-2 overflow-x-auto"
            dangerouslySetInnerHTML={{ __html: renderKatexHtml(tok.content, true) }}
          />
        );
      }
      if (tok.type === 'inline') {
        return (
          <span
            key={idx}
            className="inline-block align-baseline"
            dangerouslySetInnerHTML={{ __html: renderKatexHtml(tok.content, false) }}
          />
        );
      }
      let node: React.ReactNode = tok.content;
      if (tok.italic) {
        node = <em className="italic">{node}</em>;
      }
      if (tok.bold) {
        node = <strong className="font-semibold text-[var(--ink-primary)]">{node}</strong>;
      }
      return <React.Fragment key={idx}>{node}</React.Fragment>;
    });
  }, [text, block]);

  return <span className={className}>{rendered}</span>;
});

MathText.displayName = 'MathText';
