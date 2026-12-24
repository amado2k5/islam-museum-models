"""New museum questions (no model writes anything): section questions from headings, and the fact questions asked with
another recorded name of the page. Training and validation pages only. facts_test.json is never opened here."""
import os, sys, json, random, re, collections
os.environ["IM_VARIANT"] = "_c"; R = "WORK_FOLDER"; sys.path.insert(0, R + "/src")
from lib import jl, tk, CPART, DOC, SPLIT
L = R + "/large"; V2 = L + "/v2"
docs, chunks = jl("docs.jsonl"), jl("chunks.jsonl")
rng = random.Random(20261223)
SKIP = re.compile(r"^(summary|overview|brief|details?|the details?|description|the question|the answer|the account|the notice|the report|the text|notes?|"
                  r"for (young|younger) (visitors|readers)|for (young visitors|scholars|explorers|sprouts)|in the museum|in more detail|more|introduction|context|)$"
                  r"|not (yet )?(covered|checked)|earlier text|limits of the record|source notes|markers of doubt|does not reach|held for|\(continued\)|printed pp|^chapter \d|on the record|not yet given|^a note$|^this edition$|^perspectives$|^views$|harvest|the data\b|how do we know|^in (brief|short|summary|detail|outline)$", re.I)
MAP = {"death": "How did {p} die?", "his death": "How did {p} die?", "her death": "How did {p} die?", "early life and education": "What were the early life and education of {p}?",
       "early life": "What was the early life of {p}?", "career": "What was the career of {p}?", "works": "What are the works of {p}?", "his works": "What are the works of {p}?",
       "positions and criticism": "What positions did {p} take, and how were they criticised?", "location and context": "Where is {p} and what surrounds it?", "location": "Where exactly is {p}?",
       "how it works": "How does {p} work?", "definition": "What is meant by {p}?", "what it is": "What is {p}?", "uses by organ": "What is {p} used for in treating the organs of the body?",
       "who invented it?": "Who invented {p}?", "legacy": "What is the legacy of {p}?", "surviving examples": "Which examples of {p} survive?", "how it changed history": "How did {p} change history?",
       "impact on daily life": "How did {p} affect daily life?", "the spread": "How did {p} spread?", "what was built on it": "What was later built on {p}?",
       "what it was built on": "What was {p} built on?", "the world before it": "What was the world like before {p}?", "the maker(s)": "Who made {p}?"}
def question(h, p):
    k = h.strip().lower()
    if k in MAP: return MAP[k].replace("{p}", p)
    if h.startswith("In "):
        x = h[3:]
        if x == "culture": return f"What place does {p} have in culture?"
        return f"What {'do' if x == 'the texts' else 'does'} {x} say about {p}?"
    if h.startswith("From ") and re.search(r"series|lecture|programme|program\b|'s ", h[5:]): return f"What is said about {p} in {h[5:]}?"
    return f"{p}: {h[0].lower() + h[1:]}" if rng.random() < .6 else f"{h} ({p})"
evalq = {tk.normalize(x["q"]) for s in ("val", "test") for x in SPLIT[s]["qa"]}
part = {}; cand = collections.defaultdict(list)
for i, c in enumerate(chunks):
    d = int(DOC[i]); part[d] = int(CPART[i])
    h = " ".join(tk.plain(c.get("h", "") or "").split())
    if docs[d]["s"] == "m" and c["k"] == "prose" and not SKIP.search(h) and len(tk.plain(c["t"])) >= 150: cand[d].append((i, h))
facts = {p: json.load(open(f"{L}/facts/facts_{p}.json")) for p in ("train", "val")}
for name, pt, want in (("train", 0, 20000), ("val", 1, 1500)):
    have = {q["doc"] for q in facts[name]}
    pages = [d for d in cand if part[d] == pt]; rng.shuffle(pages); pages.sort(key=lambda d: d in have)   # pages with no fact question first
    seen = set(); out = []; heads = collections.Counter(); cap = want // 12
    for rnd in (0, 1):                                    # one question a page first, then a second
        for d in pages:
            if len(out) >= want: break
            l = [x for x in cand[d] if x[1] and heads[x[1]] < cap and not any(o == x[0] for o in seen)]
            if not l or (rnd == 1 and rng.random() < .0): continue
            i, h = rng.choice(l); p = tk.plain(docs[d]["l"]); p = "the " + p[4:] if p.startswith("The ") else p
            q = question(h, p)
            if tk.normalize(q) in evalq or len(q) > 250 or tk.normalize(h) in tk.normalize(p) or tk.normalize(p) == tk.normalize(h): continue
            seen.add(i); heads[h] += 1; out.append({"q": q, "doc": d, "chunk": i, "head": h, "c": docs[d]["c"]})
    json.dump(out, open(f"{V2}/sections_{name}.json", "w"), ensure_ascii=False)
    print(name, "section questions", len(out), "on", len({q["doc"] for q in out}), "pages", collections.Counter(q["c"] for q in out).most_common(10))
    print("  most used headings", heads.most_common(12))
    for q in rng.sample(out, 8): print("  -", q["q"], "| heading:", q["head"])
# the same fact questions with another recorded name
for name in ("train", "val"):
    out = []
    for q in facts[name]:
        d = docs[q["doc"]]; lab = tk.plain(d["l"])
        others = [n for n in (tk.plain(a) for a in d.get("n", [])) if 2 < len(n) < 70 and re.search("[A-Za-z]", n) and tk.normalize(n) != tk.normalize(lab)]
        used = lab if lab in q["q"] else next((n for n in others if n in q["q"]), lab if not lab.startswith("The ") else "the " + lab[4:])
        others = [n for n in others if n != used and used in q["q"]]
        if used != lab and used in q["q"] and lab not in q["q"]: others.append(lab)
        if others: out.append(dict(q, q=q["q"].replace(used, rng.choice(others))))
    out = [q for q in out if tk.normalize(q["q"]) not in evalq]
    json.dump(out, open(f"{V2}/spelling_{name}.json", "w"), ensure_ascii=False)
    print(name, "spelling questions", len(out))
    for q in rng.sample(out, min(8, len(out))): print("  -", q["q"], "=>", tk.plain(docs[q["doc"]]["l"]))
n = sum(1 for i, c in enumerate(chunks) if c["k"] == "qa" and CPART[i] == 1); print("validation-page review questions:", n)
