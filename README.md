# islam.museum models

Open models made from the text of [islam.museum](https://islam.museum), a free, all-digital museum of Islam, and its [university](https://university.islam.museum), [school](https://school.islam.museum) and [The Theory of Islam](https://theory.islam.museum). They run on your own computer.

| Model | What it does | Size | Right page in top 10 (3,000 test questions) | Files |
|---|---|---:|---:|---|
| [islam-museum-static-en](islam-museum-static-en/README.md) | Small English embedding model: finds passages. No neural network. | 80 MB | 66.3% (keyword search BM25: 79.4%; the two together: 79.6%) | [Hugging Face](https://huggingface.co/amado2020/islam-museum-static-en), [Zenodo](https://doi.org/10.5281/zenodo.25514855) (DOI 10.5281/zenodo.25514855), or this repository's releases |

Version 1.1.0 (22 December 2026) was rebuilt without text that had been machine-translated by Microsoft Word or Google Translate, or written with Gemini; version 1.0.0 included some. The two versions were tested on different passages, so their scores cannot be compared.

These models find passages. They do not write answers and give no religious rulings. Most of the text behind them was drafted by AI models and has not been read by a scholar.

## Try it

```bash
pip install numpy huggingface_hub
hf download amado2020/islam-museum-static-en --local-dir islam-museum-static-en
cd islam-museum-static-en
python3 -c "from islam_embed import Model; m = Model('.'); a = m.encode(['When was Baghdad founded?', 'Al-Mansur and Baghdad', 'How paper is made']); print(a[0] @ a[1:].T)"
```

The higher number is the closer passage. `model.safetensors` is not kept in git; without it the folder here will not run. It is attached to the release.

## Licence

Weights and vocabulary CC BY-SA 4.0; code MIT. Author: Ahmed Abdel Aal, ORCID [0009-0000-9215-2906](https://orcid.org/0009-0000-9215-2906). The training text, test set and knowledge graph are not distributed.
