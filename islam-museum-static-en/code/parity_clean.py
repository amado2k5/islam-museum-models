"""The Python and JavaScript loaders must give the same vectors."""
from common import *
import subprocess, random
from islam_embed import Model
PKG = os.environ["IM_PKG"]
docs, chunks = jl("docs.jsonl"), jl("chunks.jsonl")
rng = random.Random(3)
texts = [c["t"] for c in rng.sample(chunks, 1500)] + [c["q"] for c in rng.sample([c for c in chunks if c["k"] == "qa"], 300)] + [d["l"] for d in rng.sample(docs, 500)]
texts += ["", "the of and", "Khwarizmi", "al-Khuwārizmī", "Zzyzx qwfp 1258"]
js = f'''const m=await import("{PKG}/islam_embed.js");let s="";process.stdin.setEncoding("utf8");for await (const d of process.stdin) s+=d;
const M=new m.Model();process.stdout.write(JSON.stringify(M.encode(JSON.parse(s)).map(v=>Array.from(v))));'''
out = np.array(json.loads(subprocess.run(["node", "--input-type=module", "-e", js], input=json.dumps(texts), capture_output=True, text=True, check=True).stdout), np.float32)
py = Model(PKG).encode(texts)
r = {"texts": len(texts), "max_abs_difference": float(np.abs(out - py).max())}
json.dump(r, open(PKG + "/CHECKS.json", "w")); log(r)
assert r["max_abs_difference"] < 1e-4
