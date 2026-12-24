"""The confirmation quarter, once (rule in PROGRESS.md, 24 Dec ~08:20): confirm.py <finalist>
Holds if lesson MRR is above S with the interval above zero and section, fact, spelling, summary are each no more than .01 below S.
Also reported against the untouched base. Paired bootstrap by page. A second run is refused."""
import json, sys, os, numpy as np
R = "WORK_FOLDER/large"; OUT = R + "/v2/confirm.json"
assert not os.path.exists(OUT), "the confirmation quarter has been read already"
V = json.load(open(R + "/v2/valpool.json")); items = V["items"]; docs = np.array([x["doc"] for x in items]); sets = np.array([x["set"] for x in items])
use = np.isin(docs, V["confirm"]); name = sys.argv[1]
r = {"finalist": json.load(open(f"{R}/runs2/{name}/history.json"))["history"][-1]["ranks"], "S": json.load(open(R + "/runs2/start.json"))["ranks"],
     "base": json.load(open(R + "/runs2/merge2/results.json"))["base"]["ranks"]}
r = {k: np.array(v) for k, v in r.items()}; assert all(len(v) == len(items) for v in r.values())
rng = np.random.default_rng(1); out = {"finalist": name, "groups": {}}
for g in ("lesson", "section", "fact", "spelling", "summary", "heldrel"):
    m = use & (sets == g) & (r["finalist"] > 0) & (r["S"] > 0) & (r["base"] > 0); pages, inv = np.unique(docs[m], return_inverse=True)
    o = {"n": int(m.sum()), "pages": len(pages), **{k: {"mrr": float((1 / v[m]).mean()), "r10": float((v[m] <= 10).mean())} for k, v in r.items()}}
    c = np.bincount(inv); draw = rng.integers(len(pages), size=(4000, len(pages)))
    for other in ("S", "base"):
        d = 1 / r["finalist"][m] - 1 / r[other][m]; s = np.bincount(inv, weights=d); b = s[draw].sum(1) / c[draw].sum(1)
        o["minus_" + other] = [float(d.mean()), float(np.quantile(b, .025)), float(np.quantile(b, .975))]
    out["groups"][g] = o
    print(f"{g:9s} n {o['n']:4d} | finalist {o['finalist']['mrr']:.4f} S {o['S']['mrr']:.4f} base {o['base']['mrr']:.4f} | minus S {o['minus_S'][0]:+.4f} [{o['minus_S'][1]:+.4f}, {o['minus_S'][2]:+.4f}] | minus base {o['minus_base'][0]:+.4f} [{o['minus_base'][1]:+.4f}, {o['minus_base'][2]:+.4f}]")
G = out["groups"]; out["holds"] = bool(G["lesson"]["minus_S"][1] > 0 and all(G[g]["minus_S"][0] >= -.01 for g in ("section", "fact", "spelling", "summary")))
print("HOLDS" if out["holds"] else "DOES NOT HOLD"); json.dump(out, open(OUT, "w"), indent=1)
