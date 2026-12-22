"""Write every page from the files: counts are recounted here, scores are read from the result files, nothing is typed by hand."""
import collections, datetime, json, os, re, shutil, math
ROOT = "WORK_FOLDER"; P = ROOT + "/package"; U = P + "/upload"
TODAY = datetime.date.today().isoformat()
ORCID = "0009-0000-9215-2906"
jl = lambda f: [json.loads(l) for l in open(ROOT + "/corpus_t/" + f, encoding="utf-8")]
D, C = jl("docs.jsonl"), jl("chunks.jsonl")
RS = json.load(open(ROOT + "/work_t/results_final_static.json"))
RS0 = json.load(open(ROOT + "/work/results_final_notheory.json"))
RB = json.load(open(ROOT + "/work_t/results_final_bert.json"))
BASE = json.load(open(ROOT + "/work/results_baselines.json"))
CFG = json.load(open(P + "/config.json")); OC = json.load(open(P + "/ollama/CHECKS.json")); LC = json.load(open(P + "/CHECKS.json"))
BC = json.load(open(P + "/ollama/config.json"))
def mb(f): return math.floor(os.path.getsize(f) / 1e5) / 10
SZ = {"static": mb(P + "/model.safetensors"), "gguf": mb(P + "/ollama/islam-museum-bert-en-f16.gguf"), "bert_st": mb(P + "/ollama/model.safetensors")}
pct = lambda x: f"{math.floor(x * 1000) / 10:.1f}%"
n3 = lambda x: f"{math.floor(x * 1000) / 1000:.3f}"

# ------------------------------------------------------------------ counts
sites = {"m": ("Museum", "https://islam.museum"), "u": ("University", "https://university.islam.museum"),
         "s": ("School", "https://school.islam.museum"), "t": ("The Theory of Islam", "https://theory.islam.museum")}
nd = collections.Counter(d["s"] for d in D); npass = collections.Counter(D[c["d"]]["s"] for c in C)
kinds = collections.Counter((D[c["d"]]["s"], c["k"]) for c in C); allk = collections.Counter(c["k"] for c in C)
withtext = collections.Counter(c["d"] for c in C)
QA = sum(1 for c in C if c["k"] == "qa")
museum_empty = sum(1 for i, d in enumerate(D) if d["s"] == "m" and i not in withtext)
site_table = "| Site | Pages | Passages |\n|---|---:|---:|\n" + "".join(f"| [{n}]({u}) | {nd[s]:,} | {npass[s]:,} |\n" for s, (n, u) in sites.items()) + f"| **All** | **{len(D):,}** | **{len(C):,}** |\n"
kind_names = {"summary": "card summaries", "prose": "museum prose", "view": "labelled points of view", "quran": "Qur'an verses (English translation)", "lesson": "lesson and chapter text", "qa": "question and answer cards"}
kind_table = "| Kind of passage | Museum | University | School | Theory | All |\n|---|---:|---:|---:|---:|---:|\n" + "".join(
    f"| {kind_names[k]} | " + " | ".join(f"{kinds[(s, k)]:,}" for s in sites) + f" | {allk[k]:,} |\n" for k in kind_names)

HAD = {"bukhari": "Sahih al-Bukhari", "muslim": "Sahih Muslim", "abudawud": "Sunan Abi Dawud", "tirmidhi": "Jami' al-Tirmidhi", "nasai": "Sunan al-Nasa'i", "ibnmajah": "Sunan Ibn Majah", "muwatta": "Muwatta Malik"}
def group(i):
    d = D[i]
    if d["s"] != "m": return {"u": "University courses", "s": "School lessons", "t": "The Theory of Islam"}[d["s"]]
    c, ident = d["c"], d["id"]
    if c == "passage":
        if ident.startswith("passage/quran"): return "Qur'an verse pages"
        m = re.match(r"passage/(bukhari|muslim|abudawud|tirmidhi|nasai|ibnmajah|muwatta)-(api-)?\d", ident)
        return "Hadith: " + HAD[m[1]] if m else "Other passages from books"
    return {"person": "People", "place": "Places", "building": "Buildings", "work": "Books and works", "event": "History and sira (events, states, journeys, periods)",
            "polity": "History and sira (events, states, journeys, periods)", "journey": "History and sira (events, states, journeys, periods)", "period": "History and sira (events, states, journeys, periods)",
            "concept": "Ideas and practices", "practice": "Ideas and practices", "object": "Objects", "invention": "Inventions", "job": "Jobs", "group": "Groups",
            "quote": "Quotations", "screen": "Films and screen", "sport": "Sports", "language": "Languages"}.get(c, "Other museum cards (courses, questions, exhibits, figures, listings, awards)")
