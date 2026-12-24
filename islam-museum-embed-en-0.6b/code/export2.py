"""Merge the trained LoRA into Harrier and write release-model-2: safetensors with the sentence-transformers files,
GGUF f16 and q8_0 with Modelfiles. Then check every file. usage: export.py <run name | base> [out folder]"""
import json, os, shutil, sys, importlib.util
import numpy as np, torch, torch.nn.functional as F
E_ = "WORK_FOLDER"
spec = importlib.util.spec_from_file_location("ft", E_ + "/large/ft.py"); ft = importlib.util.module_from_spec(spec)
run = sys.argv[1]; OUT = sys.argv[2] if len(sys.argv) > 2 else E_ + "/release-model-2"
sys.argv = ["x", "--name", "export"]; spec.loader.exec_module(ft)
sys.path.insert(0, E_ + "/src"); import gguf_io as G
from transformers import AutoModel
NAME = "islam-museum-embed-en-0.6b"
os.makedirs(OUT + "/gguf", exist_ok=True)
model = AutoModel.from_pretrained(ft.BASE, dtype=torch.float32)
if run != "base":
    ck = torch.load(f"{ft.R}/runs2/{run}/best.pt", map_location="cpu", weights_only=False)
    sd = dict(model.named_parameters())
    with torch.no_grad():
        if ck["mode"] == "lora":
            done = 0
            for n, a in ck["weights"].items():
                if not n.endswith(".a"): continue
                mod = n[:-2]; b = ck["weights"][mod + ".b"]
                sd[mod + ".weight"] += b.float() @ a.float(); done += 1
            ft.log("merged LoRA into", done, "matrices, from step", ck["step"])
        else:
            for n, v in ck["weights"].items(): sd[n].copy_(v)
model.eval()
W = {k: v.detach().numpy() for k, v in model.state_dict().items()}
model.to(torch.bfloat16).save_pretrained(OUT, safe_serialization=True)
for f in ("tokenizer.json", "tokenizer_config.json", "vocab.json", "merges.txt", "special_tokens_map.json", "added_tokens.json", "chat_template.jinja",
          "modules.json", "config_sentence_transformers.json"):
    shutil.copy(f"{ft.BASE}/{f}", f"{OUT}/{f}")
shutil.copytree(ft.BASE + "/1_Pooling", OUT + "/1_Pooling", dirs_exist_ok=True)

shutil.copy(f"{ft.BASE}/config.json", f"{OUT}/config.json")   # keep rope_theta where older libraries look for it (newer save_pretrained moves it)

# ---- GGUF
T = [("token_embd.weight", W["embed_tokens.weight"])]
MAP = {"input_layernorm": "attn_norm", "self_attn.q_proj": "attn_q", "self_attn.k_proj": "attn_k", "self_attn.v_proj": "attn_v", "self_attn.q_norm": "attn_q_norm",
       "self_attn.k_norm": "attn_k_norm", "self_attn.o_proj": "attn_output", "post_attention_layernorm": "ffn_norm", "mlp.gate_proj": "ffn_gate", "mlp.up_proj": "ffn_up", "mlp.down_proj": "ffn_down"}
c = model.config
for i in range(c.num_hidden_layers):
    for a, b in MAP.items(): T.append((f"blk.{i}.{b}.weight", W[f"layers.{i}.{a}.weight"]))
