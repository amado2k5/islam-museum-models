"""As mix2.py, for one run named on the command line (mix3.py E1; D1 later), mixed with S at .25 .5 .75, scored on the test pool.
Each mix is written as runs2/mix_<run>_<share>/ (history.json like a training run, so compare2.py reads it; best.pt for fullval)."""
import json, sys, os
R = "WORK_FOLDER/large"
RUNS = sys.argv[1:]; src = open(R + "/ft2.py").read().replace("\nmain()\n", "\n"); sys.argv = ["mix2", "--name", "mix2"]; exec(compile(src, "ft2", "exec"))
import torch
S = torch.load(R + "/S.pt", map_location="cpu", weights_only=False)["weights"]
mods = sorted(k[:-2] for k in S if k.endswith(".a"))
model = Encoder(BASE); plain = {}
for m in mods:
    q = m.split("."); plain[m] = getattr(model.blocks[int(q[1])], q[3]).weight
for run in RUNS:
    C = torch.load(f"{R}/runs2/{run}/best.pt", map_location="cpu", weights_only=False); assert C["step"] == 1500
    for f in (.25, .5, .75):
        name = f"mix_{run}_{int(f * 100)}"; o = f"{R}/runs2/{name}"
        if os.path.exists(o + "/history.json"): continue
        W = {}
        for m in mods:                       # exact: the two low-rank changes side by side
            W[m + ".a"] = torch.cat([C["weights"][m + ".a"], S[m + ".a"]], 0); W[m + ".b"] = torch.cat([C["weights"][m + ".b"] * f, S[m + ".b"] * (1 - f)], 1)
            q = m.split("."); d = mx.array(W[m + ".b"].numpy()) @ mx.array(W[m + ".a"].numpy())
            getattr(model.blocks[int(q[1])], q[3]).weight = (plain[m].astype(mx.float32) + d).astype(mx.bfloat16)
        mx.eval(model.parameters()); r = evaluate(model); mx.clear_cache(); os.makedirs(o, exist_ok=True)
        torch.save({"weights": W, "step": 1500, "mode": "lora", "rank": W[mods[0] + ".a"].shape[0], "base": A.base, "val": {"score": r["score"]}}, o + "/best.pt")
        json.dump({"args": {"run": run, "share": f}, "history": [{"step": 1500, **r}]}, open(o + "/history.json", "w"))
        log(name, show(r))
log("MIXES DONE")