gd, gp = collections.Counter(), collections.Counter()
G = {i: group(i) for i in withtext}
for i, n in withtext.items(): gd[G[i]] += 1; gp[G[i]] += n
order = ["Qur'an verse pages"] + ["Hadith: " + v for v in HAD.values()] + ["Other passages from books", "History and sira (events, states, journeys, periods)", "People", "Places", "Buildings", "Books and works",
         "Ideas and practices", "Objects", "Inventions", "Jobs", "Groups", "Quotations", "Films and screen", "Sports", "Languages", "Other museum cards (courses, questions, exhibits, figures, listings, awards)",
         "University courses", "School lessons", "The Theory of Islam"]
cover_table = "| Subject | Pages with text | Passages |\n|---|---:|---:|\n" + "".join(f"| {g} | {gd[g]:,} | {gp[g]:,} |\n" for g in order)
assert sum(gd.values()) == len(withtext) and set(gd) <= set(order)
tafsir = {c["d"] for c in C if D[c["d"]].get("id", "").startswith("passage/quran") and "Tabari" in c.get("h", "")}
verses = sum(1 for c in C if c["k"] == "quran")
had = {i for i, g in G.items() if g.startswith("Hadith")}
had_short = sum(1 for c in C if c["d"] in had and c["t"].startswith("A report"))
COVERS = f"""## What it covers

Counted on {TODAY} from the English text the models were built from.

{cover_table}
Read these figures with care:
- Qur'an: {verses:,} verses in Pickthall's English translation; {len(tafsir):,} verse pages also carry notes from al-Tabari's commentary.
- Hadith: many hadith cards hold only a one-line description ("A report in ... that mentions ...", {had_short:,} such passages), not the full text of the report.
- The museum's explorers (Place map, Companions, Inventions, Jobs, Timeline and others) are views over these same records, not extra text.
- {museum_empty:,} museum cards had no English passage, so the models do not cover them.
"""
RELATED = """## Related models

Others have published Islamic embedding and retrieval models. A search by name on Hugging Face on 21 December 2026 found more than twenty, for example
`IslamQA/bge-m3-finetuned`, `hamtaai/bge-m3-hadith`, `IdealisticSolutions/islamqa-retriever-quran`, `sadiqoon/fiqh-embed-ar-fa`, `ridloabelian/turath-fiqh-embed-onnx`,
`ramadita/indo-islamic-sentence-bert` and `mustapha/e5-small-Quran`. Several are built on large pretrained models and cover Arabic or other languages that these English-only models do not.
We have not downloaded or compared any of them, so we make no claim that these models are better, or that they are the first.
"""
PLAIN = """## What an embedding model is

It turns a piece of text into a list of numbers. Texts that are about similar things get similar lists. A program can then find the passages whose numbers are closest to the numbers of your question.
It **finds passages**. It does not write answers, it does not check whether a passage is true, and it gives no religious rulings. It does not reason across several passages, so long questions that join many people and places are expected to be the weakest. English only.
"""
WARN = """## About the text behind it

Most of the text of these sites was drafted by AI models, and most of it has not been read by a scholar. The Theory of Islam was written by AI models and reviewed by no scholar. Do not treat a returned passage as a ruling or as verified fact: open the page and check its sources.
The training text, question-and-answer pairs, test set and knowledge graph are **not distributed**. The sites are public: [islam.museum](https://islam.museum), [university.islam.museum](https://university.islam.museum), [school.islam.museum](https://school.islam.museum), [theory.islam.museum](https://theory.islam.museum).
"""
def row_(name, r): return f"| {name} | {pct(r['r1'])} | {pct(r['r10'])} | {n3(r['mrr'])} | {r['n']:,} |\n"
HEAD = "| Method | Right page first | Right page in top 10 | MRR | Questions |\n|---|---:|---:|---:|---:|\n"
def block(title, rows): return f"**{title}**\n\n" + HEAD + "".join(row_(n, r) for n, r in rows) + "\n"
def scores():
    s = "## Test results\n\nThe test pages (10 whole university courses and a random set of other pages) were set aside before training. 'MRR' is higher when the right page is nearer the top; 1.000 is perfect. Keyword search (BM25) is the ordinary method without any model.\n\n"
    for key, title in (("test_qa", "Review-card question -> page it came from"), ("test_summary", "Card summary -> a prose passage of the same museum page")):
        s += block(title, [("Word-table model", RS["model"][key]), ("Small transformer", RB["model"][key]), ("Keyword search (BM25)", RS["BM25"][key]),
                           ("BM25 + word table", RS["hybrid"][key]), ("BM25 + transformer", RB["hybrid"][key]), ("Old 96-number count vectors (index without theory)", BASE["counts96"][key])])
    s += block("A name from a held-out museum page, spelled another way by a rule we made up", [("Word-table model", RS["spelling"]["model"]), ("Small transformer", RB["spelling"]["model"]), ("BM25", RS["spelling"]["BM25"]), ("BM25 + word table", RS["spelling"]["hybrid"]), ("BM25 + transformer", RB["spelling"]["hybrid"])])
    s += block("A separate question list written for the sites' search, never used for training (scored by whether a passage contains the expected words; a rough measure)", [("Word-table model", RS["founder"]["held_model"]), ("Small transformer", RB["founder"]["held_model"]), ("BM25", RS["founder"]["held_BM25"])])
    s += block("Theory of Islam: chapter title -> that chapter, for 20 chapters kept out of supervised training (only 20 questions: very rough)", [("Word-table model", RS["theory"]["model"]), ("Small transformer", RB["theory"]["model"]), ("BM25", RS["theory"]["BM25"])])
    s += f"**Where keyword search wins:** on the two main tests BM25 alone is well ahead of both models on review-card questions ({pct(RS['BM25']['test_qa']['r10'])} in the top 10, against {pct(RS['model']['test_qa']['r10'])} for the word table and {pct(RB['model']['test_qa']['r10'])} for the transformer). If you can run BM25, run it, and add a model as a helper.\n\n"
    s += "The word-table model was also scored once before the Theory of Islam pages were added (same test questions): " + f"top 10 {pct(RS0['model']['test_qa']['r10'])} on review cards and {pct(RS0['model']['test_summary']['r10'])} on summaries. The packaged model is the one with the theory pages.\n"
    return s

