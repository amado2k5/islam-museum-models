"""1) masked-word pretraining on training passages  2) contrastive tuning on training pairs, guided by the static model.
Everything is chosen on the validation set. Stops by time."""
from lib import *
from evaluate import run_all
from bert import *
import mlx.optimizers as optim
from mlx.utils import tree_flatten, tree_map
from tokenizers import Tokenizer
from islam_embed import Model
import argparse, collections, time
ap = argparse.ArgumentParser()
for k, v in dict(mlm_min=50.0, con_min=35.0, mlm_batch=192, con_batch=384, distill=1.0, name="bert").items():
    ap.add_argument("--" + k, type=type(v), default=v)
ap.add_argument("--resume_mlm", action="store_true")
A = ap.parse_args()
mx.set_cache_limit(6 * 1024**3); mx.random.seed(20261221)
rng = np.random.default_rng(20261221)
tok = Tokenizer.from_file(W + "/wordpiece.json")
S = {k: dict(np.load(W + f"/wp_{k}.npz")) for k in ("full", "body", "head", "title", "q")}
def get(k, i): p = S[k]["ptr"]; return S[k]["ids"][p[i]:p[i + 1]]
CFG["vocab"] = tok.get_vocab_size()
model = Bert(CFG)
log("parameters", sum(v.size for _, v in tree_flatten(model.parameters())))

held = {row("body", i).tobytes() for i in np.where(CPART != 0)[0] if len(row("body", i)) > 5}
tr = np.array([i for i in np.where(CPART == 0)[0] if row("body", i).tobytes() not in held])

# ---------------------------------------------------------------- stage 1: masked language
class MLM(nn.Module):
    def __init__(self, enc):
        super().__init__()
        d = enc.c["dim"]; self.enc = enc
        self.dense = nn.Linear(d, d); self.ln = nn.LayerNorm(d); self.bias = mx.zeros((enc.c["vocab"],))
    def loss(self, ids, att, pos, target):
        h = self.enc.hidden(ids, att).reshape(-1, self.enc.c["dim"])[pos]
        h = self.ln(nn.gelu(self.dense(h)))
        logits = h @ self.enc.tok.weight.T + self.bias
        return nn.losses.cross_entropy(logits, target, reduction="mean")

def decay_mask(opt_lr, step, total, warm):
    if step < warm: return opt_lr * (step + 1) / warm
    return opt_lr * max(0.05, (total - step) / max(1, total - warm))

def clip(g, maxnorm=1.0):
    g, _ = optim.clip_grad_norm(g, maxnorm); return g

if A.resume_mlm:
    model.load_weights(W + f"/{A.name}_mlm.safetensors")
