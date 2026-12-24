"""Write the pages of release-model-2. usage: package3.py <finalist run>
Needs: export2.py's weights, results/<run>.json and _examples.json (finaltest.py), results/marks.json (example marks, by reading),
runs2/fullval.json, v2/confirm.json, results/real201.json, results/ollama.json."""
import json, os, re, shutil, sys, collections
R = "WORK_FOLDER"; L = R + "/large"; OUT = R + "/release-model-2"; NAME = "islam-museum-embed-en-0.6b"; run = sys.argv[1]
J = lambda f: json.load(open(f))
S = J(f"{L}/results/{run}.json"); ex = J(f"{L}/results/{run}_examples.json"); marks = J(L + "/results/marks.json")
FV = J(L + "/runs2/fullval.json"); CONF = J(L + "/v2/confirm.json"); REAL = J(L + "/results/real201.json"); OL = J(L + "/results/ollama.json")
checks = J(OUT + "/CHECKS.json"); match = J(L + "/match_counts.json")
old = {(x["n"], r["url"], r["passage"][:200]): r["mark"] for x in J(R + "/work_c/examples.json") for r in x["results"]["bm25"]}
m1 = open(R + "/release-model-1.1/README.md").read()
def section(head, s=m1):
    a = s.index("## " + head); b = s.find("\n## ", a + 5); return s[a:(len(s) if b < 0 else b + 1)].rstrip() + "\n\n"
def swap(s, a, b):
    assert a in s, a; return s.replace(a, b)
n = lambda v: f"{v:,}"
alpha = S["alpha"]["tuned"]

# ---- examples: marks by reading
for x in ex:
    for k, r in enumerate(x["results"]["tuned"]): r["mark"] = marks[f"{x['n']}:{k}"]
    for k, r in enumerate(x["results"]["bm25"]): r["mark"] = old.get((x["n"], r["url"], r["passage"][:200])) or marks[f"{x['n']}:bm25:{k}"]
WORD = {"y": "yes", "p": "partly", "n": "no"}
LAB = (("tuned", "This model"), ("bm25", "Keyword search (BM25)"))
def table():
    out = "| Level (6 questions each) | This model | Keyword search (BM25) |\n|---|---|---|\n"
    for lv in ["simple", "medium", "complex", "very complicated", "all"]:
        qs = [x for x in ex if lv == "all" or x["level"] == lv]; cells = []
        for name, _ in LAB:
            first = [x["results"][name][0]["mark"] for x in qs]
            cells.append(f"first result: {first.count('y')} yes, {first.count('p')} partly, {first.count('n')} no; a 'yes' somewhere in the top 3: {sum(any(r['mark'] == 'y' for r in x['results'][name]) for x in qs)}")
        out += f"| {lv} | {cells[0]} | {cells[1]} |\n"
    return out
cut = lambda s: s if len(s) <= 330 else s[:330].rsplit(" ", 1)[0] + " ..."
def block(x, limit):
    out = f"### {x['n']}. ({x['level']}) {x['q']}\n\n"
    for name, label in LAB:
        out += f"*{label}*\n\n" + "".join(f"{k+1}. **{WORD[r['mark']]}** - [{r['title']}]({r['url']}): {cut(r['passage'])}\n" for k, r in enumerate(x["results"][name][:limit])) + "\n"
    return out
NOTE = "The marking (yes / partly / no) was done by an AI (Claude) reading each passage, not by a person or a scholar. Wrong answers are left in.\n"

# ---- tables
METHODS = [("bm25", "Keyword search (BM25)"), ("model1", "Small word-table model 1.1.0"), ("base", "Harrier 0.6B, untouched"), ("tuned", "**This model**"), ("hybrid_base", "BM25 + untouched Harrier"), ("hybrid_tuned", "BM25 + this model")]
def results(title, t):
    v = S["scores"][t]
    return f"**{title}** ({n(v['tuned']['n'])} questions)\n\n| Method | Right page first | Right page in top 10 | MRR |\n|---|---:|---:|---:|\n" + "".join(f"| {lab} | {v[m]['r1']*100:.1f}% | {v[m]['r10']*100:.1f}% | {v[m]['mrr']:.3f} |\n" for m, lab in METHODS) + "\n"
