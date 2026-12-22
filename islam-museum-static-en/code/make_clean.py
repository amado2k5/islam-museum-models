"""corpus_c/work_c: the corpus with only usable passages (multi/clean/en_ok.npy). Same pages, same page and course split.
Everything learned or counted from corpus_c therefore never sees the left-out text."""
import json, shutil, collections
import numpy as np
R = "WORK_FOLDER"
OK = np.load(R + "/multi/clean/en_ok.npy")
docs = [json.loads(l) for l in open(R + "/corpus_t/docs.jsonl", encoding="utf-8")]
lines = open(R + "/corpus_t/chunks.jsonl", encoding="utf-8").readlines()
assert len(OK) == len(lines)
keep = np.where(OK)[0]; new = {int(o): n for n, o in enumerate(keep)}
chunks = [json.loads(lines[i]) for i in keep]
open(R + "/corpus_c/chunks.jsonl", "w", encoding="utf-8").write("".join(lines[i] for i in keep))
shutil.copy(R + "/corpus_t/docs.jsonl", R + "/corpus_c/docs.jsonl"); shutil.copy(R + "/work_t/part.npy", R + "/work_c/part.npy")
info = json.load(open(R + "/corpus_t/corpus.json"))
info["chunks"] = len(chunks)
info["kinds"] = dict(collections.Counter(c["k"] for c in chunks))
info["passages"] = dict(collections.Counter(docs[c["d"]]["s"] for c in chunks))
info["left_out"] = int((~OK).sum())
json.dump(info, open(R + "/corpus_c/corpus.json", "w"), indent=1)
by = collections.defaultdict(list)
for c in chunks: by[c["d"]].append(c)
def usable(set_, x):
    l = by.get(x["doc"], [])
    if set_ == "qa": return x["chunk"] in new
    if set_ == "summary": return any(c["k"] == "summary" for c in l) and any(c["k"] == "prose" for c in l)
    return bool(l)
S = json.load(open(R + "/work_t/split.json")); left = {}
for part in ("val", "test"):
    for k in ("qa", "summary"):
        before = len(S[part][k])
        S[part][k] = [dict(x, chunk=new[x["chunk"]]) if "chunk" in x else x for x in S[part][k] if usable(k, x)]
        left[f"{part}_{k}"] = [len(S[part][k]), before]
S["theory_test"] = [x for x in S["theory_test"] if usable("theory", x)]; left["theory_test"] = len(S["theory_test"])
json.dump(S, open(R + "/work_c/split.json", "w"))
json.dump({"passages": [len(chunks), len(lines)], "questions_kept_of": left}, open(R + "/work_c/clean_counts.json", "w"), indent=1)
print(json.load(open(R + "/work_c/clean_counts.json")), info["kinds"], info["passages"])
