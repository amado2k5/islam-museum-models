"""Questions about museum pages, made by fixed sentences from the graph's own facts. No model writes anything.
A question is kept only when one passage of the same page holds both the answer and a word of the relation.
Pages keep their split: train (0), validation (1), test (2). Writes facts_{train,val,test}.json."""
import os, sys, re, random, json, collections, unicodedata, yaml
from multiprocessing import Pool
os.environ["IM_VARIANT"] = "_c"; ROOTX = "WORK_FOLDER"; sys.path.insert(0, ROOTX + "/src")
REPO = "SITE_REPOSITORY/data/"
OUT = ROOTX + "/large/facts"
AUTHORITY = re.compile(r"authority file|under the identifier|name form", re.I)
Y = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
KEEP = ("relations", "born", "died", "founded", "date", "authors", "kind", "aliases", "completed", "built", "start", "end")
def load(i):
    try: x = yaml.load(open(REPO + i + ".yaml", encoding="utf8"), Loader=Y)
    except Exception: return i, None
    return i, {k: x[k] for k in KEEP if k in x}
def fold(s):
    s = unicodedata.normalize("NFKD", s); s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    return " " + re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]+", " ", re.sub(r"[ʿʾ'’‘`]", "", s))).strip() + " "
# relation: [sentences with {s} = the page, {o} = the other], words that must be near the answer, classes of the page
T = {
 "born_in": (["Where was {s} born?", "In which town or region was {s} born?", "What is the birthplace of {s}?"], "born birth native", ("person",)),
 "died_in": (["Where did {s} die?", "In which place did {s} die?"], "died death killed martyred", ("person",)),
 "buried_in": (["Where is {s} buried?", "Where is the grave of {s}?"], "buried tomb grave mausoleum shrine", ("person",)),
 "lived_in": (["Where did {s} live?", "In which city did {s} settle?"], "lived settled resided moved dwelt taught", ("person",)),
 "traveled_to": (["Which places did {s} travel to?", "Where did {s} travel?"], "travelled traveled journey visited went", ("person",)),
 "student_of": (["Who taught {s}?", "Who were the teachers of {s}?", "With whom did {s} study?"], "studied student teacher teachers taught pupil heard learned", ("person",)),
 "child_of": (["Who was the father or mother of {s}?", "Whose child was {s}?"], "son daughter father mother", ("person",)),
 "spouse_of": (["Who was {s} married to?", "Whom did {s} marry?"], "married wife husband marriage", ("person",)),
 "authored": (["Which books did {s} write?", "What did {s} write?", "What is {s} the author of?"], "wrote author authored book work works compiled composed", ("person",)),
 "founder_of": (["What did {s} found?", "Which institution, city or movement did {s} found?"], "founded founder established", ("person", "group", "polity")),
 "ruler_of": (["What did {s} rule?", "Over which state did {s} rule?"], "ruled ruler caliph sultan king emir governor reign", ("person",)),
 "member_of": (["To which group did {s} belong?"], "member belonged tribe school one", ("person",)),
 "commentary_on": (["Which work is {s} a commentary on?", "What text does {s} explain?"], "commentary explains explanation sharh", ("work",)),
 "translation_of": (["What is {s} a translation of?"], "translation translated", ("work",)),
 "commissioned": (["What did {s} commission?", "Which building did {s} order to be built?"], "commissioned ordered built", ("person",)),
 "built": (["What did {s} build?"], "built build construction", ("person", "polity", "group")),
 "located_in": (["Where is {s}?", "In which city or country is {s} located?"], "in at", ("building", "place", "object", "group")),
 "occurred_at": (["Where did this happen: {s}?", "At which place did this happen: {s}?"], "at in near", ("event",)),
 "capital_of": (["Of which state was {s} the capital?"], "capital", ("place",)),
 "held_by": (["Which museum or library holds {s}?"], "held museum library collection kept", ("object", "work")),
 "practiced_in": (["Where is {s} practised?"], "practised practiced", ("practice", "concept", "sport")),
 "invented": (["What did {s} invent?"], "invented invention devised", ("person",)),
 "directed_by": (["Who directed {s}?"], "directed director", ("screen", "work")),
}
INV = {"authored": (["Who wrote {o}?", "Who is the author of {o}?"], "author wrote written by compiled", ("work",)),
 "founder_of": (["Who founded {o}?"], "founded founder established", ("group", "polity", "place", "building", "concept")),
 "commissioned": (["Who ordered {o} to be built?"], "commissioned ordered built", ("building", "object", "work")),
 "built": (["Who built {o}?"], "built", ("building", "place")),
 "invented": (["Who invented {o}?"], "invented invention", ("invention", "object", "concept"))}
D = {("person", "born"): (["When was {s} born?", "In what year was {s} born?"], "born birth"), ("person", "died"): (["When did {s} die?", "In what year did {s} die?"], "died death killed"),
 ("place", "founded"): (["When was {s} founded?"], "founded built established"), ("building", "founded"): (["When was {s} built?", "In what year was {s} founded?"], "built founded completed construction"),
 ("group", "founded"): (["When was {s} founded?"], "founded established"), ("event", "date"): (["When did this happen: {s}?", "In what year did this happen: {s}?"], ""),
 ("polity", "start"): (["When did {s} begin?"], "founded began established"), ("work", "date"): (["When was {s} written?"], "written completed composed")}
def year(v):
    if isinstance(v, dict): v = v.get("start", v) if "edtf" not in v else v
    e = str(v.get("edtf", "")) if isinstance(v, dict) else ""
    m = re.match(r"^(\d{4})", e); return int(m.group(1)) if m and "/" not in e else None
def main():
    from lib import jl, tk, CPART, DOC, SPLIT
    import numpy as np
    docs, chunks = jl("docs.jsonl"), jl("chunks.jsonl"); ix = {d["id"]: n for n, d in enumerate(docs) if d["s"] == "m"}
    part = {}; prose = collections.defaultdict(list)
    for i, c in enumerate(chunks):
        part[int(DOC[i])] = int(CPART[i])
        if c["k"] in ("prose", "view", "summary"): prose[int(DOC[i])].append(i)
    ids = [i for i, n in ix.items() if any(chunks[j]["k"] != "summary" for j in prose.get(n, []))]
    with Pool(6) as p: E = {i: x for i, x in p.imap_unordered(load, ids, 200) if x}
    print("pages with prose", len(ids), "read", len(E), flush=True)
    label = {i: tk.plain(docs[n]["l"]) for i, n in ix.items()}
    same = collections.Counter(fold(v) for v in label.values())                       # a name two pages share gives no question
    bare = lambda s: re.sub(r"\s*\([^)]*\)", "", s).strip()
    names = {i: [x for x in dict.fromkeys([label[i], bare(label[i])] + [tk.plain(a) for a in docs[n].get("n", [])]) if 2 < len(x) < 70 and re.search("[A-Za-z]", x)] for i, n in ix.items()}
    folded = {}
    def F(j):
        if j not in folded: folded[j] = fold(tk.plain(chunks[j]["t"]))
        return folded[j]
    sents_of = {}
    def S(j):
        if j not in sents_of: sents_of[j] = [fold(x) for x in re.split(r'(?<=[.!?;])\s+(?=[A-Z\["\u201c])', tk.plain(chunks[j]["t"]))]
        return sents_of[j]
    OTHER = {" brother ", " daughter ", " daughters ", " father ", " uncle ", " wife "}
    def find(n, answers, cue, rel, title):
        cue = cue.split(); best = None
        key = {w for w in fold(title).split() if len(w) > 3 and w not in ("with", "from", "that", "this", "after", "before", "their", "battle", "death", "killing")}
        for j in prose[n]:
            if chunks[j]["k"] == "summary" or AUTHORITY.search(chunks[j]["t"]): continue
            if best is not None and len(F(j)) >= best[0]: continue
            for t in S(j):
                for a in answers:
                    for m in re.finditer(re.escape(a), t):
                        near = t[max(0, m.start() - 140): m.end() + 140].split()
                        if cue and not any(w in near for w in cue): continue
                        if rel == "ruler_of" and any(w in t for w in OTHER): continue
                        if rel == "occurred_at" and not key & (set(t.split()) - set(a.split())): continue
                        best = (len(F(j)), j, t, a.strip())
        return best and best[1:]
    rng = random.Random(20261222); out = collections.defaultdict(list); why = collections.Counter(); used = collections.Counter()
    def add(page, rel, sents, answers, cue):
        n = ix[page]
        if same[fold(label[page])] > 1 or part.get(n) is None: why["shared name"] += 1; return
        answers = [a for a in {fold(x) for x in answers} if len(a.strip()) > 2 and a.strip() not in fold(label[page])]
        j = find(n, answers, cue, rel, label[page]) if answers else None
        if j is None: why["answer not found in one passage"] += 1; return
        nm = label[page] if rng.random() < .6 else rng.choice(names[page] or [label[page]])
        if nm.startswith("The "): nm = "the " + nm[4:]
        out[part[n]].append({"q": rng.choice(sents).replace("{s}", nm).replace("{o}", nm), "doc": n, "chunk": j[0], "sent": j[1], "ans": j[2], "rel": rel, "c": docs[n]["c"]}); used[rel] += 1
    for i in sorted(E):
        x, c, done = E[i], i.split("/")[0], set(); rel = [r for r in (x.get("relations") or []) if isinstance(r, dict)]
        by = collections.defaultdict(list)
        for r in rel:
            if r.get("target") in names: by[r.get("type")].append(r["target"])
        for t, targets in by.items():
            if t in T and c in T[t][2]: add(i, t, T[t][0], [y for o in targets for y in names[o]], T[t][1])
        for (cc, k), (sents, cue) in D.items():
            if cc == c and k in x and (y := year(x[k])) and y > 99 and not (k in ("date", "start") and re.search(r"\d{3}", label[i])): add(i, k, sents, [str(y)], cue)
        for o in x.get("authors") or []:
            if o in names and c == "work": by["_by"].append(o)
        if by.get("_by"): add(i, "author", INV["authored"][0], [y for o in by["_by"] for y in names[o]], INV["authored"][1])
        for t, (sents, cue, cl) in INV.items():
            for o in by.get(t, []):
                if o in E and o.split("/")[0] in cl and (o, t) not in done and not (t == "authored" and E[o].get("authors")):
                    done.add((o, t)); add(o, "inv_" + t, sents, names[i], cue)
    seen = set()
    for p, name in ((2, "test"), (1, "val"), (0, "train")):
        l = [q for q in out[p] if not (tk.normalize(q["q"]) in seen or seen.add(tk.normalize(q["q"])))]; rng.shuffle(l)
        json.dump(l, open(f"{OUT}/facts_{name}.json", "w"), ensure_ascii=False)
        print(name, len(l), "questions on", len({q["doc"] for q in l}), "pages", collections.Counter(q["c"] for q in l).most_common(12), flush=True)
    print(collections.Counter(used).most_common()); print(why)
    tr = json.load(open(OUT + "/facts_train.json"))
    for q in random.Random(3).sample(tr, 25): print("-", q["q"], "=>", docs[q["doc"]]["id"], "|", tk.plain(chunks[q["chunk"]]["t"])[:170].replace("\n", " "))
if __name__ == "__main__": main()