def boot(t, a, b, kind):
    d, lo, hi = S["bootstrap"][f"{t} {kind}: {a} - {b}"]
    if kind == "top10": return f"{d*100:+.1f} ({lo*100:+.1f} to {hi*100:+.1f})"
    return f"{d:+.3f} ({lo:+.3f} to {hi:+.3f})"
names = {"test_qa": "review-card questions", "test_qa_noleak": "review-card questions without near copies", "test_summary": "card summaries", "test_fact": "fact questions", "site": "the sites' own question list"}
gains = "**Is the difference real?** The change, with the range it would probably fall in if the questions were drawn again (95% bootstrap, by page). A range that includes zero means no difference was shown.\n\n"
for kind, head in (("top10", "Right page in top 10, points"), ("mrr", "MRR")):
    gains += f"| {head} | This model minus untouched Harrier | This model minus BM25 | This model minus small 1.1.0 | BM25 + this model minus BM25 + untouched Harrier |\n|---|---:|---:|---:|---:|\n" + "".join(
        f"| {lab} | {boot(t,'tuned','base',kind)} | {boot(t,'tuned','bm25',kind)} | {boot(t,'tuned','model1',kind)} | {boot(t,'hybrid_tuned','hybrid_base',kind)} |\n" for t, lab in names.items()) + "\n"
RESULTS = ("The test pages (10 whole university courses and a random set of other pages) were set aside before any training. Every choice (which recipe, which step, which mix) was made on separate validation pages. "
  f"The test was then run once, for this model only, and these are the numbers whatever they are. Every question searches all {n(352868)} usable passages. 'MRR' is higher when the right page is nearer the top; 1.000 is perfect.\n\n"
  "**Read this first:** the test questions come from held-out courses and pages of the same sites, written in the same style as the training questions, so the gain on other texts may be smaller. The fact questions, too, are made the same way as some of the training questions.\n\n"
  + results("Review-card question -> page it came from", "test_qa")
  + results("The same, leaving out every question that shares 60% or more of its content words with a training question", "test_qa_noleak")
  + results("Card summary -> a prose passage of the same museum page", "test_summary")
  + results("Questions made by fixed sentences from the museum's recorded facts (who, where, when) about test pages", "test_fact")
  + results("Questions written for the sites' search, never used for training (a hit is a page whose passage contains the expected words; a rough measure)", "site")
  + results("The Theory of Islam: chapter title -> that chapter (too few to judge anything)", "test_theory")
  + results("Qur'an verse (English) -> al-Tabari's note on it (too few to judge anything)", "test_verse") + gains)

# ---- the real questions (validation: they were also used in choosing, so they are not a clean test)
def rrow(lab, d): return f"| {lab} | {d['hit1']} | {d['hit3']} | {d['hit10']} | {d['mrr']:.3f} |\n"
B, T = FV["base"]["real"], FV[run]["real"]
REALS = (f"## Questions real people ask: little or no gain\n\n"
  f"{B['n']} questions of the kind real people type, each with the pages that would answer it. They were never used for training, but they **were** used while choosing the model, so they are not a clean test. Any listed page counts as right.\n\n"
  "| Method | Right page first | In the first 3 | In the first 10 | MRR |\n|---|---:|---:|---:|---:|\n"
  + rrow("Keyword search (BM25)", REAL["bm25"]) + rrow("Small word-table model 1.1.0", REAL["model1"]) + rrow("Harrier 0.6B, untouched", B) + rrow("**This model**", T)
  + rrow("BM25 + untouched Harrier", REAL["hybrid_base"]) + rrow("BM25 + this model", REAL["hybrid_tuned"])
  + f"| The word search used by ask.islam.museum | 111 | 131 | not measured | not measured |\n\n"
  f"**Plainly:** on these questions this model puts the right page first {T['hit1']} times (untouched Harrier {B['hit1']}), in the first three {T['hit3']} times ({B['hit3']}) and in the first ten {T['hit10']} times ({B['hit10']}). "
  + (f"The right page is in the first ten **less often** than with the untouched base model. " if T["hit10"] < B["hit10"] else "")
  + "The overall difference from the untouched model is too small to tell apart from chance. If your questions look like these, the gain over plain Harrier may be nothing.\n\n")

