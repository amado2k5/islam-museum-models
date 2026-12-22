"""Static token vectors: text vector = weighted sum over words of (word vector + mean of its character n-gram vectors)."""
from lib import *
from lib import _typemap
import mlx.core as mx

CAP = 256
mx.set_cache_limit(3 * 1024**3)

class Features:
    def __init__(self, keep_stems, buckets):
        self.keep = keep_stems; V = self.V = len(keep_stems); self.B = buckets
        names = list(STEMS)
        self.vocab = [names[i] for i in keep_stems]
        sv = np.full(NS, -1, np.int64); sv[keep_stems] = np.arange(V)
        self.stem_row = sv
        self.tw = np.where(sv[TSTEM] >= 0, sv[TSTEM], V)          # weight index of each word type (V = unknown word)
        ptr, ids, fw = [0], [], []
        for t, w in enumerate(TYPES):
            g = [V + tk.fnv1a(x) % buckets for x in tk.ngrams(w[:40])]
            s = sv[TSTEM[t]]
            if s >= 0: ids.append(s); fw.append(1.0)
            ids.extend(g); fw.extend([1.0 / len(g)] * len(g))
            ptr.append(len(ids))
        self.ptr = np.array(ptr, np.int64); self.ids = np.array(ids, np.int32); self.fw = np.array(fw, np.float32)

def occurrences(texts):
    """texts: list of arrays of word-type ids. Returns (types, text index, repeat damping)."""
    texts = [t[:CAP] for t in texts]
    lens = np.fromiter((len(t) for t in texts), np.int64, len(texts))
    ty = np.concatenate(texts).astype(np.int64)
    ix = np.repeat(np.arange(len(texts)), lens)
    key = ix * NT + ty
    o = np.argsort(key, kind="stable"); ks = key[o]
    first = np.concatenate(([True], ks[1:] != ks[:-1]))
    start = np.maximum.accumulate(np.where(first, np.arange(len(ks)), 0))
    damp = np.empty(len(ks), np.float32); damp[o] = 1.0 / (1 + np.arange(len(ks)) - start)
    return ty, ix, damp

def encode_batch(params, feat, texts):
    ty, ix, damp = occurrences(texts)
    uniq, local = np.unique(ty, return_inverse=True)
    fids, fidx = take_ragged(feat.ptr, np.arange(len(feat.ids)), uniq)
    U = mx.zeros((len(uniq), params["E"].shape[1])).at[mx.array(fidx)].add(
        mx.take(params["E"], mx.array(feat.ids[fids]), axis=0) * mx.array(feat.fw[fids])[:, None])
    w = mx.exp(mx.take(params["lw"], mx.array(feat.tw[ty]))) * mx.array(damp)
    out = mx.zeros((len(texts), params["E"].shape[1])).at[mx.array(ix)].add(mx.take(U, mx.array(local), axis=0) * w[:, None])
    return out / mx.maximum(mx.linalg.norm(out, axis=1, keepdims=True), 1e-9)

def encode_all(params, feat, texts, batch=4000):
    out = []
    for a in range(0, len(texts), batch):
        v = encode_batch(params, feat, texts[a:a + batch]); mx.eval(v); out.append(np.array(v))
    return np.concatenate(out)

def passage_text(i, title=True):
    a = [row("head", i), row("body", i)]
    if title: a.insert(0, row("title", i))
    return np.concatenate(a)

def query_types(q):
    return np.array([_typemap[w] for w in tk.content_words(tk.plain(q)) if w in _typemap], np.int32)

_cache = {}
def index_texts(which):
    if which not in _cache:
        _cache[which] = [passage_text(i) for i in range(N)] if which == "all" else [row("body", i) for i in PROSE]
    return _cache[which]

def searcher(params, feat):
    Pa = encode_all(params, feat, index_texts("all")); Pp = encode_all(params, feat, index_texts("prose"))
    def top(qs, which):
        Q = encode_all(params, feat, [query_types(q) for q in qs])
        return dense_top(Q, Pp, PROSE) if which == "summary" else dense_top(Q, Pa, ALL)
    return top
