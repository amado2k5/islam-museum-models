"""Fine-tune Harrier 0.6B on training pages. Chosen on validation only; the test set is never read here.
  python ft.py --name lora --mode lora --steps 3000          (resumes by itself from large/runs/<name>/last.pt)"""
import argparse, json, math, os, random, sys, time
os.environ.setdefault("TOKENIZERS_PARALLELISM", "false"); os.environ["HF_HUB_OFFLINE"] = "1"; os.environ["TRANSFORMERS_OFFLINE"] = "1"
import numpy as np, torch, torch.nn.functional as F
from transformers import AutoTokenizer, AutoModel
R = "WORK_FOLDER/large"; BASE = "WORK_FOLDER/bases/harrier-0.6b"
INS = "Instruct: Given a web search query, retrieve relevant passages that answer the query\nQuery: "
ap = argparse.ArgumentParser()
for k, v in dict(name="lora", mode="lora", steps=3000, batch=48, micro=16, lr=0.0, rank=16, save_min=15.0, eval_every=750, qlen=96, plen=192, smoke=0, pool_limit=0).items():
    ap.add_argument("--" + k, type=type(v), default=v)
A = ap.parse_args(); A.lr = A.lr or (2e-4 if A.mode == "lora" else 1e-5)
OUT = f"{R}/runs/{A.name}"; os.makedirs(OUT, exist_ok=True); DEV = "mps"
torch.set_num_threads(8); torch.manual_seed(20261222); T0 = time.time()
def log(*a): print(f"{time.time()-T0:8.1f}s", *a, flush=True)

class LoRA(torch.nn.Module):
    def __init__(self, base, r):
        super().__init__(); self.base = base
        self.a = torch.nn.Parameter(torch.empty(r, base.in_features)); torch.nn.init.kaiming_uniform_(self.a, a=math.sqrt(5))
        self.b = torch.nn.Parameter(torch.zeros(base.out_features, r))
    def forward(self, x):
        return self.base(x) + F.linear(F.linear(x.float(), self.a), self.b).to(x.dtype)

def load(mode, rank):
    m = AutoModel.from_pretrained(BASE, dtype=torch.bfloat16 if mode == "lora" else torch.float32)
    m.requires_grad_(False)
    if mode == "lora":
        for layer in m.layers:
            for mod, names in ((layer.self_attn, ("q_proj", "k_proj", "v_proj", "o_proj")), (layer.mlp, ("gate_proj", "up_proj", "down_proj"))):
                for n in names: setattr(mod, n, LoRA(getattr(mod, n), rank))
    else:
        m.requires_grad_(True); m.embed_tokens.requires_grad_(False)
    return m.to(DEV)

tok = AutoTokenizer.from_pretrained(BASE, padding_side="left")
def enc_batch(texts, maxlen):
    return tok(texts, padding=True, truncation=True, max_length=maxlen, pad_to_multiple_of=16, return_tensors="pt").to(DEV)
def embed(model, e):
    with torch.autocast(DEV, dtype=torch.bfloat16):
        h = model(**e, use_cache=False).last_hidden_state[:, -1]     # padding is on the left: the last place is the end token
    return F.normalize(h.float(), dim=-1)

