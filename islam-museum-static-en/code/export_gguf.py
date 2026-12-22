"""Write the GGUF, safetensors and Modelfile for the small transformer, then read the GGUF back and check it:
tensors against the source, a second WordPiece written the way llama.cpp does it, and a numpy forward pass."""
import json, os, struct, sys, unicodedata
import numpy as np
from common import *
import gguf_io as G
import mlx.core as mx
from mlx.utils import tree_flatten
from bert import *
from tokenizers import Tokenizer
NAME = "islam-museum-bert-en"
OUT = ROOT + "/package/ollama"; os.makedirs(OUT, exist_ok=True)
tok = Tokenizer.from_file(W + "/wordpiece.json"); CFG["vocab"] = tok.get_vocab_size()
model = Bert(CFG); model.load_weights(W + "/bert_best.safetensors"); model.eval()
P = {k: np.array(v) for k, v in tree_flatten(model.parameters())}

tensors = [("token_embd.weight", P["tok.weight"].astype("<f2")), ("position_embd.weight", P["pos.weight"].astype("<f4")),
           ("token_types.weight", P["typ.weight"].astype("<f4")), ("token_embd_norm.weight", P["norm.weight"].astype("<f4")),
           ("token_embd_norm.bias", P["norm.bias"].astype("<f4"))]
names = [("q", "attn_q"), ("k", "attn_k"), ("v", "attn_v"), ("o", "attn_output"), ("n1", "attn_output_norm"),
         ("up", "ffn_up"), ("down", "ffn_down"), ("n2", "layer_output_norm")]
for i in range(CFG["layers"]):
    for a, b in names:
        for part_ in ("weight", "bias"):
            x = P[f"blocks.{i}.{a}.{part_}"]
            tensors.append((f"blk.{i}.{b}.{part_}", x.astype("<f2" if x.ndim == 2 else "<f4")))

vocab = sorted(tok.get_vocab().items(), key=lambda x: x[1]); vocab = [w for w, _ in vocab]
SPECIAL = {"[PAD]", "[UNK]", "[CLS]", "[SEP]", "[MASK]"}
# llama.cpp's WordPiece marks the start of a word with U+2581 and leaves continuation pieces bare
glist = [w if w in SPECIAL else w[2:] if w.startswith("##") else "\u2581" + w for w in vocab]
types = [3 if w in SPECIAL else 1 for w in vocab]
kv = [("general.architecture", G.STR, "bert"), ("general.name", G.STR, NAME), ("general.type", G.STR, "model"),
      ("general.license", G.STR, "cc-by-sa-4.0"), ("general.file_type", G.U32, 1),
      ("bert.block_count", G.U32, CFG["layers"]), ("bert.context_length", G.U32, CFG["maxlen"]),
      ("bert.embedding_length", G.U32, CFG["dim"]), ("bert.feed_forward_length", G.U32, CFG["ffn"]),
      ("bert.attention.head_count", G.U32, CFG["heads"]), ("bert.attention.layer_norm_epsilon", G.F32, CFG["eps"]),
      ("bert.attention.causal", G.BOOL, False), ("bert.pooling_type", G.U32, 1),
      ("tokenizer.ggml.model", G.STR, "bert"), ("tokenizer.ggml.pre", G.STR, "default"),
      ("tokenizer.ggml.tokens", G.ARR, (G.STR, glist)), ("tokenizer.ggml.token_type", G.ARR, (G.I32, types)),
      ("tokenizer.ggml.token_type_count", G.U32, 2),
      ("tokenizer.ggml.unknown_token_id", G.U32, UNK), ("tokenizer.ggml.padding_token_id", G.U32, PAD),
      ("tokenizer.ggml.bos_token_id", G.U32, CLS), ("tokenizer.ggml.eos_token_id", G.U32, SEP),
      ("tokenizer.ggml.cls_token_id", G.U32, CLS), ("tokenizer.ggml.seperator_token_id", G.U32, SEP),
      ("tokenizer.ggml.mask_token_id", G.U32, MASK),
      ("tokenizer.ggml.add_bos_token", G.BOOL, True), ("tokenizer.ggml.add_eos_token", G.BOOL, True)]
path = f"{OUT}/{NAME}-f16.gguf"
G.write(path, kv, tensors)
open(f"{OUT}/Modelfile", "w").write(f"# Not yet loaded in Ollama by anyone: see README.md\nFROM ./{NAME}-f16.gguf\n")

# float32 safetensors with the same names, the tokenizer and the settings
def save_st(path, ts):
    head, off, blobs = {"__metadata__": {"format": "np"}}, 0, []
    for k, a in ts:
        b = np.ascontiguousarray(a).tobytes()
        head[k] = {"dtype": {"<f2": "F16", "<f4": "F32"}[a.dtype.str], "shape": list(a.shape), "data_offsets": [off, off + len(b)]}
        off += len(b); blobs.append(b)
    h = json.dumps(head, separators=(",", ":")).encode(); h += b" " * (-len(h) % 8)
    open(path, "wb").write(struct.pack("<Q", len(h)) + h + b"".join(blobs))
