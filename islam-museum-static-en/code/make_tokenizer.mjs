// Reads the word lists out of the museum's text.js (read only) into package/tokenizer.json.
import { readFileSync, writeFileSync, mkdirSync } from "node:fs";
const src = readFileSync("SITE_SEARCH_CODE/src/engine/text.js", "utf8");
const obj = src.slice(src.indexOf("const VARIANTS = {") + "const VARIANTS = ".length);
const variants = new Function("return " + obj.slice(0, obj.indexOf("\n};") + 2))();
const stop = src.match(/export const STOP = new Set\(\(([\s\S]*?)\)\.split/)[1];
const pairs = (name) => new Function("return " + src.match(new RegExp(`const ${name} = (\\[.*\\]);`))[1])();
mkdirSync("package", { recursive: true });
writeFileSync("package/tokenizer.json", JSON.stringify({ variants, stop: new Function("return " + stop)().split(" "), stem_step2: pairs("S2"), stem_step3: pairs("S3"), stem_step4: pairs("S4"), ngram_min: 3, ngram_max: 5 }));
