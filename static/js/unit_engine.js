import { api, button, celebratePoints, confetti, el, fail, show } from "./dom.js";
import { feedbackView, headword, listenButton, listenPair, speechInput, wordDetails } from "./components.js";
import { playLesson, questionStep, shuffle } from "./lesson.js";

const root = document.getElementById("app");
const unitId = root.dataset.unit;
let unit;

const LESSONS = [
  { key: "story", field: "story_read", title: "Hikâye", about: "Konuyu kısa bir öyküyle, parça parça oku." },
  { key: "words", field: "words_done", title: "Kelimeler", about: "Ünitenin kelimelerini kart kart öğren ve hemen dene." },
  { key: "grammar", field: "grammar_done", title: "Dilbilgisi", about: "Kuralı gör, ardından kısa alıştırmalarla pekiştir." },
  { key: "exam", field: "completed", title: "Ünite sınavı", about: "Soru soru ilerle; %80 ve konuşma göreviyle ünite biter." },
];

const lessonOpen = (i) => unit.progress.completed || i === 0 || unit.progress[LESSONS[i - 1].field];
const lessonDone = (i) => (i === 3 ? unit.progress.completed : unit.progress[LESSONS[i].field]);

/* ---------- ünite yolu ---------- */

function overview() {
  document.body.classList.remove("in-lesson");
  const done = LESSONS.filter((_, i) => lessonDone(i)).length;
  const path = el("ol", { class: "lesson-path" }, LESSONS.map((lesson, i) => {
    const open = lessonOpen(i);
    const state = lessonDone(i) ? "is-done" : open ? "is-open" : "is-locked";
    const label = lessonDone(i) ? "Tamamlandı" : open ? (i === 3 && unit.progress.exam_score ? `En iyi: %${unit.progress.exam_score}` : "Başla") : "Kilitli";
    const node = el(open ? "button" : "div", { class: `path-step ${state}`, type: open ? "button" : undefined, style: `--i:${i}` },
      el("span", { class: "path-dot", "aria-hidden": "true" }, lessonDone(i) ? "✓" : String(i + 1)),
      el("span", { class: "path-text" }, el("strong", {}, lesson.title), el("small", {}, lesson.about)),
      el("span", { class: "path-state" }, label));
    if (open) node.addEventListener("click", () => start(lesson.key));
    return el("li", {}, node);
  }));
  show(root,
    el("p", { class: "unit-meta" }, `${unit.level} · ${done} / 4 ders`),
    el("div", { class: "unit-bar" }, el("span", { style: `width:${done * 25}%` })),
    path);
}

const back = () => { overview(); window.scrollTo({ top: 0 }); };

async function finishLesson(key) {
  if (key !== "exam") {
    const data = await api(`units/${unitId}/lesson/`, { lesson: key });
    unit.progress = data.progress;
  }
}

function doneScreen(title, text, extra) {
  return {
    node: el("div", { class: "lesson-done" },
      el("div", { class: "done-badge", "aria-hidden": "true" }, "✓"),
      el("h2", {}, title), el("p", {}, text), extra ?? null),
    cta: "Üniteye dön",
  };
}

function start(key) {
  const build = { story: storySteps, words: wordSteps, grammar: grammarSteps, exam: examSteps }[key];
  const steps = build();
  playLesson(root, {
    title: LESSONS.find((l) => l.key === key).title,
    steps,
    onExit: back,
    onFinish: back,
  });
}

/* ---------- 1. hikâye ---------- */

const MARK = /\[\[(?:([^\]|]*)\|)?([^\]|]+)\]\]/g;
const plain = (text) => text.replace(MARK, (_, surface, base) => surface ?? base);

function wordSheet() {
  const dialog = el("dialog", { class: "word-dialog" });
  dialog.addEventListener("click", (event) => event.target === dialog && dialog.close());
  document.body.append(dialog);
  return (word) => {
    show(dialog,
      el("h3", { class: "word", lang: word.language }, headword(word)),
      el("p", { class: "word-meta" }, el("span", { class: "pos", lang: word.language }, word.part_of_speech), listenButton(headword(word), word.language)),
      wordDetails(word),
      button("Kapat", () => dialog.close(), "button-quiet"));
    dialog.showModal();
  };
}

