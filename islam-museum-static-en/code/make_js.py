src = open("SITE_SEARCH_CODE/src/engine/text.js", encoding="utf-8").read()
a = src.index("/** Lower case, no accents"); b = src.index("/** The index terms of a text")
body = src[a:b]
f = src.index("/** FNV-1a"); g = src.index("/** Plain words of a stored passage"); h = src.index("const ABBR")
body += src[f:h]
out = '''// Plain-rules tokenizer, copied from the islam.museum search code (MIT licence). No dependencies.
import { readFileSync } from "node:fs";
const T = JSON.parse(readFileSync(new URL("./tokenizer.json", import.meta.url), "utf8"));
const VARIANTS = T.variants;
export const STOP = new Set(T.stop);

''' + body + '''
export const contentWords = (s) => words(s).filter((w) => !STOP.has(w) && (w.length > 1 || /\\d/.test(w)));
export function ngrams(word, lo = 3, hi = 5) {
  const w = `<${word}>`, out = [];
  for (let n = lo; n <= hi; n++) for (let i = 0; i + n <= w.length; i++) out.push(w.slice(i, i + n));
  return out;
}
'''
open("WORK_FOLDER/package/tokenizer.js", "w", encoding="utf-8").write(out)
