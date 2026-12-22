"""Freeze the test and validation sets before anything is trained."""
from common import *
import random, collections
SEED = 20261221
docs, chunks = jl("docs.jsonl"), jl("chunks.jsonl")
rng = random.Random(SEED)
def course(d):
    m = re.match(r"^/en/courses/([^/]+)/", d["p"]); return m.group(1) if d["s"] == "u" and m else None
courses = sorted({course(d) for d in docs if course(d)})
rng.shuffle(courses)
nt, nv = round(len(courses) * .10), round(len(courses) * .06)
ctest, cval = set(courses[:nt]), set(courses[nt:nt + nv])
part = []
for d in docs:
    c = course(d)
    if c: part.append(2 if c in ctest else 1 if c in cval else 0)
    else:
        r = rng.random(); t, v = (.05, .025) if d["s"] == "m" else (.10, .05)
        part.append(2 if r < t else 1 if r < t + v else 0)
norm = lambda s: " ".join(tk.words(tk.plain(s)))
qn = collections.Counter(norm(c["q"]) for c in chunks if c["k"] == "qa")
by_doc = collections.defaultdict(list)
for i, c in enumerate(chunks): by_doc[c["d"]].append(i)
sets = {}
for name, p, nq, ns in (("test", 2, 3000, 2000), ("val", 1, 1500, 1000)):
    qa = [{"q": c["q"], "doc": c["d"], "chunk": i} for i, c in enumerate(chunks)
          if c["k"] == "qa" and part[c["d"]] == p and qn[norm(c["q"])] == 1 and len(tk.content_words(c["q"])) >= 2]
    summ = []
    for d, l in by_doc.items():
        if part[d] != p or docs[d]["s"] != "m": continue
        s = [i for i in l if chunks[i]["k"] == "summary"]; pr = [i for i in l if chunks[i]["k"] == "prose"]
        if s and pr: summ.append({"q": tk.plain(chunks[s[0]]["t"]), "doc": d})
    rng.shuffle(qa); rng.shuffle(summ)
    sets[name] = {"qa": qa[:nq], "summary": summ[:ns], "qa_available": len(qa), "summary_available": len(summ)}
    log(name, "qa", len(qa), "->", min(nq, len(qa)), "summary", len(summ), "->", min(ns, len(summ)))
meta = {"seed": SEED, "test_courses": sorted(ctest), "val_courses": sorted(cval), "courses": len(courses),
        "test_pages": [i for i, x in enumerate(part) if x == 2], "val_pages": [i for i, x in enumerate(part) if x == 1]}
json.dump({**meta, **sets}, open(W + "/split.json", "w"))
np.save(W + "/part.npy", np.array(part, np.int8))
log("courses", len(courses), "test", len(ctest), "val", len(cval), "test pages", len(meta["test_pages"]))
