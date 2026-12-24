"""Minimal GGUF v3 writer and reader (F32, F16 and Q8_0 tensors), following the published format."""
import struct
import numpy as np
U32, I32, F32, BOOL, STR, ARR = 4, 5, 6, 7, 8, 9
ALIGN = 32

def _s(x): b = x.encode("utf-8"); return struct.pack("<Q", len(b)) + b
def _val(t, v):
    if t == STR: return _s(v)
    return struct.pack({U32: "<I", I32: "<i", F32: "<f", BOOL: "<?"}[t], v)

Q8 = 8   # q8_0: blocks of 32 values, each a float16 step followed by 32 signed bytes
_BLOCK = np.dtype([("d", "<f2"), ("q", "i1", 32)])

def quantize_q8(a):
    x = np.asarray(a, np.float32).reshape(-1, 32)
    d = (np.abs(x).max(1) / 127).astype("<f2"); step = d.astype(np.float32)
    out = np.zeros(len(x), _BLOCK); out["d"] = d
    out["q"] = np.clip(np.rint(x / np.where(step > 0, step, 1)[:, None]), -127, 127).astype(np.int8)
    return out.reshape(a.shape[:-1] + (a.shape[-1] // 32,))

def dequantize_q8(b, shape):
    return (b["d"].astype(np.float32)[..., None] * b["q"]).reshape(shape)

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
        q8 = a.dtype == _BLOCK
        kind = Q8 if q8 else {"<f4": 0, "<f2": 1}[a.dtype.str]
        shape = a.shape[:-1] + (a.shape[-1] * 32,) if q8 else a.shape
        head += _s(name) + struct.pack("<I", len(shape)) + struct.pack(f"<{len(shape)}Q", *shape[::-1]) + struct.pack("<IQ", kind, off)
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
    tensors = {}
    for name, sh, kind, off in infos:
        if kind == Q8:
            tensors[name] = dequantize_q8(np.frombuffer(d, dtype=_BLOCK, count=int(np.prod(sh)) // 32, offset=start + off), sh)
        else:
            tensors[name] = np.frombuffer(d, dtype={0: "<f4", 1: "<f2"}[kind], count=int(np.prod(sh)), offset=start + off).reshape(sh)
    return version, kv, tensors
