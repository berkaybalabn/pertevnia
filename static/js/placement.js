import { api, busy, button, celebratePoints, confetti, el, fail, show, tabs } from "./dom.js";
import { questionBlock } from "./components.js";

const root = document.getElementById("app");
const language = root.dataset.language;

function placementPanel() {
  const box = el("div");

  const render = (data) => {
    if (data.finished) {
      confetti();
      show(box,
        el("div", { class: "callout tone-mint result" },
          el("p", { class: "big" }, data.level),
          el("p", {}, `Doğru oranı %${data.score}. ${data.exam_estimate ? `Tahmini karşılığı: ${data.exam_estimate}.` : ""}`),
          el("a", { class: "button", href: "/uniteler/" }, "Ünitelerime git")));
      return;
    }
    const block = questionBlock(data.question, language);
    const next = button("Cevapla", () => busy(next, async () => {
      render(await api(`placement/${data.attempt}/answer/`, { question: block.id, answer: block.value() }));
    }));
    show(box,
      el("progress", { max: data.total, value: data.step - 1, "aria-label": "Test ilerlemesi" }),
      el("p", { class: "muted" }, `Soru ${data.step} / ${data.total}`),
      block.node, next,
      el("p", { class: "muted" }, "Bilmiyorsan boş bırakıp ilerleyebilirsin."));
  };

  const start = button("Teste başla", () => busy(start, async () => render(await api("placement/start/", { language }))));
  show(box,
    el("p", { class: "lead" }, "14 soru sürer. Cevaplarına göre zorlaşır veya kolaylaşır; okuma, yazma ve kısa bir konuşma sorusu da var."),
    start);
  return box;
}

function checkpointPanel() {
  const box = el("div");
  const start = button("Checkpoint sınavını başlat", () => busy(start, async () => {
    const data = await api("checkpoint/start/", { language });
    const blocks = data.questions.map((q, i) => questionBlock(q, language, i + 1));
    const submit = button("Sınavı bitir", () => busy(submit, async () => {
      const answers = Object.fromEntries(blocks.map((b) => [b.id, b.value()]));
      const result = await api(`checkpoint/${data.attempt}/submit/`, { answers });
      result.results.forEach((r) => blocks.find((b) => b.id === r.id)?.mark(r));
      submit.replaceWith(el("div", { class: `callout tone-${result.passed ? "mint" : "peach"}` },
        el("p", { class: "big" }, `%${result.score}`),
        el("p", {}, result.passed
          ? `Geçtin. Yeni seviyen ${result.level}.`
          : `Geçmek için %${data.pass_score} gerekiyor. Üniteyi çalışıp tekrar deneyebilirsin.`)));
      celebratePoints(result.points);
      if (result.passed) confetti();
    }));
    show(box, el("h2", {}, `${data.level} checkpoint sınavı`), blocks.map((b) => b.node), submit);
  }));
  show(box,
    el("p", { class: "lead" }, "Bulunduğun seviyeyi ünite çalışmadan geçmek için: %85 ve üzeri alırsan üst seviye açılır. Günde en fazla 3 deneme."),
    start);
  return box;
}

try {
  show(root, tabs([["Seviye testi", placementPanel], ["Seviye atlama", checkpointPanel]]).node);
} catch (error) {
  fail(root, error);
}
