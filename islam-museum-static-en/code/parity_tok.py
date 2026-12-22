from common import *
import subprocess
docs, chunks = jl("docs.jsonl"), jl("chunks.jsonl")
texts = [tk.plain(c.get("q", "") + " " + c["t"]) for c in chunks[::7]] + [d["l"] for d in docs[::3]]
js = '''const t=await import("SITE_SEARCH_CODE/src/engine/text.js");
let s="";process.stdin.setEncoding("utf8");for await (const d of process.stdin) s+=d;
process.stdout.write(JSON.stringify(JSON.parse(s).map(x=>t.terms(x).join(" "))));'''
out = json.loads(subprocess.run(["node", "--input-type=module", "-e", js], input=json.dumps(texts), capture_output=True, text=True, check=True).stdout)
bad = [(t, a) for t, a in zip(texts, out) if " ".join(tk.stem(w) for w in tk.content_words(t)) != a]
log("texts", len(texts), "mismatches", len(bad))
for t, a in bad[:5]: print(repr(t[:200]), "|", a[:200], "|", " ".join(tk.stem(w) for w in tk.content_words(t))[:200])