@torch.no_grad()
def encode(model, texts, maxlen=320, tokens=12000):
    was = model.training; model.eval()
    order = sorted(range(len(texts)), key=lambda i: len(texts[i])); out = np.zeros((len(texts), 1024), np.float32); a = 0
    while a < len(order):
        n = max(8, min(128, tokens // max(8, len(texts[order[min(a + 63, len(order) - 1)]]) // 4)))
        b = order[a:a + n]; out[b] = embed(model, enc_batch([texts[i] for i in b], maxlen)).cpu().numpy(); a += n
    model.train(was); return out

V = json.load(open(R + "/valpool.json"))
if A.pool_limit:
    V["items"] = V["items"][:20] + V["items"][-20:]; want = {x["doc"] for x in V["items"]}
    V["pool"] = ([p for p in V["pool"] if p["d"] in want] + [p for p in V["pool"] if p["d"] not in want])[:A.pool_limit]
VDOC = np.array([p["d"] for p in V["pool"]])
BM = None if A.pool_limit or not os.path.exists(R + "/valbm.npz") else dict(np.load(R + "/valbm.npz"))
def page_rank(scores, doc):
    g = VDOC == doc
    if not g.any(): return 0
    top = scores[g].max()
    return 1 + len(set(VDOC[scores > top].tolist()))
def stats(ranks, s):
    r = np.array([ranks[j] for j, x in enumerate(V["items"]) if x["set"] == s and ranks[j] > 0])
    return {"n": len(r), "r1": float((r == 1).mean()), "r10": float((r <= 10).mean()), "mrr": float((1 / r).mean())}
def evaluate(model):
    P = encode(model, [p["t"] for p in V["pool"]]); Q = encode(model, [INS + x["q"] for x in V["items"]])
    out = {}
    for dim in (1024, 512, 256):
        p = P[:, :dim] / np.linalg.norm(P[:, :dim], axis=1, keepdims=True); q = Q[:, :dim] / np.linalg.norm(Q[:, :dim], axis=1, keepdims=True)
        S = q @ p.T
        ranks = [page_rank(S[i], x["doc"]) for i, x in enumerate(V["items"])]
        for st in ("qa", "summary"):
            if any(x["set"] == st and ranks[j] > 0 for j, x in enumerate(V["items"])): out[f"{st}{dim}"] = stats(ranks, st)
        if dim == 1024:
            out["ranks"] = ranks
            if BM is not None:                      # keyword search and the two combined, on the same pool
                B = np.zeros_like(S)
                for i, (ids, sc) in enumerate(zip(BM["ids"], BM["sc"])):
                    ok = ids >= 0; B[i][ids[ok]] = sc[ok] / max(sc[0], 1e-9)
                br = [page_rank(B[i], x["doc"]) for i, x in enumerate(V["items"])]
                out["bm25_ranks"] = br; out["bm25"] = {st: stats(br, st) for st in ("qa", "summary")}
                best = None
                for al in (.3, .4, .5, .6, .7, .8, .9):
                    hr = [page_rank(al * S[i] + (1 - al) * B[i], x["doc"]) for i, x in enumerate(V["items"])]
                    m = stats(hr, "qa")["mrr"] + stats(hr, "summary")["mrr"]
                    if best is None or m > best[0]: best = (m, al, hr)
                out["hybrid"] = {"alpha": best[1], "qa": stats(best[2], "qa"), "summary": stats(best[2], "summary")}; out["hybrid_ranks"] = best[2]
    keys = [k for k in ("qa1024", "summary1024") if k in out]
    out["score"] = float(np.mean([(out[k]["mrr"] + out[k]["r10"]) / 2 for k in keys]))
    return out

def main():
    D = json.load(open(R + "/ft_data.json"))
    text, bare, docof, pairs = D["text"], D["bare"], D["doc"], D["pairs"]
    mined = json.load(open(R + "/mined.json")) if os.path.exists(R + "/mined.json") else {}
    rng = random.Random(20261222)
    weight = {"qa": 1.0, "qa-lesson": .6, "summary": .6, "verse": 1.0, "name": .6}
    def stream():
        ep = 0
        while True:
            l = [i for i, p in enumerate(pairs) if rng.random() < weight[p[0]]]; rng.shuffle(l); yield from l; ep += 1
    model = load(A.mode, A.rank)
    params = [p for p in model.parameters() if p.requires_grad]
    log("mode", A.mode, "trainable numbers", sum(p.numel() for p in params), "lr", A.lr, "mined negatives", len(mined))
    model.gradient_checkpointing_enable(); model.config.use_cache = False; model.train()
    opt = torch.optim.AdamW(params, lr=A.lr, weight_decay=0.01)
    names = [n for n, p in model.named_parameters() if p.requires_grad]
    step, best, history = 0, -1.0, []
    if os.path.exists(OUT + "/last.pt"):
        ck = torch.load(OUT + "/last.pt", map_location="cpu", weights_only=False)
        sd = dict(model.named_parameters())
        with torch.no_grad():
            for n, v in ck["weights"].items(): sd[n].copy_(v.to(DEV))
        opt.load_state_dict(ck["opt"]); step, best, history = ck["step"], ck["best"], ck["history"]
        log("resumed at step", step)
    gen = stream()
    for _ in range(step * A.batch): next(gen)
    def weights(): sd = dict(model.named_parameters()); return {n: sd[n].detach().cpu() for n in names}
    def save(tag, extra):
        torch.save({"weights": weights(), "step": step, "mode": A.mode, "rank": A.rank, **extra}, f"{OUT}/{tag}.tmp"); os.replace(f"{OUT}/{tag}.tmp", f"{OUT}/{tag}.pt")
    def check():
        nonlocal best
        r = evaluate(model); history.append({"step": step, **r})
        json.dump({"args": vars(A), "history": history}, open(OUT + "/history.json", "w"), indent=1)
        log("validation step", step, "score", round(r["score"], 4), " ".join(f"{k} r1={v['r1']:.3f} r10={v['r10']:.3f} mrr={v['mrr']:.3f}" for k, v in r.items() if k.endswith("1024")))
        if "hybrid" in r: log("   keyword", {k: round(v["r10"], 3) for k, v in r["bm25"].items()}, "combined", {k: round(r["hybrid"][k]["r10"], 3) for k in ("qa", "summary")}, "alpha", r["hybrid"]["alpha"])
        if r["score"] > best: best = r["score"]; save("best", {"val": r}); log("best so far")
        model.train()
    if step == 0: check()     # the untouched base: training has to beat this
    saved = time.time(); acc = 0.0; t = time.time()
    while step < A.steps:
        b = [pairs[next(gen)] for _ in range(A.batch)]
        lr = A.lr * min(1, (step + 1) / 150) * max(0.1, (A.steps - step) / A.steps)
        for g in opt.param_groups: g["lr"] = lr
        qs = [INS + p[1] for p in b]
        ps = [text[str(p[2])] if p[4] else bare[str(p[2])] for p in b]; pdoc = [p[3] for p in b]; prow = [p[2] for p in b]
        for p in b:     # one wrong-but-tempting passage per question
            key = str(p[2]) + "|" + p[1][:80]
            cand = (mined.get(key) if mined and rng.random() < .6 else None) or p[5]
            if cand:
                j = rng.choice(cand); ps.append(text[str(j)]); pdoc.append(docof[str(j)]); prow.append(j)
        pdoc = np.array(pdoc); same = pdoc[None, :] == pdoc[:len(b), None]
        ptxt = np.array([x[-200:] for x in ps]); same |= ptxt[None, :] == ptxt[:len(b), None]
        same[np.arange(len(b)), np.arange(len(b))] = False
        mask = torch.from_numpy(same).to(DEV)
        # representations first without gradient, then again in small pieces with the gradient of the loss fed back
        groups, rngs = [], []
        for texts, L in ((qs, A.qlen), (ps, A.plen)):
            order = sorted(range(len(texts)), key=lambda i: len(texts[i]))
            for a in range(0, len(order), A.micro):
                ix = order[a:a + A.micro]; groups.append((len(groups), texts is qs, ix, enc_batch([texts[i] for i in ix], L)))
        Q = torch.zeros(len(qs), 1024, device=DEV); P = torch.zeros(len(ps), 1024, device=DEV)
        with torch.no_grad():
            for _, isq, ix, e in groups: (Q if isq else P)[ix] = embed(model, e)
        Q.requires_grad_(True); P.requires_grad_(True)
        loss = 0.0
        d = torch.arange(len(b), device=DEV)
        for dim, w in ((1024, 1.0), (512, .5), (256, .5)):
            S = 20.0 * F.normalize(Q[:, :dim], dim=-1) @ F.normalize(P[:, :dim], dim=-1).T
            S = S.masked_fill(mask, -1e4)
            loss = loss + w * (F.cross_entropy(S, d) + F.cross_entropy(S[:, :len(b)].T, d)) / 2
        loss = loss / 2.0; loss.backward()
        for _, isq, ix, e in groups:
            (embed(model, e) * (Q if isq else P).grad[ix]).sum().backward()
        torch.nn.utils.clip_grad_norm_(params, 1.0); opt.step(); opt.zero_grad(set_to_none=True)
        acc += loss.item(); step += 1
        assert math.isfinite(loss.item()), "loss is not finite"
        if step % 25 == 0 or step <= 3:
            log("step", step, "/", A.steps, "loss", round(acc / (25 if step % 25 == 0 else 1), 3), "seconds/step", round((time.time() - t) / (25 if step % 25 == 0 else 1), 2)); 
            if step % 25 == 0 or step < 3: acc, t = 0.0, time.time()
        if time.time() - saved > A.save_min * 60: save("last", {"opt": opt.state_dict(), "best": best, "history": history}); saved = time.time(); log("saved", step)
        if step % A.eval_every == 0 or step == A.steps: check(); save("last", {"opt": opt.state_dict(), "best": best, "history": history}); saved = time.time(); t = time.time()
    log("finished", A.name, "best", round(best, 4))

if __name__ == "__main__": main()
