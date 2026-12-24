"""The same fine-tuning as ft.py, run with MLX (faster on this chip). Chosen on validation only; no test data is read.
  python ft_mlx.py --name lora --mode lora --steps 3000          (resumes by itself from large/runs/<name>/last.*)"""
import argparse, json, math, os, random, sys, time
import numpy as np, mlx.core as mx, mlx.nn as nn, mlx.optimizers as optim
from mlx.utils import tree_flatten, tree_unflatten, tree_map
R = "WORK_FOLDER/large"; sys.path.insert(0, R)
from mlxq import *
ap = argparse.ArgumentParser()
for k, v in dict(name="lora", mode="lora", base="harrier-0.6b", steps=3000, batch=48, micro=16, lr=0.0, rank=16, save_min=15.0, eval_every=750, qlen=96, plen=192,
                 pool=0, dims="1024,512,256", smoke=0, card=0.4, mix=1, average="").items():
    ap.add_argument("--" + k, type=type(v), default=v)
A = ap.parse_args(); A.lr = A.lr or (2e-4 if A.mode == "lora" else 1e-5); DIMS = [int(x) for x in A.dims.split(",")]; FULL = DIMS[0]
BASE = R.replace("/large", "/bases/") + A.base
INS = "Instruct: Given a web search query, retrieve relevant passages that answer the query\nQuery:" + (" " if "harrier" in A.base else "")
OUT = f"{R}/runs/{A.name}"; os.makedirs(OUT, exist_ok=True); T0 = time.time()
def log(*a): print(f"{time.time()-T0:8.1f}s", *a, flush=True)
mx.random.seed(20261222); mx.set_cache_limit(8 * 1024**3)

V = json.load(open(R + "/valpool.json")); VDOC = np.array([p["d"] for p in V["pool"]])
BM = dict(np.load(R + "/valbm.npz"))
B = np.zeros((len(V["items"]), len(VDOC)), np.float32)
for i, (ids, sc) in enumerate(zip(BM["ids"], BM["sc"])):
    ok = ids >= 0; B[i][ids[ok]] = sc[ok] / max(sc[0], 1e-9)
