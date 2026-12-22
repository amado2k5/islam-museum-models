"""Load the islam.museum static embedding model and turn text into vectors. Needs only numpy.

    from islam_embed import Model
    m = Model()                      # reads the files next to this script
    v = m.encode(["When was Baghdad founded?"])     # (1, dim) array of unit vectors
    scores = m.encode(passages) @ v[0]              # higher = closer in meaning
"""
import json, os, struct
import numpy as np
import tokenizer as tk

def load_safetensors(path):
    with open(path, "rb") as f:
        n = struct.unpack("<Q", f.read(8))[0]
        head = json.loads(f.read(n))
        data = f.read()
    kinds = {"F16": "<f2", "F32": "<f4"}
    return {k: np.frombuffer(data[v["data_offsets"][0]:v["data_offsets"][1]], dtype=kinds[v["dtype"]]).reshape(v["shape"])
            for k, v in head.items() if k != "__metadata__"}

class Model:
    def __init__(self, folder=None):
        folder = folder or os.path.dirname(os.path.abspath(__file__))
        self.config = json.load(open(os.path.join(folder, "config.json"), encoding="utf-8"))
        t = load_safetensors(os.path.join(folder, "model.safetensors"))
        self.table = t["embeddings"].astype(np.float32)
        self.log_weight = t["token_log_weight"].astype(np.float32)
        words = open(os.path.join(folder, "vocab.txt"), encoding="utf-8").read().split("\n")
        self.vocab = {w: i for i, w in enumerate(words) if w}
        self.V, self.B, self.dim = self.config["vocab_size"], self.config["ngram_buckets"], self.config["dim"]
        self._cache = {}

    def word_vector(self, word):
        """(vector, weight) of one folded word: its own vector if known, plus the mean of its character n-grams."""
        hit = self._cache.get(word)
        if hit is None:
            row = self.vocab.get(tk.stem(word))
            grams = [self.V + tk.fnv1a(g) % self.B for g in tk.ngrams(word[:40], self.config["ngram_min"], self.config["ngram_max"])]
            vec = self.table[grams].mean(axis=0)
            if row is not None: vec = vec + self.table[row]
            hit = self._cache[word] = (vec, float(np.exp(self.log_weight[self.V if row is None else row])))
        return hit

    def encode(self, texts):
        if isinstance(texts, str): texts = [texts]
        out = np.zeros((len(texts), self.dim), np.float32)
        for n, text in enumerate(texts):
            words = tk.content_words(tk.plain(text))[: self.config["max_words"]]
            if not words: continue
            seen, vecs, weights = {}, [], []
            for w in words:
                vec, weight = self.word_vector(w)
                c = seen.get(w, 0); seen[w] = c + 1
                vecs.append(vec); weights.append(weight / (1 + c))
            v = np.asarray(weights, np.float32) @ np.asarray(vecs)
            out[n] = v / max(float(np.linalg.norm(v)), 1e-9)
        return out
