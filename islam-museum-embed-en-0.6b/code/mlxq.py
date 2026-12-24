"""Qwen3 encoder (Harrier 0.6B and Qwen3-Embedding-4B) in MLX, with LoRA. Right padding with a causal mask: the real
tokens cannot see the padding, so the vector is read at each text's last real place (the end token)."""
import glob, json, math
import numpy as np, mlx.core as mx, mlx.nn as nn

class Lin(nn.Module):
    def __init__(self, w, rank=0):
        super().__init__(); self.weight = w; self.rank = rank
        if rank:
            self.a = mx.random.uniform(-1, 1, (rank, w.shape[1])) / math.sqrt(w.shape[1]); self.b = mx.zeros((w.shape[0], rank))
    def __call__(self, x):
        y = x @ self.weight.T
        if self.rank: y = y + ((x.astype(mx.float32) @ self.a.T) @ self.b.T).astype(y.dtype)
        return y

class Block(nn.Module):
    def __init__(self, W, i, c, rank, dtype):
        super().__init__()
        w = lambda n: W[f"layers.{i}.{n}.weight"].astype(dtype)
        L = lambda n: Lin(w(n), rank)
        self.q_proj, self.k_proj, self.v_proj, self.o_proj = (L(f"self_attn.{n}") for n in ("q_proj", "k_proj", "v_proj", "o_proj"))
        self.gate_proj, self.up_proj, self.down_proj = (L(f"mlp.{n}") for n in ("gate_proj", "up_proj", "down_proj"))
        self.input_norm, self.post_norm, self.q_norm, self.k_norm = w("input_layernorm"), w("post_attention_layernorm"), w("self_attn.q_norm"), w("self_attn.k_norm")
        self.h, self.kv, self.hd, self.eps, self.theta = c["num_attention_heads"], c["num_key_value_heads"], c["head_dim"], c["rms_norm_eps"], c["rope_theta"]
    def __call__(self, x):
        B, L, D = x.shape; y = mx.fast.rms_norm(x, self.input_norm, self.eps)
        q = mx.fast.rms_norm(self.q_proj(y).reshape(B, L, self.h, self.hd), self.q_norm, self.eps).transpose(0, 2, 1, 3)
        k = mx.fast.rms_norm(self.k_proj(y).reshape(B, L, self.kv, self.hd), self.k_norm, self.eps).transpose(0, 2, 1, 3)
        v = self.v_proj(y).reshape(B, L, self.kv, self.hd).transpose(0, 2, 1, 3)
        q = mx.fast.rope(q, self.hd, traditional=False, base=self.theta, scale=1.0, offset=0)
        k = mx.fast.rope(k, self.hd, traditional=False, base=self.theta, scale=1.0, offset=0)
        rep = self.h // self.kv
        k, v = mx.repeat(k, rep, axis=1), mx.repeat(v, rep, axis=1)
        a = mx.fast.scaled_dot_product_attention(q, k, v, scale=self.hd ** -0.5, mask="causal")
        x = x + self.o_proj(a.transpose(0, 2, 1, 3).reshape(B, L, -1))
        y = mx.fast.rms_norm(x, self.post_norm, self.eps)
        return x + self.down_proj(nn.silu(self.gate_proj(y)) * self.up_proj(y))

def raw_weights(folder):
    W = {}
    for f in sorted(glob.glob(folder + "/model*.safetensors")):
        W.update({k.removeprefix("model."): v for k, v in mx.load(f).items() if not k.startswith("lm_head")})
    return W