subs = "| Subject | Question | Questions | BM25 | Small 1.1.0 | Untouched Harrier | This model | BM25 + untouched | BM25 + this model |\n|---|---|---:|---:|---:|---:|---:|---:|---:|\n" + "".join(
    f"| {r['subject']} | {r['task']}" + (" (too few to judge)" if r["n"] <= 20 else "") + f" | {r['n']} | " + " | ".join(f"{r[m]*100:.0f}%" for m in ("bm25", "model1", "base", "tuned", "hybrid_base", "hybrid_tuned")) + " |\n" for r in S["subjects"] if r["n"] >= 5)
SUBJECT = ("Share of held-out questions with the right page in the top 10. Rows with fewer than 5 questions are left out, and rows with few questions say little. "
  "**Not measured:** the hadith collections (hardly any held-out hadith page has both a summary and usable prose) and, beyond a handful of questions, explanations of Qur'an verses.\n\n" + subs + "\n")

# ---- where it is worse than the untouched model, and where keyword search does not help: computed, never typed
def v(t, m, k="r10"): return f"{S['scores'][t][m][k]*100:.1f}%"
def mr(t, m): return f"{S['scores'][t][m]['mrr']:.3f}"
FVb, FVt = FV["base"]["real"], FV[run]["real"]
for t in ("test_qa", "test_summary"): assert max(S["scores"][t], key=lambda m: S["scores"][t][m]["r10"]) == "hybrid_tuned"
SHORT = (f"**What it does best:** together with ordinary word search it was the best of everything tested on review-card questions (right page in the top ten {v('test_qa','hybrid_tuned')}, against {v('test_qa','bm25')} for word search alone and {v('test_qa','base')} for the original model) "
    f"and on card summaries ({v('test_summary','hybrid_tuned')}, against {v('test_summary','bm25')} and {v('test_summary','base')}). The review-card questions are the **same kind it was trained on**. Use it that way: [how](#how-to-use-it).\n\n"
    f"**Where it is worse:** alone, on card summaries searched among bare text it is behind the original model, word search and our small model (MRR {mr('test_summary','tuned')} against {mr('test_summary','base')}, {mr('test_summary','bm25')} and {mr('test_summary','model1')}). "
    f"On {FVt['n']} questions real people ask, from outside the project, it is level with the original overall (MRR {FVt['mrr']:.3f} against {FVb['mrr']:.3f}) and has **fewer** right pages in the first ten ({FVt['hit10']} against {FVb['hit10']}).")