save_st(f"{OUT}/model.safetensors", tensors)
tok.save(f"{OUT}/tokenizer.json")
open(f"{OUT}/vocab.txt", "w").write("\n".join(vocab) + "\n")
json.dump(CFG | {"architecture": "bert", "pooling": "mean", "normalize": True, "lowercase": True, "strip_accents": True}, open(f"{OUT}/config.json", "w"), indent=1)

# ---- checks
ver, kv2, t2 = G.read(path)
check = {"gguf_version": ver, "tensor_count": len(t2), "file_bytes": os.path.getsize(path)}
assert len(t2) == len(tensors) and all(np.array_equal(t2[n], a) for n, a in tensors)
assert kv2["tokenizer.ggml.tokens"] == glist and kv2["bert.pooling_type"] == 1
check["tensors_identical_to_source"] = True
table = {w: i for i, w in enumerate(kv2["tokenizer.ggml.tokens"])}
def is_punct(c):
    o = ord(c); return 33 <= o <= 47 or 58 <= o <= 64 or 91 <= o <= 96 or 123 <= o <= 126 or unicodedata.category(c).startswith("P")
def wpm(text):
    text = unicodedata.normalize("NFD", text)
    out = []
    for c in text:
        cat_ = unicodedata.category(c)
        if cat_ == "Mn" or (cat_.startswith("C") and c not in "\t\n\r"): continue
        c = c.lower()
        o = ord(c[0])
        out.append(f" {c} " if is_punct(c) or 0x4E00 <= o <= 0x9FFF else " " if c.isspace() else c)
    ids = []
    for word in "".join(out).split():
        if len(word) > 100: ids.append(UNK); continue
        s, got = 0, []
        while s < len(word):
            for e in range(len(word), s, -1):
                piece = ("\u2581" if s == 0 else "") + word[s:e]
                if piece in table: got.append(table[piece]); s = e; break
            else:
                got = [UNK]; break
        ids += got
    return ids
chunks = jl("chunks.jsonl")
sample = [tk.plain(c.get("q", "") + " " + c["t"]) for c in chunks[::211]]
same = sum(wpm(s) == tok.encode(s, add_special_tokens=False).ids for s in sample)
check["wordpiece_texts_compared"], check["wordpiece_texts_identical"] = len(sample), same

def ln(x, w, b, eps):
    m = x.mean(-1, keepdims=True); v = x.var(-1, keepdims=True); return (x - m) / np.sqrt(v + eps) * w + b
def forward(ids):
    t = {k: v.astype(np.float32) for k, v in t2.items()}; L = len(ids); d = CFG["dim"]; h = CFG["heads"]; eps = CFG["eps"]
    lin = lambda x, n: x @ t[n + ".weight"].T + t[n + ".bias"]
    x = ln(t["token_embd.weight"][ids] + t["position_embd.weight"][:L] + t["token_types.weight"][0], t["token_embd_norm.weight"], t["token_embd_norm.bias"], eps)
    for i in range(CFG["layers"]):
        b = f"blk.{i}."
        q, k, v = (lin(x, b + n).reshape(L, h, d // h).transpose(1, 0, 2) for n in ("attn_q", "attn_k", "attn_v"))
        a = q @ k.transpose(0, 2, 1) / np.sqrt(d // h); a = np.exp(a - a.max(-1, keepdims=True)); a /= a.sum(-1, keepdims=True)
        x = ln(x + lin((a @ v).transpose(1, 0, 2).reshape(L, d), b + "attn_output"), t[b + "attn_output_norm.weight"], t[b + "attn_output_norm.bias"], eps)
        u = lin(x, b + "ffn_up"); from scipy.special import erf; u = 0.5 * u * (1 + erf(u / np.sqrt(2)))
        x = ln(x + lin(u, b + "ffn_down"), t[b + "layer_output_norm.weight"], t[b + "layer_output_norm.bias"], eps)
    v = x.mean(0); return v / np.linalg.norm(v)
texts = sample[:40]
seqs = [np.array(tok.encode(s, add_special_tokens=False).ids, np.int32) for s in texts]
ref = encode(model, seqs)
cos = [float(forward(np.array([CLS] + wpm(s)[:254] + [SEP])) @ r) for s, r in zip(texts, ref)]
check["numpy_from_gguf_vs_training_code_min_cosine"] = min(cos)
json.dump(check, open(f"{OUT}/CHECKS.json", "w"), indent=1)
log(check)
