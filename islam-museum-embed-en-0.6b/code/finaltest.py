"""The final test, run once (PROGRESS.md, 24 Dec ~08:20): finaltest.py <finalist run in runs2/>
Full-corpus scores: BM25, base, finalist ("tuned"), each combined with BM25, and model 1.1.0. Share of the hybrid chosen on validation."""
import os, sys, json, importlib.util; os.environ["IM_VARIANT"] = "_c"
import numpy as np
E_ = "WORK_FOLDER"; R = E_ + "/large"
run = sys.argv[1]
DRY = os.environ.get("DRY") == "1"      # rehearsal on validation data only: no test question is read
OUTNAME = run + ("-dry" if DRY else "")
assert DRY or not os.path.exists(f"{R}/results/{run}.json"), "the final test has been run already"
sys.path.insert(0, E_ + "/src")
from lib import *
import tokenizer as tk
sys.path.insert(0, R); import mlx.core as mx
from mlxq import Tok, Encoder, load_run, encode
mx.set_cache_limit(8 * 1024**3)
BASENAME = "harrier-0.6b"; BASE = E_ + "/bases/" + BASENAME
INS = "Instruct: Given a web search query, retrieve relevant passages that answer the query\nQuery:" + (" " if "harrier" in BASENAME else "")
BTAG = "base" if "harrier" in BASENAME else "base4b"; tok_ = Tok(BASE)
def enc(model, texts, L=320): return encode(model, tok_(texts, L))
docs, chunks = jl("docs.jsonl"), jl("chunks.jsonl")
if DRY: SPLIT["test"] = SPLIT["val"]
SUB = json.load(open(W + "/subject_sets.json")); EX = json.load(open(ROOT + "/examples/questions.json"))
trows = np.array([i for i in range(N) if docs[chunks[i]["d"]]["s"] == "t"]); quran = np.array([c["k"] == "quran" for c in chunks])
TASKS = {f"{s}_{k}": (SPLIT[s][k], "prose" if k == "summary" else "all") for s in ("val", "test") for k in ("qa", "summary")}
FACTS = json.load(open(R + "/facts/facts_" + ("val" if DRY else "test") + ".json")); TASKS["test_fact"] = (FACTS, "all")
TASKS["test_verse"] = (SUB["verse"], "noquran"); TASKS["test_theory"] = (SUB["theory"], "theorybare")
TASKS["examples"] = ([{"q": q, "doc": -1} for l in EX.values() for q in l], "all")
import subprocess, re
SRC = "SITE_SEARCH_CODE/eval/questions.mjs"
js = f'const m=await import("{SRC}");const f=(s)=>s.filter(x=>x[1]).map(x=>[x[0],x[1].source,x[1].flags]);console.log(JSON.stringify(f(m.DEV).concat(f(m.HELD))))'
SITEQ = json.loads(subprocess.run(["node", "--input-type=module", "-e", js], capture_output=True, text=True, check=True).stdout)
TASKS["site"] = ([{"q": q, "doc": -1, "rx": re.compile(r, re.I if "i" in fl else 0)} for q, r, fl in SITEQ], "all")
if DRY:
    TASKS.pop("test_verse"); TASKS.pop("test_theory")
    TASKS["site"] = ([dict(x, rx=re.compile(".")) for x in TASKS["val_qa"][0][:50]], "all"); SUB = {k: [] for k in SUB}
INDEX = {"all": ALL, "prose": PROSE, "noquran": ALL[~quran], "theorybare": ALL}
def bm_index(name):
    if name == "prose": return BM25(PROSE, ("body",))
    if name != "theorybare": return BM25(INDEX[name])
    p, d = F["title"]; inside = np.isin(np.arange(N), trows); lens = np.diff(p); keep = np.repeat(~inside, lens); lens = np.where(inside, 0, lens)
    F["title"] = (np.concatenate(([0], np.cumsum(lens))).astype(np.int64), d[keep]); b = BM25(ALL); F["title"] = (p, d); return b
