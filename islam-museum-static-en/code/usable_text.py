"""Which passages may be used for training: not translated by Microsoft Word, Google or Bing, and not written by Gemini, by what each file says of itself.
Writes multi/clean/en_ok.npy (rows of the English chunks.jsonl) and <lang>_ok.npy (rows of multi/<lang>/chunks.jsonl), true = usable."""
import collections, json, os, re, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np
REPO = "SITE_REPOSITORY/"; OUT = os.path.dirname(os.path.abspath(__file__))
EN = sys.argv[1]
BAD = re.compile(r"microsoft|translate document|word for (mac|windows)|google[- ]translate|google translate|translate\.google|\bbing\b|azure|gemini", re.I)
def front(p):
    try: s = open(p, encoding="utf8").read(6000)
    except FileNotFoundError: return None
    m = re.match(r"---\r?\n(.*?)\r?\n---", s, re.S); return m.group(1) if m else ""
def record(p):   # the lines of a record that say who made it
    try: s = open(p, encoding="utf8").read()
    except FileNotFoundError: return None
    m = re.findall(r"^(?:provenance|status):.*(?:\n[ \t-].*)*", s, re.M); return "\n".join(m)
def run(name, folder, lang):
    docs = [json.loads(x) for x in open(folder + "/docs.jsonl")]; ch = [json.loads(x) for x in open(folder + "/chunks.jsonl")]
    def path(d):
        if d["s"] == "m": return front(f"{REPO}content/{lang}/{d['id']}.md"), record(f"{REPO}data/{d['id']}.yaml")
        if d["s"] == "u" and d["id"].count("/") == 2: _, c, l = d["id"].split("/"); return front(f"{REPO}university/curriculum/courses/{c}/lessons/{l}.{lang}.md"), ""
        return "", ""
    with ThreadPoolExecutor(16) as ex: P = list(ex.map(path, docs))
    fb = [bool(a and BAD.search(a)) for a, _ in P]; rb = [bool(b and BAD.search(b)) for _, b in P]; missing = sum(1 for d, (a, b) in zip(docs, P) if d["s"] == "m" and b is None)
    ok = np.ones(len(ch), bool); why = collections.Counter()
    for i, c in enumerate(ch):
        d = docs[c["d"]]; k = c["k"]
        if k == "quran": bad = lang not in ("en", "ar", "ur")
        elif d["s"] == "m": bad = fb[c["d"]] if k == "prose" else rb[c["d"]] or (name != "en" and lang != "ar")   # short texts of records: English and Arabic were written with the record
        else: bad = fb[c["d"]] or (name != "en" and d["s"] == "u")
        ok[i] = not bad; why[(d["s"], k, "left out" if bad else "used")] += 1
    np.save(f"{OUT}/{name}_ok.npy", ok); print(name, "used", int(ok.sum()), "of", len(ok), "records without a file", missing)
    for k, v in sorted(why.items()): print("   ", *k, v)
run("en", EN, "en")
for l in ("ar", "ur"): run(l, OUT + "/../" + l, l)
