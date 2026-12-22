"""The 24 questions on the word-table model and BM25 over a corpus folder. usage: IM_VARIANT=_c examples_static.py <model folder> <out.json>"""
import sys
from lib import *
from islam_embed import Model
docs, chunks = jl("docs.jsonl"), jl("chunks.jsonl")
SITES = {"m": "https://islam.museum", "u": "https://university.islam.museum", "s": "https://school.islam.museum", "t": "https://theory.islam.museum"}
def text(i):
    c = chunks[i]; return " . ".join(x for x in (docs[c["d"]]["l"], "" if c.get("q") else c.get("h", ""), c["t"]) if x)
Q = json.load(open(ROOT + "/examples/questions.json"))
qs = [q for l in Q.values() for q in l]; levels = [k for k, l in Q.items() for _ in l]
M = Model(sys.argv[1])
found = {"static": dense_top(M.encode(qs), M.encode([text(i) for i in range(N)]), ALL)[0], "bm25": BM25(ALL).top(qs)[0]}
out = []
for n, q in enumerate(qs):
    e = {"n": n + 1, "level": levels[n], "q": q, "results": {}}
    for name, ids in found.items():
        seen, res = set(), []
        for i in ids[n]:
            d = int(DOC[i])
            if i < 0 or d in seen: continue
            seen.add(d); doc = docs[d]
            res.append({"title": doc["l"], "url": SITES[doc["s"]] + doc["p"], "passage": " ".join(tk.plain(chunks[int(i)]["t"]).split())})
            if len(res) == 3: break
        e["results"][name] = res
    out.append(e)
json.dump(out, open(sys.argv[2], "w"), ensure_ascii=False, indent=1); log("saved")
