"""Write the package from the run with the best validation score."""
from common import *
import glob, struct, sys
runs = {}
for f in glob.glob(W + "/*_history.json"):
    h = json.load(open(f))
    runs[os.path.basename(f)[:-13]] = max((x["val"]["val_qa"]["mrr"] + x["val"]["val_summary"]["mrr"]) / 2 for x in h["history"])
name = sys.argv[1] if len(sys.argv) > 1 else max(runs, key=runs.get)
log("runs", {k: round(v, 4) for k, v in sorted(runs.items(), key=lambda x: -x[1])}, "-> export", name)
z = np.load(W + f"/{name}_best.npz")
types = json.load(open(W + "/types.json"))
stems = list(dict.fromkeys(tk.stem(w) for w in types))
keep, E, lw, B = z["keep"], z["E"], z["lw"], int(z["buckets"])
V = len(keep)
drop = {"daesh", "daish", "hezbollah", "hizbullah", "hizballah", "qaeda", "qaida"}  # names kept out of the word list
ok = [r for r, s in enumerate(keep) if stems[s] not in drop]
E = np.concatenate([E[ok], E[V:]]).astype("<f2"); lw = np.append(lw[ok], lw[V]).astype("<f4")
P = os.environ.get("IM_PKG", ROOT + "/package")
def save_safetensors(path, tensors, meta):
    head, off, blobs = {"__metadata__": meta}, 0, []
    for k, a in tensors.items():
        b = a.tobytes()
        head[k] = {"dtype": {"<f2": "F16", "<f4": "F32"}[a.dtype.str], "shape": list(a.shape), "data_offsets": [off, off + len(b)]}
        off += len(b); blobs.append(b)
    h = json.dumps(head, separators=(",", ":")).encode()
    h += b" " * (-len(h) % 8)
    with open(path, "wb") as f:
        f.write(struct.pack("<Q", len(h)) + h + b"".join(blobs))
save_safetensors(P + "/model.safetensors", {"embeddings": E, "token_log_weight": lw}, {"format": "np"})
np.save(P + "/embeddings.npy", E); np.save(P + "/token_log_weight.npy", lw)
open(P + "/vocab.txt", "w").write("\n".join(stems[keep[r]] for r in ok) + "\n")
commit = json.load(open(ROOT + "/corpus" + VAR + "/corpus.json"))["commit"]
json.dump({"name": "islam-museum-static-en", "model_type": "static-token-embedding", "language": "en", "dim": int(E.shape[1]),
           "vocab_size": len(ok), "ngram_buckets": B, "ngram_min": 3, "ngram_max": 5, "hash": "fnv1a-32", "max_words": 256,
           "similarity": "cosine", "dtype": "float16", "training_run": name, "corpus_commit": commit, "seed": 20261221}, open(P + "/config.json", "w"), indent=1)
from safetensors.numpy import load_file
s = load_file(P + "/model.safetensors")
assert np.array_equal(s["embeddings"], E) and np.array_equal(s["token_log_weight"], lw)
log("package written; official safetensors reader agrees", E.shape)
