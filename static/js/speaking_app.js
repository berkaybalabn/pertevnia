import { api, busy, button, celebratePoints, el, fail, show, tabs } from "./dom.js";
import { accentPicker, feedbackView, listenButton, speechInput } from "./components.js";

const root = document.getElementById("app");
const language = root.dataset.language;

function coachPanel(options) {
  if (!options.prompts.length) return el("p", {}, "Bu seviyede henüz konuşma sorusu yok.");
  const select = el("select", { "aria-label": "Soru seç" },
    options.prompts.map((p) => el("option", { value: p.id }, p.prompt)));
  const prompt = el("p", { class: "callout tone-lavender prompt", lang: language });
  const sync = () => (prompt.textContent = options.prompts.find((p) => String(p.id) === select.value).prompt);
  select.addEventListener("change", sync);
  sync();

  const input = speechInput(language);
  const result = el("div", { "aria-live": "polite" });
  const send = button("Geri bildirim al", () => busy(send, async () => {
    input.stop();
    show(result, el("p", { class: "loading" }, "Koç cevabını inceliyor"));
    try {
      const data = await api("speaking/coach/", { prompt: Number(select.value), text: input.value() });
      show(result, feedbackView(data.feedback, language) ?? el("p", {}, "Geri bildirim alınamadı, tekrar dene."));
      celebratePoints(data.points);
    } catch (error) {
      show(result);
      throw error;
    }
  }));
  return el("div", {}, options.prompts.length > 1 ? select : null, prompt, input.node, send, result);
}

function dialoguePanel(options) {
  const box = el("div");
  const choose = () => show(box,
    el("p", {}, "Bir sahne seç; yapay zekâ karşındaki kişi olacak."),
    el("div", { class: "scenario-list" }, options.scenarios.map((s) => button(s.title, () => chat(s), "button-quiet"))));

  const chat = (scenario) => {
    let session = null;
    const log = el("div", { class: "chat", "aria-live": "polite" });
    const input = speechInput(language, "Mesajını yaz");
    const bubble = (who, ...content) => {
      const node = el("div", { class: `bubble ${who}` }, content);
      log.append(node);
      node.scrollIntoView({ behavior: "smooth", block: "nearest" });
      return node;
    };
    const send = button("Gönder", () => busy(send, async () => {
      input.stop();
      const text = input.value();
      if (!text) return;
      const mine = bubble("me", el("p", { lang: language }, text));
      const waiting = bubble("them", el("p", { class: "loading" }, "Yazıyor"));
      input.area.value = "";
      try {
        const data = await api("speaking/dialogue/", session ? { session, text } : { language, scenario: scenario.key, text });
        session = data.session;
        waiting.replaceChildren(el("p", { lang: language }, data.reply), listenButton(data.reply, language) ?? "");
        if (data.tip) {
          mine.append(el("p", { class: "tip" }, "İpucu: ", el("strong", { lang: language }, data.tip.corrected), ` ${data.tip.note_tr}`));
        }
        if (data.turns_left <= 0) {
          send.hidden = true;
          log.append(el("p", { class: "muted" }, "Diyalog tamamlandı."));
        }
      } catch (error) {
        waiting.remove();
        mine.remove();
        input.area.value = text;
        throw error;
      }
    }));
    show(box,
      el("p", {}, el("strong", {}, scenario.title), " ", button("Sahne değiştir", choose, "button-quiet")),
      el("p", { class: "muted" }, "Sohbeti sen başlat."), log, input.node, send);
  };
  choose();
  return box;
}

try {
  const options = await api(`speaking/?language=${language}`);
  show(root,
    el("p", { class: "muted" }, `Seviye ${options.level}. Yazdıkların Google Gemini'ye gönderilir; kişisel bilgi paylaşma.`),
    language === "en" ? accentPicker() : null,
    tabs([["Senaryo koçu", () => coachPanel(options)], ["Karşılıklı diyalog", () => dialoguePanel(options)]]).node);
} catch (error) {
  fail(root, error);
}