INTRO = f"""---
language:
- en
license: cc-by-sa-4.0
base_model: microsoft/harrier-oss-v1-0.6b
library_name: sentence-transformers
pipeline_tag: sentence-similarity
tags:
- islam
- islamic
- quran
- hadith
- tafsir
- seerah
- fiqh
- islamic-history
- muslim
- embeddings
- semantic-search
- information-retrieval
- retrieval
- rag
- sentence-transformers
- gguf
---

# {NAME}

Finds passages about Islam, its history, people, places and books in English text. It is Microsoft's **Harrier 0.6B** embedding model, further trained on the English text of four public sites: [islam.museum](https://islam.museum), [university.islam.museum](https://university.islam.museum), [school.islam.museum](https://school.islam.museum) and [theory.islam.museum](https://theory.islam.museum). More about these models: <https://ask.islam.museum/#models>.

{SHORT}

"""
project = section("The project behind it").split("\n\nThis is the **small**")[0].rstrip()
project += "\n\nThis is the **medium** model made from this text: much heavier than the small word-table model ([DOI 10.5281/zenodo.25514855](https://doi.org/10.5281/zenodo.25514855)). The test results show where it is better and where it is not.\n\n"
SITES = """## The four sites today

Read on 2026-12-24 from the sites themselves; they keep growing, so the text this model learned from is older and smaller (see Training text).

| Site | What it shows on that day |
|---|---|
| [islam.museum](https://islam.museum) | 96,121 records with a page of their own, drafts included ([counts](https://api.islam.museum/api/v1/meta/counts.json)) |
| [university.islam.museum](https://university.islam.museum) | 102 courses in the programme; 4,732 of 4,732 planned lessons written |
| [school.islam.museum](https://school.islam.museum) | courses in Islamic Studies, Hadith, Islamic History, Qur'an and Arabic for grades 1 to 12 (60 courses, counted from its list) |
| [theory.islam.museum](https://theory.islam.museum) | "Eighty-one ideas, and what each one rests on"; written by AI models, reviewed by no scholar |
| [ask.islam.museum](https://ask.islam.museum/#models) | search across the sites, and the page about these models |

"""
HOW = f"""## What this model is and how it was built

- Starting point: [microsoft/harrier-oss-v1-0.6b](https://huggingface.co/microsoft/harrier-oss-v1-0.6b) (MIT licence), a multilingual model of about 0.6 billion numbers, 28 layers, 1,024-number vectors. We did not build it, and we have no knowledge of what it was trained on beyond what its page says.
- Further training: a small set of added weights (LoRA, rank 16, about 10 million numbers), merged into the model afterwards, in two rounds, then mixed: the released weights are halfway between the first round (itself taken at half strength) and the second.
- What it practised on, from training pages only: a review question and the lesson or article passage that holds its answer (matched **automatically**, never annotated by a person: {n(match['exact'])} by the exact answer words, {n(match['overlap'])} by shared words, {n(match['dropped as weak'])} dropped as too weak); questions and their short answer cards; a card summary and a passage of its page; a page title and a passage. The second round added questions made by fixed sentences from the museum's recorded facts, from section headings and from other spellings of names. No model wrote them.
- Every question also saw a wrong answer card from the same course or subject and wrong passages that the model itself confused with the right one.
- Built on one Apple M4 Max Mac (128 GB) with MLX. English only for the added training. The base model knows many languages; we did not test them after training.

**How the model was chosen, and what that means.** Twenty candidates were compared on validation questions: the first-round choice (itself picked from several steps and strengths) and nineteen later ones. The plan was changed once along the way: after the recipe with the new museum questions was scored and found to lose ground on summaries, a recipe with more summary questions was run before the one that adds questions written by a local model; the latter showed no gain and is not used. Trying many candidates makes a lucky winner likelier, which is why one quarter of the validation pages was kept unread and used once: on it the model {"held up" if CONF["holds"] else "did not hold up"} against the first-round model (lesson questions, MRR {CONF["groups"]["lesson"]["minus_S"][0]:+.3f}, 95% range {CONF["groups"]["lesson"]["minus_S"][1]:+.3f} to {CONF["groups"]["lesson"]["minus_S"][2]:+.3f}).

"""
TEXT = "## Training text\n\n" + swap(section("Training text").split("\n\n", 1)[1], "They were not used for training, word counts, wrong answers or testing.", "They were not used for this training, for wrong answers or for testing.")
def cos(k): return f"{OL[k]['min_cos_q']:.4f} on questions, {OL[k]['min_cos_p']:.4f} on passages"
def rk(v): return f"right page first {v['r1']*100:.1f}%, in top 10 {v['r10']*100:.1f}%, MRR {v['mrr']:.3f}"
OLLAMA = f"""**Ollama.** `gguf/` holds the model in GGUF form, f16 and q8_0, each with a Modelfile:

```sh
ollama create {NAME}:q8_0 -f Modelfile.q8_0
curl http://127.0.0.1:11434/api/embed -d '{{"model": "{NAME}:q8_0", "input": "Instruct: Given a web search query, retrieve relevant passages that answer the query\\nQuery: When was Baghdad founded?"}}'
```

Ollama does **not** add the question sentence: type it yourself before every question (nothing before a passage).
Tested in Ollama {OL['version']} on {n(OL['questions'])} validation questions, each searched among the same {n(OL['passages'])} candidate passages (not the whole corpus, so these figures are higher than in the tables above and only compare the three against each other):

| Form | Smallest similarity to the main package's vectors | Ranking |
|---|---|---|
| main package (safetensors weights) | | {rk(OL['main'])} |
| Ollama f16 | {cos('f16')} | {rk(OL['f16'])} |
| Ollama q8_0 | {cos('q8_0')} | {rk(OL['q8_0'])} |

Of the passages, {OL['q8_0']['below_999']} (q8_0) and {OL['f16']['below_999']} (f16) have a similarity below 0.999; the lowest is {OL['q8_0']['min_cos_p']:.4f}. They are ordinary texts: rounding, not a fault.

**Long texts:** {OL['limit_text']}

"""
USE = f"""## How to use it

**Recommended: together with ordinary word search.** Score = {alpha} x this model's similarity + {round(1 - alpha, 1)} x (BM25 score divided by the best BM25 score for that question); the share was chosen on validation questions. `hybrid_search.py` does this on a few sample passages (run here):

```sh
python hybrid_search.py path/to/{NAME} "When was Baghdad founded?"
```

Put your own passages in it. The scores in this page used our own word search over title, heading and body; the short example has a plain BM25, so its results will differ somewhat. On the {FV[run]["real"]["n"]} real people's questions, adding word search did **not** help (right page first {REAL["hybrid_tuned"]["hit1"]} times against {FV[run]["real"]["hit1"]} for the model alone), so try both on your own questions.

**The question sentence.** Put this sentence before a **question**, and nothing before a passage:

```
Instruct: Given a web search query, retrieve relevant passages that answer the query
Query: your question
```

With `transformers` (run here):

```python
import torch, torch.nn.functional as F
from transformers import AutoModel, AutoTokenizer
tok = AutoTokenizer.from_pretrained("path/to/{NAME}", padding_side="left")
m = AutoModel.from_pretrained("path/to/{NAME}", dtype=torch.float32).eval()
INS = "Instruct: Given a web search query, retrieve relevant passages that answer the query\\nQuery: "
def embed(texts):
    e = tok(texts, padding=True, truncation=True, max_length=512, return_tensors="pt")
    with torch.no_grad(): h = m(**e, use_cache=False).last_hidden_state[:, -1]
    return F.normalize(h, dim=-1)
q = embed([INS + "When was Baghdad founded?"])
p = embed(["...your passages..."])
print(q @ p.T)
```

With `sentence-transformers` (the files for it are included, but the library was not installed here, so this has **not** been run):

```python
from sentence_transformers import SentenceTransformer
m = SentenceTransformer("path/to/{NAME}")
q = m.encode(["When was Baghdad founded?"], prompt_name="web_search_query")
P = m.encode(["...your passages..."])
```

**Length:** training used up to 96 tokens for a question and 192 for a passage; passages were scored up to 320 tokens. Short passages (a paragraph) are what it was made for.

""" + OLLAMA
sel = [x for x in ex if x["n"] in (1, 3, 7, 8, 13, 15, 19, 20)]
EXSEC = "## Tested examples, from simple to very complicated\n\n" + table() + "\n" + NOTE + "\nThe top answers for eight of the 24 questions; all of them, with the first three results, are in EXAMPLES.md.\n\n" + "".join(block(x, 1) for x in sel)
LIMITS = """## Limits

- It **finds passages**. It does not write answers, check whether a passage is true, or give religious rulings.
- It does not reason across several passages: questions that join many people, places and times are the weakest.
- English only for what was added. Hadith collections and explanations of Qur'an verses were hardly measured.
- Gains were measured on text and question styles from the same four sites.

"""
AUTH = section("Authors")
CITE = f"""## Citation

```bibtex
@software{{islam_museum_embed_en_2026,
  author  = {{Ahmed Abdel Aal}},
  title   = {{{NAME}}},
  version = {{1.0.0}},
  year    = {{2026}},
  url     = {{https://ask.islam.museum/#models}},
  note    = {{ORCID: 0009-0000-9215-2906. Fine-tuned from microsoft/harrier-oss-v1-0.6b (MIT). Weights CC BY-SA 4.0, code MIT}}
}}
```

A `CITATION.cff` file is beside this page.

"""
LIC = "## Licence\n\nThe released weights: **CC BY-SA 4.0**. Code: **MIT**. The starting model, Harrier 0.6B by Microsoft, is under the **MIT** licence; its notice is in `LICENSE-HARRIER` and stays with it. Most of the training prose is CC BY-SA 4.0, and whether model weights are an adaptation of their training text is not settled, so the same terms are passed on.\n\n"
related = swap(section("Related models"), "that these English-only models do not.", "that this model was not trained on.")
related = swap(related, "we make no claim that these models are better, or that they are the first.", "we make no claim that this model is better, or that it is the first.")
md = (INTRO + project + SITES + section("What an embedding model is") + HOW + TEXT + swap(section("What it covers"), "the model does not cover them", "this training did not cover them")
      + "## Test results\n\n" + RESULTS + REALS + "## Results by subject\n\n" + SUBJECT + EXSEC + USE + LIMITS + section("About the text behind it") + related + AUTH + CITE + LIC
      + swap(section("Sources to credit"), "None of those texts is included in this model.", "None of those texts is included in this model as text."))
