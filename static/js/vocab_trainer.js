import { api, busy, button, celebratePoints, el, fail, show, tabs } from "./dom.js";
import { accentPicker, headword, listenButton, listenPair, wordCard, wordDetails } from "./components.js";

const root = document.getElementById("app");
const language = root.dataset.language;
const MASTERY = ["Yeni", "Öğreniliyor", "Pekiştirildi", "Ustalaşıldı"];

function listPanel() {
  const results = el("div", { class: "card-grid" });
  const search = el("input", { type: "search", placeholder: "Kelime veya Türkçe karşılık", "aria-label": "Ara" });
  const option = (value, label) => el("option", { value }, label);
  const level = el("select", { "aria-label": "Seviye" }, option("", "Tüm seviyeler"), ["A1", "A2", "B1", "B2", "C1"].map((l) => option(l, l)));
  const unit = el("select", { "aria-label": "Ünite" }, option("", "Tüm üniteler"));
  const status = el("select", { "aria-label": "Öğrenme durumu" },
    option("", "Tüm durumlar"), option("new", "Hiç çalışılmadı"), MASTERY.map((label, i) => option(String(i), label)));
  const sort = el("select", { "aria-label": "Sıralama" }, option("alpha", "Alfabetik"), option("mastery", "Öğrenme durumuna göre"));

  api(`overview/?language=${language}`).then((data) =>
    unit.append(...data.units.map((u) => option(String(u.id), `${u.level}: ${u.title}`))));

  let latest = 0;
  const load = async () => {
    const request = ++latest;
    const query = new URLSearchParams({ language, q: search.value, level: level.value, unit: unit.value, status: status.value });
    try {
      const { words } = await api(`vocab/?${query}`);
      if (request !== latest) return;
      if (sort.value === "mastery") words.sort((a, b) => (a.mastery ?? -1) - (b.mastery ?? -1));
      show(results, words.length
        ? words.map((word, i) => {
            const card = wordCard(word, i);
            card.append(el("p", { class: "muted" }, word.mastery === null ? "Hiç çalışılmadı" : MASTERY[word.mastery]));
            return card;
          })
        : el("p", {}, "Bu filtreye uyan kelime yok."));
    } catch (error) {
      fail(results, error);
    }
  };
  let timer;
  search.addEventListener("input", () => { clearTimeout(timer); timer = setTimeout(load, 250); });
  [level, unit, status, sort].forEach((control) => control.addEventListener("change", load));
  load();
  return el("div", {},
    el("div", { class: "filters" }, search, level, unit, status, sort, language === "en" ? accentPicker() : null),
    results);
}

/** Tekrar kuyruğunu sırayla gösterir. render(kart, ilerle) bir düğüm döner. */
function session(render) {
  const box = el("div", { class: "trainer" });
  const run = async () => {
    show(box, el("p", { class: "loading" }, "Kartlar hazırlanıyor"));
    try {
      const { cards } = await api(`vocab/review/?language=${language}`);
      if (!cards.length) {
        show(box, el("p", { class: "callout tone-mint" }, "Şu an tekrar edilecek kelime yok. Daha sonra yine bak."));
        return;
      }
      let index = 0;
      const next = () => {
        if (index >= cards.length) {
          show(box, el("p", { class: "callout tone-mint" }, `${cards.length} kelimelik turu bitirdin.`), button("Yeni tur", run));
          return;
        }
        const card = cards[index++];
        show(box, el("p", { class: "muted" }, `${index} / ${cards.length}`), render(card, next));
        box.querySelector("input")?.focus();
      };
      next();
    } catch (error) {
      fail(box, error);
    }
  };
  run();
  return box;
}

function flashcard(word, next) {
  const front = el("div", { class: "face front tone-lavender" },
    el("p", { class: "word", lang: language }, headword(word)),
    listenButton(headword(word), language));
  const back = el("div", { class: "face back tone-sky" },
    el("p", { class: "word-meta" }, el("span", { class: "pos", lang: language }, word.part_of_speech)),
    wordDetails(word));
  const card = el("div", { class: "flip" }, front, back);
  back.inert = true;

  const rate = (rating) => (event) => busy(event.target, async () => {
    const data = await api(`vocab/${word.id}/rate/`, { rating });
    celebratePoints(data.points);
    next();
  });
  const ratings = el("div", { class: "ratings", hidden: true },
    button("Tekrar et", rate("again"), "button-quiet"),
    button("Zor", rate("hard"), "button-quiet"),
    button("Biliyorum", rate("known")));
  const reveal = button("Kartı çevir", () => {
    card.classList.add("is-flipped");
    front.inert = true;
    back.inert = false;
    reveal.hidden = true;
    ratings.hidden = false;
  });
  return el("div", {}, card, reveal, ratings);
}

function typing(mode) {
  return (word, next) => {
    const input = el("input", { type: "text", class: "answer", autocomplete: "off", autocapitalize: "off", spellcheck: "false", "aria-label": "Kelime", lang: language });
    const result = el("div", { "aria-live": "polite" });
    const check = button("Kontrol et", () => {
      if (!input.value.trim()) return;
      busy(check, async () => {
        const data = await api(`vocab/${word.id}/type/`, { answer: input.value });
        celebratePoints(data.points);
        input.disabled = true;
        check.hidden = true;
        const proceed = button("Sıradaki", next);
        show(result,
          el("p", { class: `score tone-${data.correct ? "mint" : "peach"}` }, data.correct ? "Doğru" : `Doğrusu: ${headword(word)}`),
          proceed);
        proceed.focus();
      });
    });
    input.addEventListener("keydown", (event) => event.key === "Enter" && check.click());
    const clue = mode === "listen"
      ? el("div", {}, el("p", {}, "Duyduğun kelimeyi yaz."), listenPair(headword(word), language))
      : el("p", { class: "prompt", lang: language }, word.definition);
    return el("div", {}, clue, input, check, result);
  };
}

show(root, tabs([
  ["Sözlük", listPanel],
  ["Flashcard", () => session(flashcard)],
  ["Tanımdan yaz", () => session(typing("definition"))],
  ["Dinle ve yaz", () => session(typing("listen"))],
]).node);
