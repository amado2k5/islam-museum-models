"""Encode every passage (and the theory passages without their titles) with a base or a trained run, in MLX. Resumes.
usage: encode_all.py <tag> <base folder name> [best.pt]"""
import os, sys, json, time
import numpy as np, mlx.core as mx
E_ = "WORK_FOLDER"; R = E_ + "/large"; sys.path.insert(0, R); sys.path.insert(0, E_ + "/package")
from mlxq import *
import tokenizer as tk
mx.set_cache_limit(8 * 1024**3); T0 = time.time()
tag, base = sys.argv[1], E_ + "/bases/" + sys.argv[2]; pt = sys.argv[3] if len(sys.argv) > 3 else None
docs = [json.loads(l) for l in open(E_ + "/corpus_c/docs.jsonl")]; chunks = [json.loads(l) for l in open(E_ + "/corpus_c/chunks.jsonl")]
def text(c, title=True):
    return " . ".join(x for x in ((tk.plain(docs[c["d"]]["l"]) if title else ""), "" if c.get("q") else c.get("h", ""), tk.plain(c["t"])) if x)
tok = Tok(base); model = load_run(base, pt); os.makedirs(R + "/emb", exist_ok=True)
def run(name, texts):
    f = f"{R}/emb/{tag}_{name}.npy"; prog = f + ".done"
    M = np.lib.format.open_memmap(f, mode="r+" if os.path.exists(prog) else "w+", dtype=np.float16, shape=(len(texts), model.c["hidden_size"]))
    done = int(open(prog).read()) if os.path.exists(prog) else 0
    for a in range(done, len(texts), 8000):
        M[a:a + 8000] = encode(model, tok(texts[a:a + 8000], 320)); M.flush(); e = min(len(texts), a + 8000); open(prog, "w").write(str(e)); mx.clear_cache()
        print(f"{time.time()-T0:8.1f}s", name, e, "/", len(texts), flush=True)
run("all", [text(c) for c in chunks])
run("theorybare", [text(c, False) for c in chunks if docs[c["d"]]["s"] == "t"])
print("done", tag, flush=True)