class Encoder(nn.Module):
    def __init__(self, folder, rank=0, dtype=mx.bfloat16, full=False):
        super().__init__()
        c = json.load(open(folder + "/config.json")); self.c = c; W = raw_weights(folder)
        self.embed = W["embed_tokens.weight"].astype(mx.bfloat16)
        self.blocks = [Block(W, i, c, rank, dtype) for i in range(c["num_hidden_layers"])]
        self.norm = W["norm.weight"].astype(dtype); self.eps = c["rms_norm_eps"]; self.compute = mx.bfloat16
        self.freeze()
        if full:                                             # everything but the word table is trained, in float32
            for b in self.blocks: b.unfreeze()
            self.unfreeze(keys=["norm"], recurse=False)
        elif rank:
            for b in self.blocks:
                for m in b.children().values():
                    if isinstance(m, Lin): m.unfreeze(keys=["a", "b"], recurse=False)
    def __call__(self, ids, last, checkpoint=False):
        x = self.embed[ids]
        for b in self.blocks:
            x = mx.checkpoint(b)(x) if checkpoint else b(x)
        x = mx.fast.rms_norm(x, self.norm.astype(x.dtype), self.eps)
        h = x[mx.arange(ids.shape[0]), last].astype(mx.float32)
        return h / mx.maximum(mx.linalg.norm(h, axis=1, keepdims=True), 1e-9)

class Tok:
    def __init__(self, folder):
        from tokenizers import Tokenizer
        self.t = Tokenizer.from_file(folder + "/tokenizer.json"); self.t.no_padding(); self.t.no_truncation()
        self.end = self.t.token_to_id("<|endoftext|>")
        self.appends = self.t.encode("x").ids[-1] == self.end
    def __call__(self, texts, maxlen):
        out = []
        for e in self.t.encode_batch(list(texts)):
            ids = e.ids
            if self.appends: ids = ids[:-1]
            out.append(ids[:maxlen - 1] + [self.end])
        return out

def pad(seqs, step=16):
    L = (max(len(s) for s in seqs) + step - 1) // step * step
    a = np.full((len(seqs), L), 151643, np.int32)
    for i, s in enumerate(seqs): a[i, :len(s)] = s
    return mx.array(a), mx.array(np.array([len(s) - 1 for s in seqs], np.int32))

def encode(model, seqs, tokens=16000):
    order = sorted(range(len(seqs)), key=lambda i: len(seqs[i])); dim = model.c["hidden_size"]; out = np.zeros((len(seqs), dim), np.float32); a = 0
    while a < len(order):
        n = max(4, min(128, tokens // len(seqs[order[min(a + 63, len(order) - 1)]])))
        b = order[a:a + n]; ids, last = pad([seqs[i] for i in b])
        v = model(ids, last); mx.eval(v); out[b] = np.array(v); a += n
    return out

def load_run(base, pt=None):
    """The base model, or the base with a saved run (best.pt) merged in. Weights are kept in bfloat16."""
    m = Encoder(base)
    if pt is None: return m
    import torch
    ck = torch.load(pt, map_location="cpu", weights_only=False); W = ck["weights"]
    NORM = {"input_layernorm": "input_norm", "post_attention_layernorm": "post_norm"}
    def place(key):                                   # released name -> (holder, attribute)
        if key == "norm.weight": return m, "norm"
        p = key.split("."); b = m.blocks[int(p[1])]
        if p[2] in NORM: return b, NORM[p[2]]
        if p[3] in ("q_norm", "k_norm"): return b, p[3]
        return getattr(b, p[3]), "weight"
    done = 0
    for k, v in W.items():
        if k.endswith(".b"): continue
        if k.endswith(".a"):
            mod = k[:-2]; h, at = place(mod + ".weight")
            new = getattr(h, at).astype(mx.float32) + mx.array(W[mod + ".b"].numpy()) @ mx.array(v.numpy())
        else:
            h, at = place(k); new = mx.array(v.numpy())
        setattr(h, at, new.astype(mx.bfloat16)); done += 1
    mx.eval(m.parameters()); print("loaded", done, "trained matrices from step", ck["step"], flush=True)
    return m

def raw_hidden(model, ids, last, checkpoint=False):
    """The last token's vector before length normalisation (for the reranker's one-number head)."""
    x = model.embed[ids]
    for b in model.blocks:
        x = mx.checkpoint(b)(x) if checkpoint else b(x)
    x = mx.fast.rms_norm(x, model.norm.astype(x.dtype), model.eps)
    return x[mx.arange(ids.shape[0]), last].astype(mx.float32)
