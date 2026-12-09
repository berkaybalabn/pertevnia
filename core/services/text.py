import itertools
import re
import unicodedata

_PUNCTUATION = re.compile(r"[.,!?;:\"„“”«»…()\-–—]+")
# Almancada anlam ayıran harfler korunur; diğer aksanlar (Lucía, İzmir, café) yok sayılır.
_KEEP = str.maketrans({"ä": "\x01", "ö": "\x02", "ü": "\x03", "Ä": "\x04", "Ö": "\x05", "Ü": "\x06"})
_RESTORE = str.maketrans({"\x01": "ä", "\x02": "ö", "\x03": "ü", "\x04": "Ä", "\x05": "Ö", "\x06": "Ü"})
# Kısaltmalar açılır: isn't = is not, I'm = I am. 's (is / has / iyelik) ayrıca denenir.
_CONTRACTIONS = [
    (re.compile(r"\bcan't\b"), "can not"),
    (re.compile(r"\bcannot\b"), "can not"),
    (re.compile(r"\bwon't\b"), "will not"),
    (re.compile(r"\bshan't\b"), "shall not"),
    (re.compile(r"n't\b"), " not"),
    # Telefonda kesme işareti sık atlanır: dont, isnt, im.
    (re.compile(r"\b(do|does|did|is|are|was|were|has|have|had|could|should|would)nt\b"), r"\1 not"),
    (re.compile(r"\bcant\b"), "can not"),
    (re.compile(r"\bim\b"), "i am"),
    (re.compile(r"\bive\b"), "i have"),
    (re.compile(r"\b(you|they)re\b"), r"\1 are"),
    (re.compile(r"'m\b"), " am"),
    (re.compile(r"'re\b"), " are"),
    (re.compile(r"'ve\b"), " have"),
    (re.compile(r"'ll\b"), " will"),
]
_S = re.compile(r"'s\b")


def normalize(value, expand=True):
    """Yazılı cevap karşılaştırması: büyük/küçük harf, noktalama, boşluk ve yabancı aksan farkı sayılmaz."""
    value = unicodedata.normalize("NFC", str(value)).replace("’", "'").replace("‘", "'").translate(_KEEP)
    value = "".join(ch for ch in unicodedata.normalize("NFD", value) if not unicodedata.combining(ch))
    value = value.translate(_RESTORE).replace("ı", "i")
    value = _PUNCTUATION.sub(" ", value).casefold()
    for pattern, full in _CONTRACTIONS if expand else ():
        value = pattern.sub(full, value)
    return " ".join(value.split())


_FINAL_CONTRACTION = re.compile(r"'(m|re|s|ve|ll|d)$")


def _forms(value):
    """'s üç anlama gelebilir; hepsi denenir (en fazla 4 'ler için)."""
    parts = _S.split(normalize(value))
    if len(parts) == 1 or len(parts) > 5:
        return {parts[0]} if len(parts) == 1 else {normalize(value)}
    forms = set()
    for choice in itertools.product(("'s", " is", " has"), repeat=len(parts) - 1):
        text = parts[0] + "".join(c + p for c, p in zip(choice, parts[1:]))
        forms.add(" ".join(text.split()))
    return forms


def matches(answer, accepted):
    """accepted: kabul edilen biçimler " | " ile ayrılır."""
    options = accepted.split(" | ")
    # Olumlu kısaltma cümle sonunda kullanılamaz (Yes, I'm. / Yes, there's.); bu hata açılımla örtülmez.
    if _FINAL_CONTRACTION.search(normalize(answer, expand=False)):
        return normalize(answer, expand=False) in {normalize(o, expand=False) for o in options}
    given = _forms(answer)
    return bool(normalize(answer)) and any(given & _forms(option) for option in options)


def is_correct(question, answer):
    if not isinstance(answer, str):
        return False
    if question.options:
        return answer == question.correct_answer
    return matches(answer, question.correct_answer)


def words_in(value):
    return re.findall(r"[^\W\d_]+(?:['’][^\W\d_]+)?", value)
