"""Append the Theory of Islam rows to a copy of the corpus. Existing row numbers, and the frozen test set, do not move.
20 theory chapters are held out of supervised training for a small separate measure."""
import json, os, random, shutil
import numpy as np
ROOT = "WORK_FOLDER"; SRC = "CORPUS_SOURCE/"
os.makedirs(ROOT + "/corpus_t", exist_ok=True); os.makedirs(ROOT + "/work_t", exist_ok=True)
D = [json.loads(l) for l in open(SRC + "docs.jsonl", encoding="utf-8")]
C = [json.loads(l) for l in open(SRC + "chunks.jsonl", encoding="utf-8")]
base = [l for l in open(ROOT + "/corpus/docs.jsonl", encoding="utf-8")]
n0 = len(base)
new = {i: n0 + k for k, i in enumerate(i for i, d in enumerate(D) if d["s"] == "t")}
tc = [dict(c, d=new[c["d"]]) for c in C if c["d"] in new]
shutil.copy(ROOT + "/corpus/docs.jsonl", ROOT + "/corpus_t/docs.jsonl"); shutil.copy(ROOT + "/corpus/chunks.jsonl", ROOT + "/corpus_t/chunks.jsonl")
with open(ROOT + "/corpus_t/docs.jsonl", "a", encoding="utf-8") as f:
    f.write("".join(json.dumps(D[i], ensure_ascii=False) + "\n" for i in new))
with open(ROOT + "/corpus_t/chunks.jsonl", "a", encoding="utf-8") as f:
    f.write("".join(json.dumps(c, ensure_ascii=False) + "\n" for c in tc))
info = json.load(open(ROOT + "/corpus/corpus.json"))
info["docs"] += len(new); info["chunks"] += len(tc); info["cards"]["t"] = len(new); info["passages"]["t"] = len(tc)
for c in tc: info["kinds"][c["k"]] += 1
json.dump(info, open(ROOT + "/corpus_t/corpus.json", "w"), indent=1)
part = np.load(ROOT + "/work/part.npy")
chapters = [new[i] for i in new if D[i]["p"].startswith("/steps/")]
held = set(random.Random(20261221).sample(chapters, 20))
np.save(ROOT + "/work_t/part.npy", np.concatenate([part, np.array([2 if new[i] in held else 0 for i in new], np.int8)]))
split = json.load(open(ROOT + "/work/split.json"))
split["theory_test"] = [{"q": D[i]["l"], "doc": new[i]} for i in new if new[i] in held]
json.dump(split, open(ROOT + "/work_t/split.json", "w"))
print("theory pages", len(new), "passages", len(tc), "chapters", len(chapters), "held out", len(held), "docs", info["docs"], "passages", info["chunks"])