# ------------------------------------------------------------------ examples and marks
EX = json.load(open(ROOT + "/examples/results.json")); MK = json.load(open(ROOT + "/examples/marks.json"))
NAMES = {"static": "Word-table model", "transformer": "Small transformer", "bm25": "Keyword search (BM25)"}
LEVELS = ["simple", "medium", "complex", "very complicated"]
W3 = {"y": "yes", "p": "partly", "n": "no"}
def count_table():
    s = "| Level (6 questions each) | " + " | ".join(NAMES.values()) + " |\n|---|" + "---|" * 3 + "\n"
    for lv in LEVELS + ["all"]:
        cells = []
        for m in NAMES:
            marks = [MK[str(e["n"])][m] for e in EX if lv in ("all", e["level"])]
            cells.append(f"first result: {sum(x[0] == 'y' for x in marks)} yes, {sum(x[0] == 'p' for x in marks)} partly; some result in top 3 answers: {sum('y' in x for x in marks)} yes")
        s += f"| {lv} | " + " | ".join(cells) + " |\n"
    return s + "\nThe marking was done by an AI (Claude) reading each passage, not by a person or a scholar.\n"
def cut(t, n=420): return t if len(t) <= n else t[:n].rsplit(" ", 1)[0] + " ..."
def one(e, models, depth=3, n=420):
    s = f"### {e['n']}. ({e['level']}) {e['q']}\n\n"
    for m in models:
        s += f"*{NAMES[m]}*\n\n"
        for k, r in enumerate(e["results"][m][:depth]):
            s += f"{k + 1}. **{W3[MK[str(e['n'])][m][k]]}** - [{r['title']}]({r['url']}): {cut(r['passage'], n)}\n"
        s += "\n"
    return s