md = md.replace("This model was made from their English text so that anyone can search such text on their own computer.", "This model was further trained on their English text so that anyone can search such text on their own computer.")
open(OUT + "/README.md", "w").write(md)
open(OUT + "/EXAMPLES.md", "w").write("# 24 example questions, all of them\n\nThe models return passages; they do not reason across several of them. Passages are shortened. The questions were written before any result was seen, and none was dropped or replaced.\n\n" + table() + "\n" + NOTE + "\n" + "".join(block(x, 3) for x in ex))
td = open(R + "/release-model-1.1/TRAINING-DATA.md").read().replace("(version 1.1.0, ", "(").replace("The models do not contain the passages, but their vocabulary and numbers are derived from them.", "The models do not contain the passages as text, but their numbers were adjusted on them.")
td = re.sub(r"Version 1\.1\.0 was rebuilt[^\n]*?included some\. ", "Text machine-translated by Microsoft Word or Google Translate, or written with Gemini, was not used. ", td)
open(OUT + "/TRAINING-DATA.md", "w").write(td)
open(OUT + "/LICENSE-HARRIER", "w").write("""The starting model, microsoft/harrier-oss-v1-0.6b, is published by Microsoft under the MIT licence, as stated on its model page
(https://huggingface.co/microsoft/harrier-oss-v1-0.6b). The downloaded files hold no separate licence file.

MIT License

Copyright (c) Microsoft Corporation

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
""")
open(OUT + "/CITATION.cff", "w").write(f"""cff-version: 1.2.0
message: "If you use this model, please cite it."
title: "{NAME}"
type: software
license: CC-BY-SA-4.0
version: "1.0.0"
date-released: "2026-12-24"
url: "https://ask.islam.museum/#models"
authors:
  - family-names: "Abdel Aal"
    given-names: "Ahmed"
    orcid: "https://orcid.org/0009-0000-9215-2906"
""")

