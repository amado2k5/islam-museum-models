# islam.museum models

Open models made from the text of [islam.museum](https://islam.museum), a free, all-digital museum of Islam, and its [university](https://university.islam.museum), [school](https://school.islam.museum) and [The Theory of Islam](https://theory.islam.museum). They run on your own computer.

| Model | What it does | Size | Right page in top 10 (3,000 test questions) | Files |
|---|---|---:|---:|---|
| [islam-museum-embed-en-0.6b](islam-museum-embed-en-0.6b/README.md) (medium) | English embedding model: finds passages. Microsoft's Harrier 0.6B, further trained on the four sites. Also for Ollama. | 1.2 GB, or 639 MB in the smaller Ollama form | 83.2%; together with keyword search 87.2% | [Hugging Face](https://huggingface.co/amado2020/islam-museum-embed-en-0.6b), [Zenodo](https://doi.org/10.5281/zenodo.25607311) (DOI 10.5281/zenodo.25607311), or this repository's [release](https://github.com/amado2k5/islam-museum-models/releases/tag/embed-en-0.6b-1.0.0) |
| [islam-museum-static-en](islam-museum-static-en/README.md) (small) | English embedding model: finds passages. No neural network. | 80 MB | 66.3%; together with keyword search 79.6% | [Hugging Face](https://huggingface.co/amado2020/islam-museum-static-en), [Zenodo](https://doi.org/10.5281/zenodo.25514855) (DOI 10.5281/zenodo.25514855), or this repository's [release](https://github.com/amado2k5/islam-museum-models/releases/tag/static-en-1.1.0) |

Keyword search alone (BM25) finds 79.4%, and Harrier 0.6B before our training 64.2%. The test questions come from the same sites and are of the same kind the medium model was trained on. On 201 questions real people ask, from outside the project, the medium model did not beat plain Harrier; its page gives every number, the worse ones too.

Version 1.1.0 of the small model (22 December 2026) was rebuilt without text that had been machine-translated by Microsoft Word or Google Translate, or written with Gemini; version 1.0.0 included some. The two versions were tested on different passages, so their scores cannot be compared.

These models find passages. They do not write answers and give no religious rulings. Most of the text behind them was drafted by AI models and has not been read by a scholar.

## Try it

The medium model in [Ollama](https://ollama.com):

```bash
ollama pull hf.co/amado2020/islam-museum-embed-en-0.6b:Q8_0
curl http://127.0.0.1:11434/api/embed -d '{"model": "hf.co/amado2020/islam-museum-embed-en-0.6b:Q8_0", "input": "Instruct: Given a web search query, retrieve relevant passages that answer the query\nQuery: When was Baghdad founded?"}'
```

It answers with a list of 1,024 numbers. Type the `Instruct: ... Query: ` sentence before a question, and nothing before a passage. With Python: [how](islam-museum-embed-en-0.6b/README.md#how-to-use-it).

The small model:

```bash
pip install numpy huggingface_hub
hf download amado2020/islam-museum-static-en --local-dir islam-museum-static-en
cd islam-museum-static-en
python3 -c "from islam_embed import Model; m = Model('.'); a = m.encode(['When was Baghdad founded?', 'Al-Mansur and Baghdad', 'How paper is made']); print(a[0] @ a[1:].T)"
```

The higher number is the closer passage. Weights (`model.safetensors`, `.gguf`) are not kept in git; without them the folders here will not run. They are attached to the releases.

## Licence

Weights and vocabulary CC BY-SA 4.0; code MIT. The medium model starts from Microsoft's Harrier 0.6B (MIT; notice in its folder). Author: Ahmed Abdel Aal, ORCID [0009-0000-9215-2906](https://orcid.org/0009-0000-9215-2906). The training text, test set and knowledge graph are not distributed.
