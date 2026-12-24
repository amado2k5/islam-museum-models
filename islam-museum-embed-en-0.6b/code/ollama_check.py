"""The Ollama forms against the main package, on validation questions (not the final test). usage: ollama_check.py
Needs release-model-2 and the Ollama already running on 127.0.0.1:11434 with islam-museum-embed-en-0.6b:{f16,q8_0} created."""
import os, sys, json, random, time, urllib.request; os.environ["IM_VARIANT"] = "_c"
import numpy as np
E_ = "WORK_FOLDER"; R = E_ + "/large"; OUT = E_ + "/release-model-2"; NAME = "islam-museum-embed-en-0.6b"
sys.path.insert(0, E_ + "/src"); from lib import DOC; import tokenizer as tk
sys.path.insert(0, R); from mlxq import Tok, load_run, encode
DOC = np.asarray(DOC); run = sys.argv[1]
jl = lambda f: [json.loads(l) for l in open(f"{E_}/corpus_c/{f}.jsonl")]
docs, chunks = jl("docs"), jl("chunks")
def text(i):
    c = chunks[i]; return " . ".join(x for x in (tk.plain(docs[c["d"]]["l"]), "" if c.get("q") else c.get("h", ""), tk.plain(c["t"])) if x)
INS = "Instruct: Given a web search query, retrieve relevant passages that answer the query\nQuery: "
def api(path, body=None):
    q = urllib.request.Request("http://127.0.0.1:11434" + path, data=None if body is None else json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(q, timeout=600))
def oll(tag, texts):
    out = []
    for a in range(0, len(texts), 32):
        out += api("/api/embed", {"model": f"{NAME}:{tag}", "input": texts[a:a + 32]})["embeddings"]
    v = np.array(out, np.float32); return v / np.linalg.norm(v, axis=1, keepdims=True)
V = json.load(open(R + "/v2/valpool.json")); items = [x for x in V["items"] if x["set"] in ("lesson", "section", "fact", "spelling")]
items = random.Random(5).sample(items, 300)
tok = Tok(OUT); model = load_run(OUT)
Q = encode(model, tok([INS + x["q"] for x in items], 2048))
P = np.load(f"{R}/emb/{run}_all.npy").astype(np.float32)
import mlx.core as mx
Pm = mx.array(P); cand = set()
for a in range(0, len(items), 64):
    S = np.array(mx.array(Q[a:a + 64].astype(np.float32)) @ Pm.T)
    for k, x in enumerate(items[a:a + 64]):
        top = np.argpartition(-S[k], 50)[:50]; cand.update(int(i) for i in top); cand.update(int(i) for i in np.where(DOC == x["doc"])[0][:12])
del Pm, P; cand = sorted(cand); texts = [text(i) for i in cand]; D = DOC[np.array(cand)]
M = encode(model, tok(texts, 2048))
def ranks(q, p):
    S = q.astype(np.float32) @ p.astype(np.float32).T; r = []
    for k, x in enumerate(items):
        best = S[k][D == x["doc"]].max(); r.append(1 + len(np.unique(D[S[k] > best])))
    r = np.array(r); return {"r1": float((r == 1).mean()), "r10": float((r <= 10).mean()), "mrr": float((1 / r).mean())}
res = {"version": api("/api/version")["version"], "questions": len(items), "passages": len(cand), "main": ranks(Q, M)}
for tag in ("f16", "q8_0"):
    t = time.time(); q = oll(tag, [INS + x["q"] for x in items]); p = oll(tag, texts)
    res[tag] = {**ranks(q, p), "min_cos_q": float((q * Q).sum(1).min()), "min_cos_p": float((p * M).sum(1).min()), "seconds": time.time() - t}
    print(tag, res[tag], flush=True)
# how long a text is taken before it is cut
lim = {}
for k in (1000, 2000, 2040, 2060, 3000, 4000, 8000, 16000, 33000):
    body = {"model": f"{NAME}:q8_0", "input": "Baghdad " * k}
    try: lim[k] = {"tokens": api("/api/embed", body)["prompt_eval_count"]}
    except Exception as e: lim[k] = {"error": str(e)}
    try: api("/api/embed", dict(body, truncate=False)); lim[k]["refused_when_truncate_false"] = False
    except Exception as e: lim[k]["refused_when_truncate_false"] = (e.read().decode()[:200] if hasattr(e, "read") else str(e))
res["limit_probe"] = lim
# is a cut text's vector still the model's vector for the start of the text?
long = " ".join(texts[:400])
o = oll("q8_0", [long])[0]; n_ = api("/api/embed", {"model": f"{NAME}:q8_0", "input": long})["prompt_eval_count"]
res["long_text"] = {"ollama_tokens": n_, "cos_vs_main_cut_to_same": float(o @ encode(model, tok([long], n_))[0])}
json.dump(res, open(R + "/results/ollama.json", "w"), indent=1); print(json.dumps(res, indent=1))
