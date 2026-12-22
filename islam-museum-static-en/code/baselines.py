"""BM25 and the 96-number count-based vectors, on validation and test."""
from counts import *
from evaluate import run_all

def main():
    bm_all, bm_prose = BM25(ALL), BM25(PROSE, ("body",))
    res = {}
    res["BM25"] = run_all(lambda qs, which: (bm_all if which != "summary" else bm_prose).top(qs), "BM25")
    # 96-number vectors, counted from training pages only (question then answer text, as the original does)
    tr = np.where(CPART == 0)[0]
    keep, Wv, cnt, total = count_vectors(tr, ("q", "body"), 96, 5)
    Wv, sif = sif_and_center(Wv, cnt, total)
    Wv = Wv * sif[:, None]
    table = np.zeros((NS, 96), np.float32); table[keep] = Wv
    def encode(rows_stems, weights, idx, n):
        out = np.zeros((n, 96), np.float32)
        np.add.at(out, idx, table[rows_stems] * weights[:, None])
        return out / np.maximum(np.linalg.norm(out, axis=1, keepdims=True), 1e-9)
    def occurrences(lists):
        s, w, idx = [], [], []
        for n, parts in enumerate(lists):
            seen = {}
            for arr, wt in parts:
                for x in arr:
                    c = seen.get(x, 0); seen[x] = c + 1; s.append(x); w.append(wt / (1 + c)); idx.append(n)
        return np.array(s, np.int64), np.array(w, np.float32), np.array(idx, np.int64)
    def passages(rows, title):
        out = []
        for a in range(0, len(rows), 20000):
            r = rows[a:a + 20000]
            l = [[(TSTEM[row("body", i)].tolist(), 1.0)] + ([(TSTEM[row("title", i)].tolist(), .3 if KIND[i] == 5 else 1.5)] if title else []) for i in r]
            out.append(encode(*occurrences(l), len(r)))
        return np.concatenate(out)
    P_all, P_prose = passages(ALL, True), passages(PROSE, False)
    log("96-d passages encoded")
    def top(qs, which):
        Q = encode(*occurrences([[(query_stems(q), 1.0)] for q in qs]), len(qs))
        return dense_top(Q, P_prose if which == "summary" else P_all, PROSE if which == "summary" else ALL)
    res["counts96"] = run_all(top, "counts96")
    json.dump(res, open(W + "/results_baselines.json", "w"), indent=1)

main()
