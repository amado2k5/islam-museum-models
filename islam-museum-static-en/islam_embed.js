// Load the islam.museum static embedding model and turn text into vectors. Node 18+, no dependencies.
//   import { Model } from "./islam_embed.js";
//   const m = new Model();
//   const [v] = m.encode(["When was Baghdad founded?"]);   // Float32Array, length m.dim, unit length
import { readFileSync } from "node:fs";
import { contentWords, hash, ngrams, plain, stem } from "./tokenizer.js";

function f16(u16) {
  const out = new Float32Array(u16.length);
  for (let i = 0; i < u16.length; i++) {
    const h = u16[i], s = h & 0x8000 ? -1 : 1, e = (h >> 10) & 31, m = h & 1023;
    out[i] = s * (e === 0 ? m * 2 ** -24 : e === 31 ? (m ? NaN : Infinity) : (1 + m / 1024) * 2 ** (e - 15));
  }
  return out;
}
export function loadSafetensors(path) {
  const buf = readFileSync(path), n = Number(buf.readBigUInt64LE(0)), head = JSON.parse(buf.toString("utf8", 8, 8 + n));
  const out = {};
  for (const [name, t] of Object.entries(head)) {
    if (name === "__metadata__") continue;
    const [a, b] = t.data_offsets, bytes = new Uint8Array(buf.subarray(8 + n + a, 8 + n + b)); // a fresh, aligned copy
    out[name] = { shape: t.shape, data: t.dtype === "F16" ? f16(new Uint16Array(bytes.buffer)) : new Float32Array(bytes.buffer) };
  }
  return out;
}

export class Model {
  constructor(folder = new URL("./", import.meta.url)) {
    const at = (f) => new URL(f, folder);
    this.config = JSON.parse(readFileSync(at("config.json"), "utf8"));
    const t = loadSafetensors(at("model.safetensors"));
    this.table = t.embeddings.data; this.logWeight = t.token_log_weight.data;
    this.vocab = new Map(readFileSync(at("vocab.txt"), "utf8").split("\n").filter(Boolean).map((w, i) => [w, i]));
    this.dim = this.config.dim; this.cache = new Map();
  }
  wordVector(word) {
    let hit = this.cache.get(word);
    if (hit) return hit;
    const { dim, config, table } = this, V = config.vocab_size, B = config.ngram_buckets;
    const row = this.vocab.get(stem(word)), grams = ngrams(word.slice(0, 40), config.ngram_min, config.ngram_max);
    const vec = new Float32Array(dim);
    for (const g of grams) { const o = (V + (hash(g) % B)) * dim; for (let d = 0; d < dim; d++) vec[d] += table[o + d]; }
    for (let d = 0; d < dim; d++) vec[d] /= grams.length;
    if (row !== undefined) for (let d = 0; d < dim; d++) vec[d] += table[row * dim + d];
    hit = { vec, weight: Math.exp(this.logWeight[row === undefined ? V : row]) };
    this.cache.set(word, hit);
    return hit;
  }
  encode(texts) {
    return (typeof texts === "string" ? [texts] : texts).map((text) => {
      const out = new Float32Array(this.dim), seen = new Map();
      for (const w of contentWords(plain(text)).slice(0, this.config.max_words)) {
        const { vec, weight } = this.wordVector(w), c = seen.get(w) ?? 0;
        seen.set(w, c + 1);
        const x = weight / (1 + c);
        for (let d = 0; d < this.dim; d++) out[d] += x * vec[d];
      }
      let n = 0; for (let d = 0; d < this.dim; d++) n += out[d] * out[d];
      n = Math.max(Math.sqrt(n), 1e-9); for (let d = 0; d < this.dim; d++) out[d] /= n;
      return out;
    });
  }
}
export const cosine = (a, b) => a.reduce((s, x, i) => s + x * b[i], 0);