BMS = {n: bm_index(n) for n in INDEX}
found = {"bm25": {t: BMS[ix].top([x["q"] for x in items]) for t, (items, ix) in TASKS.items()}}
log("keyword search done")
def dense(tag):
    model = load_run(BASE, None if tag == BTAG else f"{R}/runs2/{tag}/best.pt")
    A_ = np.load(f"{R}/emb/{tag}_all.npy", mmap_mode="r"); Tb = np.load(f"{R}/emb/{tag}_theorybare.npy")
    out = {}
    for name in ("all", "prose", "noquran", "theorybare"):
        if name == "prose":   # the summary test searches prose bodies without titles, as for the other models
            M = enc(model, [tk.plain(chunks[i]["t"]) for i in PROSE])
        elif name == "theorybare": M = np.array(A_, np.float32); M[trows] = Tb
        else: M = np.array(A_[INDEX[name]], np.float32)
        M = mx.array(M.astype(np.float32))
        for t, (items, ix) in TASKS.items():
            if ix != name: continue
            Q = enc(model, [INS + x["q"] for x in items]); ids, sc = [], []
            for a in range(0, len(items), 128):
                S = mx.array(Q[a:a + 128]) @ M.T; i = mx.argpartition(-S, 1000, axis=1)[:, :1000]; v = mx.take_along_axis(S, i, axis=1)
                o = mx.argsort(-v, axis=1); i, v = mx.take_along_axis(i, o, axis=1), mx.take_along_axis(v, o, axis=1)
                ids.append(INDEX[name][np.array(i)]); sc.append(np.array(v))
            out[t] = (np.concatenate(ids), np.concatenate(sc))
        del M; mx.clear_cache(); log(tag, name)
    return out
found["base"] = dense(BTAG); found["tuned"] = dense(run)
def small():                                           # the word-table model 1.1.0, on the same tasks
    sys.path.insert(0, E_ + "/release-model-1.1"); from islam_embed import Model
    m = Model(E_ + "/release-model-1.1")
    def text(i, title=True):
        c = chunks[i]; return " . ".join(x for x in ((docs[c["d"]]["l"] if title else ""), "" if c.get("q") else c.get("h", ""), c["t"]) if x)
    Pa = m.encode([text(i) for i in range(N)]); out = {}
    Pp = m.encode([chunks[i]["t"] for i in PROSE]); Pt = Pa.copy(); Pt[trows] = m.encode([text(i, False) for i in trows])
    for t, (items, ix) in TASKS.items():
        P_, rows_ = {"all": (Pa, ALL), "prose": (Pp, PROSE), "noquran": (Pa[INDEX["noquran"]], INDEX["noquran"]), "theorybare": (Pt, ALL)}[ix]
        out[t] = dense_top(m.encode([x["q"] for x in items]), P_, rows_)
    log("model 1.1.0 done")
    return out
found["model1"] = small()
res, ranks = {}, {}
TEXT = {}
def plain_(i):
    if i not in TEXT: c = chunks[i]; TEXT[i] = tk.plain(" . ".join(x for x in (docs[c["d"]]["l"], "" if c.get("q") else c.get("h", ""), c["t"]) if x))
    return TEXT[i]
def match_ranks(ids, items):                          # rank of the first page with a passage that says what a right answer must say
    out = []
    for l, x in zip(ids, items):
        seen, r = [], 0
        for i in l:
            if i < 0 or len(seen) >= 100: break
            d = int(DOC[i])
            if d not in seen: seen.append(d)
            if x["rx"].search(plain_(int(i))): r = seen.index(d) + 1; break
        out.append(r)
    return np.array(out)
def put(method, t, ids):
    if t == "examples": return
    r = match_ranks(ids, TASKS[t][0]) if t == "site" else page_ranks(ids, [x["doc"] for x in TASKS[t][0]]); ranks[f"{method}:{t}"] = r.tolist(); res.setdefault(t, {})[method] = metrics(r)
for m, d in found.items():
    for t, (ids, _) in d.items(): put(m, t, ids)
alphas = {}
for m in ("base", "tuned"):
    best = None
    for al in (.3, .4, .5, .6, .7, .8, .9):
        s = sum(metrics(page_ranks(hybrid(*found[m][t], *found["bm25"][t], al), [x["doc"] for x in TASKS[t][0]]))["mrr"] for t in ("val_qa", "val_summary"))
        if best is None or s > best[0]: best = (s, al)
    alphas[m] = al = best[1]; log("mix for", m, al)
    for t in TASKS:
        h = hybrid(*found[m][t], *found["bm25"][t], al); put("hybrid_" + m, t, h)
        if t == "examples": found.setdefault("hybrid_" + m, {})[t] = (h, None)
