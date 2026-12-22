"""The counts on the model pages, recounted from a corpus folder. usage: coverage.py corpus_c"""
import json, re, sys, collections
R = "WORK_FOLDER"
docs = [json.loads(l) for l in open(f"{R}/{sys.argv[1]}/docs.jsonl")]; ch = [json.loads(l) for l in open(f"{R}/{sys.argv[1]}/chunks.jsonl")]
HAD = {"bukhari": "Hadith: Sahih al-Bukhari", "muslim": "Hadith: Sahih Muslim", "abudawud": "Hadith: Sunan Abi Dawud", "tirmidhi": "Hadith: Jami' al-Tirmidhi",
       "nasai": "Hadith: Sunan al-Nasa'i", "ibnmajah": "Hadith: Sunan Ibn Majah", "muwatta": "Hadith: Muwatta Malik"}
CLS = {"event": "History and sira (events, states, journeys, periods)", "polity": "History and sira (events, states, journeys, periods)", "journey": "History and sira (events, states, journeys, periods)",
       "period": "History and sira (events, states, journeys, periods)", "person": "People", "place": "Places", "building": "Buildings", "work": "Books and works", "concept": "Ideas and practices",
       "practice": "Ideas and practices", "object": "Objects", "invention": "Inventions", "job": "Jobs", "group": "Groups", "quote": "Quotations", "screen": "Films and screen", "sport": "Sports", "language": "Languages"}
def subject(d):
    if d["s"] == "u": return "University courses"
    if d["s"] == "s": return "School lessons"
    if d["s"] == "t": return "The Theory of Islam"
    if d["c"] == "passage":
        x = d["id"].split("/")[1]; p = x.split("-")[0]
        if p in HAD and re.search(r"-(kitab|muqaddima)", x): return "Other passages from books"
        return "Qur'an verse pages" if p == "quran" else HAD.get(p, "Other passages from books")
    return CLS.get(d["c"], "Other museum cards (courses, questions, exhibits, figures, listings, awards)")
pages, n = collections.defaultdict(set), collections.Counter()
for c in ch:
    s = subject(docs[c["d"]]); pages[s].add(c["d"]); n[s] += 1
kinds = collections.Counter((docs[c["d"]]["s"], c["k"]) for c in ch)
site_pages = collections.Counter(d["s"] for d in docs); site_n = collections.Counter(docs[c["d"]]["s"] for c in ch)
with_text = {c["d"] for c in ch}
out = {"passages": len(ch), "pages": len(docs), "qa_cards": sum(v for (s, k), v in kinds.items() if k == "qa"),
       "subjects": {s: [len(pages[s]), n[s]] for s in n}, "kinds": {f"{s}|{k}": v for (s, k), v in kinds.items()},
       "site_pages": dict(site_pages), "site_pages_with_text": dict(collections.Counter(docs[d]["s"] for d in with_text)), "site_passages": dict(site_n),
       "quran_verses": kinds[("m", "quran")],
       "quran_pages_with_tabari": len({c["d"] for c in ch if c["k"] == "prose" and "Tabari" in c.get("h", "") and subject(docs[c["d"]]) == "Qur'an verse pages"}),
       "one_line_hadith": sum(1 for c in ch if docs[c["d"]]["c"] == "passage" and re.match(r"A report ", c["t"])),
       "museum_cards_without_text": sum(1 for i, d in enumerate(docs) if d["s"] == "m" and i not in with_text)}
json.dump(out, open(f"{R}/{sys.argv[1]}/coverage.json", "w"), indent=1)
if __name__ == "__main__":
    for k, v in out.items():
        if k != "kinds": print(k, v)
