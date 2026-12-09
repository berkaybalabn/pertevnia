/** Yazılı cevap karşılaştırması; core/services/text.py ile birebir aynı kurallar. */
const PUNCTUATION = /[.,!?;:"„“”«»…()\-–—]+/g;
const KEEP = { "ä": "\u0001", "ö": "\u0002", "ü": "\u0003", "Ä": "\u0004", "Ö": "\u0005", "Ü": "\u0006" };
const RESTORE = Object.fromEntries(Object.entries(KEEP).map(([k, v]) => [v, k]));
const CONTRACTIONS = [
  [/\bcan't\b/g, "can not"],
  [/\bcannot\b/g, "can not"],
  [/\bwon't\b/g, "will not"],
  [/\bshan't\b/g, "shall not"],
  [/n't\b/g, " not"],
  [/\b(do|does|did|is|are|was|were|has|have|had|could|should|would)nt\b/g, "$1 not"],
  [/\bcant\b/g, "can not"],
  [/\bim\b/g, "i am"],
  [/\bive\b/g, "i have"],
  [/\b(you|they)re\b/g, "$1 are"],
  [/'m\b/g, " am"],
  [/'re\b/g, " are"],
  [/'ve\b/g, " have"],
  [/'ll\b/g, " will"],
];

export function normalize(text, expand = true) {
  let value = String(text).normalize("NFC").replace(/[’‘]/g, "'").replace(/[äöüÄÖÜ]/g, (c) => KEEP[c]);
  value = value.normalize("NFD").replace(/\p{M}/gu, "").replace(/[\u0001-\u0006]/g, (c) => RESTORE[c]).replace(/ı/g, "i");
  value = value.replace(PUNCTUATION, " ").toLowerCase().replace(/ß/g, "ss");
  if (expand) for (const [pattern, full] of CONTRACTIONS) value = value.replace(pattern, full);
  return value.split(/\s+/).filter(Boolean).join(" ");
}

// 's üç anlama gelebilir (is / has / iyelik); hepsi denenir.
function forms(text) {
  const parts = normalize(text).split(/'s\b/);
  if (parts.length === 1 || parts.length > 5) return new Set([normalize(text)]);
  let results = [parts[0]];
  parts.slice(1).forEach((part) => {
    results = results.flatMap((head) => ["'s", " is", " has"].map((s) => head + s + part));
  });
  return new Set(results.map((t) => t.split(/\s+/).filter(Boolean).join(" ")));
}

// Olumlu kısaltma cümle sonunda kullanılamaz (Yes, I'm. / Yes, there's.); bu hata açılımla örtülmez.
const FINAL_CONTRACTION = /'(m|re|s|ve|ll|d)$/;

export function matches(answer, accepted) {
  if (!normalize(answer)) return false;
  const strict = normalize(answer, false);
  if (FINAL_CONTRACTION.test(strict)) return accepted.some((option) => normalize(option, false) === strict);
  const given = forms(answer);
  return accepted.some((option) => [...forms(option)].some((f) => given.has(f)));
}
