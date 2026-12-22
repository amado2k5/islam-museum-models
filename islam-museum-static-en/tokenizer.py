"""Plain-rules tokenizer: lower case, no accents, common spellings folded, stop words removed, Porter stemming.
A port of the islam.museum search tokenizer (MIT). No dependencies."""
import json, os, re, unicodedata

_T = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "tokenizer.json"), encoding="utf-8"))
VARIANTS, STOP = _T["variants"], set(_T["stop"])
_S2, _S3 = _T["stem_step2"], _T["stem_step3"]
_S4 = sorted(_T["stem_step4"], key=len, reverse=True)

_LINK = re.compile(r"\[\[([^\]|]+)\|([^\]]*)\]\]")
_EMPH = re.compile(r"\*\*?|__")
def plain(s):
    """[[id|label]] -> label."""
    return _EMPH.sub("", _LINK.sub(r"\2", s or ""))

def normalize(s):
    s = re.sub("[\ufdfa\ufdfb\ufdfd\u2066-\u2069\u200e\u200f]", " ", s or "")
    s = re.sub("['\u2019][sS]\\b", "", s, flags=re.ASCII)
    s = re.sub("[\u0300-\u036f]", "", unicodedata.normalize("NFKD", s)).lower()
    s = re.sub("['\u2019\u2018`\u02bf\u02be\u02bc\u02bb\u00b4]", "", s)
    for a, b in (("\u0131", "i"), ("\u00df", "ss"), ("\u00e6", "ae"), ("\u00f8", "o"), ("\u0111", "d"), ("\u0142", "l")):
        s = s.replace(a, b)
    return re.sub("[^a-z0-9]+", " ", s).strip()

def words(s):
    n = normalize(s)
    if not n: return []
    out = [VARIANTS.get(w, w) for w in n.split(" ")]
    return [w[:-1] if len(w) > 4 and w.endswith("ah") else w for w in out]

def content_words(s):
    return [w for w in words(s) if w not in STOP and (len(w) > 1 or w.isdigit())]

def _is_c(w, i):
    c = w[i]
    if c in "aeiou": return False
    if c == "y": return True if i == 0 else not _is_c(w, i - 1)
    return True
def _measure(w):
    m, i, n = 0, 0, len(w)
    while i < n and _is_c(w, i): i += 1
    while i < n:
        while i < n and not _is_c(w, i): i += 1
        if i >= n: break
        m += 1
        while i < n and _is_c(w, i): i += 1
    return m
def _has_v(w): return any(not _is_c(w, i) for i in range(len(w)))
def _dbl(w): return len(w) > 1 and w[-1] == w[-2] and _is_c(w, len(w) - 1)
def _cvc(w):
    n = len(w)
    return n > 2 and _is_c(w, n - 1) and not _is_c(w, n - 2) and _is_c(w, n - 3) and w[-1] not in "wxy"

_cache = {}
def stem(word):
    if len(word) < 4 or any(c.isdigit() for c in word): return word
    if word in _cache: return _cache[word]
    w = word
    if w.endswith("sses") or w.endswith("ies"): w = w[:-2]
    elif not w.endswith("ss") and w.endswith("s"): w = w[:-1]
    if w.endswith("eed"):
        if _measure(w[:-3]) > 0: w = w[:-1]
    else:
        cut = None
        if w.endswith("ed") and _has_v(w[:-2]): cut = w[:-2]
        elif w.endswith("ing") and _has_v(w[:-3]): cut = w[:-3]
        if cut is not None:
            w = cut
            if w.endswith(("at", "bl", "iz")): w += "e"
            elif _dbl(w) and w[-1] not in "lsz": w = w[:-1]
            elif _measure(w) == 1 and _cvc(w): w += "e"
    if w.endswith("y") and _has_v(w[:-1]): w = w[:-1] + "i"
    for table in (_S2, _S3):
        for a, b in table:
            if w.endswith(a):
                st = w[:-len(a)]
                if _measure(st) > 0: w = st + b
                break
    done = False
    for a in _S4:
        if w.endswith(a):
            st = w[:-len(a)]
            if _measure(st) > 1: w = st
            done = True
            break
    if not done and w.endswith(("sion", "tion")) and _measure(w[:-3]) > 1: w = w[:-3]
    if w.endswith("e"):
        st = w[:-1]
        if _measure(st) > 1 or (_measure(st) == 1 and not _cvc(st)): w = st
    if _measure(w) > 1 and _dbl(w) and w.endswith("l"): w = w[:-1]
    _cache[word] = w
    return w

def fnv1a(s):
    h = 2166136261
    for ch in s.encode("ascii"):
        h = ((h ^ ch) * 16777619) & 0xFFFFFFFF
    return h

def ngrams(word, lo=3, hi=5):
    w = "<" + word + ">"
    return [w[i:i + n] for n in range(lo, hi + 1) for i in range(len(w) - n + 1)]
