"""Step 1d and step 2: the new validation set and pool, all training pairs, and new hard negatives chosen by S.
usage: data.py pool    (needs emb/S0_all.npy: the corpus encoded with the passage run's best, used before S is chosen)
       data.py pairs   (needs S.pt and emb/S_all.npy). No test question is read."""
import sys as _s; STAGE = _s.argv[1]
import os, sys, json, random, collections, time
os.environ["IM_VARIANT"] = "_c"; R = "WORK_FOLDER"; L = R + "/large"; V2 = L + "/v2"
sys.path.insert(0, R + "/src"); sys.path.insert(0, L)
from lib import *
import lib, mlx.core as mx
from mlxq import Encoder, Tok, encode, load_run
docs, chunks = jl("docs.jsonl"), jl("chunks.jsonl"); rng = random.Random(20261224)
def text(i, title=True, head=True):
    c = chunks[i]; return " . ".join(x for x in ((tk.plain(docs[c["d"]]["l"]) if title else ""), "" if (c.get("q") or not head) else c.get("h", ""), tk.plain(c["t"])) if x)
INS = "Instruct: Given a web search query, retrieve relevant passages that answer the query\nQuery: "
held = {row("body", i).tobytes() for i in np.where(CPART != 0)[0] if len(row("body", i)) > 5}
tr = np.array([int(i) for i in np.where(CPART == 0)[0] if row("body", i).tobytes() not in held]); trset = set(tr.tolist())
allby = collections.defaultdict(list)
for i in range(N): allby[int(DOC[i])].append(i)
J = lambda f: json.load(open(f))

# ---- validation questions, by group
seen = set(); items = []
for i in np.where(CPART == 1)[0]:
    c = chunks[i]
    if c["k"] == "qa" and len(row("q", i)) >= 2 and tk.normalize(c["q"]) not in seen:
        seen.add(tk.normalize(c["q"])); items.append({"set": "lesson", "q": tk.plain(c["q"]), "doc": int(DOC[i]), "chunk": int(i)})
for name, f in (("fact", L + "/facts/facts_val.json"), ("section", V2 + "/sections_val.json"), ("spelling", V2 + "/spelling_val.json")):
    items += [{"set": name, "q": x["q"], "doc": x["doc"], "chunk": x["chunk"]} for x in J(f)]