KEEP = np.arange(len(VDOC))
if A.pool:                                  # a smaller, fixed pool for slow models: every question's pages plus random others
    want = {x["doc"] for x in V["items"]}; mine_ = [k for k, d in enumerate(VDOC) if d in want]; rest = [k for k, d in enumerate(VDOC) if d not in want]
    KEEP = np.array(sorted(random.Random(2).sample(mine_, min(len(mine_), A.pool * 3 // 4)) + random.Random(3).sample(rest, min(len(rest), A.pool // 4))))
    VDOC = VDOC[KEEP]; B = B[:, KEEP]
NOCARD = np.array([V["pool"][k]["k"] != "qa" for k in KEEP])
def page_rank(s, doc, keep=None):
    g = (VDOC == doc) if keep is None else (VDOC == doc) & keep
    if keep is not None: s = np.where(keep, s, -1e9)
    return 0 if not g.any() else 1 + len(set(VDOC[s > s[g].max()].tolist()))
def stats(ranks, st):
    r = np.array([ranks[j] for j, x in enumerate(V["items"]) if x["set"] == st and ranks[j] > 0])
    return {"n": len(r), "r1": float((r == 1).mean()), "r10": float((r <= 10).mean()), "mrr": float((1 / r).mean())}
tok = Tok(BASE)
VP = tok([V["pool"][k]["t"] for k in KEEP], 320); VQ = tok([INS + x["q"] for x in V["items"]], 320)

def judge(S, keep):
    """Model alone, keyword search alone and both together, on one pool."""
    o = {}
    br = [page_rank(B[i], x["doc"], keep) for i, x in enumerate(V["items"])]; o["bm25_ranks"] = br; o["bm25"] = {s: stats(br, s) for s in ("qa", "summary")}
    r = [page_rank(S[i], x["doc"], keep) for i, x in enumerate(V["items"])]; o["ranks"] = r
    for st in ("qa", "summary"): o[st] = stats(r, st)
    best = None
    for al in (.3, .4, .5, .6, .7, .8, .9):
        hr = [page_rank(al * S[i] + (1 - al) * B[i], x["doc"], keep) for i, x in enumerate(V["items"])]
        m = stats(hr, "qa")["mrr"] + stats(hr, "summary")["mrr"]
        if best is None or m > best[0]: best = (m, al, hr)
    o["hybrid"] = {"alpha": best[1], "qa": stats(best[2], "qa"), "summary": stats(best[2], "summary")}; o["hybrid_ranks"] = best[2]
    return o

def evaluate(model):
    t = time.time(); P = encode(model, VP); Q = encode(model, VQ); out = {"seconds": time.time() - t}
    S = Q @ P.T
    out["full"] = judge(S, None); out["nocard"] = judge(S, NOCARD)
    for dim in DIMS[1:]:
        p = P[:, :dim] / np.linalg.norm(P[:, :dim], axis=1, keepdims=True); q = Q[:, :dim] / np.linalg.norm(Q[:, :dim], axis=1, keepdims=True)
        Sd = q @ p.T
        for name, keep in (("full", None), ("nocard", NOCARD)):
            ranks = [page_rank(Sd[i], x["doc"], keep) for i, x in enumerate(V["items"])]
            out[name][str(dim)] = {s: stats(ranks, s) for s in ("qa", "summary")}
    out["score"] = float(np.mean([(out[w][s]["mrr"] + out[w][s]["r10"]) / 2 for w in ("full", "nocard") for s in ("qa", "summary")]))
    return out

def below(r, base):
    """Measures on which this version is below the untouched base by more than the bootstrap noise."""
    rng_ = np.random.default_rng(1); bad = []
    for w in ("full", "nocard"):
        for st in ("qa", "summary"):
            a, b = np.array(r[w]["ranks"]), np.array(base[w]["ranks"])
            ix = np.array([j for j, x in enumerate(V["items"]) if x["set"] == st and b[j] > 0])
            for name, f in (("r10", lambda v: (v <= 10) * 1.0), ("mrr", lambda v: 1 / v)):
                d = f(a[ix]) - f(b[ix]); m = d[rng_.integers(len(d), size=(3000, len(d)))].mean(1)
                if np.quantile(m, .975) < 0: bad.append(f"{w} {st} {name} {d.mean():+.3f}")
    return bad

def show(r):
    return " || ".join(f"{w}: " + " ".join(f"{s} r1={r[w][s]['r1']:.3f} r10={r[w][s]['r10']:.3f} mrr={r[w][s]['mrr']:.3f}" for s in ("qa", "summary"))
                       + " | BM25 r10 " + "/".join(f"{r[w]['bm25'][s]['r10']:.3f}" for s in ("qa", "summary"))
                       + f" | hybrid({r[w]['hybrid']['alpha']}) r10 " + "/".join(f"{r[w]['hybrid'][s]['r10']:.3f}" for s in ("qa", "summary")) for w in ("full", "nocard"))

# attribute names here -> names in the released weights
NAMES = {"input_norm": "input_layernorm.weight", "post_norm": "post_attention_layernorm.weight", "q_norm": "self_attn.q_norm.weight", "k_norm": "self_attn.k_norm.weight"}
def released(key):
    p = key.split(".")
    if p[0] == "norm": return "norm.weight"
    i, m = p[1], p[2]
    if m in NAMES: return f"layers.{i}.{NAMES[m]}"
    mod = ("self_attn." if m in ("q_proj", "k_proj", "v_proj", "o_proj") else "mlp.") + m
    return f"layers.{i}.{mod}.{p[3]}"

def main():
    import torch
    D = json.load(open(R + "/ft_data.json")); text, bare, docof, pairs = D["text"], D["bare"], D["doc"], D["pairs"]
    mined = json.load(open(R + "/mined.json")) if os.path.exists(R + "/mined.json") else {}
    rng = random.Random(20261222); weight = {"qa": A.card if A.mix else 0.0, "qa-best": 1.0, "qa-lesson": 0.0, "summary": .6, "verse": 1.0, "name": .4}
    byq = {k.split("|", 1)[1]: v for k, v in mined.items()}
    CARDROWS = set(json.load(open(R + "/cardrows.json")))
    def stream():
        while True:
            l = [i for i, p in enumerate(pairs) if rng.random() < weight[p[0]]]; rng.shuffle(l); yield from l
    model = Encoder(BASE, rank=A.rank if A.mode == "lora" else 0, full=A.mode == "full", dtype=mx.float32 if A.mode == "full" else mx.bfloat16)
    params = model.trainable_parameters()
    log("mode", A.mode, "trainable numbers", sum(v.size for _, v in tree_flatten(params)), "lr", A.lr, "mined negatives", len(mined))
    opt = optim.AdamW(learning_rate=A.lr, weight_decay=0.01, bias_correction=True)
    step, best, history = 0, -1.0, []
    if os.path.exists(OUT + "/last.json") and A.average:
        best = json.load(open(OUT + "/last.json"))["best"]
    elif os.path.exists(OUT + "/last.json"):
        st = json.load(open(OUT + "/last.json")); step, best, history = st["step"], st["best"], st["history"]
        model.update(tree_unflatten(list(mx.load(OUT + "/last.safetensors").items())))
        opt.state = tree_unflatten(list(mx.load(OUT + "/last_opt.safetensors").items())); log("resumed at step", step)
    gen = stream()
    for _ in range(step * A.batch): next(gen)
    def save_last():
        mx.save_safetensors(OUT + "/tmp.safetensors", dict(tree_flatten(model.trainable_parameters()))); os.replace(OUT + "/tmp.safetensors", OUT + "/last.safetensors")
        mx.save_safetensors(OUT + "/tmp_o.safetensors", {k: (v if isinstance(v, mx.array) else mx.array(v)) for k, v in tree_flatten(opt.state)}); os.replace(OUT + "/tmp_o.safetensors", OUT + "/last_opt.safetensors")
        json.dump({"step": step, "best": best, "history": history}, open(OUT + "/last.tmp", "w")); os.replace(OUT + "/last.tmp", OUT + "/last.json")
    def save_best(val):
        w = {released(k): torch.from_numpy(np.array(v.astype(mx.float32))) for k, v in tree_flatten(model.trainable_parameters())}
        torch.save({"weights": w, "step": step, "mode": A.mode, "rank": A.rank, "base": A.base, "val": val}, OUT + "/best.tmp"); os.replace(OUT + "/best.tmp", OUT + "/best.pt")
    def check():
        nonlocal best
        cache = f"{R}/base_val2_{A.base}_{A.pool}.json"
        if step == 0 and os.path.exists(cache): r = json.load(open(cache))
        else:
            r = evaluate(model)
            if step == 0: json.dump(r, open(cache, "w"))
        history.append({"step": step, **r})
        json.dump({"args": vars(A), "history": history}, open(OUT + "/history.json", "w"))
        bad = below(r, history[0])
        log("validation step", step, "score", round(r["score"], 4), show(r), "| worse than base:", bad or "nothing")
        if not bad and r["score"] > best: best = r["score"]; save_best({"score": r["score"]}); log("best so far")
    if A.average:                                   # base plus a share of the change, for a finished run
        base0 = dict(tree_flatten(model.trainable_parameters()))
        base0 = {k: mx.array(v) for k, v in base0.items()}
        final = mx.load(f"{R}/runs/{A.name}/last.safetensors"); hist = json.load(open(OUT + "/history.json"))["history"]
        out = []
        for f in [float(x) for x in A.average.split(",")]:
            if A.mode == "lora": w = [(k, v * f if k.endswith(".b") else v) for k, v in final.items()]
            else: w = [(k, base0[k] + f * (v - base0[k])) for k, v in final.items()]
            model.update(tree_unflatten(w)); r = evaluate(model); bad = below(r, hist[0])
            out.append({"frac": f, "bad": bad, **r}); json.dump(out, open(OUT + "/average.json", "w"))
            log("share", f, "score", round(r["score"], 4), show(r), "| worse than base:", bad or "nothing")
            if not bad and r["score"] > best:
                best = r["score"]; step_ = step
                torch.save({"weights": {released(k): torch.from_numpy(np.array(v.astype(mx.float32))) for k, v in w}, "step": f"{hist[-1]['step']} x {f}", "mode": A.mode, "rank": A.rank, "base": A.base, "val": {"score": r["score"]}}, OUT + "/best.pt"); log("best so far")
        return
    if step == 0: check()
    def surrogate(m, ids, last, g): return (m(ids, last) * g).sum()
    grad_fn = nn.value_and_grad(model, surrogate)
    def contrast(Q, P, mask, n):
        d = mx.arange(n); loss = 0.0
        for dim, w in zip(DIMS, [1.0] + [.5] * (len(DIMS) - 1)):
            q = Q[:, :dim] / mx.linalg.norm(Q[:, :dim], axis=1, keepdims=True); p = P[:, :dim] / mx.linalg.norm(P[:, :dim], axis=1, keepdims=True)
            S = mx.where(mask, -1e4, 20.0 * q @ p.T)
            S2 = S[:, :n]
            loss = loss + w * (-(S[d, d] - mx.logsumexp(S, axis=1)).mean() - (S2[d, d] - mx.logsumexp(S2, axis=0)).mean()) / 2
        return loss / (1 + .5 * (len(DIMS) - 1))
    saved = time.time(); acc = 0.0; t = time.time()
    while step < A.steps:
        b = [pairs[next(gen)] for _ in range(A.batch)]
        opt.learning_rate = A.lr * min(1, (step + 1) / 100) * max(0.1, (A.steps - step) / A.steps)
        qs = [INS + p[1] for p in b]; ps = [text[str(p[2])] if p[4] else bare[str(p[2])] for p in b]; pdoc = [p[3] for p in b]
        for p in b:
            mined_ = [j for j in byq.get(p[1][:80], []) if str(j) in docof and docof[str(j)] != p[3]] if rng.random() < .6 else []
            if p[0].startswith("qa"):                     # one wrong answer card (same course or subject) and one wrong prose passage
                m_prose = [j for j in mined_ if j not in CARDROWS]
                picks = ([rng.choice(p[6])] if A.mix and p[6] else []) + [rng.choice(m_prose or p[7])]
            else:
                cand = mined_ or p[5]; picks = [rng.choice(cand)] if cand else []
            for j in picks: ps.append(text[str(j)]); pdoc.append(docof[str(j)])
        pdoc = np.array(pdoc); same = pdoc[None, :] == pdoc[:len(b), None]; ptxt = np.array([x[-200:] for x in ps]); same |= ptxt[None, :] == ptxt[:len(b), None]
        same[np.arange(len(b)), np.arange(len(b))] = False
        groups = []
        Q = np.zeros((len(qs), model.c["hidden_size"]), np.float32); P = np.zeros((len(ps), model.c["hidden_size"]), np.float32)
        for texts, L, dest in ((qs, A.qlen, Q), (ps, A.plen, P)):
            seqs = tok(texts, L); order = sorted(range(len(seqs)), key=lambda i: len(seqs[i]))
            for a in range(0, len(order), A.micro):
                ix = order[a:a + A.micro]; ids, last = pad([seqs[i] for i in ix]); v = model(ids, last); mx.eval(v); dest[ix] = np.array(v); groups.append((dest is Q, ix, ids, last))
        loss, (gq, gp) = mx.value_and_grad(contrast, argnums=[0, 1])(mx.array(Q), mx.array(P), mx.array(same), len(b))
        mx.eval(loss, gq, gp); gq, gp = np.array(gq), np.array(gp); total = None
        for isq, ix, ids, last in groups:
            _, g = grad_fn(model, ids, last, mx.array((gq if isq else gp)[ix]))
            total = g if total is None else tree_map(mx.add, total, g); mx.eval(total)
        total, norm = optim.clip_grad_norm(total, 1.0)
        opt.update(model, total); mx.eval(model.trainable_parameters(), opt.state, norm)
        value = loss.item(); assert math.isfinite(value) and math.isfinite(norm.item()), "not finite"
        acc += value; step += 1
        if step in (1, 5, 10): log("step", step, "loss", round(value, 3), "grad norm", round(norm.item(), 3), "seconds/step", round((time.time() - t) / step, 2), "peak GB", round(mx.get_peak_memory() / 1e9, 1))
        if step % 50 == 0: log("step", step, "/", A.steps, "loss", round(acc / 50, 3), "seconds/step", round((time.time() - t) / 50, 2)); acc, t = 0.0, time.time()
        if time.time() - saved > A.save_min * 60: save_last(); saved = time.time(); log("saved", step)
        if step % A.eval_every == 0 or step == A.steps: check(); save_last(); saved = time.time(); t = time.time(); acc = 0.0
    log("finished", A.name, "best", round(best, 4))

main()