HOWEX = """## How to reproduce the examples

The questions were written before any result was seen, and none was dropped or replaced. `code/examples.py` searches every passage with each method. It needs the site text, which is not distributed; with your own passages the same few lines work:

```python
from islam_embed import Model
m = Model("path/to/model")
passages = ["...your passages..."]
P = m.encode(passages)
q = m.encode(["In what year was the city of Baghdad founded?"])[0]
for i in (P @ q).argsort()[::-1][:3]:
    print(passages[i])
```
"""
full = f"# 24 example questions, all of them ({TODAY})\n\nThe models return passages; they do not reason across several of them, so the hardest level is expected to be the weakest. Passages are shortened.\n\n{count_table()}\n" + "".join(one(e, NAMES) for e in EX) + HOWEX
open(P + "/EXAMPLES.md", "w").write(full)
def selection(model):
    """two per level: the first question of the level, and the first one the model fails on (if any)."""
    out = []
    for lv in LEVELS:
        l = [e for e in EX if e["level"] == lv]
        bad = [e for e in l if "y" not in MK[str(e["n"])][model]] or [e for e in l if MK[str(e["n"])][model][0] != "y"]
        chosen = [l[0]] + [e for e in bad if e is not l[0]][:1]
        out += chosen
    s = "## Tested examples (a selection from every level, failures included)\n\n" + count_table() + "\nThe results below are this model's and BM25's top answer. All 24 questions with all results are in EXAMPLES.md.\n\n"
    for e in out: s += one(e, [model], 3, 260) + one(e, ["bm25"], 1, 200).split("\n", 2)[2]
    return s

# ------------------------------------------------------------------ authors, citation, licence
AI = "The corpus text was largely drafted by AI models. The models, the training and test code and these pages were written and run by an AI coding agent (Anthropic's Claude) on the author's computer, on the author's instructions; the example answers were marked by the same kind of agent. AI tools are not authors."
def authors(name="{{AUTHOR_NAME}}", bio="{{BIO}}"):
    return f"## Authors\n\n{name} - ORCID [{ORCID}](https://orcid.org/{ORCID})\n\n{bio}\n\n**Part played by AI:** {AI}\n"
M2 = {"static": ("islam-museum-static-en", "islam.museum static embedding model (English)"), "bert": ("islam-museum-bert-en", "islam.museum small BERT embedding model (English)")}
def bib(k, name="{{AUTHOR_NAME}}"):
    return f"@software{{{M2[k][0].replace('-', '_')}_{TODAY[:4]},\n  author  = {{{name}}},\n  title   = {{{M2[k][1]}}},\n  year    = {{{TODAY[:4]}}},\n  url     = {{https://islam.museum}},\n  note    = {{ORCID: {ORCID}. Weights CC BY-SA 4.0, code MIT}}\n}}\n"
def cff(k):
    return f'cff-version: 1.2.0\nmessage: "If you use this model, please cite it."\ntitle: "{M2[k][1]}"\ntype: software\nlicense: CC-BY-SA-4.0\ndate-released: "{TODAY}"\nauthors:\n  - name: "{{{{AUTHOR_NAME}}}}"\n    orcid: "https://orcid.org/{ORCID}"\n'