function storySteps() {
  const words = new Map(unit.vocabulary.map((w) => [w.word, w]));
  const openWord = wordSheet();
  const paragraph = (text) => el("p", {}, text.split(/(\[\[[^\]]+\]\])/).map((part) => {
    const marked = part.match(/^\[\[(?:([^\]|]*)\|)?([^\]|]+)\]\]$/);
    if (!marked) return part;
    const word = words.get(marked[2]);
    return word
      ? el("button", { type: "button", class: "term", onclick: () => openWord(word) }, marked[1] ?? marked[2])
      : (marked[1] ?? marked[2]);
  }));

  // Paragraflar yaklaşık 90 kelimelik ekranlara bölünür.
  const chunks = [];
  let current = [];
  let count = 0;
  for (const text of unit.story.split(/\n\n+/)) {
    current.push(text);
    count += plain(text).split(/\s+/).length;
    if (count >= 90) { chunks.push(current); current = []; count = 0; }
  }
  if (current.length) chunks.push(current);

  const steps = chunks.map((group, i) => ({
    node: el("div", { class: "story-step" },
      i === 0 ? el("p", { class: "q-sub" }, "Altı çizili kelimelere dokunursan sözlük kartı açılır.") : null,
      el("div", { class: "reading-text", lang: unit.language }, group.map(paragraph))),
  }));
  steps[steps.length - 1].cta = "Hikâyeyi bitir";
  steps.push({
    ...doneScreen("Hikâye tamam", "Sırada ünitenin kelimeleri var."),
    onShow: () => finishLesson("story").catch(() => {}),
  });
  return steps;
}

/* ---------- 2. kelimeler ---------- */

function wordCardStep(word) {
  const example = word.examples[0];
  return {
    node: el("article", { class: "flash" },
      el("p", { class: "word-meta" }, el("span", { class: "pos", lang: word.language }, word.part_of_speech)),
      el("h2", { class: "word", lang: word.language }, headword(word)),
      listenPair(headword(word), word.language),
      el("p", { class: "meaning" }, word.translation),
      el("p", { class: "definition", lang: word.language }, word.definition),
      example ? el("blockquote", {}, el("span", { lang: word.language }, example.text), " ", listenButton(example.text, word.language), el("small", {}, example.tr)) : null,
      word.collocations.length ? el("p", { class: "chips" }, word.collocations.map((c) => el("span", { lang: word.language }, c))) : null,
      word.note ? el("p", { class: "usage" }, word.note) : null),
  };
}

function wordQuiz(word, pool, reverse) {
  const others = shuffle(pool.filter((w) => w !== word)).slice(0, 2);
  if (reverse) {
    return questionStep({
      sub: "Hangi kelime?",
      prompt: word.translation,
      options: shuffle([word, ...others].map(headword)),
      language: word.language,
      check: async (value) => ({ correct: value === headword(word), answer: headword(word) }),
    });
  }
  return questionStep({
    sub: "Anlamını seç",
    prompt: headword(word),
    audio: headword(word),
    options: shuffle([word, ...others].map((w) => w.translation)),
    language: word.language,
    check: async (value) => ({ correct: value === word.translation, answer: word.translation }),
  });
}

function wordSteps() {
  const pool = unit.vocabulary;
  const steps = [];
  for (let i = 0; i < pool.length; i += 4) {
    const group = pool.slice(i, i + 4);
    group.forEach((word) => steps.push(wordCardStep(word)));
    shuffle(group).slice(0, 2).forEach((word, j) => steps.push(wordQuiz(word, pool, j % 2 === 1)));
  }
  steps.push({
    ...doneScreen("Kelimeler tamam", `${pool.length} kelimeyi gördün. Hepsi Kelimeler bölümünde tekrar için seni bekliyor.`),
    onShow: () => finishLesson("words").catch(() => {}),
  });
  return steps;
}

/* ---------- 3. dilbilgisi ---------- */

