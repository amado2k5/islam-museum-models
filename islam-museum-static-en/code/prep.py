"""Tokenise every passage once. A 'type' is a folded content word; texts are arrays of type ids."""
from common import *
docs, chunks = jl("docs.jsonl"), jl("chunks.jsonl")
log("read", len(docs), len(chunks))
types = {}
def ids(s):
    out = []
    for w in tk.content_words(tk.plain(s)):
        i = types.get(w)
        if i is None: i = types[w] = len(types)
        out.append(i)
    return out
fields = {k: [] for k in ("title", "head", "body", "q")}
title_of = [ids(d["l"]) for d in docs]
for c in chunks:
    fields["title"].append(title_of[c["d"]])
    fields["head"].append(ids(c["h"]) if c.get("h") and not c.get("q") else [])
    fields["body"].append(ids(c["t"]))
    fields["q"].append(ids(c["q"]) if c.get("q") else [])
log("tokenised", len(types), "word types")
out = {}
for k, v in fields.items():
    out[k + "_ptr"] = np.concatenate(([0], np.cumsum([len(x) for x in v]))).astype(np.int64)
    out[k + "_ids"] = np.fromiter((i for x in v for i in x), dtype=np.int32, count=int(out[k + "_ptr"][-1]))
out["doc"] = np.array([c["d"] for c in chunks], np.int32)
kinds = ["summary", "prose", "view", "quran", "lesson", "qa"]
out["kind"] = np.array([kinds.index(c["k"]) for c in chunks], np.int8)
np.savez(W + "/prep.npz", **out)
json.dump(list(types), open(W + "/types.json", "w"))
log("saved")
