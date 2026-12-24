"""Training pairs from training pages only, with BM25 hard negatives; and a validation pool. Nothing from the test set."""
import os, sys, random, collections, re; os.environ["IM_VARIANT"] = "_c"
sys.path.insert(0, "WORK_FOLDER/src")
from lib import *
import lib
R = ROOT + "/large"
docs, chunks = jl("docs.jsonl"), jl("chunks.jsonl")
rng = random.Random(20261222)
def text(i, title=True):
    c = chunks[i]; return " . ".join(x for x in ((tk.plain(docs[c["d"]]["l"]) if title else ""), "" if c.get("q") else c.get("h", ""), tk.plain(c["t"])) if x)
held = {row("body", i).tobytes() for i in np.where(CPART != 0)[0] if len(row("body", i)) > 5}
tr = np.array([int(i) for i in np.where(CPART == 0)[0] if row("body", i).tobytes() not in held])
by = collections.defaultdict(list)
for i in tr: by[int(DOC[i])].append(int(i))
evalq = {tk.normalize(x["q"]) for s in ("val", "test") for x in SPLIT[s]["qa"]}
pairs = []   # [kind, query text, positive row, page, positive has title]
for d, l in by.items():
    lessons = [i for i in l if KIND[i] == 4]; prose = [i for i in l if KIND[i] == 1]
    summ = [i for i in l if KIND[i] == 0]; quran = [i for i in l if KIND[i] == 3]
    for i in l:
        c = chunks[i]
        if c["k"] == "qa" and len(row("q", i)) >= 2 and tk.normalize(c["q"]) not in evalq:
            pairs.append(["qa", tk.plain(c["q"]), i, d, True])
            if lessons and rng.random() < .5: pairs.append(["qa-lesson", tk.plain(c["q"]), rng.choice(lessons), d, True])
    if summ and prose:
        pairs.append(["summary", tk.plain(chunks[summ[0]]["t"]), rng.choice(prose), d, rng.random() < .5])
    tafsir = [i for i in prose if "Tabari" in chunks[i].get("h", "")]
    if quran and tafsir: pairs.append(["verse", tk.plain(chunks[quran[0]]["t"]), rng.choice(tafsir), d, True])
    body = [i for i in l if KIND[i] in (1, 4)]
    if body and docs[d]["c"] != "passage" and rng.random() < .35:
        pairs.append(["name", tk.plain(docs[d]["l"]), rng.choice(body), d, False])
# for each card question, the lesson or article passage of the same page that best carries the question and its answer
N_tr = len(tr); dfc = collections.Counter(t for i in tr for t in set(TSTEM[row("body", i)].tolist()))
plainl = lambda i: " " + " ".join(tk.plain(chunks[i]["t"]).lower().split()) + " "
match = collections.Counter()
def best_passage(d, q, ans):
    """Automatically matched, never annotated: the answer word for word, else enough of the question and answer words."""
    want = set(query_stems(q + " " + ans)); cands = [i for i in by[d] if KIND[i] in (1, 4)]
    if not cands or not want: match["no lesson or article passage"] += 1; return None
    idf = {t: float(np.log(1 + N_tr / (1 + dfc[t]))) for t in want}; all_ = sum(idf.values())
    sc = {i: sum(idf[t] for t in want & (set(TSTEM[row("body", i)].tolist()) | set(TSTEM[row("head", i)].tolist()))) / all_ for i in cands}
    a = " ".join(ans.lower().split()).rstrip(".")
    if 2 <= len(a) and len(a.split()) <= 12:
        rx = re.compile(r"(?<!\w)" + re.escape(a) + r"(?!\w)"); exact = [i for i in cands if rx.search(plainl(i))]
        if exact:
            top = max(exact, key=sc.get)
            if sc[top] >= .25: match["exact"] += 1; return top
    top = max(cands, key=sc.get)
    if sc[top] >= .5: match["overlap"] += 1; return top
    match["dropped as weak"] += 1; return None
for d, l in by.items():
    for i in l:
        c = chunks[i]
        if c["k"] == "qa" and len(row("q", i)) >= 2 and tk.normalize(c["q"]) not in evalq:
            j = best_passage(d, tk.plain(c["q"]), tk.plain(c["t"]))
            if j is not None: pairs.append(["qa-best", tk.plain(c["q"]), j, d, True])
log("card questions matched to a passage", dict(match)); json.dump(dict(match), open(ROOT + "/large/match_counts.json", "w"))
log("pairs", collections.Counter(p[0] for p in pairs))