const EXERCISE_LABEL = { gap: "Boşluğu doldur", fix: "Hatayı düzelt", order: "Sözcükleri sıraya diz" };
// Sunucudaki karşılaştırmayla aynı: harf büyüklüğü, noktalama ve boşluk farkı sayılmaz.
const normalize = (text) => text.normalize("NFC").replace(/[’‘]/g, "'")
  .replace(/[.,!?;:"„“”«»…()\-–—]+/g, " ").toLowerCase().split(/\s+/).filter(Boolean).join(" ");

const ruleScreen = (...children) => ({ node: el("div", { class: "rule" }, children) });

// Yeni standart: diyalog, tablolu kurallar, okunuşlu örnekler ve yazmalı alıştırmalar.
const BLOCKS = {
  dialogue: (block) => [ruleScreen(
    el("p", { class: "q-sub" }, "Diyalog"),
    el("p", {}, block.intro),
    el("dl", { class: "dialogue" }, block.lines.map((line) => [
      el("dt", {}, line.speaker),
      el("dd", {}, el("span", { lang: unit.language }, line.text), el("small", {}, line.tr)),
    ])))],
  rule: (block) => [ruleScreen(
    el("p", { class: "q-sub" }, "Kural"),
    el("h2", {}, block.title),
    block.intro ? el("p", {}, block.intro) : null,
    block.rows.length ? el("div", { class: "table-scroll" }, el("table", { class: "rule-table" },
      el("thead", {}, el("tr", {}, block.head.map((cell) => el("th", { scope: "col" }, cell)))),
      el("tbody", {}, block.rows.map((row) => el("tr", {}, row.map((cell) => el("td", {}, cell))))))) : null,
    block.notes.length ? el("ul", { class: "rule-notes" }, block.notes.map((note) => el("li", {}, note))) : null)],
  examples: (block) => [ruleScreen(
    el("p", { class: "q-sub" }, "Örnek cümleler"),
    el("ul", { class: "rule-examples" }, block.items.map((item) => el("li", {},
      el("span", { lang: unit.language }, item.text), " ", listenButton(item.text, unit.language),
      el("small", { class: "ipa" }, item.ipa),
      el("small", {}, item.tr)))))],
  exercises: (block) => block.items.map((item) => questionStep({
    sub: EXERCISE_LABEL[item.type],
    prompt: item.prompt,
    language: unit.language,
    check: async (value) => ({
      correct: item.answers.some((answer) => normalize(answer) === normalize(value)),
      answer: item.answers[0],
      explanation: item.explanation,
    }),
  })),
};

function grammarSteps() {
  const steps = [];
  unit.grammar.forEach((note) => {
    if (note.kind) {
      steps.push(...BLOCKS[note.kind](note));
      return;
    }
    steps.push({
      node: el("div", { class: "rule" },
        el("p", { class: "q-sub" }, "Dilbilgisi"),
        el("h2", {}, note.title),
        el("p", {}, note.explanation),
        el("p", { class: "pattern" }, note.pattern),
        el("ul", { class: "rule-examples" }, note.examples.map((example) =>
          el("li", {}, el("span", { lang: unit.language }, example), " ", listenButton(example, unit.language))))),
    });
    (note.practice ?? []).forEach((item) => steps.push(questionStep({
      sub: "Boşluğu doldur",
      prompt: item.prompt,
      options: item.options,
      language: unit.language,
      check: async (value) => ({ correct: value === item.answer, answer: item.answer, explanation: item.explanation }),
    })));
  });
  steps.push({
    ...doneScreen("Dilbilgisi tamam", "Artık ünite sınavına hazırsın."),
    onShow: () => finishLesson("grammar").catch(() => {}),
  });
  return steps;
}

/* ---------- 4. sınav ---------- */

const SKILL_HINT = {
  listening_dictation: "Dinle",
  vocab: "Kelime",
  grammar: "Dilbilgisi",
  reading_inference: "Okuma",
};

function examSteps() {
  const answers = {};
  const steps = [{
    node: el("div", { class: "lesson-intro" },
      el("p", { class: "q-sub" }, "Ünite sınavı"),
      el("h2", {}, `${unit.exam.length} soru ve bir konuşma görevi`),
      el("p", {}, "Her soruyu cevaplayınca doğrusunu hemen görürsün. Üniteyi bitirmek için en az %80 alman ve konuşma görevini yapman gerekir."),
      unit.progress.exam_score ? el("p", { class: "muted" }, `Şimdiye kadarki en iyi puanın: %${unit.progress.exam_score}`) : null),
    cta: "Başla",
  }];

  unit.exam.forEach((question, i) => {
    const typed = !question.options.length;
    steps.push(questionStep({
      sub: `${i + 1} / ${unit.exam.length} · ${SKILL_HINT[question.skill] ?? "Soru"}`,
      prompt: question.prompt,
      audio: question.audio,
      options: question.options,
      language: unit.language,
      placeholder: typed ? "Cümleyi yaz" : undefined,
      check: async (value) => {
        answers[question.id] = value;
        return api(`units/${unitId}/answer/`, { question: question.id, answer: value });
      },
    }));
  });

  const result = el("div");
  let examData = null;
  steps.push(speakingStep(async () => {
    examData = await api(`units/${unitId}/exam/`, { answers });
    unit.progress = examData.progress;
  }, () => examData, result));
  steps.push({ node: result, cta: "Üniteye dön", onShow: () => renderResult(result, examData) });
  return steps;
}

function speakingStep(submitExam, getExam, result) {
  const input = speechInput(unit.language);
  const answer = el("div", { "aria-live": "polite" });
  const send = button("Cevabımı gönder", async () => {
    input.stop();
    send.disabled = true;
    show(answer, el("p", { class: "loading" }, "Koç cevabını inceliyor"));
    try {
      const data = await api(`units/${unitId}/speaking/`, { text: input.value() });
      unit.progress = data.progress;
      celebratePoints(data.points);
      show(answer, data.notice ? el("p", { class: "muted" }, data.notice) : null, feedbackView(data.feedback, unit.language));
      refreshStep();
    } catch (error) {
      show(answer, el("p", { class: "form-error" }, error.message));
      send.disabled = false;
    }
  }, "button-quiet");
  let refreshStep = () => {};
  const speaking = unit.speaking;
  return {
    node: speaking
      ? el("div", { class: "q-step" },
          el("p", { class: "q-sub" }, `Konuşma görevi · en az ${unit.speaking_min_words} kelime`),
          el("h2", { class: "q-prompt", lang: unit.language }, speaking.prompt),
          unit.progress.speaking_completed ? el("p", { class: "muted" }, "Bu görevi daha önce tamamladın; istersen yeniden deneyebilirsin.") : null,
          input.node, send, answer)
      : el("p", {}, "Bu ünitede konuşma görevi yok."),
    cta: "Sınavı bitir",
    onShow: async (refresh) => {
      refreshStep = refresh;
      refresh();
      // Sınav puanı konuşma ekranı açılırken kaydedilir; böylece görev atlanmaz, puan da kaybolmaz.
      if (!getExam()) {
        try { await submitExam(); } catch (error) { show(result, el("p", { class: "form-error" }, error.message)); }
      }
    },
  };
}

function renderResult(node, data) {
  if (!data) return;
  const passed = data.score >= 80;
  celebratePoints(data.points);
  if (unit.progress.completed && data.points) confetti();
  show(node, el("div", { class: "lesson-done" },
    el("div", { class: `done-badge ${passed ? "" : "is-low"}`, "aria-hidden": "true" }, `%${data.score}`),
    el("h2", {}, unit.progress.completed ? "Ünite tamamlandı!" : passed ? "Sınavı geçtin" : "Biraz daha çalışalım"),
    el("p", {}, unit.progress.completed
      ? "Bir sonraki ünitenin kilidi açıldı."
      : passed
        ? "Üniteyi bitirmek için konuşma görevini tamamla."
        : "Geçmek için %80 gerekiyor. Kelimeleri tekrar edip sınavı yeniden çözebilirsin.")));
}

try {
  unit = await api(`units/${unitId}/`);
  overview();
} catch (error) {
  fail(root, error);
}
