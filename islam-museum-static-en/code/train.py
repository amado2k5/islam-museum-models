"""Train on pages that are not in the validation or test sets. Model chosen on validation only."""
from counts import *
from model import *
from evaluate import run_all
import mlx.optimizers as optim
import argparse, collections
ap = argparse.ArgumentParser()
for k, v in dict(dim=256, buckets=60000, epochs=6, batch=1024, lr=2e-3, lrw=2e-2, scale=20.0, hard=1, name="m1", a=4e-4, qarep=3, span=150000).items():
    ap.add_argument("--" + k, type=type(v), default=v)
A = ap.parse_args()
rng = np.random.default_rng(20261221)

# training passages: pages outside validation/test, and not word-for-word copies of a held-out passage
held = {row("body", i).tobytes() for i in np.where(CPART != 0)[0] if len(row("body", i)) > 5}
tr = np.array([i for i in np.where(CPART == 0)[0] if row("body", i).tobytes() not in held])
log("training passages", len(tr))

keep, Wv, cnt, total = count_vectors(tr, ("title", "head", "body", "q"), A.dim, 3)
mean = ((1 / (1 + cnt / (total * A.a))) * cnt) @ Wv; mean /= np.linalg.norm(mean)
Wv = Wv - np.outer(Wv @ mean, mean)
feat = Features(keep, A.buckets)
V = feat.V
E = np.zeros((V + A.buckets, A.dim), np.float32); E[:V] = Wv
n = np.zeros(A.buckets)
names = list(STEMS)
words_of = collections.defaultdict(list)
for t in np.unique(passage_rows(tr)[0]): words_of[TSTEM[t]].append(TYPES[t])
for r, s in enumerate(keep):
    for w in words_of.get(s, [names[s]]):
        for g in tk.ngrams(w[:40]):
            b = tk.fnv1a(g) % A.buckets; E[V + b] += Wv[r]; n[b] += 1
E[V:] *= (.5 / np.maximum(n, 1))[:, None]
lw = np.append(np.log(1 / (1 + cnt / (total * A.a))), np.log(.7)).astype(np.float32)
params = {"E": mx.array(E), "lw": mx.array(lw)}
log("vocabulary", V, "n-gram buckets used", int((n > 0).sum()))

# ---------------------------------------------------------------- training pairs
by_doc = collections.defaultdict(list)
for i in tr: by_doc[DOC[i]].append(i)
qa, summ, title, sib = [], [], [], []
for d, l in by_doc.items():
    lessons = [i for i in l if KIND[i] == 4]
    prose = [i for i in l if KIND[i] == 1]
    for i in l:
        if KIND[i] == 5 and len(row("q", i)) >= 2: qa.append((i, d, lessons))
        if KIND[i] == 0 and prose: summ.append((i, d, prose))
    cand = [i for i in l if KIND[i] in (1, 4, 0, 2)]
    if cand and len(row("title", l[0])): title.append((d, cand))
    if len(cand) > 1: sib.append(cand)
spanable = np.array([i for i in tr if len(row("body", i)) >= 12])
log("pairs: qa", len(qa), "summary", len(summ), "title", len(title), "sibling pages", len(sib), "span passages", len(spanable))
empty = np.zeros(0, np.int32)

def pick(l): return l[rng.integers(len(l))]

# hard negatives: high BM25 score for the question, but another page
neg = {}
if A.hard:
    bm = BM25(tr)
    for key, items, text in (("qa", qa, lambda x: row("q", x[0])), ("summ", summ, lambda x: row("body", x[0]))):
        qptr, qid = lists_to_ragged([np.unique(TSTEM[text(x)]) for x in items])
        ids, _ = __import__("lib")._bm25_top(qptr, qid.astype(np.int64), bm.M.indptr.astype(np.int64), bm.M.indices.astype(np.int64), bm.M.data, len(tr), 30)
        out = []
        for x, r in zip(items, ids):
            c = [tr[j] for j in r if j >= 0 and DOC[tr[j]] != x[1]][:15]
            out.append(c or [pick(tr)])
        neg[key] = out
        log("hard negatives", key)

