"""A small BERT encoder in MLX, shaped like the 'bert' architecture that GGUF readers expect."""
import mlx.core as mx, mlx.nn as nn
import numpy as np

PAD, UNK, CLS, SEP, MASK = 0, 1, 2, 3, 4
CFG = dict(vocab=30000, dim=384, layers=4, heads=6, ffn=1536, maxlen=256, eps=1e-12)

class Block(nn.Module):
    def __init__(self, c):
        super().__init__()
        d = c["dim"]; self.h = c["heads"]
        self.q, self.k, self.v, self.o = (nn.Linear(d, d) for _ in range(4))
        self.n1, self.n2 = nn.LayerNorm(d, eps=c["eps"]), nn.LayerNorm(d, eps=c["eps"])
        self.up, self.down = nn.Linear(d, c["ffn"]), nn.Linear(c["ffn"], d)
        self.drop = nn.Dropout(0.1)
    def __call__(self, x, mask):
        B, L, d = x.shape
        sp = lambda t: t.reshape(B, L, self.h, d // self.h).transpose(0, 2, 1, 3)
        a = mx.fast.scaled_dot_product_attention(sp(self.q(x)), sp(self.k(x)), sp(self.v(x)), scale=(d // self.h) ** -0.5, mask=mask)
        x = self.n1(x + self.drop(self.o(a.transpose(0, 2, 1, 3).reshape(B, L, d))))
        return self.n2(x + self.drop(self.down(nn.gelu(self.up(x)))))

class Bert(nn.Module):
    def __init__(self, c=CFG):
        super().__init__()
        self.c = c; d = c["dim"]
        self.tok, self.pos, self.typ = nn.Embedding(c["vocab"], d), nn.Embedding(c["maxlen"], d), nn.Embedding(2, d)
        for e in (self.tok, self.pos, self.typ):
            e.weight = mx.random.normal(e.weight.shape) * 0.02
        self.norm = nn.LayerNorm(d, eps=c["eps"])
        self.blocks = [Block(c) for _ in range(c["layers"])]
        for b in self.blocks:
            for l in (b.q, b.k, b.v, b.o, b.up, b.down):
                l.weight = mx.random.normal(l.weight.shape) * 0.02; l.bias = mx.zeros(l.bias.shape)
        self.drop = nn.Dropout(0.1)
    def hidden(self, ids, attn):
        L = ids.shape[1]
        x = self.drop(self.norm(self.tok(ids) + self.pos.weight[:L] + self.typ.weight[0]))
        mask = mx.where(attn[:, None, None, :], 0.0, -1e9)
        for b in self.blocks:
            x = b(x, mask)
        return x
    def __call__(self, ids, attn):
        h = self.hidden(ids, attn)
        v = (h * attn[:, :, None]).sum(1) / attn.sum(1, keepdims=True)
        return v / mx.maximum(mx.linalg.norm(v, axis=1, keepdims=True), 1e-9)

def pad(seqs, maxlen=256):
    """token lists without specials -> ([CLS] ... [SEP] padded, attention flags). Width is a multiple of 16."""
    L = min(maxlen, (max(len(s) for s in seqs) + 2 + 15) // 16 * 16)
    ids = np.zeros((len(seqs), L), np.int32); att = np.zeros((len(seqs), L), bool)
    for i, s in enumerate(seqs):
        s = s[: L - 2]; n = len(s) + 2
        ids[i, 0] = CLS; ids[i, 1:n - 1] = s; ids[i, n - 1] = SEP; att[i, :n] = True
    return ids, att

def encode(model, seqs, batch=256, maxlen=256):
    model.eval()
    order = np.argsort([len(s) for s in seqs], kind="stable")
    out = np.zeros((len(seqs), model.c["dim"]), np.float32)
    for a in range(0, len(seqs), batch):
        sel = order[a:a + batch]
        ids, att = pad([seqs[i] for i in sel], maxlen)
        v = model(mx.array(ids), mx.array(att)); mx.eval(v); out[sel] = np.array(v)
    return out