# ---- code, without private paths
def scrub(s):
    for a, b in (("SITE_SEARCH_CODE", "SITE_SEARCH_CODE"), ("SITE_REPOSITORY", "SITE_REPOSITORY"),
                 ("python", "python"), (R, "WORK_FOLDER"), ("OLLAMA_FOLDER", "OLLAMA_FOLDER")):
        s = s.replace(a, b)
    return s
os.makedirs(OUT + "/code", exist_ok=True)
CODE = ["src/make_clean.py", "src/lib.py", "src/common.py", "src/gguf_io.py", "large/mlxq.py", "large/ft_data.py", "large/facts/make_facts.py", "large/v2/make_questions.py", "large/v2/data.py", "large/ft.py", "large/ft_mlx.py",
        "large/v2/mix3.py", "large/encode_all.py", "large/v2/fullval.py", "large/v2/confirm.py", "large/finaltest.py", "large/export2.py", "large/real201.py", "large/ollama_check.py", "large/package3.py"]
for f in CODE:
    open(f"{OUT}/code/{os.path.basename(f)}", "w").write(scrub(open(f"{R}/{f}").read()))
open(OUT + "/code/README.md", "w").write("The code that trained, chose and scored the model, as it was run. It needs the site text (not distributed) and has placeholder folder names, so it is a record rather than a ready tool.\n")

