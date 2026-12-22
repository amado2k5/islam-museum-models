"""Score the finished package (the numpy loader itself) next to BM25, with the two combined."""
from lib import *
from evaluate import run_all
from islam_embed import Model
import random, sys

KIND_ = sys.argv[1] if len(sys.argv) > 1 else "static"
chunks, docs = jl("chunks.jsonl"), jl("docs.jsonl")
def text(i, title=True):
    c = chunks[i]; return " . ".join(x for x in ((docs[c["d"]]["l"] if title else ""), "" if c.get("q") else c.get("h", ""), c["t"]) if x)
if KIND_ == "static":
    M = Model(os.environ.get("IM_PKG", ROOT + "/package")); enc = M.encode
    encode_texts = lambda rows, title=True: enc([text(i, title) for i in rows])
    encode_bodies = lambda rows: enc([chunks[i]["t"] for i in rows])
else:
    from bert import *
    from tokenizers import Tokenizer
    tok = Tokenizer.from_file(W + "/wordpiece.json"); CFG["vocab"] = tok.get_vocab_size()
    BC_ = json.load(open(W + "/bert_cfg.json")); CFG["layers"] = BC_["layers"]; L_ = BC_["maxlen"]
    import functools, bert as _b; encode = functools.partial(_b.encode, maxlen=L_)
    bm_ = Bert(CFG); bm_.load_weights(W + "/bert_best.safetensors")
    S = {k: dict(np.load(W + f"/wp_{k}.npz")) for k in ("full", "body")}
    seqs = lambda k, rows: [S[k]["ids"][S[k]["ptr"][i]:S[k]["ptr"][i + 1]] for i in rows]
    enc = lambda ts: encode(bm_, [np.array(e.ids, np.int32) for e in tok.encode_batch([tk.plain(t) for t in ts], add_special_tokens=False)])
    encode_texts = lambda rows, title=True: encode(bm_, seqs("full", rows)) if title else enc([text(i, False) for i in rows])
    encode_bodies = lambda rows: encode(bm_, seqs("body", rows))
Pa = encode_texts(range(N)); log("encoded all passages")
Pp = encode_bodies(PROSE); log("encoded prose bodies")
bm_all, bm_prose = BM25(ALL), BM25(PROSE, ("body",))
def dense(qs, which):
    return dense_top(enc(qs), Pp if which == "summary" else Pa, PROSE if which == "summary" else ALL)
def bm(qs, which):
    return (bm_prose if which == "summary" else bm_all).top(qs)
def hyb(alpha):
    def top(qs, which):
        a, b = dense(qs, which), bm(qs, which)
        return hybrid(*a, *b, alpha), None
    return top

res = {"model": run_all(dense, "model")}
res["BM25"] = run_all(bm, "BM25")
scores = {}
for alpha in (.1, .2, .3, .4, .5, .6, .7):
    r = run_all(hyb(alpha), f"hybrid {alpha}", splits=("val",))
    scores[alpha] = (r["val_qa"]["mrr"] + r["val_summary"]["mrr"]) / 2
alpha = max(scores, key=scores.get); log("alpha chosen on validation", alpha)
res["hybrid"] = run_all(hyb(alpha), "hybrid", splits=("test",)); res["alpha"] = alpha; res["val_alpha_scores"] = scores

# ---- names typed another way: titles of held-out museum person/place pages, one spelling change each (made up by rule)
rng = random.Random(7)
def respell(s):
    rules = [("q", "k"), ("ee", "i"), ("i", "ee"), ("u", "ou"), ("a", "aa"), ("kh", "k"), ("dh", "d"), ("th", "t"), ("h", "")]
    w = tk.normalize(s).split()
    cand = [(j, a, b) for j, x in enumerate(w) if len(x) > 4 and x not in tk.STOP for a, b in rules if a in x[1:]]
    if not cand: return None
    j, a, b = rng.choice(cand); k = w[j].index(a, 1); w[j] = w[j][:k] + b + w[j][k + len(a):]
    return " ".join(w)
pages = [d for d in SPLIT["test_pages"] if docs[d]["s"] == "m" and docs[d].get("c") in ("person", "place", "building", "work")]
rng.shuffle(pages)
items = []
for d in pages:
    q = respell(docs[d]["l"])
    if q: items.append((q, d))
    if len(items) == 1000: break
res["spelling"] = {}
for name, top in (("model", dense), ("BM25", bm), ("hybrid", hyb(alpha))):
    ids, _ = top([q for q, _ in items], "qa")
    res["spelling"][name] = metrics(page_ranks(ids, [d for _, d in items])); log("respelled names", name, res["spelling"][name])

# ---- the founder's own question list (never used for training or tuning): does the passage say what the answer must say?
src = "SITE_SEARCH_CODE/eval/questions.mjs"
import subprocess
js = f'const m=await import("{src}");const f=(s)=>s.filter(x=>x[1]).map(x=>[x[0],x[1].source,x[1].flags]);console.log(JSON.stringify({{dev:f(m.DEV),held:f(m.HELD)}}))'
sets = json.loads(subprocess.run(["node", "--input-type=module", "-e", js], capture_output=True, text=True, check=True).stdout)
res["founder"] = {}
for sname, items in sets.items():
    for name, top in (("model", dense), ("BM25", bm), ("hybrid", hyb(alpha))):
        ids, _ = top([x[0] for x in items], "qa")
        ranks = []
        for (q, pat, fl), r in zip(items, ids):
            rx = re.compile(pat, re.I if "i" in fl else 0)
            ranks.append(next((k + 1 for k, i in enumerate(list(r)[:100]) if rx.search(tk.plain(text(int(i))))), 0))
        res["founder"][f"{sname}_{name}"] = metrics(np.array(ranks)); log("founder", sname, name, res["founder"][f"{sname}_{name}"])
# ---- Theory of Islam chapters held out of supervised training: can the chapter's title find a passage of that chapter?
# The titles are taken out of the theory passages in the index, for the model and for BM25 alike.
if "theory_test" in SPLIT:
    items = SPLIT["theory_test"]; tq = [x["q"] for x in items]; gold = [x["doc"] for x in items]
    trows = np.array([i for i in range(N) if docs[chunks[i]["d"]]["s"] == "t"])
    Pt = Pa.copy(); Pt[trows] = encode_texts(trows, False)
    p, d = F["title"]; lens = np.diff(p); keep = np.repeat(~np.isin(np.arange(N), trows), lens)
    lens = np.where(np.isin(np.arange(N), trows), 0, lens)
    F["title"] = (np.concatenate(([0], np.cumsum(lens))).astype(np.int64), d[keep]); bm_t = BM25(ALL); F["title"] = (p, d)
    res["theory"] = {}
    for name, ids in (("model", dense_top(enc(tq), Pt, ALL)[0]), ("BM25", bm_t.top(tq)[0])):
        res["theory"][name] = metrics(page_ranks(ids, gold)); log("theory", name, res["theory"][name])
json.dump(res, open(W + f"/results_final_{KIND_}.json", "w"), indent=1)
