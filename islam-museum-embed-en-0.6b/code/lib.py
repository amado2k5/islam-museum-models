from common import *
import numba as nb
nb.set_num_threads(8)

z, TYPES = load_prep()
DOC, KIND = z["doc"], z["kind"]
N = len(DOC); NT = len(TYPES)
F = {k: (z[k + "_ptr"], z[k + "_ids"]) for k in ("title", "head", "body", "q")}
STEMS, TSTEM = {}, np.empty(NT, np.int32)
for i, w in enumerate(TYPES):
    TSTEM[i] = STEMS.setdefault(tk.stem(w), len(STEMS))
NS = len(STEMS)
part = np.load(W + "/part.npy")
CPART = part[DOC]
SPLIT = json.load(open(W + "/split.json"))

def row(f, i):
    p, d = F[f]; return d[p[i]:p[i + 1]]

def passage_rows(rows, fields=("title", "head", "body")):
    """(type ids, text index) for the given passages."""
    a, b = [], []
    for f in fields:
        i, t = take_ragged(*F[f], rows); a.append(i); b.append(t)
    a, b = np.concatenate(a), np.concatenate(b)
    o = np.argsort(b, kind="stable")
    return a[o], b[o]

def lists_to_ragged(lists):
    ptr = np.concatenate(([0], np.cumsum([len(x) for x in lists]))).astype(np.int64)
    ids = np.concatenate([np.asarray(x, np.int32) for x in lists]) if lists else np.zeros(0, np.int32)
    return ptr, ids.astype(np.int32)

_typemap = {w: i for i, w in enumerate(TYPES)}
def query_stems(q):
    return [STEMS[s] for s in (tk.stem(w) for w in tk.content_words(tk.plain(q))) if s in STEMS]

# ---------------------------------------------------------------- BM25
@nb.njit(parallel=True, cache=False)
def _bm25_top(qptr, qid, tptr, tdoc, tval, n, K):
    nq = len(qptr) - 1
    ids = np.full((nq, K), -1, np.int32); sc = np.zeros((nq, K), np.float32)
    for q in nb.prange(nq):
        acc = np.zeros(n, np.float32)
        for e in range(qptr[q], qptr[q + 1]):
            t = qid[e]
            for j in range(tptr[t], tptr[t + 1]):
                acc[tdoc[j]] += tval[j]
        # K best by a small heap
        hs = np.zeros(K, np.float32); hi = np.full(K, -1, np.int32)
        for d in range(n):
            v = acc[d]
            if v > hs[0]:
                i = 0
                while True:
                    c = 2 * i + 1
                    if c >= K: break
                    if c + 1 < K and hs[c + 1] < hs[c]: c += 1
                    if hs[c] >= v: break
                    hs[i] = hs[c]; hi[i] = hi[c]; i = c
                hs[i] = v; hi[i] = d
        o = np.argsort(-hs, kind="mergesort")
        ids[q] = hi[o]; sc[q] = hs[o]
    return ids, sc

class BM25:
    def __init__(self, rows, fields=("title", "head", "body"), k1=1.2, b=0.75):
        import scipy.sparse as sp
        self.rows = rows
        t, d = passage_rows(rows, fields)
        M = sp.csr_matrix((np.ones(len(t), np.float32), (TSTEM[t], d)), shape=(NS, len(rows)))
        M.sum_duplicates()
        L = np.asarray(M.sum(axis=0)).ravel(); avg = L.mean()
        df = np.diff(M.indptr); idf = np.log(1 + (len(rows) - df + .5) / (df + .5))
        tf = M.data
        M.data = (np.repeat(idf, df) * tf * (k1 + 1) / (tf + k1 * (1 - b + b * L[M.indices] / avg))).astype(np.float32)
        self.M = M
    def top(self, queries, K=1000):
        qptr, qid = lists_to_ragged([sorted(query_stems(q)) for q in queries])
        ids, sc = _bm25_top(qptr, qid.astype(np.int64), self.M.indptr.astype(np.int64), self.M.indices.astype(np.int64), self.M.data, len(self.rows), K)
        return np.where(ids >= 0, self.rows[np.maximum(ids, 0)], -1), sc

# ---------------------------------------------------------------- dense search
def dense_top(Q, P, rows, K=1000, batch=256):
    import mlx.core as mx
    Pm = mx.array(P); out_i, out_s = [], []
    for a in range(0, len(Q), batch):
        S = mx.array(Q[a:a + batch]) @ Pm.T
        idx = mx.argpartition(-S, K - 1, axis=1)[:, :K]
        val = mx.take_along_axis(S, idx, axis=1)
        o = mx.argsort(-val, axis=1)
        idx, val = mx.take_along_axis(idx, o, axis=1), mx.take_along_axis(val, o, axis=1)
        mx.eval(idx, val)
        out_i.append(rows[np.array(idx)]); out_s.append(np.array(val))
    return np.concatenate(out_i), np.concatenate(out_s)

# ---------------------------------------------------------------- metrics
def page_ranks(ids, gold_docs, cut=100):
    ranks = []
    for r, g in zip(ids, gold_docs):
        seen, rank = set(), 0
        for i in r:
            if i < 0: break
            d = DOC[i]
            if d in seen: continue
            seen.add(d)
            if d == g: rank = len(seen); break
            if len(seen) >= cut: break
        ranks.append(rank)
    return np.array(ranks)

def metrics(ranks):
    r = np.asarray(ranks)
    return {"n": len(r), "r1": float((r == 1).mean()), "r10": float(((r > 0) & (r <= 10)).mean()),
            "mrr": float(np.where(r > 0, 1.0 / np.maximum(r, 1), 0).mean())}

ALL = np.arange(N)
PROSE = np.where(KIND == 1)[0]

def hybrid(di, ds, bi, bs, alpha):
    """alpha * cosine + (1-alpha) * BM25 scaled to the best BM25 score of the query, over the union of both lists."""
    out = []
    for a, b, c, d in zip(di, ds, bi, bs):
        top = d[0] if len(d) and d[0] > 0 else 1.0
        cos = dict(zip(a.tolist(), b.tolist())); bm = {i: s / top for i, s in zip(c.tolist(), d.tolist()) if i >= 0}
        floor = float(b[-1])
        keys = list(set(cos) | set(bm))
        sc = [alpha * cos.get(k, floor) + (1 - alpha) * bm.get(k, 0.0) for k in keys]
        out.append([keys[j] for j in np.argsort(sc)[::-1][:1000]])
    return out
