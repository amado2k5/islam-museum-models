"""Finalists on every usable passage with validation questions only (the pool is easier than the whole corpus).
usage: fullval.py TAG [TAG ...]   (emb/<TAG>_all.npy from encode_all.py; model: S.pt for S, runs2/<TAG>/last state for a run)"""
import os, sys, json, numpy as np, mlx.core as mx
R = "WORK_FOLDER/large"; sys.path.insert(0, R)
from mlxq import *
V = json.load(open(R + "/v2/valpool.json")); items = V["items"]; conf = set(V["confirm"])
B = R.replace("/large", "/bases/harrier-0.6b"); tok = Tok(B)
INS = "Instruct: Given a web search query, retrieve relevant passages that answer the query\nQuery: "
os.environ["IM_VARIANT"] = "_c"; sys.path.insert(0, R.replace("/large", "/src"))
from lib import DOC
DOC = np.asarray(DOC); out = json.load(open(R + "/runs2/fullval.json")) if os.path.exists(R + "/runs2/fullval.json") else {}
# as in the test pool: a summary question stands word for word in its page's cards, so those cards are left out for that group
SP = {x["doc"] for x in items if x["set"] == "summary"}
CARDS = np.array([json.loads(l)["k"] != "prose" for l in open(R.replace("/large", "/corpus_c/chunks.jsonl"))]) & np.isin(DOC, list(SP))
# 201 real people's questions (validation only, never training): any listed page counts, so the score is a floor
REAL = json.load(open(R.replace("/large", "/outside/real_questions_val.json")))["questions"]
num = {json.loads(l)["id"]: n for n, l in enumerate(open(R.replace("/large", "/corpus_c/docs.jsonl")))}
for tag in sys.argv[1:]:
    import glob
    pt = None if tag == "base" else (R + "/S.pt" if tag == "S" else sorted(glob.glob(R + "/runs/passage/snapshots/*-best.pt"))[0] if tag == "p1000" else f"{R}/runs2/{tag}/best.pt")
    model = load_run(B, pt); Q = encode(model, tok([INS + x["q"] for x in items], 96)); P = np.load(R + f"/emb/{tag}_all.npy").astype(np.float32)
    assert len(P) == len(DOC); ranks = []
    Pm = mx.array(P)
    for a in range(0, len(items), 64):
        S = np.array(mx.array(Q[a:a + 64]) @ Pm.T)
        for k, x in enumerate(items[a:a + 64]):
            s = np.where(CARDS, -1e9, S[k]) if x["set"] == "summary" else S[k]; best = s[DOC == x["doc"]].max(); ranks.append(1 + len(np.unique(DOC[s > best])))
    ranks = np.array(ranks); out[tag] = {"ranks": ranks.tolist()}
    RQ = encode(model, tok([INS + x["q"] for x in REAL], 96)); rr = []
    for a in range(0, len(REAL), 64):
        S = np.array(mx.array(RQ[a:a + 64]) @ Pm.T)
        for k, x in enumerate(REAL[a:a + 64]):
            want = np.isin(DOC, [num[p] for p in x["pages"]])
            if not want.any(): rr.append(10**6); continue     # the listed page has no passage in the corpus: a miss for every model
            best = S[k][want].max(); rr.append(1 + len(np.unique(DOC[(S[k] > best) & ~want])))
    rr = np.array(rr); out[tag]["real"] = {"n": len(rr), "hit1": int((rr <= 1).sum()), "hit3": int((rr <= 3).sum()), "hit10": int((rr <= 10).sum()), "mrr": float((1 / rr).mean()), "ranks": rr.tolist()}
    print(tag, "real people's questions:", {k: v for k, v in out[tag]["real"].items() if k != "ranks"}, flush=True)
    for g in ("lesson", "section", "fact", "spelling", "summary"):
        r = ranks[[i for i, x in enumerate(items) if x["set"] == g and x["doc"] not in conf]]
        out[tag][g] = {"n": len(r), "mrr": float((1 / r).mean()), "r10": float((r <= 10).mean())}
    out[tag]["main"] = (out[tag]["lesson"]["mrr"] + out[tag]["section"]["mrr"]) / 2
    print(tag, "main", round(out[tag]["main"], 4), {g: (round(out[tag][g]["mrr"], 3), round(out[tag][g]["r10"], 3)) for g in ("lesson", "section", "fact", "spelling", "summary")}, flush=True)
    json.dump(out, open(R + "/runs2/fullval.json", "w"))
