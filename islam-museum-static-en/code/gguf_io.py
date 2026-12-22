"""Minimal GGUF v3 writer and reader (F32 and F16 tensors), following the published format."""
import struct
import numpy as np
U32, I32, F32, BOOL, STR, ARR = 4, 5, 6, 7, 8, 9
ALIGN = 32

def _s(x): b = x.encode("utf-8"); return struct.pack("<Q", len(b)) + b
def _val(t, v):
    if t == STR: return _s(v)
    return struct.pack({U32: "<I", I32: "<i", F32: "<f", BOOL: "<?"}[t], v)

def write(path, kv, tensors):
    """kv: list of (key, type, value) with type ARR given as ('array', elem_type, list). tensors: list of (name, array)."""
    head = b"GGUF" + struct.pack("<IQQ", 3, len(tensors), len(kv))
    for key, t, v in kv:
        head += _s(key) + struct.pack("<I", t)
        if t == ARR:
            et, items = v
            head += struct.pack("<IQ", et, len(items)) + b"".join(_val(et, x) for x in items)
        else:
            head += _val(t, v)
    off, blobs = 0, []
    for name, a in tensors:
        kind = {"<f4": 0, "<f2": 1}[a.dtype.str]
        head += _s(name) + struct.pack("<I", a.ndim) + struct.pack(f"<{a.ndim}Q", *a.shape[::-1]) + struct.pack("<IQ", kind, off)
        b = np.ascontiguousarray(a).tobytes(); b += b"\0" * (-len(b) % ALIGN)
        blobs.append(b); off += len(b)
    head += b"\0" * (-len(head) % ALIGN)
    with open(path, "wb") as f:
        f.write(head + b"".join(blobs))

def read(path):
    d = open(path, "rb").read(); p = 0
    def u(fmt):
        nonlocal p
        v = struct.unpack_from(fmt, d, p); p += struct.calcsize(fmt); return v[0]
    def s():
        nonlocal p
        n = u("<Q"); x = d[p:p + n].decode("utf-8"); p += n; return x
    def val(t):
        if t == STR: return s()
        if t == ARR:
            et, n = u("<I"), u("<Q"); return [val(et) for _ in range(n)]
        return u({U32: "<I", I32: "<i", F32: "<f", BOOL: "<?"}[t])
    assert d[:4] == b"GGUF"; p = 4
    version, nt, nk = u("<I"), u("<Q"), u("<Q")
    kv = {}
    for _ in range(nk):
        k = s(); kv[k] = val(u("<I"))
    infos = []
    for _ in range(nt):
        name = s(); nd = u("<I"); dims = [u("<Q") for _ in range(nd)]; kind = u("<I"); off = u("<Q")
        infos.append((name, dims[::-1], kind, off))
    start = p + (-p % ALIGN)
    tensors = {name: np.frombuffer(d, dtype={0: "<f4", 1: "<f2"}[kind], count=int(np.prod(sh)), offset=start + off).reshape(sh) for name, sh, kind, off in infos}
    return version, kv, tensors
