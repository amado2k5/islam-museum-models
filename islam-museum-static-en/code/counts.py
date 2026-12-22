"""Count-based word vectors: positive PMI of words standing near each other, reduced by truncated eigendecomposition."""
from lib import *
import scipy.sparse as sp

def count_vectors(rows, fields, dim, min_df, max_v=60000, seed=20261221):
    """Returns (stem ids kept, unit vectors V x dim, stem counts, stream length)."""
    t, d = passage_rows(rows, fields)
    s = TSTEM[t]
    pairs = np.unique(np.stack([d, s], 1), axis=0)
    df = np.bincount(pairs[:, 1], minlength=NS)
    names = list(STEMS)
    keep = [i for i in np.argsort(-df, kind="stable") if df[i] >= min_df and not names[i].isdigit()][:max_v]
    keep = np.array(keep); V = len(keep)
    vi = np.full(NS, -2, np.int64); vi[keep] = np.arange(V)
    # stream with -1 between passages
    stream = np.full(len(s) + len(rows), -1, np.int64)
    stream[np.arange(len(s)) + d] = vi[s]
    cnt = np.bincount(stream[stream >= 0], minlength=V).astype(np.float64)
    brk = np.concatenate(([0], np.cumsum(stream == -1)))
    M = sp.csr_matrix((V, V), dtype=np.float32)
    for k in range(1, 7):
        a, b = stream[:-k], stream[k:]
        ok = (a >= 0) & (b >= 0) & (a != b) & (brk[1:len(a) + 1] == brk[k + 1:])
        P = sp.csr_matrix((np.full(ok.sum(), 1 / (1 + .25 * (k - 1)), np.float32), (a[ok], b[ok])), shape=(V, V))
        M = M + P + P.T
        log("window", k, M.nnz)
    M = M.tocsr()
    total = np.asarray(M.sum(axis=1)).ravel()
    pw = cnt ** .75
    r = np.repeat(np.arange(V), np.diff(M.indptr))
    val = np.log(np.maximum(M.data * pw.sum() / (total[r] * pw[M.indices]), 1e-12))
    val[(M.data < 1.6) | (val < 0)] = 0
    M.data = val.astype(np.float32); M.eliminate_zeros()
    log("ppmi", V, M.nnz)
    rng = np.random.default_rng(seed)
    K = dim + 24
    X = np.linalg.qr(rng.standard_normal((V, K)).astype(np.float32))[0]
    for _ in range(7):
        X = np.linalg.qr(M @ X)[0]
    H = X.T @ (M @ X); H = (H + H.T) / 2
    ev, E = np.linalg.eigh(H)
    o = np.argsort(-ev)[:dim]
    Wv = (X @ E[:, o]) * np.sqrt(np.maximum(ev[o], 0))
    Wv /= np.maximum(np.linalg.norm(Wv, axis=1, keepdims=True), 1e-9)
    return keep, Wv.astype(np.float32), cnt, len(stream)

def sif_and_center(Wv, cnt, total):
    sif = 1 / (1 + cnt / (total * .0004))
    mean = (sif * cnt) @ Wv; mean /= np.linalg.norm(mean)
    return (Wv - np.outer(Wv @ mean, mean)).astype(np.float32), sif.astype(np.float32)