# the card questions again without any that nearly repeat a training question
leak = json.load(open(E_ + "/multi/clean/leak_" + ("val" if DRY else "test") + ".json")); assert len(leak) == len(TASKS["test_qa"][0])
far = np.array(leak) < .6
for k in [k for k in ranks if k.endswith(":test_qa")]:
    r = np.array(ranks[k])[far]; ranks[k + "_noleak"] = r.tolist(); res.setdefault("test_qa_noleak", {})[k.split(":")[0]] = metrics(r)
log("card questions with no near copy in training", int(far.sum()), "of", len(far))
# by subject, test questions only
rows = []
for task, sub_task, key in (("review card", "test_qa", "card"), ("summary to prose", "test_summary", "description"), ("verse to al-Tabari note", "test_verse", "verse"), ("chapter title to chapter", "test_theory", "theory")):
    if DRY: break
    items = TASKS[sub_task][0]; by = {}
    for j, x in enumerate(SUB[key]):
        assert x["doc"] == items[j]["doc"]
        for s in x["subjects"]: by.setdefault(s, []).append(j)
    for s, ix in sorted(by.items()):
        rows.append({"subject": s, "task": task, "n": len(ix), **{m: float(np.mean([0 < ranks[f"{m}:{sub_task}"][j] <= 10 for j in ix])) for m in ("bm25", "model1", "base", "tuned", "hybrid_base", "hybrid_tuned")}})
rng = np.random.default_rng(1); boot = {}
def keys_(t):           # the page of each question; site questions have none, so each is its own
    if t == "site": return np.arange(len(TASKS[t][0]))
    d = np.array([x["doc"] for x in TASKS["test_qa" if t == "test_qa_noleak" else t][0]]); return d[far] if t == "test_qa_noleak" else d
for t in ("test_qa", "test_qa_noleak", "test_summary", "test_fact", "site"):
    pages, inv = np.unique(keys_(t), return_inverse=True); c = np.bincount(inv); draw = rng.integers(len(pages), size=(4000, len(pages)))
    for a, b in (("tuned", "base"), ("tuned", "bm25"), ("hybrid_tuned", "bm25"), ("hybrid_tuned", "hybrid_base"), ("tuned", "model1")):
        ra, rb = np.array(ranks[f"{a}:{t}"]), np.array(ranks[f"{b}:{t}"])
        for name, f in (("top10", lambda r: ((r > 0) & (r <= 10)) * 1.0), ("mrr", lambda r: np.where(r > 0, 1 / np.maximum(r, 1), 0.0))):
            d = f(ra) - f(rb); m = np.bincount(inv, weights=d)[draw].sum(1) / c[draw].sum(1)
            boot[f"{t} {name}: {a} - {b}"] = [float(d.mean()), float(np.quantile(m, .025)), float(np.quantile(m, .975))]
# the 24 questions
SITES = {"m": "https://islam.museum", "u": "https://university.islam.museum", "s": "https://school.islam.museum", "t": "https://theory.islam.museum"}
ex = []
for n, x in enumerate(TASKS["examples"][0]):
    e = {"n": n + 1, "q": x["q"], "level": [k for k, l in EX.items() for _ in l][n], "results": {}}
    for m in ("tuned", "bm25", "hybrid_tuned", "base"):
        seen, out = set(), []
        for i in found[m]["examples"][0][n]:
            d = int(DOC[i])
            if i < 0 or d in seen: continue
            seen.add(d); out.append({"title": docs[d]["l"], "url": SITES[docs[d]["s"]] + docs[d]["p"], "passage": " ".join(tk.plain(chunks[int(i)]["t"]).split()), "row": int(i)})
            if len(out) == 3: break
        e["results"][m] = out
    ex.append(e)
os.makedirs(f"{R}/results", exist_ok=True)
json.dump({"run": run, "alpha": alphas, "scores": res, "subjects": rows, "bootstrap": boot, "noleak_n": int(far.sum()), "ranks": ranks}, open(f"{R}/results/{OUTNAME}.json", "w"), indent=1)
json.dump(ex, open(f"{R}/results/{OUTNAME}_examples.json", "w"), ensure_ascii=False, indent=1)
for t, v in res.items(): log(t, {m: (round(x["r1"], 3), round(x["r10"], 3), round(x["mrr"], 3)) for m, x in v.items()})
log(boot)