def cite(k): return f"## Citation\n\n```bibtex\n{bib(k)}```\n\nA `CITATION.cff` file is beside this page.\n"
LIC = """## Licence

Proposed: weights and vocabulary **CC BY-SA 4.0**, code **MIT**. The reason: most of the training prose is CC BY-SA 4.0, and whether model weights are an adaptation of their training text is not settled, so the cautious choice is to pass the same terms on. A person should confirm this before publishing (see TRAINING-DATA.md).
"""

# ------------------------------------------------------------------ model cards
def what(k):
    if k == "static":
        return f"""## What this model is and how it was built

A table of word vectors: each word, and each short run of letters inside words, has {CFG['dim']} numbers. A text's vector is the weighted sum for its words. There is no neural network to run; it needs only numpy (Python) or plain JavaScript.

- Built from scratch (no pretrained model). Start: counts of which words stand near each other; then training to pull a question towards its answer and a title towards its page.
- Size {SZ['static']} MB (`model.safetensors`, 16-bit). Dimensions {CFG['dim']}. Vocabulary {CFG['vocab_size']:,} word stems plus {CFG['ngram_buckets']:,} letter-group slots.
- Built on one Apple M4 Max Mac (128 GB); one training run takes about 10 minutes on its graphics chip.
- Python and JavaScript loaders give the same vectors (largest difference {LC['max_abs_difference']:.1e} over {LC['texts']:,} texts).
"""
    return f"""## What this model is and how it was built

A small transformer of the BERT kind: {BC['layers']} layers, {BC['dim']} wide, {BC['heads']} heads, at most {BC['maxlen']} word pieces, mean pooling.

- Built from scratch (no pretrained model): first it learned to fill in hidden words of the training text, then to match questions with answers, with the word-table model as a guide.
- Size {SZ['gguf']} MB (GGUF, 16-bit). Dimensions {BC['dim']}. Vocabulary {BC['vocab']:,} word pieces.
- Built on one Apple M4 Max Mac (128 GB) in under two hours of computing. That is very little training for a transformer, and the scores show it.
- **The GGUF file has not been loaded in Ollama or llama.cpp by anyone.** Ollama was not installed and nothing was downloaded. What was checked: the file was read back; all {OC['tensor_count']} tensors are identical to the source; a second tokenizer written the way llama.cpp describes it agreed on {OC['wordpiece_texts_identical']:,} of {OC['wordpiece_texts_compared']:,} texts; a separate numpy forward pass from the file agreed with the training code (lowest cosine {math.floor(OC['numpy_from_gguf_vs_training_code_min_cosine'] * 10000) / 10000}).
"""
def how(k):
    if k == "static":
        return """## How to use it

```python
from islam_embed import Model        # needs numpy; files: islam_embed.py, tokenizer.py, tokenizer.json, config.json, vocab.txt, model.safetensors
m = Model(".")
v = m.encode(["When was Baghdad founded?"])
```
```js
import { Model } from "./islam_embed.js";   // Node 18+, no packages
const [v] = new Model().encode(["When was Baghdad founded?"]);
```
"""
    return """## How to use it with Ollama (not yet tried)

```sh
ollama create islam-museum-bert-en -f Modelfile
curl http://localhost:11434/api/embed -d '{"model":"islam-museum-bert-en","input":"When was Baghdad founded?"}'
```
"""
def card(k):
    model = "static" if k == "static" else "transformer"
    return (f"# {M2[k][1]}\n\nFinds passages about Islam, its history, people, places and books in English text. Made from four public sites: "
            "[islam.museum](https://islam.museum), [university.islam.museum](https://university.islam.museum), [school.islam.museum](https://school.islam.museum) and [theory.islam.museum](https://theory.islam.museum).\n\n"
            + PLAIN + "\n" + what(k) + "\n## Training text\n\n" + f"Counted on {TODAY}: {len(C):,} passages from {len(D):,} pages, {QA:,} of them question-and-answer cards. Some pages and courses were held out for testing and were not used in training.\n\n"
            + site_table + "\n" + kind_table + "\n" + COVERS + "\n" + scores() + "\n" + selection(model) + HOWEX + "\n" + how(k) + "\n" + WARN + "\n" + RELATED + "\n" + authors() + "\n" + cite(k) + "\n" + LIC)
