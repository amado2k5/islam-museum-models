"""Search your own passages with the model and ordinary word search together.
usage: python hybrid_search.py <model folder> "your question"
needs: torch, transformers. Put your passages in PASSAGES."""
import math, re, sys, collections
import torch, torch.nn.functional as F
from transformers import AutoModel, AutoTokenizer

PASSAGES = [
    "Al-Mansur founded Baghdad on the river Tigris. Work began in 762, which is 145 in the Hijri calendar.",
    "Fasting in Ramadan: Muslims go without food and drink from dawn until sunset.",
    "Ibn Battuta left Tangier in 1325 and travelled for almost thirty years, reaching India and China.",
    "Fatima al-Fihri gave her inheritance to build the Qarawiyyin mosque in Fez.",
]
INS = "Instruct: Given a web search query, retrieve relevant passages that answer the query\nQuery: "

def words(t):
    return re.findall(r"[a-z0-9]+", t.lower())

def bm25(question, passages, k1=1.2, b=0.75):
    docs = [collections.Counter(words(p)) for p in passages]
    mean = sum(sum(d.values()) for d in docs) / len(docs)
    scores = [0.0] * len(docs)
    for w in set(words(question)):
        n = sum(w in d for d in docs)
        if not n:
            continue
        idf = math.log(1 + (len(docs) - n + 0.5) / (n + 0.5))
        for i, d in enumerate(docs):
            scores[i] += idf * d[w] * (k1 + 1) / (d[w] + k1 * (1 - b + b * sum(d.values()) / mean))
    return scores

tok = AutoTokenizer.from_pretrained(sys.argv[1], padding_side="left")
model = AutoModel.from_pretrained(sys.argv[1], dtype=torch.float32).eval()

def embed(texts):
    e = tok(texts, padding=True, truncation=True, max_length=512, return_tensors="pt")
    with torch.no_grad():
        h = model(**e, use_cache=False).last_hidden_state[:, -1]
    return F.normalize(h, dim=-1)

question = sys.argv[2]
meaning = (embed(PASSAGES) @ embed([INS + question])[0]).tolist()   # for many passages, compute these once and keep them
word = bm25(question, PASSAGES)
top = max(word) or 1.0
score = [0.7 * m + 0.3 * w / top for m, w in zip(meaning, word)]
for i in sorted(range(len(score)), key=lambda i: -score[i])[:3]:
    print(f"{score[i]:.3f}  {PASSAGES[i]}")