T.append(("output_norm.weight", W["norm.weight"]))
assert len(T) == len(W), (len(T), len(W))
tj = json.load(open(ft.BASE + "/tokenizer.json"))
tokens = [f"[PAD{i}]" for i in range(c.vocab_size)]; types = [5] * c.vocab_size
for t, i in tj["model"]["vocab"].items(): tokens[i] = t; types[i] = 1
for t in tj["added_tokens"]: tokens[t["id"]] = t["content"]; types[t["id"]] = 3 if t["special"] else 4
merges = [" ".join(m) if isinstance(m, list) else m for m in tj["model"]["merges"]]
END = 151643
def kv(ftype):
    return [("general.architecture", G.STR, "qwen3"), ("general.type", G.STR, "model"), ("general.name", G.STR, NAME), ("general.license", G.STR, "cc-by-sa-4.0"), ("general.file_type", G.U32, ftype),
            ("qwen3.context_length", G.U32, c.max_position_embeddings), ("qwen3.embedding_length", G.U32, c.hidden_size), ("qwen3.block_count", G.U32, c.num_hidden_layers),
            ("qwen3.feed_forward_length", G.U32, c.intermediate_size), ("qwen3.attention.head_count", G.U32, c.num_attention_heads), ("qwen3.attention.head_count_kv", G.U32, c.num_key_value_heads),
            ("qwen3.attention.key_length", G.U32, c.head_dim), ("qwen3.attention.value_length", G.U32, c.head_dim), ("qwen3.attention.layer_norm_rms_epsilon", G.F32, c.rms_norm_eps),
            ("qwen3.rope.freq_base", G.F32, 1000000.0), ("qwen3.pooling_type", G.U32, 3),
            ("tokenizer.ggml.model", G.STR, "gpt2"), ("tokenizer.ggml.pre", G.STR, "qwen2"), ("tokenizer.ggml.tokens", G.ARR, (G.STR, tokens)), ("tokenizer.ggml.token_type", G.ARR, (G.I32, types)),
            ("tokenizer.ggml.merges", G.ARR, (G.STR, merges)), ("tokenizer.ggml.eos_token_id", G.U32, END), ("tokenizer.ggml.padding_token_id", G.U32, END),
            ("tokenizer.ggml.add_bos_token", G.BOOL, False), ("tokenizer.ggml.add_eos_token", G.BOOL, True)]
versions = {"f16": (1, lambda a: a.astype("<f2") if a.ndim == 2 else a.astype("<f4")), "q8_0": (7, lambda a: G.quantize_q8(a) if a.ndim == 2 else a.astype("<f4"))}
checks = {"ollama_tested": False, "llama_cpp_tested": False}   # set by hand after ollama_check.py
for tag, (ftype, conv) in versions.items():
    path = f"{OUT}/gguf/{NAME}-{tag}.gguf"
    G.write(path, kv(ftype), [(n, conv(a)) for n, a in T])
    open(f"{OUT}/gguf/Modelfile.{tag}", "w").write(f"# ollama create {NAME}:{tag} -f Modelfile.{tag}\n# Ollama does not add the question sentence: type it before every question (see ../README.md).\nFROM ./{NAME}-{tag}.gguf\n")
    ft.log("wrote", tag, os.path.getsize(path))

# ---- checks: the saved folder and the GGUF weights must give the same vectors as the merged model
texts = [ft.INS + "In what year was the city of Baghdad founded?", "Al-Mansur founded Baghdad in 145 AH.", "a much longer passage " * 40, "Ibn Khaldun wrote the Muqaddima."]
def vec(m):
    e = ft.tok(texts, padding=True, return_tensors="pt")
    with torch.no_grad(): h = m(**e, use_cache=False).last_hidden_state[:, -1].float()
    return F.normalize(h, dim=-1)
ref = vec(model.float())
checks["saved_safetensors_vs_merged_min_cosine"] = float((vec(AutoModel.from_pretrained(OUT, dtype=torch.float32).eval()) * ref).sum(1).min())
for tag in versions:
    ver, meta, t = G.read(f"{OUT}/gguf/{NAME}-{tag}.gguf")
    assert meta["tokenizer.ggml.tokens"] == tokens and meta["tokenizer.ggml.merges"] == merges and len(t) == len(T)
    state = {"embed_tokens.weight": t["token_embd.weight"], "norm.weight": t["output_norm.weight"]}
    for i in range(c.num_hidden_layers):
        for a, b in MAP.items(): state[f"layers.{i}.{a}.weight"] = t[f"blk.{i}.{b}.weight"]
    model.load_state_dict({k: torch.from_numpy(np.array(v, np.float32)) for k, v in state.items()})
    checks[f"gguf_{tag}_weights_vs_merged_min_cosine"] = float((vec(model) * ref).sum(1).min())
    ft.log(tag, checks[f"gguf_{tag}_weights_vs_merged_min_cosine"])
json.dump(checks, open(OUT + "/CHECKS.json", "w"), indent=1); ft.log(checks)
