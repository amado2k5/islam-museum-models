import json, os, sys, time, re
import numpy as np
ROOT = "WORK_FOLDER"
VAR = os.environ.get("IM_VARIANT", "")          # "_t" = with the Theory of Islam pages appended
W = ROOT + "/work" + VAR
sys.path.insert(0, ROOT + "/package")
import tokenizer as tk
T0 = time.time()
def log(*a): print(f"{time.time()-T0:7.1f}s", *a, flush=True)
def jl(f): return [json.loads(l) for l in open(ROOT + "/corpus" + VAR + "/" + f, encoding="utf-8")]
def load_prep():
    z = np.load(W + "/prep.npz")
    return z, json.load(open(W + "/types.json"))
def ragged(z, name):
    return z[name + "_ptr"], z[name + "_ids"]
def take_ragged(ptr, ids, rows):
    """concatenate rows of a ragged array; returns (ids, row index of each)."""
    lens = ptr[rows + 1] - ptr[rows]
    total = int(lens.sum())
    off = np.repeat(ptr[rows] - np.concatenate(([0], np.cumsum(lens)[:-1])), lens) + np.arange(total)
    return ids[off], np.repeat(np.arange(len(rows)), lens)