FM = "---\nlanguage: en\nlicense: cc-by-sa-4.0\npipeline_tag: {tag}\ntags:\n- islam\n- embeddings\n- retrieval\n{extra}---\n\n"
FILES = {"static": ["model.safetensors", "embeddings.npy", "token_log_weight.npy", "vocab.txt", "config.json", "tokenizer.json", "tokenizer.py", "tokenizer.js", "islam_embed.py", "islam_embed.js", "package.json", "CHECKS.json", "TRAINING-DATA.md", "EXAMPLES.md"],
         "bert": ["ollama/islam-museum-bert-en-f16.gguf", "ollama/Modelfile", "ollama/model.safetensors", "ollama/tokenizer.json", "ollama/vocab.txt", "ollama/config.json", "ollama/CHECKS.json", "TRAINING-DATA.md", "EXAMPLES.md"]}
def put(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True); open(path, "w").write(text)

put(P + "/TRAINING-DATA.md", f"""# Training data and licences ({TODAY})

The training text is **not distributed**. It is the English text of four public sites.

{site_table}
| Part | Licence stated by the project |
|---|---|
| Museum prose | CC BY-SA 4.0 |
| Museum data (names, summaries, dates, links) | CC0 1.0 |
| Code | MIT |
| Theory of Islam text | CC BY-SA 4.0 (its data CC0, code MIT) |
| Qur'an translation | Pickthall (1930), through the Tanzil Project, under Tanzil's terms |
| University and school lessons | not checked here: a person should confirm the licence |

Third-party material: some passages quote or summarise other works (for example translated hadith reports and explanations from the Translated Encyclopedia of Prophetic Hadiths, open hadith editions, al-Tabari's commentary, and biographical dictionaries). The models do not contain the passages, but their vocabulary and numbers are derived from them.

**Proposed licence for the weights: CC BY-SA 4.0** (code MIT). Reason: the largest share of the text is CC BY-SA 4.0, and the legal status of weights is unsettled, so pass on the same terms.

**A person should decide before publishing:** (1) that licence; (2) whether the terms of Tanzil and of the hadith sources allow this use; (3) the licence of the university and school text; (4) that publishing a model built from AI-drafted, mostly unreviewed text is acceptable.

{WARN}""")
put(P + "/README.md", FM.format(tag="sentence-similarity", extra="") + card("static"))
put(P + "/ollama/README.md", FM.format(tag="sentence-similarity", extra="- gguf\n- ollama\n") + card("bert"))
# code, with private folder names taken out
os.makedirs(P + "/code", exist_ok=True)
for f in sorted(os.listdir(ROOT + "/src")):
    if f.endswith((".py", ".mjs")):
        s = open(ROOT + "/src/" + f, encoding="utf-8").read()
        s = re.sub(r"/Users/[^\"'\s]*?/ask/", "SITE_SEARCH_CODE/", s).replace("CORPUS_SOURCE/", "CORPUS_SOURCE/").replace(ROOT, "WORK_FOLDER")
        put(P + "/code/" + f, s)
put(P + "/code/README.md", "The code that built the models. It needs the site text (not distributed) and has placeholder folder names (WORK_FOLDER, SITE_SEARCH_CODE, CORPUS_SOURCE). Order: make_tokenizer.mjs, prep.py, split.py, baselines.py, train.py, export.py, final.py, wp.py, train_bert.py, export_gguf.py, examples.py, pages.py. add_theory.py adds the Theory of Islam rows.\n")