def epoch_pairs():
    """list of (query types, positive types, page, negative passage or None)."""
    out = []
    for rep in range(A.qarep):
        for n_, (i, d, lessons) in enumerate(qa):
            p = i if (rep < 2 or not lessons) else pick(lessons)
            out.append((row("q", i), passage_text(p), d, pick(neg["qa"][n_]) if neg else None))
    for n_, (i, d, prose) in enumerate(summ):
        if rng.random() < .6:
            out.append((row("body", i), passage_text(pick(prose), rng.random() < .4), d, pick(neg["summ"][n_]) if neg else None))
    for k in rng.permutation(len(title))[:60000]:
        d, cand = title[k]; p = pick(cand)
        out.append((row("title", p), passage_text(p, False), d, None))
    for p in rng.choice(spanable, A.span, replace=False):
        b = row("body", p); L = int(rng.integers(3, 11)); s = int(rng.integers(0, len(b) - L))
        q = b[s:s + L][rng.random(L) < .85]
        rest = np.concatenate((b[:s], b[s + L:])) if rng.random() < .6 else b
        out.append((q if len(q) else b[s:s + 2], np.concatenate((row("title", p), row("head", p), rest)), DOC[p], None))
    for k in rng.integers(len(sib), size=50000):
        l = sib[k]; a, b = rng.choice(len(l), 2, replace=False)
        out.append((passage_text(l[a], False), passage_text(l[b]), DOC[l[a]], None))
    return [out[k] for k in rng.permutation(len(out))]

def loss_fn(params, logit_scale, qs, ps, mask, B):
    q = encode_batch(params, feat, qs); p = encode_batch(params, feat, ps)
    s = mx.exp(logit_scale["s"])
    S = s * (q @ p.T) + mask
    d = mx.arange(B)
    l1 = -(mx.take_along_axis(S, d[:, None], 1).squeeze() - mx.logsumexp(S, axis=1)).mean()
    S2 = S[:, :B]
    l2 = -(mx.take_along_axis(S2, d[:, None], 1).squeeze() - mx.logsumexp(S2, axis=0)).mean()
    return (l1 + l2) / 2

def evaluate_val(params):
    r = run_all(searcher(params, feat), A.name, splits=("val",))
    return (r["val_qa"]["mrr"] + r["val_summary"]["mrr"]) / 2, r

ls = {"s": mx.array(float(np.log(A.scale)))}
opts = {"E": optim.Adam(A.lr, bias_correction=True), "lw": optim.Adam(A.lrw, bias_correction=True), "s": optim.Adam(.01, bias_correction=True)}
grad = mx.value_and_grad(loss_fn, argnums=[0, 1])
def save(tag, params):
    np.savez(W + f"/{A.name}_{tag}.npz", E=np.array(params["E"]), lw=np.array(params["lw"]), keep=keep, buckets=A.buckets)

best, r0 = evaluate_val(params)
history = [{"epoch": 0, "val": r0}]
save("init", params); save("best", params)
steps_total = None
for ep in range(1, A.epochs + 1):
    pairs = epoch_pairs(); steps = len(pairs) // A.batch
    if steps_total is None: steps_total = steps * A.epochs; done = 0
    tot = 0
    for st in range(steps):
        b = pairs[st * A.batch:(st + 1) * A.batch]
        qs = [x[0] for x in b]; ps = [x[1] for x in b]; pd = [x[2] for x in b]
        hard = [x[3] for x in b if x[3] is not None]
        ps += [passage_text(h) for h in hard]; pd += [DOC[h] for h in hard]
        pd = np.array(pd); B = len(b)
        same = pd[None, :] == pd[:B, None]
        same[np.arange(B), np.arange(B)] = False
        mask = mx.array(np.where(same, -1e9, 0).astype(np.float32))
        loss, (g, gs) = grad(params, ls, qs, ps, mask, B)
        decay = max(.1, 1 - done / steps_total); done += 1
        opts["E"].learning_rate = A.lr * decay; opts["lw"].learning_rate = A.lrw * decay
        params["E"] = opts["E"].apply_gradients({"x": g["E"]}, {"x": params["E"]})["x"]
        params["lw"] = opts["lw"].apply_gradients({"x": g["lw"]}, {"x": params["lw"]})["x"]
        ls = opts["s"].apply_gradients(gs, ls)
        mx.eval(params, ls, loss); tot += loss.item()
        if st in (1, 5, 20, 50) or st % 100 == 0: log("epoch", ep, "step", st, "/", steps, "loss", round(tot / (st + 1), 3), "GB active/peak", round(mx.get_active_memory()/1e9, 1), round(mx.get_peak_memory()/1e9, 1))
    mx.clear_cache()
    score, r = evaluate_val(params)
    history.append({"epoch": ep, "loss": tot / steps, "val": r, "scale": float(mx.exp(ls["s"]).item())})
    json.dump({"args": vars(A), "history": history}, open(W + f"/{A.name}_history.json", "w"), indent=1)
    save(f"ep{ep}", params)
    if score > best: best = score; save("best", params); log("best so far", ep, round(score, 4))
log("done, best", best)
