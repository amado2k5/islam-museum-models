---
language:
- en
license: cc-by-sa-4.0
base_model: microsoft/harrier-oss-v1-0.6b
base_model_relation: finetune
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

# islam-museum-embed-en-0.6b

Finds passages about Islam, its history, people, places and books in English text. It is Microsoft's **Harrier 0.6B** embedding model, further trained on the English text of four public sites: [islam.museum](https://islam.museum), [university.islam.museum](https://university.islam.museum), [school.islam.museum](https://school.islam.museum) and [theory.islam.museum](https://theory.islam.museum). More about these models: <https://ask.islam.museum/#models>.

**What it does best:** together with ordinary word search it was the best of everything tested on review-card questions (right page in the top ten 87.2%, against 79.4% for word search alone and 64.2% for the original model) and on card summaries (98.0%, against 97.1% and 97.4%). The review-card questions are the **same kind it was trained on**. Use it that way: [how](#how-to-use-it).

**Where it is worse:** alone, on card summaries searched among bare text it is behind the original model, word search and our small model (MRR 0.847 against 0.895, 0.905 and 0.873). On 201 questions real people ask, from outside the project, it is level with the original overall (MRR 0.666 against 0.667) and has **fewer** right pages in the first ten (163 against 177).

## The project behind it

[islam.museum](https://islam.museum) is an open, free, all-digital museum of Islam: the faith, its history, peoples, places, books, ideas, objects and living culture. Beside it stand the [university](https://university.islam.museum) (courses and lessons), the [school](https://school.islam.museum) (lessons by grade) and [The Theory of Islam](https://theory.islam.museum). All four are free to read, need no account, and link to one another. This model was further trained on their English text so that anyone can search such text on their own computer.

This is the **medium** model made from this text: much heavier than the small word-table model ([DOI 10.5281/zenodo.25514855](https://doi.org/10.5281/zenodo.25514855)). The test results show where it is better and where it is not.

## The four sites today

Read on 2026-12-24 from the sites themselves; they keep growing, so the text this model learned from is older and smaller (see Training text).

| Site | What it shows on that day |
|---|---|
| [islam.museum](https://islam.museum) | 96,121 records with a page of their own, drafts included ([counts](https://api.islam.museum/api/v1/meta/counts.json)) |
| [university.islam.museum](https://university.islam.museum) | 102 courses in the programme; 4,732 of 4,732 planned lessons written |
| [school.islam.museum](https://school.islam.museum) | courses in Islamic Studies, Hadith, Islamic History, Qur'an and Arabic for grades 1 to 12 (60 courses, counted from its list) |
| [theory.islam.museum](https://theory.islam.museum) | "Eighty-one ideas, and what each one rests on"; written by AI models, reviewed by no scholar |
| [ask.islam.museum](https://ask.islam.museum/#models) | search across the sites, and the page about these models |

## What an embedding model is

It turns a piece of text into a list of numbers. Texts that are about similar things get similar lists. A program can then find the passages whose numbers are closest to the numbers of your question.
It **finds passages**. It does not write answers, it does not check whether a passage is true, and it gives no religious rulings. It does not reason across several passages, so long questions that join many people and places are expected to be the weakest. English only.

## What this model is and how it was built

- Starting point: [microsoft/harrier-oss-v1-0.6b](https://huggingface.co/microsoft/harrier-oss-v1-0.6b) (MIT licence), a multilingual model of about 0.6 billion numbers, 28 layers, 1,024-number vectors. We did not build it, and we have no knowledge of what it was trained on beyond what its page says.
- Further training: a small set of added weights (LoRA, rank 16, about 10 million numbers), merged into the model afterwards, in two rounds, then mixed: the released weights are halfway between the first round (itself taken at half strength) and the second.
- What it practised on, from training pages only: a review question and the lesson or article passage that holds its answer (matched **automatically**, never annotated by a person: 4,558 by the exact answer words, 24,981 by shared words, 1,427 dropped as too weak); questions and their short answer cards; a card summary and a passage of its page; a page title and a passage. The second round added questions made by fixed sentences from the museum's recorded facts, from section headings and from other spellings of names. No model wrote them.
- Every question also saw a wrong answer card from the same course or subject and wrong passages that the model itself confused with the right one.
- Built on one Apple M4 Max Mac (128 GB) with MLX. English only for the added training. The base model knows many languages; we did not test them after training.

**How the model was chosen, and what that means.** Twenty candidates were compared on validation questions: the first-round choice (itself picked from several steps and strengths) and nineteen later ones. The plan was changed once along the way: after the recipe with the new museum questions was scored and found to lose ground on summaries, a recipe with more summary questions was run before the one that adds questions written by a local model; the latter showed no gain and is not used. Trying many candidates makes a lucky winner likelier, which is why one quarter of the validation pages was kept unread and used once: on it the model held up against the first-round model (lesson questions, MRR +0.019, 95% range +0.001 to +0.037).

## Training text

Counted on 2026-12-22: 352,868 passages, 41,659 of them question-and-answer cards. Some pages and courses were held out for testing and were not used in training.

**Left out on purpose:** 29,664 of 382,532 passages, because their files say they were machine-translated by Microsoft Word or Google Translate, or written with Gemini. They were not used for this training, for wrong answers or for testing. Almost all of them are museum prose.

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
- 18,823 museum cards had no usable English passage, so this training did not cover them.

## Test results

The test pages (10 whole university courses and a random set of other pages) were set aside before any training. Every choice (which recipe, which step, which mix) was made on separate validation pages. The test was then run once, for this model only, and these are the numbers whatever they are. Every question searches all 352,868 usable passages. 'MRR' is higher when the right page is nearer the top; 1.000 is perfect.

**Read this first:** the test questions come from held-out courses and pages of the same sites, written in the same style as the training questions, so the gain on other texts may be smaller. The fact questions, too, are made the same way as some of the training questions.

**Review-card question -> page it came from** (3,000 questions)

| Method | Right page first | Right page in top 10 | MRR |
|---|---:|---:|---:|
| Keyword search (BM25) | 45.0% | 79.4% | 0.572 |
| Small word-table model 1.1.0 | 23.5% | 66.3% | 0.373 |
| Harrier 0.6B, untouched | 33.1% | 64.2% | 0.440 |
| **This model** | 50.7% | 83.2% | 0.624 |
| BM25 + untouched Harrier | 47.4% | 80.9% | 0.593 |
| BM25 + this model | 57.6% | 87.2% | 0.686 |

**The same, leaving out every question that shares 60% or more of its content words with a training question** (2,734 questions)

| Method | Right page first | Right page in top 10 | MRR |
|---|---:|---:|---:|
| Keyword search (BM25) | 47.1% | 81.5% | 0.594 |
| Small word-table model 1.1.0 | 24.5% | 67.6% | 0.386 |
| Harrier 0.6B, untouched | 34.5% | 65.6% | 0.454 |
| **This model** | 52.9% | 84.7% | 0.644 |
| BM25 + untouched Harrier | 49.5% | 82.8% | 0.614 |
| BM25 + this model | 60.2% | 89.0% | 0.710 |

**Card summary -> a prose passage of the same museum page** (1,122 questions)

| Method | Right page first | Right page in top 10 | MRR |
|---|---:|---:|---:|
| Keyword search (BM25) | 85.7% | 97.1% | 0.905 |
| Small word-table model 1.1.0 | 80.7% | 96.7% | 0.873 |
| Harrier 0.6B, untouched | 83.8% | 97.4% | 0.895 |
| **This model** | 77.5% | 95.0% | 0.847 |
| BM25 + untouched Harrier | 87.3% | 97.7% | 0.918 |
| BM25 + this model | 88.0% | 98.0% | 0.923 |

**Questions made by fixed sentences from the museum's recorded facts (who, where, when) about test pages** (432 questions)

| Method | Right page first | Right page in top 10 | MRR |
|---|---:|---:|---:|
| Keyword search (BM25) | 82.4% | 96.5% | 0.878 |
| Small word-table model 1.1.0 | 43.1% | 84.7% | 0.575 |
| Harrier 0.6B, untouched | 91.0% | 97.9% | 0.936 |
| **This model** | 94.2% | 98.8% | 0.960 |
| BM25 + untouched Harrier | 90.0% | 97.9% | 0.932 |
| BM25 + this model | 94.4% | 98.8% | 0.962 |

**Questions written for the sites' search, never used for training (a hit is a page whose passage contains the expected words; a rough measure)** (116 questions)

| Method | Right page first | Right page in top 10 | MRR |
|---|---:|---:|---:|
| Keyword search (BM25) | 50.9% | 91.4% | 0.649 |
| Small word-table model 1.1.0 | 54.3% | 94.0% | 0.697 |
| Harrier 0.6B, untouched | 81.9% | 99.1% | 0.893 |
| **This model** | 86.2% | 100.0% | 0.920 |
| BM25 + untouched Harrier | 75.9% | 98.3% | 0.848 |
| BM25 + this model | 88.8% | 99.1% | 0.928 |

**The Theory of Islam: chapter title -> that chapter (too few to judge anything)** (20 questions)

| Method | Right page first | Right page in top 10 | MRR |
|---|---:|---:|---:|
| Keyword search (BM25) | 20.0% | 50.0% | 0.279 |
| Small word-table model 1.1.0 | 10.0% | 40.0% | 0.208 |
| Harrier 0.6B, untouched | 35.0% | 90.0% | 0.586 |
| **This model** | 55.0% | 100.0% | 0.717 |
| BM25 + untouched Harrier | 20.0% | 70.0% | 0.362 |
| BM25 + this model | 45.0% | 95.0% | 0.570 |

**Qur'an verse (English) -> al-Tabari's note on it (too few to judge anything)** (10 questions)

| Method | Right page first | Right page in top 10 | MRR |
|---|---:|---:|---:|
| Keyword search (BM25) | 30.0% | 80.0% | 0.426 |
| Small word-table model 1.1.0 | 30.0% | 60.0% | 0.423 |
| Harrier 0.6B, untouched | 60.0% | 100.0% | 0.764 |
| **This model** | 80.0% | 100.0% | 0.883 |
| BM25 + untouched Harrier | 50.0% | 80.0% | 0.620 |
| BM25 + this model | 70.0% | 90.0% | 0.770 |

**Is the difference real?** The change, with the range it would probably fall in if the questions were drawn again (95% bootstrap, by page). A range that includes zero means no difference was shown.

| Right page in top 10, points | This model minus untouched Harrier | This model minus BM25 | This model minus small 1.1.0 | BM25 + this model minus BM25 + untouched Harrier |
|---|---:|---:|---:|---:|
| review-card questions | +19.0 (+17.4 to +20.8) | +3.8 (+2.4 to +5.2) | +17.0 (+15.1 to +18.8) | +6.3 (+5.3 to +7.4) |
| review-card questions without near copies | +19.1 (+17.3 to +21.0) | +3.2 (+1.8 to +4.6) | +17.1 (+15.2 to +19.0) | +6.3 (+5.2 to +7.3) |
| card summaries | -2.4 (-3.6 to -1.3) | -2.1 (-3.4 to -1.0) | -1.7 (-3.0 to -0.4) | +0.4 (+0.1 to +0.7) |
| fact questions | +0.9 (+0.2 to +1.9) | +2.3 (+1.0 to +4.0) | +14.1 (+9.8 to +18.9) | +0.9 (+0.2 to +1.9) |
| the sites' own question list | +0.9 (+0.0 to +2.6) | +8.6 (+4.3 to +13.8) | +6.0 (+1.7 to +10.3) | +0.9 (+0.0 to +2.6) |

| MRR | This model minus untouched Harrier | This model minus BM25 | This model minus small 1.1.0 | BM25 + this model minus BM25 + untouched Harrier |
|---|---:|---:|---:|---:|
| review-card questions | +0.185 (+0.169 to +0.200) | +0.052 (+0.036 to +0.068) | +0.251 (+0.233 to +0.268) | +0.093 (+0.084 to +0.103) |
| review-card questions without near copies | +0.190 (+0.174 to +0.206) | +0.050 (+0.033 to +0.065) | +0.259 (+0.240 to +0.277) | +0.096 (+0.086 to +0.106) |
| card summaries | -0.048 (-0.065 to -0.033) | -0.058 (-0.076 to -0.040) | -0.026 (-0.045 to -0.008) | +0.005 (-0.003 to +0.013) |
| fact questions | +0.024 (+0.011 to +0.037) | +0.082 (+0.055 to +0.111) | +0.385 (+0.338 to +0.434) | +0.030 (+0.016 to +0.044) |
| the sites' own question list | +0.027 (-0.006 to +0.063) | +0.271 (+0.197 to +0.345) | +0.223 (+0.160 to +0.289) | +0.080 (+0.039 to +0.123) |

## Questions real people ask: little or no gain

201 questions of the kind real people type, each with the pages that would answer it. They were never used for training, but they **were** used while choosing the model, so they are not a clean test. Any listed page counts as right.

| Method | Right page first | In the first 3 | In the first 10 | MRR |
|---|---:|---:|---:|---:|
| Keyword search (BM25) | 66 | 101 | 142 | 0.449 |
| Small word-table model 1.1.0 | 65 | 101 | 140 | 0.441 |
| Harrier 0.6B, untouched | 109 | 154 | 177 | 0.667 |
| **This model** | 113 | 152 | 163 | 0.666 |
| BM25 + untouched Harrier | 88 | 126 | 157 | 0.554 |
| BM25 + this model | 108 | 145 | 166 | 0.648 |
| The word search used by ask.islam.museum | 111 | 131 | not measured | not measured |

**Plainly:** on these questions this model puts the right page first 113 times (untouched Harrier 109), in the first three 152 times (154) and in the first ten 163 times (177). The right page is in the first ten **less often** than with the untouched base model. The overall difference from the untouched model is too small to tell apart from chance. If your questions look like these, the gain over plain Harrier may be nothing.

## Results by subject

Share of held-out questions with the right page in the top 10. Rows with fewer than 5 questions are left out, and rows with few questions say little. **Not measured:** the hadith collections (hardly any held-out hadith page has both a summary and usable prose) and, beyond a handful of questions, explanations of Qur'an verses.

| Subject | Question | Questions | BM25 | Small 1.1.0 | Untouched Harrier | This model | BM25 + untouched | BM25 + this model |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| School lessons | review card | 41 | 29% | 24% | 37% | 46% | 37% | 54% |
| University courses | review card | 2959 | 80% | 67% | 65% | 84% | 81% | 88% |
| Books and works | summary to prose | 109 | 99% | 99% | 100% | 100% | 99% | 100% |
| Buildings | summary to prose | 40 | 95% | 92% | 100% | 95% | 100% | 100% |
| History and sira | summary to prose | 154 | 97% | 99% | 99% | 98% | 98% | 98% |
| Ideas and practices | summary to prose | 197 | 95% | 93% | 93% | 94% | 95% | 96% |
| Inventions | summary to prose (too few to judge) | 14 | 100% | 100% | 100% | 100% | 100% | 100% |
| Jobs | summary to prose (too few to judge) | 8 | 100% | 100% | 100% | 100% | 100% | 100% |
| Objects | summary to prose | 22 | 100% | 100% | 95% | 95% | 100% | 100% |
| Other museum cards | summary to prose | 91 | 93% | 98% | 98% | 97% | 96% | 96% |
| People | summary to prose | 376 | 98% | 97% | 99% | 95% | 99% | 99% |
| Places | summary to prose | 102 | 97% | 97% | 96% | 84% | 97% | 97% |
| Qur'an verse pages | summary to prose (too few to judge) | 7 | 100% | 100% | 100% | 100% | 100% | 100% |
| Qur'an verse pages | verse to al-Tabari note (too few to judge) | 10 | 80% | 60% | 100% | 100% | 80% | 90% |
| The Theory of Islam | chapter title to chapter (too few to judge) | 20 | 50% | 40% | 90% | 100% | 70% | 95% |

## Tested examples, from simple to very complicated

| Level (6 questions each) | This model | Keyword search (BM25) |
|---|---|---|
| simple | first result: 4 yes, 1 partly, 1 no; a 'yes' somewhere in the top 3: 5 | first result: 2 yes, 0 partly, 4 no; a 'yes' somewhere in the top 3: 3 |
| medium | first result: 3 yes, 3 partly, 0 no; a 'yes' somewhere in the top 3: 6 | first result: 0 yes, 3 partly, 3 no; a 'yes' somewhere in the top 3: 2 |
| complex | first result: 1 yes, 3 partly, 2 no; a 'yes' somewhere in the top 3: 3 | first result: 3 yes, 0 partly, 3 no; a 'yes' somewhere in the top 3: 5 |
| very complicated | first result: 1 yes, 5 partly, 0 no; a 'yes' somewhere in the top 3: 4 | first result: 0 yes, 4 partly, 2 no; a 'yes' somewhere in the top 3: 0 |
| all | first result: 9 yes, 12 partly, 3 no; a 'yes' somewhere in the top 3: 18 | first result: 5 yes, 7 partly, 12 no; a 'yes' somewhere in the top 3: 10 |

The marking (yes / partly / no) was done by an AI (Claude) reading each passage, not by a person or a scholar. Wrong answers are left in.

The top answers for eight of the 24 questions; all of them, with the first three results, are in EXAMPLES.md.

### 1. (simple) In what year was the city of Baghdad founded?

*This model*

1. **yes** - [Baghdad](https://islam.museum/en/place/baghdad/): Baghdad is a city on the Tigris, founded by the Abbasid caliph al-Mansur in 762 CE and named by him Madinat al-Salam. The Turkish encyclopaedia of Islam calls it one of the important centres of history, learning and culture of the Islamic world and the seat of the caliphate from its foundation to the fall of the Abbasid state ...

*Keyword search (BM25)*

1. **no** - [Who founded Baghdad?](https://school.islam.museum/en/grades/5/islamic-history/who-founded-baghdad/): A village called Baghdad was there before. The new city's official name was Madinat al-Salam, which means City of Peace. Today we still call the city Baghdad.

### 3. (simple) When did Salah al-Din die?

*This model*

1. **partly** - [Deathbed, burial and estate of Salah al-Din](https://islam.museum/en/event/deathbed-and-estate-of-salah-al-din/): His state grew grave on the night of Wednesday, 27 Safar, and he sent for Shaykh Abu Ja'far, imam of the Kallasa, to spend the night with him reading the Qur'an and prompting him with the declaration of faith. The shaykh related that he was reciting to him while he was in the throes and read a verse that God knows the unseen ...

*Keyword search (BM25)*

1. **no** - [al-Malik al-Zahir Ghiyath al-Din Ghazi ibn Salah al-Din](https://islam.museum/en/person/al-malik-al-zahir-ghazi/): Salah al-Din's son; Aleppo settled for him in 589.

### 7. (medium) Why do Muslims fast during Ramadan?

*This model*

1. **partly** - [Why do Muslims fast in Ramadan?](https://islam.museum/en/questions/why-fast-in-ramadan/): Fasting is abstaining from food, drink and all other things that break the fast, from dawn until sunset. This act of worship has social and spiritual dimensions, such as charity and night prayer, which the entry Fasting in Ramadan explains.

*Keyword search (BM25)*

1. **partly** - [Fasting in Ramadan](https://islam.museum/en/practice/sawm-ramadan/): Fasting in Ramadan is a duty. Muslims abstain from food and drink from dawn to sunset.

### 8. (medium) How did paper making reach the Muslim world?

*This model*

1. **yes** - [The coming of paper](https://university.islam.museum/en/courses/MSP510/03-01/): • A tradition reported by al-Tha'alibi links paper-making in Samarkand to prisoners taken at Talas in 133/751. • Bloom notes the source is late and paper was known earlier in Central Asia. • Makers in the Islamic lands relied heavily on rags, a different emphasis from China's. • Paper spread from Baghdad to Syria, Egypt, the ...

*Keyword search (BM25)*

1. **partly** - [Paper at Samarkand](https://school.islam.museum/en/grades/5/islamic-history/paper-at-samarkand/): A historian of today, Jonathan Bloom, doubts this story. He says paper was already known in Central Asia before. So we are not sure how paper-making reached Samarkand.

### 13. (complex) the man who travelled for almost thirty years from Morocco to China and dictated his journey afterwards

*This model*

1. **partly** - [Reading a travel account with care](https://university.islam.museum/en/courses/HIS202/01-03/): He left in Rajab 725, June 1325, and reached Fez in 750/1349.

*Keyword search (BM25)*

1. **yes** - [Ibn Battuta, Muhammad ibn Abd Allah](https://islam.museum/en/person/ibn-battuta-muhammad/): Muhammad ibn Battuta was a Moroccan traveler who began his journey from Tangier to perform the Hajj, traveling across the Islamic world and beyond for nearly thirty years. He visited Mecca, Egypt, Africa, Persia, India, the Maldives, and China, dictating his famous travelogue describing peoples, cultures, and traditions.

### 15. (complex) giving a fixed share of your savings to people in need every year

*This model*

1. **partly** - [Five actions](https://school.islam.museum/en/grades/6/hadith/five-actions/): a share of certain kinds of wealth that must be given when set conditions are met, to people in need and others the Qur'an names

*Keyword search (BM25)*

1. **no** - [Fixed charge or share of the crop](https://university.islam.museum/en/courses/ESP511/02-03/): • Compute the harvests. 50 times 12, 8 and 2 gives 600, 400 and 100 measures. Reason: every later figure rests on the total harvest. • Compute the fixed charge. 50 jaribs at 2 measures gives 100 measures in every year. Reason: a fixed charge does not depend on the harvest, though the village may not be able to pay it. • Compute ...

### 19. (very complicated) How did knowledge of medicine move from Greek texts to scholars in Baghdad and later to universities in Europe through Spain?

*This model*

1. **partly** - [Into Latin: Toledo and other routes](https://university.islam.museum/en/courses/HIS301/10-01/): The translations changed teaching in the new universities, but differently in each place and field. At Paris, the reading of Aristotle's works on nature was forbidden in 1210 and again in the statutes of 1215, before the arts faculty prescribed them in 1255; other universities, such as Oxford, had no such ban. Aristotle was ...

*Keyword search (BM25)*

1. **partly** - [Gerard of Cremona](https://islam.museum/en/person/gerard-of-cremona/): The article on Orientalists describes a group of scholars who devoted themselves to translating from Arabic into Latin for over two centuries. Some came from outside Spain, and Jewish scholars played a role the article compares with that of the Nestorian scholars in the earlier Baghdad translation movement. The texts sought ...

### 20. (very complicated) Which scholars from Bukhara, Nishapur and Baghdad in the ninth century collected hadith, and who taught them?

*This model*

1. **partly** - [Makka, Yemen and Nishapur: three local traditions](https://university.islam.museum/en/courses/CSP410/03-02/): Nishapur, a great city of Khurasan, was in the third/ninth and fourth/tenth centuries one of the main centres of hadith learning in the east, and it produced a history of its own. Al-Hakim al-Naysaburi (d. 405/1014), who is also known for a large collection of hadith, wrote the Tarikh Naysabur, a history of the scholars of the ...

*Keyword search (BM25)*

1. **partly** - [Families, clients and cities](https://university.islam.museum/en/courses/HSP512/10-02/): The objective asks you to explain how the centres of transmission shifted between the third and ninth centuries. The list shows chosen examples; it is not a measured share of transmitters by city, and the regional claims rest on the works you cite for them: • Third century: Baghdad became a major centre, alongside Basra and ...

## How to use it

**Recommended: together with ordinary word search.** Score = 0.7 x this model's similarity + 0.3 x (BM25 score divided by the best BM25 score for that question); the share was chosen on validation questions. `hybrid_search.py` does this on a few sample passages (run here):

```sh
python hybrid_search.py amado2020/islam-museum-embed-en-0.6b "When was Baghdad founded?"
```

Put your own passages in it. The scores in this page used our own word search over title, heading and body; the short example has a plain BM25, so its results will differ somewhat. On the 201 real people's questions, adding word search did **not** help (right page first 108 times against 113 for the model alone), so try both on your own questions.

`amado2020/islam-museum-embed-en-0.6b` is the address on Hugging Face, and the files are fetched the first time; a folder you downloaded works in its place.

**The question sentence.** Put this sentence before a **question**, and nothing before a passage:

```
Instruct: Given a web search query, retrieve relevant passages that answer the query
Query: your question
```

With `transformers` (run here):

```python
import torch, torch.nn.functional as F
from transformers import AutoModel, AutoTokenizer
tok = AutoTokenizer.from_pretrained("amado2020/islam-museum-embed-en-0.6b", padding_side="left")
m = AutoModel.from_pretrained("amado2020/islam-museum-embed-en-0.6b", dtype=torch.float32).eval()
INS = "Instruct: Given a web search query, retrieve relevant passages that answer the query\nQuery: "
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
m = SentenceTransformer("amado2020/islam-museum-embed-en-0.6b")
q = m.encode(["When was Baghdad founded?"], prompt_name="web_search_query")
P = m.encode(["...your passages..."])
```

**Length:** training used up to 96 tokens for a question and 192 for a passage; passages were scored up to 320 tokens. Short passages (a paragraph) are what it was made for.

**Ollama.** One command fetches the smaller form (639 MB) from Hugging Face; put `:F16` in place of `:Q8_0` for the larger one (1.2 GB):

```sh
ollama pull hf.co/amado2020/islam-museum-embed-en-0.6b:Q8_0
curl http://127.0.0.1:11434/api/embed -d '{"model": "hf.co/amado2020/islam-museum-embed-en-0.6b:Q8_0", "input": "Instruct: Given a web search query, retrieve relevant passages that answer the query\nQuery: When was Baghdad founded?"}'
```

It answers with a list of 1,024 numbers, not with a sentence. Or build it from the files in `gguf/`, which holds both forms, each with a Modelfile:

```sh
ollama create islam-museum-embed-en-0.6b:q8_0 -f Modelfile.q8_0
curl http://127.0.0.1:11434/api/embed -d '{"model": "islam-museum-embed-en-0.6b:q8_0", "input": "Instruct: Given a web search query, retrieve relevant passages that answer the query\nQuery: When was Baghdad founded?"}'
```

Ollama does **not** add the question sentence: type it yourself before every question (nothing before a passage).
Tested in Ollama 0.40.25 on 300 validation questions, each searched among the same 13,883 candidate passages (not the whole corpus, so these figures are higher than in the tables above and only compare the three against each other):

| Form | Smallest similarity to the main package's vectors | Ranking |
|---|---|---|
| main package (safetensors weights) | | right page first 71.0%, in top 10 90.0%, MRR 0.784 |
| Ollama f16 | 0.9996 on questions, 0.9985 on passages | right page first 71.0%, in top 10 90.0%, MRR 0.784 |
| Ollama q8_0 | 0.9994 on questions, 0.9977 on passages | right page first 71.3%, in top 10 90.3%, MRR 0.786 |

Of the passages, 3 (q8_0) and 2 (f16) have a similarity below 0.999; the lowest is 0.9977. They are ordinary texts: rounding, not a fault.

**Long texts:** Ollama 0.40.25 takes up to 32,767 tokens of one text (the model's own context); a longer text is cut to that, or refused if you send `"truncate": false`. The model was trained and scored on paragraphs (scored up to 320 tokens), so split long texts into paragraphs and embed each. With `transformers`, cut wherever you set `max_length`; two programs that cut a long text at different lengths will give different vectors for it.

## Limits

- It **finds passages**. It does not write answers, check whether a passage is true, or give religious rulings.
- It does not reason across several passages: questions that join many people, places and times are the weakest.
- English only for what was added. Hadith collections and explanations of Qur'an verses were hardly measured.
- Gains were measured on text and question styles from the same four sites.

## About the text behind it

Most of the text of these sites was drafted by AI models, and most of it has not been read by a scholar. The Theory of Islam was written by AI models and reviewed by no scholar. Do not treat a returned passage as a ruling or as verified fact: open the page and check its sources.
The training text, question-and-answer pairs, test set and knowledge graph are **not distributed**. The sites are public: [islam.museum](https://islam.museum), [university.islam.museum](https://university.islam.museum), [school.islam.museum](https://school.islam.museum), [theory.islam.museum](https://theory.islam.museum).

## Related models

Others have published Islamic embedding and retrieval models. A search by name on Hugging Face on 21 December 2026 found more than twenty, for example
`IslamQA/bge-m3-finetuned`, `hamtaai/bge-m3-hadith`, `IdealisticSolutions/islamqa-retriever-quran`, `sadiqoon/fiqh-embed-ar-fa`, `ridloabelian/turath-fiqh-embed-onnx`,
`ramadita/indo-islamic-sentence-bert` and `mustapha/e5-small-Quran`. Several are built on large pretrained models and cover Arabic or other languages that this model was not trained on.
We have not downloaded or compared any of them, so we make no claim that this model is better, or that it is the first.

## Authors

Ahmed Abdel Aal - ORCID [0009-0000-9215-2906](https://orcid.org/0009-0000-9215-2906)

**Part played by AI:** The corpus text was largely drafted by AI models. The models, the training and test code and these pages were written and run by an AI coding agent (Anthropic's Claude) on the author's computer, on the author's instructions; the example answers were marked by the same kind of agent. AI tools are not authors.

## Citation

DOI: [10.5281/zenodo.25607311](https://doi.org/10.5281/zenodo.25607311)

```bibtex
@software{islam_museum_embed_en_2026,
  author  = {Ahmed Abdel Aal},
  title   = {islam-museum-embed-en-0.6b},
  version = {1.0.0},
  year    = {2026},
  doi     = {10.5281/zenodo.25607311},
  url     = {https://ask.islam.museum/#models},
  note    = {ORCID: 0009-0000-9215-2906. Fine-tuned from microsoft/harrier-oss-v1-0.6b (MIT). Weights CC BY-SA 4.0, code MIT}
}
```

A `CITATION.cff` file is beside this page.

## Licence

The released weights: **CC BY-SA 4.0**. Code: **MIT**. The starting model, Harrier 0.6B by Microsoft, is under the **MIT** licence; its notice is in `LICENSE-HARRIER` and stays with it. Most of the training prose is CC BY-SA 4.0, and whether model weights are an adaptation of their training text is not settled, so the same terms are passed on.

## Sources to credit

The English meaning of the Qur'an is Marmaduke Pickthall's translation (1930), taken from the [Tanzil Project](https://tanzil.net). Some museum pages quote or summarise translated hadith reports and explanations from the Translated Encyclopedia of Prophetic Hadiths, open hadith editions, al-Tabari's commentary and biographical dictionaries; each museum page names its own source. None of those texts is included in this model as text.