items += [dict(x, set="summary") for x in SPLIT["val"]["summary"]]
# the relation left out of all training, to see whether what is learned carries over: the few validation-page questions, and
# (as a second look, on pages training does see) the training-page questions of that relation. Never in the main number.
HELD = "buried_in"
items += [{"set": "heldrel", "q": x["q"], "doc": x["doc"], "chunk": x["chunk"], "from": p} for p in ("val", "train") for x in J(L + f"/facts/facts_{p}.json") if x["rel"] == HELD]
# a quarter of the validation pages set aside, to be used once, on the finalist against S
val_pages = sorted({x["doc"] for x in items if CPART[x["chunk"] if "chunk" in x else allby[x["doc"]][0]] == 1})
CONFIRM = sorted(random.Random(77).sample(val_pages, len(val_pages) // 4))
log("validation questions", collections.Counter(x["set"] for x in items))

# ---- vectors of the whole usable corpus, and the model that made them
TAG = "S0" if STAGE == "pool" else "S"
assert int(open(L + f"/emb/{TAG}_all.npy.done").read()) == N
P = np.load(L + f"/emb/{TAG}_all.npy")
S_DIR = R + "/bases/harrier-0.6b"; tok = Tok(S_DIR); model = load_run(S_DIR, L + ("/runs/passage/best.pt" if STAGE == "pool" else "/S.pt"))
def embed(qs): return encode(model, tok([INS + q for q in qs], 96))
def search(Q, rows, k):
    """rows of the k most similar passages among `rows`, best first"""
    M = mx.array(P[rows].astype(np.float32)); out = []
    for a in range(0, len(Q), 512):
        s = mx.array(Q[a:a + 512]) @ M.T; top = mx.argpartition(-s, k, axis=1)[:, :k]
        order = mx.argsort(-mx.take_along_axis(s, top, axis=1), axis=1)
        out.append(np.array(mx.take_along_axis(top, order, axis=1))); mx.eval(s)
    return np.asarray(rows)[np.concatenate(out)]

if STAGE == "pool":
    # ---- neutral pool: right passages, BM25's 50, the same number of nearest from the untouched base and from S0, 30,000 random
    qs = [x["q"] for x in items]
    near_s = search(embed(qs), np.arange(N), 20)
    P = np.load(L + "/emb/base_all.npy"); model = load_run(S_DIR); near_base = search(embed(qs), np.arange(N), 20)
    full = BM25(ALL); near_b, _ = full.top(qs, K=50)
    pool = set()
    for x in items:
        g = allby[x["doc"]]; pool.update([x["chunk"]] if "chunk" in x else []); pool.update(rng.sample(g, min(12, len(g))))
    pool |= {int(i) for l in (near_s, near_base) for r in l for i in r} | {int(i) for r in near_b for i in r if i >= 0}
    pool |= set(rng.sample(range(N), 30000))
    pool -= {i for x in items if x["set"] == "summary" for i in allby[x["doc"]] if chunks[i]["k"] != "prose"}
    pool = sorted(pool)
    log("neutral pool", len(pool))
    json.dump({"k": 20, "confirm": CONFIRM, "held": HELD, "items": items, "pool": [{"i": i, "d": int(DOC[i]), "c": docs[int(DOC[i])]["c"], "k": chunks[i]["k"], "t": text(i)} for i in pool]}, open(V2 + "/valpool.json", "w"))
    rows = np.array(pool); ids, sc = BM25(rows).top(qs, K=1000); pos = {int(r): n for n, r in enumerate(rows)}
    np.savez(V2 + "/valbm.npz", ids=np.array([[pos.get(int(i), -1) for i in r] for r in ids], np.int32), sc=sc)
    log("BM25 over the pool done")
    sys.exit(0)

# ---- training pairs: yesterday's, plus the museum questions
D = J(L + "/ft_data.json"); pairs = D["pairs"]; old_n = len(pairs)
evalq = {tk.normalize(x["q"]) for s in ("val", "test") for x in SPLIT[s]["qa"]} | {tk.normalize(x["q"]) for x in items}
new = []; rel = {}
for kind, f in (("fact", L + "/facts/facts_train.json"), ("section", V2 + "/sections_train.json"), ("spell", V2 + "/spelling_train.json")):
    for x in J(f):
        if x["chunk"] in trset and tk.normalize(x["q"]) not in evalq:
            if "rel" in x: rel[old_n + len(new)] = x["rel"]
            new.append([kind, x["q"], x["chunk"], x["doc"], "nohead" if kind == "section" and rng.random() < .5 else True])
log("new pairs", collections.Counter(p[0] for p in new))
label = {int(d): tk.normalize(docs[int(d)]["l"]) for d in np.unique(DOC[tr])}
def ws(i): return frozenset(row("body", i).tolist())
def near(a, b):
    x, y = ws(a), ws(b); return bool(x) and len(x & y) / len(x | y) > .6
def ok(j, p):
    d = int(DOC[j]); return d != p[3] and label.get(d) != label.get(p[3]) and not near(j, p[2])
bm = BM25(tr); qptr, qid = lists_to_ragged([np.unique(np.array(query_stems(p[1]), np.int32)) for p in new])
ids, _ = lib._bm25_top(qptr, qid.astype(np.int64), bm.M.indptr.astype(np.int64), bm.M.indices.astype(np.int64), bm.M.data, len(tr), 40)
prose_tr = [int(i) for i in tr if KIND[i] in (1, 4)]
for p, r in zip(new, ids):
    cand = [int(tr[j]) for j in r if j >= 0 and ok(int(tr[j]), p)]
    pr = [j for j in cand if KIND[j] in (1, 4)][:8]
    while len(pr) < 3:
        j = rng.choice(prose_tr)
        if ok(j, p): pr.append(j)
    p += [cand[:12], [], pr]
log("BM25 negatives of the new pairs done")
pairs = pairs + new

# ---- step 2: negatives chosen by S, ranks 5 to 50, different pages
use = [n for n, p in enumerate(pairs) if p[0] != "qa" and p[0] != "qa-lesson"]
Q = embed([pairs[n][1] for n in use]); top = search(Q, tr, 60); log("S searched", len(use), "questions")
# pages that turn up for very many questions (hubs) must not fill the negatives
hub = collections.Counter(d for r in top for d in {int(DOC[int(j)]) for j in r[:50]})
mean = sum(hub.values()) / len(hub); CAP = int(round(4 * mean))
print("pages seen in any top 50:", len(hub), "mean questions per page", round(mean, 1), "cap on uses as a wrong passage", CAP)
for d, c in hub.most_common(20): print("  in", c, "top-50 lists:", docs[d]["id"])
mined = {}; used = collections.Counter(); order = list(range(len(use))); rng.shuffle(order)
for m in order:
    n = use[m]; p = pairs[n]; pages = set(); c = []
    for rank, j in enumerate(top[m][:50], 1):
        j = int(j); d = int(DOC[j])
        if rank < 5 or d in pages or used[d] >= CAP or not ok(j, p): continue
        pages.add(d); c.append(j)
    mined[n] = rng.sample(c, min(len(c), 12))
    for j in mined[n]: used[int(DOC[j])] += 1
json.dump({"cap": CAP, "mean": mean, "worst": [[docs[d]["id"], c] for d, c in hub.most_common(20)]}, open(V2 + "/hubs.json", "w"))
log("mined", len(mined), "mean per question", round(float(np.mean([len(v) for v in mined.values()])), 1))
need = {p[2] for p in pairs} | {j for p in pairs for l in p[5:] for j in l} | {j for v in mined.values() for j in v}
T = dict(D["text"]); T.update({str(i): text(i) for i in need if str(i) not in T})
json.dump({"pairs": pairs, "old_pairs": old_n, "rel": rel, "held": HELD, "text": T, "bare": D["bare"], "nohead": {str(p[2]): text(p[2], True, False) for p in new if p[4] == "nohead"},
           "doc": {str(i): int(DOC[int(i)]) for i in T}, "mined_s": mined}, open(V2 + "/ft_data.json", "w"))
log("done; rows with text", len(T))