else:
    mlm = MLM(model)
    opt = optim.AdamW(learning_rate=6e-4, weight_decay=0.02, betas=[0.9, 0.98], bias_correction=True)
    lg = nn.value_and_grad(mlm, lambda m, *a: m.loss(*a))
    lens = S["full"]["ptr"][tr + 1] - S["full"]["ptr"][tr]
    def batches():
        while True:
            p = rng.permutation(len(tr)); bs = A.mlm_batch
            # sort inside large random windows so that a batch holds passages of like length
            out = []
            for a in range(0, len(p), bs * 100):
                w = p[a:a + bs * 100]; w = w[np.argsort(lens[w])]
                out += [w[b:b + bs] for b in range(0, len(w) - bs + 1, bs)]
            for k in rng.permutation(len(out)): yield tr[out[k]]
    gen = batches(); start = time.time(); step = 0; total_t = A.mlm_min * 60; acc = 0; ntok = 0
    mlm.train()
    while time.time() - start < total_t:
        rows = next(gen)
        ids, att = pad([get("full", i) for i in rows])
        cand = att & (ids >= 5)
        m = cand & (rng.random(ids.shape) < 0.15)
        pos = np.flatnonzero(m.ravel()); pos = pos[: len(pos) // 64 * 64]
        tgt = ids.ravel()[pos].copy()
        flat = ids.ravel().copy(); r = rng.random(len(pos))
        flat[pos[r < .8]] = MASK
        rr = (r >= .8) & (r < .9); flat[pos[rr]] = rng.integers(5, CFG["vocab"], int(rr.sum()))
        frac = (time.time() - start) / total_t
        opt.learning_rate = 6e-4 * min(1, (step + 1) / 500) * max(0.1, 1 - frac)
        loss, g = lg(mlm, mx.array(flat.reshape(ids.shape)), mx.array(att), mx.array(pos), mx.array(tgt))
        opt.update(mlm, clip(g)); mx.eval(mlm.parameters(), opt.state, loss)
        acc += loss.item(); step += 1; ntok += int(att.sum())
        if step % 500 == 0:
            log("mlm step", step, "loss", round(acc / 500, 3), "million tokens", round(ntok / 1e6)); acc = 0
        if step % 3000 == 0:
            model.save_weights(W + f"/{A.name}_mlm.safetensors")
    model.save_weights(W + f"/{A.name}_mlm.safetensors")
    log("mlm done: steps", step, "million tokens", round(ntok / 1e6), "epochs", round(step * A.mlm_batch / len(tr), 1))
mx.clear_cache()

# ---------------------------------------------------------------- stage 2: contrastive
teacher = Model(ROOT + "/package")
chunks, docs = jl("chunks.jsonl"), jl("docs.jsonl")
def ttext(parts): return tk.plain(" . ".join(parts))
by_doc = collections.defaultdict(list)
for i in tr: by_doc[DOC[i]].append(i)
qa, summ, title, sib = [], [], [], []
for d, l in by_doc.items():
    lessons = [i for i in l if KIND[i] == 4]; prose = [i for i in l if KIND[i] == 1]
    for i in l:
        if KIND[i] == 5 and len(row("q", i)) >= 2: qa.append((i, d, lessons))
        if KIND[i] == 0 and prose: summ.append((i, d, prose))
    cand = [i for i in l if KIND[i] in (1, 4, 0, 2)]
    if cand: title.append((d, cand))
    if len(cand) > 1: sib.append(cand)
span = tr[(S["body"]["ptr"][tr + 1] - S["body"]["ptr"][tr]) >= 20]
bm = BM25(tr)
neg = {}
for key, items, text in (("qa", qa, lambda x: row("q", x[0])), ("summ", summ, lambda x: row("body", x[0]))):
    qptr, qid = lists_to_ragged([np.unique(TSTEM[text(x)]) for x in items])
    ids_, _ = __import__("lib")._bm25_top(qptr, qid.astype(np.int64), bm.M.indptr.astype(np.int64), bm.M.indices.astype(np.int64), bm.M.data, len(tr), 30)
    neg[key] = [([tr[j] for j in r if j >= 0 and DOC[tr[j]] != x[1]][:15] or [tr[0]]) for x, r in zip(items, ids_)]
pick = lambda l: l[rng.integers(len(l))]
cat = np.concatenate
SEPDOT = np.array(tok.encode(".", add_special_tokens=False).ids, np.int32)
def passage(i, title_=True):
    return get("full", i) if title_ else get("body", i)
def epoch_pairs():
    """(query tokens, positive tokens, page, hard negative passage or None)"""
    out = []
    for rep in range(3):
        for n, (i, d, lessons) in enumerate(qa):
            p = i if (rep < 2 or not lessons) else pick(lessons)
            out.append((get("q", i), passage(p), d, pick(neg["qa"][n])))
    for n, (i, d, prose) in enumerate(summ):
        if rng.random() < .6: out.append((get("body", i), passage(pick(prose), rng.random() < .4), d, pick(neg["summ"][n])))
    for k in rng.permutation(len(title))[:60000]:
        d, cand = title[k]; p = pick(cand); out.append((get("title", p), get("body", p), d, None))
    for p in rng.choice(span, 120000, replace=False):
        b = get("body", p); L = int(rng.integers(5, 17)); s = int(rng.integers(0, len(b) - L))
        rest = cat((b[:s], b[s + L:])) if rng.random() < .6 else b
        out.append((b[s:s + L], cat((get("head", p), SEPDOT, rest)), DOC[p], None))
    for k in rng.integers(len(sib), size=40000):
        l = sib[k]; a, b = rng.choice(len(l), 2, replace=False); out.append((get("body", l[a]), get("full", l[b]), DOC[l[a]], None))
    return [out[k] for k in rng.permutation(len(out))]

SAMPLE = None
def searcher():
    Pa = encode(model, [get("full", i) for i in range(N)]); Pp = encode(model, [get("body", i) for i in PROSE])
    def top(qs, which):
        Q = encode(model, [np.array(e.ids, np.int32) for e in tok.encode_batch([tk.plain(q) for q in qs], add_special_tokens=False)])
        return dense_top(Q, Pp if which == "summary" else Pa, PROSE if which == "summary" else ALL)
    return top
def val(tag):
    r = run_all(searcher(), tag, splits=("val",))
    return (r["val_qa"]["mrr"] + r["val_summary"]["mrr"]) / 2, r

tids = lambda rows_: teacher.encode(rows_)
def loss_fn(m, scale, qi, qa_, pi, pa_, mask, tq, tp, B):
    q = m(qi, qa_); p = m(pi, pa_)
    s = mx.exp(scale["s"])
    S_ = s * (q @ p.T) + mask
    d = mx.arange(B)
    l1 = -(mx.take_along_axis(S_, d[:, None], 1).squeeze() - mx.logsumexp(S_, axis=1)).mean()
    S2 = S_[:, :B]
    l2 = -(mx.take_along_axis(S2, d[:, None], 1).squeeze() - mx.logsumexp(S2, axis=0)).mean()
    T = mx.softmax(20.0 * (tq @ tp.T) + mask, axis=1)
    kd = -(T * (S_ - mx.logsumexp(S_, axis=1, keepdims=True)) * (mask == 0)).sum(1).mean()
    return (l1 + l2) / 2 + A.distill * kd

# the teacher reads word text, not WordPiece ids: its vectors for tokens come from the decoded text
def tvec(seqs):
    return teacher.encode([t.replace(" ##", "") for t in tok.decode_batch([s.tolist() for s in seqs], skip_special_tokens=False)])

scale = {"s": mx.array(float(np.log(20)))}
opt = optim.AdamW(learning_rate=1e-4, weight_decay=0.02, bias_correction=True)
sopt = optim.Adam(1e-2)
lg = mx.value_and_grad(lambda params, sc, *a: loss_fn(model.update(params) or model, sc, *a), argnums=[0, 1])
score, r = val(A.name + " after mlm")
history = [{"minutes": 0, "val": r}]
best = score; model.save_weights(W + f"/{A.name}_best.safetensors")
start = time.time(); total_t = A.con_min * 60; step = 0; next_eval = total_t / 4; acc = 0; spent = 0.0
pairs = []; at = 0
model.train()
while spent < total_t:
    t0 = time.time()
    if at + A.con_batch > len(pairs): pairs = epoch_pairs(); at = 0; log("new pass,", len(pairs), "pairs")
    b = pairs[at:at + A.con_batch]; at += A.con_batch; B = len(b)
    qs = [x[0][:126] for x in b]; ps = [x[1][:190] for x in b]; pd = [x[2] for x in b]
    hard = [x[3] for x in b if x[3] is not None][:B // 2]
    ps += [get("full", h)[:190] for h in hard]; pd += [DOC[h] for h in hard]
    ps += [ps[0]] * (B + B // 2 - len(ps)); pd += [pd[0]] * (B + B // 2 - len(pd))  # fixed column count
    pd = np.array(pd); same = pd[None, :] == pd[:B, None]; same[np.arange(B), np.arange(B)] = False
    mask = mx.array(np.where(same, -1e9, 0).astype(np.float32))
    qi, qa_ = pad(qs); pi, pa_ = pad(ps)
    tq, tp = (mx.array(tvec(qs)), mx.array(tvec(ps))) if A.distill else (mx.zeros((B, 1)), mx.zeros((len(ps), 1)))
    params = model.trainable_parameters()
    loss, (g, gs) = lg(params, scale, mx.array(qi), mx.array(qa_), mx.array(pi), mx.array(pa_), mask, tq, tp, B)
    model.update(params)
    frac = spent / total_t
    opt.learning_rate = 1e-4 * min(1, (step + 1) / 200) * max(0.1, 1 - frac)
    opt.update(model, clip(g)); scale = sopt.apply_gradients(gs, scale)
    mx.eval(model.parameters(), opt.state, scale, loss)
    acc += loss.item(); step += 1; spent += time.time() - t0
    if step % 200 == 0 or step == 20: log("contrastive step", step, "loss", round(acc / 200, 3), "minutes", round(spent / 60, 1)); acc = 0
    if spent >= next_eval:
        next_eval += total_t / 4
        score, r = val(A.name)
        history.append({"minutes": spent / 60, "steps": step, "val": r})
        if score > best: best = score; model.save_weights(W + f"/{A.name}_best.safetensors"); log("best so far", round(score, 4))
        json.dump({"args": vars(A), "cfg": CFG, "history": history}, open(W + f"/{A.name}_history.json", "w"), indent=1)
        model.train()
score, r = val(A.name)
history.append({"minutes": spent / 60, "steps": step, "val": r})
if score > best: best = score; model.save_weights(W + f"/{A.name}_best.safetensors")
json.dump({"args": vars(A), "cfg": CFG, "history": history}, open(W + f"/{A.name}_history.json", "w"), indent=1)
log("done, best", best)
