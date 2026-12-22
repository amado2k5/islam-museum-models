"""Train a WordPiece vocabulary (BERT style, lower case, no accents) on training pages only, and tokenise every passage."""
from lib import *
from tokenizers import Tokenizer, models, trainers, normalizers, pre_tokenizers

docs, chunks = jl("docs.jsonl"), jl("chunks.jsonl")
def ptext(i):
    c = chunks[i]
    return tk.plain(" . ".join(x for x in (docs[c["d"]]["l"], "" if c.get("q") else c.get("h", ""), c["t"]) if x))

if os.path.exists(W + "/wordpiece.json"):     # variant runs reuse the vocabulary already trained
    tok = Tokenizer.from_file(W + "/wordpiece.json")
else:
    tok = Tokenizer(models.WordPiece(unk_token="[UNK]", max_input_chars_per_word=100))
    tok.normalizer = normalizers.BertNormalizer(clean_text=True, handle_chinese_chars=True, strip_accents=True, lowercase=True)
    tok.pre_tokenizer = pre_tokenizers.BertPreTokenizer()
    tr = np.where(CPART == 0)[0]
    SPECIAL = ["[PAD]", "[UNK]", "[CLS]", "[SEP]", "[MASK]"]
    tok.train_from_iterator((ptext(i) for i in tr), trainers.WordPieceTrainer(vocab_size=30000, special_tokens=SPECIAL, min_frequency=2, limit_alphabet=1500, show_progress=False))
    tok.save(W + "/wordpiece.json")
    log("vocabulary", tok.get_vocab_size())
def pack(name, texts):
    out = []
    for a in range(0, len(texts), 20000):
        out += [e.ids[:254] for e in tok.encode_batch(texts[a:a + 20000], add_special_tokens=False)]
    ptr, ids = lists_to_ragged(out)
    np.savez(W + f"/wp_{name}.npz", ptr=ptr, ids=ids); log(name, len(out), len(ids))
pack("full", [ptext(i) for i in range(N)])
pack("body", [tk.plain(c["t"]) for c in chunks])
pack("head", [tk.plain(". ".join(x for x in (docs[c["d"]]["l"], "" if c.get("q") else c.get("h", "")) if x)) for c in chunks])
pack("title", [docs[c["d"]]["l"] for c in chunks])
pack("q", [tk.plain(c.get("q", "")) for c in chunks])
