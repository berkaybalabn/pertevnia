import re
import unicodedata

_PUNCTUATION = re.compile(r"[.,!?;:\"„“”«»…()\-–—]+")


def normalize(value):
    """Yazılı cevap karşılaştırması: büyük/küçük harf, noktalama ve boşluk farkı sayılmaz."""
    value = unicodedata.normalize("NFC", str(value)).replace("’", "'").replace("‘", "'")
    return " ".join(_PUNCTUATION.sub(" ", value).casefold().split())


def matches(answer, accepted):
    """accepted: kabul edilen biçimler " | " ile ayrılır."""
    given = normalize(answer)
    return bool(given) and any(given == normalize(option) for option in accepted.split(" | "))


def is_correct(question, answer):
    if not isinstance(answer, str):
        return False
    if question.options:
        return answer == question.correct_answer
    return matches(answer, question.correct_answer)


def words_in(value):
    return re.findall(r"[^\W\d_]+(?:['’][^\W\d_]+)?", value)
