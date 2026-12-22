"""Run the 24 questions (written before any result was seen) on both models and BM25; save the top 3 pages of each."""
from lib import *
from islam_embed import Model
from bert import *
from tokenizers import Tokenizer
docs, chunks = jl("docs.jsonl"), jl("chunks.jsonl")
SITES = {"m": "https://islam.museum", "u": "https://university.islam.museum", "s": "https://school.islam.museum", "t": "https://theory.islam.museum"}
def text(i):
    c = chunks[i]; return " . ".join(x for x in (docs[c["d"]]["l"], "" if c.get("q") else c.get("h", ""), c["t"]) if x)
Q = json.load(open(ROOT + "/examples/questions.json"))
qs = [q for l in Q.values() for q in l]; levels = [k for k, l in Q.items() for _ in l]
texts = [tk.plain(text(i)) for i in range(N)]
M = Model(ROOT + "/package")
found = {}
ids, _ = dense_top(M.encode(qs), M.encode(texts), ALL); found["static"] = ids; log("static")
tok = Tokenizer.from_file(W + "/wordpiece.json"); CFG["vocab"] = tok.get_vocab_size()
bm = Bert(CFG); bm.load_weights(W + "/bert_best.safetensors")
z = np.load(W + "/wp_full.npz"); p, t = z["ptr"], z["ids"]
P = encode(bm, [t[p[i]:p[i + 1]] for i in range(N)])
QV = encode(bm, [np.array(e.ids, np.int32) for e in tok.encode_batch([tk.plain(q) for q in qs], add_special_tokens=False)])
ids, _ = dense_top(QV, P, ALL); found["transformer"] = ids; log("transformer")
ids, _ = BM25(ALL).top(qs); found["bm25"] = ids
out = []
for n, q in enumerate(qs):
    e = {"n": n + 1, "level": levels[n], "q": q, "results": {}}
    for name, ids in found.items():
        seen, res = set(), []
        for i in ids[n]:
            d = int(DOC[i])
            if i < 0 or d in seen: continue
            seen.add(d); doc = docs[d]
            res.append({"title": doc["l"], "url": SITES[doc["s"]] + doc["p"], "passage": " ".join(tk.plain(chunks[int(i)]["t"]).split()), "row": int(i)})
            if len(res) == 3: break
        e["results"][name] = res
    out.append(e)
json.dump(out, open(ROOT + "/examples/results.json", "w"), ensure_ascii=False, indent=1); log("saved")