# ---- upload folders (hard links, nothing copied twice)
body = md[md.index("\n---\n", 3) + 5:].lstrip()
def link(a, b):
    os.makedirs(os.path.dirname(b), exist_ok=True)
    if os.path.exists(b): os.remove(b)
    os.link(a, b)
ROOTFILES = [f for f in sorted(os.listdir(OUT)) if f not in ("upload",) and not f.startswith(".") and os.path.isfile(f"{OUT}/{f}")]
ALLFILES = ROOTFILES + [os.path.relpath(os.path.join(d, f), OUT) for sub in ("1_Pooling", "gguf", "code") for d, _, fs in os.walk(f"{OUT}/{sub}") for f in sorted(fs) if not f.startswith(".")]
U = OUT + "/upload"
for site in ("huggingface", "modelscope"):
    for f in ALLFILES: link(f"{OUT}/{f}", f"{U}/{site}/{NAME}/{f}")
os.makedirs(f"{U}/github/{NAME}", exist_ok=True); os.makedirs(f"{U}/kaggle/{NAME}", exist_ok=True); os.makedirs(f"{U}/zenodo/{NAME}", exist_ok=True); os.makedirs(f"{U}/ollama/{NAME}", exist_ok=True)
for f in ("README.md", "CITATION.cff"): link(f"{OUT}/{f}", f"{U}/github/{NAME}/{f}")
open(f"{U}/github/{NAME}/FILES.txt", "w").write("For a GitHub repository or release: README.md and CITATION.cff here; attach the files of ../../huggingface/ to a release (each under 2 GB). Do not commit model files to the islam-museum repository.\n")
for f in ALLFILES:
    link(f"{OUT}/{f}", f"{U}/kaggle/{NAME}/{f}"); link(f"{OUT}/{f}", f"{U}/zenodo/{NAME}/files/{f}")
json.dump({"ownerSlug": "KAGGLE_USER_NAME", "title": NAME, "slug": NAME, "isPrivate": False, "subtitle": "Finds passages about Islam and its history in English text", "description": body}, open(f"{U}/kaggle/{NAME}/model-metadata.json", "w"), indent=1, ensure_ascii=False)
json.dump({"metadata": {"title": NAME + ": English text-embedding model (islam.museum)", "upload_type": "model", "creators": [{"name": "Abdel Aal, Ahmed", "orcid": "0009-0000-9215-2906"}], "version": "1.0.0", "access_right": "open", "license": "cc-by-sa-4.0", "language": "eng",
    "description": "<p>Finds passages about Islam, its history, people, places and books in English text: Microsoft's Harrier 0.6B embedding model (MIT), further trained on the English text of islam.museum, university.islam.museum, school.islam.museum and theory.islam.museum. Test results, limits and licences are in README.md.</p><p>Use of AI: the corpus text was largely drafted by AI models; the training and test code and the pages were written and run by an AI coding agent (Anthropic's Claude) on the author's instructions, and the example answers were marked by the same kind of agent. AI tools are not authors.</p>",
    "keywords": ["Islam", "text embedding", "semantic search", "information retrieval", "Islamic history"], "related_identifiers": [{"identifier": "https://huggingface.co/microsoft/harrier-oss-v1-0.6b", "relation": "isDerivedFrom"}, {"identifier": "10.5281/zenodo.25514855", "relation": "references"}]}},
    open(f"{U}/zenodo/{NAME}/metadata.json", "w"), indent=1)
for tag in ("f16", "q8_0"):
    link(f"{OUT}/gguf/Modelfile.{tag}", f"{U}/ollama/{NAME}/Modelfile.{tag}"); link(f"{OUT}/gguf/{NAME}-{tag}.gguf", f"{U}/ollama/{NAME}/{NAME}-{tag}.gguf")
link(f"{OUT}/README.md", f"{U}/ollama/{NAME}/README.md")
open(f"{U}/README.md", "w").write("# Upload pages (prepared only; nothing has been uploaded)\n\nOne folder per site: huggingface and modelscope (complete), github, kaggle (put your user name in model-metadata.json), zenodo (metadata.json, resource type 'model'), ollama.\nThere is no dataset page anywhere: the training text, test set and knowledge graph are not to be published.\n")
print("wrote", OUT, "README", len(md), "characters")
