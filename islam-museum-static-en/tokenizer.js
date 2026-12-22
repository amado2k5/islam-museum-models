// Plain-rules tokenizer, copied from the islam.museum search code (MIT licence). No dependencies.
import { readFileSync } from "node:fs";
const T = JSON.parse(readFileSync(new URL("./tokenizer.json", import.meta.url), "utf8"));
const VARIANTS = T.variants;
export const STOP = new Set(T.stop);

/** Lower case, no accents, no apostrophes or ayn/hamza marks, the honorific signs out, hyphens to spaces. */
export function normalize(s) {
  return String(s ?? "")
    .replace(/[\ufdfa\ufdfb\ufdfd]|[\u2066-\u2069\u200e\u200f]/g, " ")
    .replace(/['’](s|S)\b/g, "")
    .normalize("NFKD").replace(/[\u0300-\u036f]/g, "")
    .toLowerCase()
    .replace(/['’‘`ʿʾʼʻ´]/g, "")
    .replace(/ı/g, "i").replace(/ß/g, "ss").replace(/æ/g, "ae").replace(/ø/g, "o").replace(/đ/g, "d").replace(/ł/g, "l")
    .replace(/[^a-z0-9]+/g, " ").trim();
}

/** Every word of the text in order, folded to one spelling. */
export function words(s) {
  const n = normalize(s);
  if (!n) return [];
  // Muqaddimah and Muqaddima, sunnah and sunna: a closing "ah" is written both ways, so both lose the h
  return n.split(" ").map((w) => (Object.hasOwn(VARIANTS, w) ? VARIANTS[w] : w)).map((w) => (w.length > 4 && w.endsWith("ah") ? w.slice(0, -1) : w));
}

// ---- The Porter stemmer (M. F. Porter, 1980), the plain algorithm, so "prayed", "prays" and "praying" meet. ----
const isC = (w, i) => { const c = w[i]; return "aeiou".includes(c) ? false : c === "y" ? (i === 0 ? true : !isC(w, i - 1)) : true; };
const measure = (w) => { let m = 0, i = 0; const n = w.length; while (i < n && isC(w, i)) i++; while (i < n) { while (i < n && !isC(w, i)) i++; if (i >= n) break; m++; while (i < n && isC(w, i)) i++; } return m; };
const hasV = (w) => { for (let i = 0; i < w.length; i++) if (!isC(w, i)) return true; return false; };
const dbl = (w) => w.length > 1 && w[w.length - 1] === w[w.length - 2] && isC(w, w.length - 1);
const cvc = (w) => { const n = w.length; return n > 2 && isC(w, n - 1) && !isC(w, n - 2) && isC(w, n - 3) && !"wxy".includes(w[n - 1]); };
const S2 = [["ational", "ate"], ["tional", "tion"], ["enci", "ence"], ["anci", "ance"], ["izer", "ize"], ["abli", "able"], ["alli", "al"], ["entli", "ent"], ["eli", "e"], ["ousli", "ous"], ["ization", "ize"], ["ation", "ate"], ["ator", "ate"], ["alism", "al"], ["iveness", "ive"], ["fulness", "ful"], ["ousness", "ous"], ["aliti", "al"], ["iviti", "ive"], ["biliti", "ble"]];
const S3 = [["icate", "ic"], ["ative", ""], ["alize", "al"], ["iciti", "ic"], ["ical", "ic"], ["ful", ""], ["ness", ""]];
const S4 = ["al", "ance", "ence", "er", "ic", "able", "ible", "ant", "ement", "ment", "ent", "ou", "ism", "ate", "iti", "ous", "ive", "ize"];
const cache = new Map();
export function stem(word) {
  if (word.length < 4 || /\d/.test(word)) return word;
  const hit = cache.get(word);
  if (hit) return hit;
  let w = word;
  if (w.endsWith("sses")) w = w.slice(0, -2); else if (w.endsWith("ies")) w = w.slice(0, -2); else if (!w.endsWith("ss") && w.endsWith("s")) w = w.slice(0, -1);
  if (w.endsWith("eed")) { if (measure(w.slice(0, -3)) > 0) w = w.slice(0, -1); }
  else {
    let cut = null;
    if (w.endsWith("ed") && hasV(w.slice(0, -2))) cut = w.slice(0, -2); else if (w.endsWith("ing") && hasV(w.slice(0, -3))) cut = w.slice(0, -3);
    if (cut !== null) { w = cut; if (/(at|bl|iz)$/.test(w)) w += "e"; else if (dbl(w) && !/[lsz]$/.test(w)) w = w.slice(0, -1); else if (measure(w) === 1 && cvc(w)) w += "e"; }
  }
  if (w.endsWith("y") && hasV(w.slice(0, -1))) w = w.slice(0, -1) + "i";
  for (const [a, b] of S2) if (w.endsWith(a)) { const st = w.slice(0, -a.length); if (measure(st) > 0) w = st + b; break; }
  for (const [a, b] of S3) if (w.endsWith(a)) { const st = w.slice(0, -a.length); if (measure(st) > 0) w = st + b; break; }
  { let done = false; for (const a of [...S4].sort((x, y) => y.length - x.length)) if (w.endsWith(a)) { const st = w.slice(0, -a.length); if (measure(st) > 1) w = st; done = true; break; }
    if (!done && /[st]ion$/.test(w) && measure(w.slice(0, -3)) > 1) w = w.slice(0, -3); }
  if (w.endsWith("e")) { const st = w.slice(0, -1); if (measure(st) > 1 || (measure(st) === 1 && !cvc(st))) w = st; }
  if (measure(w) > 1 && dbl(w) && w.endsWith("l")) w = w.slice(0, -1);
  if (cache.size > 400000) cache.clear();
  cache.set(word, w);
  return w;
}

/** FNV-1a: which shard a key lives in. */
export function hash(s) {
  let h = 2166136261;
  for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); }
  return h >>> 0;
}

/** Plain words of a stored passage: [[id|label]] is a link to a card, *x* emphasis. */
export const plain = (s) => String(s ?? "").replace(/\[\[([^\]|]+)\|([^\]]*)\]\]/g, "$2").replace(/\*\*?|__/g, "");


export const contentWords = (s) => words(s).filter((w) => !STOP.has(w) && (w.length > 1 || /\d/.test(w)));
export function ngrams(word, lo = 3, hi = 5) {
  const w = `<${word}>`, out = [];
  for (let n = lo; n <= hi; n++) for (let i = 0; i + n <= w.length; i++) out.push(w.slice(i, i + n));
  return out;
}
