"""Müfredat içeriği. Tamamı bu proje için özgün yazılmıştır.

Biçim kuralları:
- Hikâyede hedef kelimeler [[başlık]] veya [[metindeki biçim|başlık]] olarak işaretlenir.
- Çoktan seçmeli sorularda ilk şık doğru cevaptır; yükleyici şıkları karıştırır.
- Yazarak cevaplanan sorularda kabul edilen biçimler " | " ile ayrılır.
"""


def word(headword, pos, translation, definition, examples, collocations=(), note="", **german_meta):
    return {
        "word": headword,
        "part_of_speech": pos,
        "translation_tr": translation,
        "definition_target": definition,
        "examples": [{"text": text, "tr": tr} for text, tr in examples],
        "collocations": list(collocations),
        "usage_note": note,
        "german_meta": german_meta,
    }


def grammar(title, explanation, pattern, *examples):
    return {"title": title, "explanation": explanation, "pattern": pattern, "examples": list(examples)}


def _question(skill, prompt, answer, explanation="", options=(), audio=""):
    return {
        "skill_type": skill,
        "prompt_text": prompt,
        "correct_answer": answer,
        "explanation": explanation,
        "options": list(options),
        "audio_script": audio,
    }


def vocab_q(prompt, options, explanation=""):
    return _question("vocab", prompt, options[0], explanation, options)


def grammar_q(prompt, options, explanation=""):
    return _question("grammar", prompt, options[0], explanation, options)


def build_q(prompt, answer, explanation=""):
    """Cümle kurma: kullanıcı cümleyi yazar."""
    return _question("grammar", prompt, answer, explanation)


def listening_q(audio, prompt, options, explanation=""):
    return _question("listening_dictation", prompt, options[0], explanation, options, audio)


def dictation_q(audio, explanation=""):
    return _question("listening_dictation", "Duyduğun cümleyi yaz.", audio, explanation, audio=audio)


def reading_q(prompt, options, explanation=""):
    return _question("reading_inference", prompt, options[0], explanation, options)


def speaking_q(prompt, criteria):
    """criteria: AI değerlendirmesinin bakacağı ölçüt."""
    return _question("speaking_prompt", prompt, criteria)
