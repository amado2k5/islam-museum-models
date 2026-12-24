"""BM25, model 1.1.0 and the hybrids on the 201 real people's questions (validation, not the final test). usage: real201.py <finalist run>"""
import os, sys, json; os.environ["IM_VARIANT"] = "_c"
import numpy as np
E_ = "WORK_FOLDER"; R = E_ + "/large"; run = sys.argv[1]
sys.path.insert(0, E_ + "/src"); from lib import *; import tokenizer as tk
sys.path.insert(0, R); import mlx.core as mx
from mlxq import Tok, load_run, encode
docs, chunks = jl("docs.jsonl"), jl("chunks.jsonl"); DOC = np.asarray(DOC)
REAL = json.load(open(E_ + "/outside/real_questions_val.json"))["questions"]; num = {d["id"]: n for n, d in enumerate(docs)}
qs = [x["q"] for x in REAL]; want = [{num[p] for p in x["pages"]} for x in REAL]
INS = "Instruct: Given a web search query, retrieve relevant passages that answer the query\nQuery: "
def score(ids):
    rr = []
    for l, w in zip(ids, want):
        seen, r = set(), 10**6
        for i in l:
            if i < 0 or len(seen) >= 100: break
            d = int(DOC[i])
            if d in seen: continue
            seen.add(d)
            if d in w: r = len(seen); break
        rr.append(r)
    rr = np.array(rr); return {"n": len(rr), "hit1": int((rr <= 1).sum()), "hit3": int((rr <= 3).sum()), "hit10": int((rr <= 10).sum()), "mrr": float(np.where(rr < 10**6, 1 / rr, 0).mean())}
bm = BM25(ALL).top(qs); out = {"bm25": score(bm[0])}
tok = Tok(E_ + "/bases/harrier-0.6b"); alpha = json.load(open(f"{R}/results/{run}.json"))["alpha"]
for m, tag, pt in (("base", "base", None), ("tuned", run, f"{R}/runs2/{run}/best.pt")):
    model = load_run(E_ + "/bases/harrier-0.6b", pt); Q = encode(model, tok([INS + q for q in qs], 96))
    d = dense_top(Q, np.load(f"{R}/emb/{tag}_all.npy").astype(np.float32), ALL); out[m] = score(d[0]); out["hybrid_" + m] = score(hybrid(*d, *bm, alpha[m]))
sys.path.insert(0, E_ + "/release-model-1.1"); from islam_embed import Model
m1 = Model(E_ + "/release-model-1.1")
def text(i): c = chunks[i]; return " . ".join(x for x in (docs[c["d"]]["l"], "" if c.get("q") else c.get("h", ""), c["t"]) if x)
out["model1"] = score(dense_top(m1.encode(qs), m1.encode([text(i) for i in range(N)]), ALL)[0])
json.dump(out, open(R + "/results/real201.json", "w"), indent=1); print(json.dumps(out))