# ------------------------------------------------------------------ upload folders (files only; nothing is uploaded)
if os.path.isdir(U): shutil.rmtree(U)
for k, (slug, title) in M2.items():
    model = "static" if k == "static" else "transformer"
    d = f"{U}/huggingface/{slug}"
    put(d + "/README.md", (P + "/README.md" if k == "static" else P + "/ollama/README.md") and open(P + ("/README.md" if k == "static" else "/ollama/README.md")).read())
    for f in FILES[k]: shutil.copy(f"{P}/{f}", f"{d}/{os.path.basename(f)}")
    shutil.copytree(P + "/code", d + "/code"); put(d + "/CITATION.cff", cff(k))
    for site in ("modelscope", "github"):
        d = f"{U}/{site}/{slug}"
        front = FM.format(tag="sentence-similarity", extra="") if site == "modelscope" else ""
        put(d + "/README.md", front + card(k)); put(d + "/CITATION.cff", cff(k))
        put(d + "/FILES.txt", "Upload these from the package folder, with the README.md and CITATION.cff here:\n" + "\n".join(FILES[k] + ["code/"]) + "\n")
    d = f"{U}/kaggle/{slug}"
    put(d + "/README.md", card(k)); put(d + "/CITATION.cff", cff(k))
    put(d + "/model-metadata.json", json.dumps({"ownerSlug": "{{KAGGLE_ACCOUNT}}", "title": title, "slug": slug, "subtitle": "Finds passages about Islam in English text", "isPrivate": True,
        "description": card(k), "publishTime": "", "provenanceSources": "Text of islam.museum, university.islam.museum, school.islam.museum and theory.islam.museum (not distributed)"}, indent=1))
    put(d + "/FILES.txt", "\n".join(FILES[k] + ["code/"]) + "\n")
    d = f"{U}/ollama/{slug}" if k == "bert" else None
    if d:
        put(d + "/README.md", card(k)); put(d + "/CITATION.cff", cff(k)); shutil.copy(P + "/ollama/Modelfile", d + "/Modelfile")
        shutil.copy(P + "/ollama/islam-museum-bert-en-f16.gguf", d + "/")
    # Zenodo: the author's name as on the existing Zenodo records
    d = f"{U}/zenodo/{slug}"
    ai = ("## AI assistance and human responsibility\n\nThe author set the task and the rules and takes responsibility for the decision to publish these files. "
          "AI did most of the work: the training text was largely drafted by AI models; an AI coding agent (Anthropic's Claude) wrote and ran the training and test code, chose the settings on a validation set, wrote the example questions, marked the example answers and wrote this description. "
          "The author has not checked every number or output, and no scholar has reviewed the models. AI tools are not authors.\n")
    body = card(k).replace(authors(), "## Author\n\nAbdel Aal, Ahmed - ORCID [" + ORCID + "](https://orcid.org/" + ORCID + ")\n\n" + ai).replace("{{AUTHOR_NAME}}", "Abdel Aal, Ahmed")
    put(d + "/DESCRIPTION.md", body); put(d + "/CITATION.cff", cff(k).replace('name: "{{AUTHOR_NAME}}"', 'family-names: "Abdel Aal"\n    given-names: "Ahmed"'))
    put(d + "/metadata.json", json.dumps({"metadata": {"resource_type": {"id": "model"}, "title": title, "publication_date": TODAY, "languages": [{"id": "eng"}],
        "creators": [{"person_or_org": {"type": "personal", "family_name": "Abdel Aal", "given_name": "Ahmed", "identifiers": [{"scheme": "orcid", "identifier": ORCID}]}}],
        "rights": [{"id": "cc-by-sa-4.0"}], "description": body,
        "related_identifiers": [{"scheme": "url", "identifier": u, "relation_type": {"id": "isderivedfrom"}} for _, u in sites.values()]}}, indent=1))
    put(d + "/FILES.txt", "\n".join(FILES[k] + ["code/"]) + "\n")
