---
language:
- en
license: cc-by-sa-4.0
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
- word-embeddings
- static-embeddings
- semantic-search
- information-retrieval
- retrieval
- rag
- numpy
- javascript
- offline
---

# islam.museum static embedding model (English)

Version 1.1.0 was rebuilt without text that had been machine-translated by Microsoft Word or Google Translate, or written with Gemini; version 1.0.0 included some.

Finds passages about Islam, its history, people, places and books in English text. Made from four public sites: [islam.museum](https://islam.museum), [university.islam.museum](https://university.islam.museum), [school.islam.museum](https://school.islam.museum) and [theory.islam.museum](https://theory.islam.museum).

## The project behind it

[islam.museum](https://islam.museum) is an open, free, all-digital museum of Islam: the faith, its history, peoples, places, books, ideas, objects and living culture. Beside it stand the [university](https://university.islam.museum) (courses and lessons), the [school](https://school.islam.museum) (lessons by grade) and [The Theory of Islam](https://theory.islam.museum). All four are free to read, need no account, and link to one another. This model was made from their English text so that anyone can search such text on their own computer.

This is the **small** model. It is the lightest, not the most accurate: see the test results. The medium model, [islam-museum-embed-en-0.6b](https://huggingface.co/amado2020/islam-museum-embed-en-0.6b), is much heavier and finds the right page more often on most of our tests, and also runs in Ollama.

## What an embedding model is

It turns a piece of text into a list of numbers. Texts that are about similar things get similar lists. A program can then find the passages whose numbers are closest to the numbers of your question.
It **finds passages**. It does not write answers, it does not check whether a passage is true, and it gives no religious rulings. It does not reason across several passages, so long questions that join many people and places are expected to be the weakest. English only.

## What this model is and how it was built

A table of word vectors: each word, and each short run of letters inside words, has 384 numbers. A text's vector is the weighted sum for its words. There is no neural network to run; it needs only numpy (Python) or plain JavaScript.

- Built from scratch (no pretrained model). Start: counts of which words stand near each other; then training to pull a question towards its answer and a title towards its page.
- Size 80.2 MB (`model.safetensors`, 16-bit). Dimensions 384. Vocabulary 44,178 word stems plus 60,000 letter-group slots.
- Built on one Apple M4 Max Mac (128 GB); one training run takes a few minutes on its graphics chip. The settings are the ones chosen for version 1.0.0.
- Python and JavaScript loaders give the same vectors (largest difference 1.3e-07 over 2,305 texts).

## Training text

Counted on 2026-12-22: 352,868 passages, 41,659 of them question-and-answer cards. Some pages and courses were held out for testing and were not used in training.

**Left out on purpose:** 29,664 of 382,532 passages, because their files say they were machine-translated by Microsoft Word or Google Translate, or written with Gemini. They were not used for training, word counts, wrong answers or testing. Almost all of them are museum prose.

| Site | Pages | Pages with text used | Passages used |
|---|---:|---:|---:|
| [Museum](https://islam.museum) | 81,814 | 62,991 | 179,604 |
| [University](https://university.islam.museum) | 4,834 | 4,730 | 160,290 |
| [School](https://school.islam.museum) | 1,980 | 1,870 | 10,677 |
| [The Theory of Islam](https://theory.islam.museum) | 90 | 90 | 2,297 |
| **All** | **88,718** | **69,681** | **352,868** |

| Kind of passage | Museum | University | School | Theory | All |
|---|---:|---:|---:|---:|---:|
| card summaries | 56,199 | 0 | 0 | 0 | 56,199 |
| museum prose | 116,848 | 0 | 0 | 0 | 116,848 |
| labelled points of view | 1,090 | 0 | 0 | 0 | 1,090 |
| Qur'an verses (English translation) | 5,467 | 0 | 0 | 0 | 5,467 |
| lesson and chapter text | 0 | 122,128 | 7,180 | 2,297 | 131,605 |
| question and answer cards | 0 | 38,162 | 3,497 | 0 | 41,659 |

## What it covers

Counted on 2026-12-22 from the English text this version was built from.

| Subject | Pages with text | Passages |
|---|---:|---:|
| Qur'an verse pages | 5,587 | 8,224 |
| Hadith: Sahih al-Bukhari | 2,173 | 2,198 |
| Hadith: Sahih Muslim | 1,949 | 1,949 |
| Hadith: Sunan Abi Dawud | 1,287 | 1,287 |
| Hadith: Jami' al-Tirmidhi | 1,309 | 1,309 |
| Hadith: Sunan al-Nasa'i | 1,365 | 1,365 |
| Hadith: Sunan Ibn Majah | 1,134 | 1,134 |
| Hadith: Muwatta Malik | 781 | 934 |
| Other passages from books | 8,826 | 9,009 |
| History and sira (events, states, journeys, periods) | 5,070 | 17,105 |
| People | 11,725 | 47,888 |
| Places | 2,655 | 10,947 |
| Buildings | 5,528 | 8,368 |
| Books and works | 4,188 | 22,792 |
| Ideas and practices | 5,157 | 26,827 |
| Objects | 556 | 2,450 |
| Inventions | 201 | 4,554 |
| Jobs | 209 | 2,190 |
| Groups | 540 | 2,290 |
| Quotations | 586 | 586 |
| Films and screen | 312 | 517 |
| Sports | 17 | 72 |
| Languages | 15 | 44 |
| Other museum cards (courses, questions, exhibits, figures, listings, awards) | 1,821 | 5,565 |
| University courses | 4,730 | 160,290 |
| School lessons | 1,870 | 10,677 |
| The Theory of Islam | 90 | 2,297 |

Read these figures with care:
- Qur'an: 5,467 verses in Pickthall's English translation. Only 263 verse pages still carry English notes from al-Tabari's commentary (version 1.0.0 had 4,396): most of those notes were machine-translated and are left out, so this model knows much less about explanations of verses.
- Hadith: many hadith cards hold only a one-line description ("A report in ... that mentions ...", about 9,454 such passages), not the full text of the report. Much of the Muwatta's prose is left out.
- The museum's explorers (Place map, Companions, Inventions, Jobs, Timeline and others) are views over these same records, not extra text.
- 18,823 museum cards had no usable English passage, so the model does not cover them.

## Test results

The test pages (10 whole university courses and a random set of other pages) were set aside before training. 'MRR' is higher when the right page is nearer the top; 1.000 is perfect. Keyword search (BM25) is the ordinary method without any model.

Questions and search are both on the usable text only. All 3,000 review-card questions remain; of the 1,353 summary questions 1,122 remain. Because the searched text changed, these figures cannot be compared directly with version 1.0.0's.

**Review-card question -> page it came from**

| Method | Right page first | Right page in top 10 | MRR | Questions |
|---|---:|---:|---:|---:|
| Word-table model | 23.5% | 66.3% | 0.373 | 3,000 |
| Keyword search (BM25) | 45.0% | 79.4% | 0.572 | 3,000 |
| BM25 + word table | 45.1% | 79.6% | 0.573 | 3,000 |
| Old 96-number count vectors | 11.1% | 35.2% | 0.188 | 3,000 |

**Card summary -> a prose passage of the same museum page**

| Method | Right page first | Right page in top 10 | MRR | Questions |
|---|---:|---:|---:|---:|
| Word-table model | 80.7% | 96.7% | 0.873 | 1,122 |
| Keyword search (BM25) | 85.7% | 97.1% | 0.905 | 1,122 |
| BM25 + word table | 85.6% | 97.1% | 0.904 | 1,122 |
| Old 96-number count vectors | 57.8% | 82.0% | 0.661 | 1,122 |

**A name from a held-out museum page, spelled another way by a rule we made up**

| Method | Right page first | Right page in top 10 | MRR | Questions |
|---|---:|---:|---:|---:|
| Word-table model | 38.1% | 60.2% | 0.460 | 1,000 |
| BM25 | 42.9% | 59.1% | 0.492 | 1,000 |
| BM25 + word table | 45.2% | 62.9% | 0.521 | 1,000 |

**A separate question list written for the sites' search, never used for training (scored by whether a passage contains the expected words; a rough measure)**

| Method | Right page first | Right page in top 10 | MRR | Questions |
|---|---:|---:|---:|---:|
| Word-table model | 47.3% | 92.7% | 0.624 | 55 |
| BM25 | 47.3% | 89.1% | 0.630 | 55 |

**Theory of Islam: chapter title -> that chapter, for 20 chapters kept out of supervised training (only 20 questions: very rough)**

| Method | Right page first | Right page in top 10 | MRR | Questions |
|---|---:|---:|---:|---:|
| Word-table model | 10.0% | 40.0% | 0.208 | 20 |
| BM25 | 20.0% | 50.0% | 0.279 | 20 |

**Where keyword search wins:** on review-card questions BM25 alone is well ahead of this model (79.4% in the top 10, against 66.3%). If you can run BM25, run it, and add a model as a helper.

## Tested examples (a selection from every level, failures included)

| Level (6 questions each) | Word-table model | Keyword search (BM25) |
|---|---|---|
| simple | first result: 2 yes, 0 partly; some result in top 3 answers: 4 yes | first result: 2 yes, 0 partly; some result in top 3 answers: 3 yes |
| medium | first result: 0 yes, 2 partly; some result in top 3 answers: 3 yes | first result: 0 yes, 3 partly; some result in top 3 answers: 2 yes |
| complex | first result: 2 yes, 0 partly; some result in top 3 answers: 4 yes | first result: 3 yes, 0 partly; some result in top 3 answers: 5 yes |
| very complicated | first result: 0 yes, 4 partly; some result in top 3 answers: 0 yes | first result: 0 yes, 4 partly; some result in top 3 answers: 0 yes |
| all | first result: 4 yes, 6 partly; some result in top 3 answers: 11 yes | first result: 5 yes, 7 partly; some result in top 3 answers: 10 yes |

The marking was done by an AI (Claude) reading each passage, not by a person or a scholar.

The results below are this model's and BM25's top answer. All 24 questions with all results are in EXAMPLES.md.

### 1. (simple) In what year was the city of Baghdad founded?

*Word-table model*

1. **no** - [Al-Tabari on the founding of Baghdad](https://university.islam.museum/en/courses/ARB302/04-02/): Madinat al-Salam, the City of Peace.
2. **no** - [Who founded Baghdad?](https://school.islam.museum/en/grades/5/islamic-history/who-founded-baghdad/): A village called Baghdad was there before. The new city's official name was Madinat al-Salam, which means City of Peace. Today we still call the city Baghdad.
3. **yes** - [The Founding of Madinat al-Salam (Baghdad)](https://islam.museum/en/event/founding-of-baghdad/): Al-Baladhuri reports that Baghdad was an old place, and that al-Mansur made it a garrison city and built in it a city he began in 145 AH, and named it the City of Peace.

*Keyword search (BM25)*

1. **no** - [Who founded Baghdad?](https://school.islam.museum/en/grades/5/islamic-history/who-founded-baghdad/): A village called Baghdad was there before. The new city's official name was Madinat al-Salam, which means City of Peace. Today we still call the city Baghdad.
2. **no** - [Ahmad in Baghdad: reports before opinion](https://university.islam.museum/en/courses/FIQ202/06-01/): The city. Baghdad had been founded by the caliph al-Mansur only about eighteen years before. It was the Abbasid capital, the largest city of its world, and the place where the jurists of Kufa now served as judges: Abu Yusuf, the chief judge of lesson 3.2, was at the height of his career when Ahmad was a boy. Ahmad was a ...
3. **no** - [One date, two cities](https://school.islam.museum/en/grades/7/islamic-history/one-date-two-cities/): The museum's record of Baghdad gives the founding by al-Mansur, the Round City, al-Rusafa and the later rebuilding of the mosque.

### 3. (simple) When did Salah al-Din die?

*Word-table model*

1. **no** - [The last words](https://school.islam.museum/en/grades/10/quran/what-the-last-verse-of-al-kahf-asks/): a human being, who will die

*Keyword search (BM25)*

1. **no** - [al-Malik al-Zahir Ghiyath al-Din Ghazi ibn Salah al-Din](https://islam.museum/en/person/al-malik-al-zahir-ghazi/): Salah al-Din's son; Aleppo settled for him in 589.

### 7. (medium) Why do Muslims fast during Ramadan?

*Word-table model*

1. **partly** - [What is the month of Ramadan?](https://islam.museum/en/questions/what-is-ramadan/): Ramadan is the ninth month of the Hijri year, in which fasting is obligatory. Its details are in the entry on fasting Ramadan. Al-Baqara 185 mentions that this is the month in which the Quran was revealed. From here the month is linked to both reading and fasting. Fasting itself is one of the five pillars of Islam. We have ...

*Keyword search (BM25)*

1. **partly** - [Fasting in Ramadan](https://islam.museum/en/practice/sawm-ramadan/): Fasting in Ramadan is a duty. Muslims abstain from food and drink from dawn to sunset.

### 8. (medium) How did paper making reach the Muslim world?

*Word-table model*

1. **partly** - [Samarkand paper and the transmission of papermaking to the Islamic world](https://islam.museum/en/invention/paper-mill-samarkand/): Before paper, Islamic administration wrote on Egyptian papyrus (kirtas) and on parchment. China had known paper for centuries before Islam, so the story here is the reception of a mature craft, not the creation of a new material.

*Keyword search (BM25)*

1. **partly** - [Paper at Samarkand](https://school.islam.museum/en/grades/5/islamic-history/paper-at-samarkand/): A historian of today, Jonathan Bloom, doubts this story. He says paper was already known in Central Asia before. So we are not sure how paper-making reached Samarkand.

### 13. (complex) the man who travelled for almost thirty years from Morocco to China and dictated his journey afterwards

*Word-table model*

1. **yes** - [Ibn Battuta, Muhammad ibn Abd Allah](https://islam.museum/en/person/ibn-battuta-muhammad/): Muhammad ibn Battuta was a Moroccan traveler who began his journey from Tangier to perform the Hajj, traveling across the Islamic world and beyond for nearly thirty years. He visited Mecca, Egypt, Africa, Persia, India, the Maldives, and China, dictating his famous travelogue describing peoples, cultures, and traditions.

*Keyword search (BM25)*

1. **yes** - [Ibn Battuta, Muhammad ibn Abd Allah](https://islam.museum/en/person/ibn-battuta-muhammad/): Muhammad ibn Battuta was a Moroccan traveler who began his journey from Tangier to perform the Hajj, traveling across the Islamic world and beyond for nearly thirty years. He visited Mecca, Egypt, Africa, Persia, India, the Maldives, and China, dictating his famous travelogue describing peoples, cultures, and traditions.

### 15. (complex) giving a fixed share of your savings to people in need every year

*Word-table model*

1. **no** - [Idkhar (saving and storing wealth: the state's reserves, individuals' savings, zakat and hoarding)](https://islam.museum/en/concept/idkhar-fiqh/): Where revenue exceeds the public treasury's expenses, the Shafi'is and one Hanbali view hold that the state may not save it, but must distribute it on the interests of Muslims, citing the practice of Umar and Ali with the treasury. The Hanafis and one Hanbali view hold that the state should keep the surplus against calamities, ...

*Keyword search (BM25)*

1. **no** - [Fixed charge or share of the crop](https://university.islam.museum/en/courses/ESP511/02-03/): • Compute the harvests. 50 times 12, 8 and 2 gives 600, 400 and 100 measures. Reason: every later figure rests on the total harvest. • Compute the fixed charge. 50 jaribs at 2 measures gives 100 measures in every year. Reason: a fixed charge does not depend on the harvest, though the village may not be able to pay it. • Compute ...

### 19. (very complicated) How did knowledge of medicine move from Greek texts to scholars in Baghdad and later to universities in Europe through Spain?

*Word-table model*

1. **partly** - [Gerard of Cremona](https://islam.museum/en/person/gerard-of-cremona/): The article on Orientalists describes a group of scholars who devoted themselves to translating from Arabic into Latin for over two centuries. Some came from outside Spain, and Jewish scholars played a role the article compares with that of the Nestorian scholars in the earlier Baghdad translation movement. The texts sought ...

*Keyword search (BM25)*

1. **partly** - [Gerard of Cremona](https://islam.museum/en/person/gerard-of-cremona/): The article on Orientalists describes a group of scholars who devoted themselves to translating from Arabic into Latin for over two centuries. Some came from outside Spain, and Jewish scholars played a role the article compares with that of the Nestorian scholars in the earlier Baghdad translation movement. The texts sought ...

### 20. (very complicated) Which scholars from Bukhara, Nishapur and Baghdad in the ninth century collected hadith, and who taught them?

*Word-table model*

1. **partly** - [The collections and their compilers](https://university.islam.museum/en/courses/ISL101/03-03/): The six were contemporaries. Their deaths fall within about fifty years. They travelled to the same centres of learning, heard from many of the same teachers, and knew each other's work. Al-Tirmidhi studied with al-Bukhari, and Muslim learned from him. Abu Dawud was a student of Ahmad ibn Hanbal. They came from the east. ...

*Keyword search (BM25)*

1. **partly** - [Families, clients and cities](https://university.islam.museum/en/courses/HSP512/10-02/): The objective asks you to explain how the centres of transmission shifted between the third and ninth centuries. The list shows chosen examples; it is not a measured share of transmitters by city, and the regional claims rest on the works you cite for them: • Third century: Baghdad became a major centre, alongside Basra and ...

## How to reproduce the examples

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

## How to use it

```python
from islam_embed import Model        # needs numpy; files: islam_embed.py, tokenizer.py, tokenizer.json, config.json, vocab.txt, model.safetensors
m = Model(".")
v = m.encode(["When was Baghdad founded?"])
```
```js
import { Model } from "./islam_embed.js";   // Node 18+, no packages
const [v] = new Model().encode(["When was Baghdad founded?"]);
```

## About the text behind it

Most of the text of these sites was drafted by AI models, and most of it has not been read by a scholar. The Theory of Islam was written by AI models and reviewed by no scholar. Do not treat a returned passage as a ruling or as verified fact: open the page and check its sources.
The training text, question-and-answer pairs, test set and knowledge graph are **not distributed**. The sites are public: [islam.museum](https://islam.museum), [university.islam.museum](https://university.islam.museum), [school.islam.museum](https://school.islam.museum), [theory.islam.museum](https://theory.islam.museum).

## Related models

Others have published Islamic embedding and retrieval models. A search by name on Hugging Face on 21 December 2026 found more than twenty, for example
`IslamQA/bge-m3-finetuned`, `hamtaai/bge-m3-hadith`, `IdealisticSolutions/islamqa-retriever-quran`, `sadiqoon/fiqh-embed-ar-fa`, `ridloabelian/turath-fiqh-embed-onnx`,
`ramadita/indo-islamic-sentence-bert` and `mustapha/e5-small-Quran`. Several are built on large pretrained models and cover Arabic or other languages that these English-only models do not.
We have not downloaded or compared any of them, so we make no claim that these models are better, or that they are the first.

## Authors

Ahmed Abdel Aal - ORCID [0009-0000-9215-2906](https://orcid.org/0009-0000-9215-2906)

**Part played by AI:** The corpus text was largely drafted by AI models. The models, the training and test code and these pages were written and run by an AI coding agent (Anthropic's Claude) on the author's computer, on the author's instructions; the example answers were marked by the same kind of agent. AI tools are not authors.

## Citation

DOI: [10.5281/zenodo.25514855](https://doi.org/10.5281/zenodo.25514855), the archived copy of version 1.1.0 on Zenodo.

```bibtex
@software{islam_museum_static_en_2026,
  author  = {Ahmed Abdel Aal},
  title   = {islam.museum static embedding model (English)},
  version = {1.1.0},
  year    = {2026},
  doi = {10.5281/zenodo.25514855},
  url     = {https://islam.museum},
  note    = {ORCID: 0009-0000-9215-2906. Weights CC BY-SA 4.0, code MIT}
}
```

A `CITATION.cff` file is beside this page.

## Licence

Weights and vocabulary: **CC BY-SA 4.0**. Code: **MIT**. Most of the training prose is CC BY-SA 4.0, and whether model weights are an adaptation of their training text is not settled, so the same terms are passed on.

## Sources to credit

The English meaning of the Qur'an is Marmaduke Pickthall's translation (1930), taken from the [Tanzil Project](https://tanzil.net). Some museum pages quote or summarise translated hadith reports and explanations from the Translated Encyclopedia of Prophetic Hadiths, open hadith editions, al-Tabari's commentary and biographical dictionaries; each museum page names its own source. None of those texts is included in this model.