# ---- hard negatives from BM25: ranked high, another page, not a page of the same name, not a near copy of the answer
bm = BM25(tr)
qptr, qid = lists_to_ragged([np.unique(np.array(query_stems(p[1]), np.int32)) for p in pairs])
ids, _ = lib._bm25_top(qptr, qid.astype(np.int64), bm.M.indptr.astype(np.int64), bm.M.indices.astype(np.int64), bm.M.data, len(tr), 40)
label = {d: tk.normalize(docs[d]["l"]) for d in by}
words = {}
def ws(i):
    w = words.get(i)
    if w is None: w = words[i] = frozenset(row("body", i).tolist())
    return w
def near(a, b):
    x, y = ws(a), ws(b); return bool(x) and len(x & y) / len(x | y) > 0.6
def ok(j, p):
    d = int(DOC[j]); return d != p[3] and label.get(d) != label[p[3]] and not near(j, p[2])
for p, r in zip(pairs, ids):
    p.append([int(tr[j]) for j in r if j >= 0 and ok(int(tr[j]), p)][:12])
log("BM25 negatives done")
# every card question also gets one answer card from the same course or subject, and prose passages, as wrong answers
def group(d):
    x = docs[d]; return x["id"].rsplit("/", 1)[0] if x["s"] in "us" else x["c"]
cards = collections.defaultdict(list)
for i in tr:
    if chunks[i]["k"] == "qa": cards[group(int(DOC[i]))].append(int(i))
prose_tr = [int(i) for i in tr if KIND[i] in (1, 4)]
ans = lambda i: tk.normalize(chunks[i]["t"])
def card_of(j):
    return next((i for i in by[chunks[j]["d"]] if chunks[i]["k"] == "qa"), None)
gold_answer = {}
for p in pairs:
    if p[0] == "qa": gold_answer[(p[3], p[1])] = ans(p[2])
for p in pairs:
    if not p[0].startswith("qa"): continue
    pool_ = cards.get(group(p[3]), []); got = []
    for j in rng.sample(pool_, min(len(pool_), 30)):
        if int(DOC[j]) != p[3] and ans(j) != gold_answer.get((p[3], p[1])) and label.get(int(DOC[j]), "") != label[p[3]]: got.append(j)
        if len(got) == 4: break
    pr = [j for j in p[5] if KIND[j] in (1, 4)][:8]
    while len(pr) < 3:
        j = rng.choice(prose_tr)
        if ok(j, p): pr.append(j)
    p.append(got); p.append(pr)
log("card and prose negatives done")
rows = {p[2] for p in pairs} | {j for p in pairs for l in p[5:] for j in l}
json.dump({"pairs": pairs, "text": {i: text(i) for i in rows}, "bare": {p[2]: text(p[2], False) for p in pairs if not p[4]},
           "doc": {i: int(DOC[i]) for i in rows}, "mine_rows": sorted(set(rows) | set(rng.sample(tr.tolist(), 60000)))}, open(R + "/ft_data.json", "w"))
mine = sorted(set(rows) | set(rng.sample(tr.tolist(), 60000)))
json.dump([int(i) for i in tr if chunks[i]["k"] == "qa"], open(R + "/cardrows.json", "w"))
log("rows with text", len(rows))

# ---- validation pool: every validation question, their pages, BM25's picks and random passages
allby = collections.defaultdict(list)
for i in range(N): allby[int(DOC[i])].append(i)
items = [dict(x, set="qa") for x in SPLIT["val"]["qa"]] + [dict(x, set="summary") for x in SPLIT["val"]["summary"]]
full = BM25(ALL); ids, _ = full.top([x["q"] for x in items], K=20)
pool = set(rng.sample(range(N), 6000))
for x, r in zip(items, ids):
    g = [i for i in allby[x["doc"]] if x["set"] == "qa" or chunks[i]["k"] == "prose"]
    pool.update(([x["chunk"]] if "chunk" in x else []) + rng.sample(g, min(3, len(g)))); pool.update(int(i) for i in r[:8] if i >= 0)
pool -= {i for x in items if x["set"] == "summary" for i in allby[x["doc"]] if chunks[i]["k"] != "prose"}
pool = sorted(pool)
json.dump({"items": items, "pool": [{"i": i, "d": int(DOC[i]), "k": chunks[i]["k"], "t": text(i)} for i in pool]}, open(R + "/valpool.json", "w"))
log("validation pool", len(pool), "queries", len(items))