put(U + "/README.md", """# Upload pages (prepared only; nothing has been uploaded)

One folder per site and per model: huggingface (complete, with the files), modelscope, github, kaggle, zenodo (metadata.json; resource type "model", which is in Zenodo's list), ollama.
There is no dataset page anywhere: the training text, test set and knowledge graph are not to be published.

Before uploading: run `python3 ../fill_authors.py --name "..." --bio "..."` (add `--kaggle yourname` for Kaggle). It refuses to finish while any placeholder remains. Read TRAINING-DATA.md and decide the licence.
""")
put(P + "/fill_authors.py", '''#!/usr/bin/env python3
"""Fill the author placeholders in every page. Fails while any placeholder remains."""
import argparse, json, os, re, sys
a = argparse.ArgumentParser(); a.add_argument("--name"); a.add_argument("--bio"); a.add_argument("--orcid", default="%s"); a.add_argument("--kaggle")
o = a.parse_args()
root = os.path.dirname(os.path.abspath(__file__))
values = {"{{AUTHOR_NAME}}": o.name, "{{ORCID}}": o.orcid, "{{BIO}}": o.bio, "{{KAGGLE_ACCOUNT}}": o.kaggle}
left = []
for folder, _, files in os.walk(root):
    for f in files:
        if not f.endswith((".md", ".json", ".cff", ".txt")) or f == "vocab.txt": continue
        p = os.path.join(folder, f); s = open(p, encoding="utf-8").read(); t = s
        for k, v in values.items():
            if v: t = t.replace(k, json.dumps(v)[1:-1] if f.endswith((".json", ".cff")) else v)
        if t != s: open(p, "w", encoding="utf-8").write(t)
        left += [(os.path.relpath(p, root), k) for k in values if k in t]
if left:
    print("NOT FINISHED. Placeholders remain:", sorted({k for _, k in left}), "in", len({p for p, _ in left}), "files"); sys.exit(1)
print("All placeholders filled.")
''' % ORCID)

# ------------------------------------------------------------------ MODELS.md for the engineering docs
def all_scores(R, key):
    out = []
    for t in ("test_qa", "test_summary"):
        out.append(f"  - {t}: top1 {pct(R[key][t]['r1'])}, top10 {pct(R[key][t]['r10'])}, MRR {n3(R[key][t]['mrr'])}, n={R[key][t]['n']}")
    return "\n".join(out)
links = "".join(f"- public link, {s}: \n" for s in ("Hugging Face", "ModelScope", "Kaggle", "GitHub", "Zenodo", "Ollama"))
mm = f"# Models ({TODAY})\n\nNothing has been uploaded. Full pages: README.md (word table), ollama/README.md (transformer).\n\nTraining data: {len(C):,} passages, {len(D):,} pages, {QA:,} question-and-answer cards (part held out).\n\n{site_table}\n"
for k, name, typ, size, dim, vocab, time_, run, R in (
        ("static", "islam-museum-static-en", "static word and letter-group vector table, from scratch", SZ["static"], CFG["dim"], f"{CFG['vocab_size']:,} stems + {CFG['ngram_buckets']:,} letter-group slots", "about 10 minutes per training run (more for the settings search)", "numpy: islam_embed.py; Node: islam_embed.js", RS),
        ("bert", "islam-museum-bert-en", "BERT-type encoder, from scratch; files: safetensors (16-bit), GGUF for Ollama (one Ollama version, F16; never loaded in Ollama)", f"{SZ['gguf']} (GGUF), {SZ['bert_st']} (safetensors)", BC["dim"], f"{BC['vocab']:,} word pieces", "under 2 hours", "ollama create islam-museum-bert-en -f Modelfile (untried)", RB)):
    mm += f"## {name}\n\n- type: {typ}\n- size in MB: {size}\n- dimensions: {dim}\n- vocabulary: {vocab}\n- hardware and time: Apple M4 Max, 128 GB; {time_}\n- licence (proposed): weights CC BY-SA 4.0, code MIT\n- how to run: {run}\n- examples: EXAMPLES.md\n\n{links}\n"
mm += "## All test scores, with baselines\n\n" + scores() + "\n## Example counts\n\n" + count_table() + "\nTested example queries (all 24): " + "; ".join(e["q"] for e in EX) + "\n"
put(P + "/MODELS.md", mm)
print("pages written", len(C), len(D), QA, museum_empty)
