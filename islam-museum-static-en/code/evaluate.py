from lib import *

def run_all(top, name, splits=("val", "test"), keep=None):
    """top(queries, which) -> (passage ids [q x K], scores). which is 'qa', 'summary' or 'founder'."""
    out = {}
    for sp in splits:
        for which in ("qa", "summary"):
            items = SPLIT[sp][which]
            ids, sc = top([x["q"] for x in items], which)
            ranks = page_ranks(ids, [x["doc"] for x in items])
            out[f"{sp}_{which}"] = metrics(ranks)
            if keep is not None: keep[f"{sp}_{which}"] = (ids, sc, ranks)
            log(name, sp, which, {k: round(v, 3) for k, v in out[f"{sp}_{which}"].items()})
    return out
