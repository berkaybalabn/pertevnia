import { SLOW_RATE, accent, canListen, canSpeak, listen, speak, voiceFor } from "./speech.js";
import { button, el, toast } from "./dom.js";

export function listenButton(text, language, { label = "Dinle", rate } = {}) {
  if (!canSpeak) return null;
  const control = el("button", { type: "button", class: "listen", "aria-label": `${label}: sesli oku` }, label);
  control.addEventListener("click", (event) => {
    event.stopPropagation();
    control.classList.add("is-speaking");
    speak(text, voiceFor(language), {
      rate,
      onEnd: () => control.classList.remove("is-speaking"),
      onMissingVoice: () => toast("Cihazında bu dil için ses bulunamadı.", "peach"),
    });
  });
  return control;
}

/** Normal ve yavaş dinleme düğmeleri */
export const listenPair = (text, language) =>
  el("span", { class: "listen-pair" }, listenButton(text, language), listenButton(text, language, { label: "Yavaş", rate: SLOW_RATE }));

export function accentPicker() {
  const select = el(
    "select",
    { class: "accent", "aria-label": "İngilizce aksanı" },
    el("option", { value: "en-GB" }, "İngiliz aksanı"),
    el("option", { value: "en-US" }, "Amerikan aksanı"),
  );
  select.value = accent();
  select.addEventListener("change", () => {
    try { localStorage.setItem("accent", select.value); } catch { /* gizli pencere */ }
  });
  return select;
}

export const headword = (word) => (word.german?.article ? `${word.german.article} ${word.word}` : word.word);

export function wordDetails(word) {
  const german = [
    word.german?.plural && `Plural: ${word.german.plural}`,
    word.german?.past_participle && `Perfekt: ${word.german.auxiliary} ${word.german.past_participle}`,
  ].filter(Boolean);
  return [
    el("p", { lang: word.language }, word.definition),
    el("p", { class: "meaning" }, word.translation),
    german.length ? el("p", { class: "muted", lang: "de" }, german.join(", ")) : null,
    word.examples.length
      ? el("ul", { class: "examples" }, word.examples.map((example) =>
          el("li", {}, el("span", { lang: word.language }, example.text), el("small", {}, example.tr))))
      : null,
    word.collocations.length
      ? el("p", { class: "chips" }, word.collocations.map((c) => el("span", { lang: word.language }, c)))
      : null,
    word.note ? el("p", { class: "usage" }, word.note) : null,
  ];
}

const TONES = ["lavender", "peach", "mint", "sky"];
export const toneOf = (index) => `tone-${TONES[index % TONES.length]}`;

export function wordCard(word, index = 0) {
  return el(
    "article",
    { class: `card ${toneOf(index)}` },
    el("h3", { class: "word", lang: word.language }, headword(word)),
    el("p", { class: "word-meta" }, el("span", { class: "pos", lang: word.language }, word.part_of_speech), listenButton(headword(word), word.language)),
    wordDetails(word),
  );
}

/** Yazı kutusu; tarayıcı destekliyorsa mikrofonla da doldurulur. */
export function speechInput(language, placeholder = "Cevabını buraya yaz") {
  const area = el("textarea", { rows: 4, maxlength: 2000, placeholder, "aria-label": "Cevabın", lang: language });
  let session = null;
  const idle = () => {
    session = null;
    mic.textContent = "Mikrofonla konuş";
    mic.classList.remove("is-recording");
  };
  const mic = button("Mikrofonla konuş", () => {
    if (session) return session.stop();
    try {
      session = listen(language, {
        onText: (text) => (area.value = `${area.value} ${text}`.trim()),
        onEnd: idle,
        onError: (code) => {
          if (code === "not-allowed") toast("Mikrofon izni verilmedi. Cevabını yazabilirsin.", "peach");
          else if (code !== "no-speech" && code !== "aborted") toast("Ses tanınamadı. Cevabını yazabilirsin.", "peach");
        },
      });
      mic.textContent = "Dinlemeyi bitir";
      mic.classList.add("is-recording");
    } catch {
      idle();
      toast("Mikrofon başlatılamadı. Cevabını yazabilirsin.", "peach");
    }
  }, "button-quiet mic");
  const node = el("div", { class: "speech-input" }, area,
    canListen ? mic : el("p", { class: "muted" }, "Bu tarayıcı ses tanımayı desteklemiyor, cevabını yaz."));
  return { node, value: () => area.value.trim(), stop: () => session?.stop(), area };
}

let questionSerial = 0;

/** Sınav sorusu: { node, value(), mark(sonuç) } */
export function questionBlock(question, language, number) {
  const name = `q${++questionSerial}`;
  const parts = [
    el("p", { class: "prompt" }, number ? `${number}. ` : "", question.prompt),
    question.audio ? listenPair(question.audio, language) : null,
  ];
  let value;
  if (question.skill === "speaking_prompt") {
    const input = speechInput(language);
    parts.push(input.node);
    value = input.value;
  } else if (question.options.length) {
    parts.push(el("div", { class: "options" }, question.options.map((option) =>
      el("label", {}, el("input", { type: "radio", name, value: option }), el("span", {}, option)))));
    value = () => node.querySelector("input:checked")?.value ?? "";
  } else {
    const input = el("input", { type: "text", class: "answer", autocomplete: "off", autocapitalize: "off", spellcheck: "false", "aria-label": "Cevabın", lang: language });
    parts.push(input);
    value = () => input.value.trim();
  }
  const node = el("fieldset", { class: "question" }, parts);
  const mark = (result) => {
    node.classList.add(result.correct ? "is-right" : "is-wrong");
    node.disabled = true;
    const lines = [result.correct ? "Doğru" : "Yanlış"];
    if (!result.correct && result.answer) lines.push(`Doğrusu: ${result.answer}`);
    node.append(el("p", { class: "verdict" }, lines.join(". ")), result.explanation ? el("p", { class: "muted" }, result.explanation) : "");
  };
  return { node, value, mark, id: question.id };
}

export function feedbackView(feedback, language) {
  if (!feedback || !feedback.natural_version) return null;
  return el("div", { class: "feedback" },
    feedback.corrections.length
      ? [el("h3", {}, "Düzeltmeler"), el("ul", {}, feedback.corrections.map((c) =>
          el("li", {}, el("s", { lang: language }, c.original), " ", el("strong", { lang: language }, c.corrected), el("small", {}, c.explanation_tr))))]
      : el("p", {}, "Düzeltilecek bir hata bulunmadı."),
    el("h3", {}, "Daha doğal hâli"),
    el("p", { lang: language }, feedback.natural_version, " ", listenButton(feedback.natural_version, language)),
    feedback.advanced_phrases.length
      ? [el("h3", {}, "Kullanabileceğin kalıplar"), el("ul", {}, feedback.advanced_phrases.map((p) =>
          el("li", {}, el("strong", { lang: language }, p.phrase), el("small", {}, p.meaning_tr))))]
      : null,
    el("p", { class: "muted" }, [feedback.grammar_comment_tr, feedback.vocabulary_comment_tr].filter(Boolean).join(" ")),
  );
}
