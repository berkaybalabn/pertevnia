import { api, el, fail, show } from "./dom.js";

const root = document.getElementById("app");
const stat = (label, value, tone) =>
  el("div", { class: `stat tone-${tone}` }, el("dt", {}, label), el("dd", {}, value));

try {
  const data = await api(`overview/?language=${root.dataset.language}`);
  const next = data.units.find((u) => u.unlocked && !u.completed && u.level === data.level)
    ?? data.units.find((u) => u.unlocked && !u.completed);
  show(root,
    data.placement_done ? null : el("div", { class: "callout tone-lavender" },
      el("p", {}, "Bu dilde henüz seviyeni ölçmedik. Yaklaşık 10 dakikalık seviye testiyle başla."),
      el("a", { class: "button", href: "/seviye-testi/" }, "Seviye testine başla")),
    el("dl", { class: "stats" },
      stat("Seviye", data.level, "sky"),
      stat("Günlük seri", `${data.streak} gün`, "peach"),
      stat("Toplam puan", data.points, "butter"),
      stat("Tekrar bekleyen", `${data.due_words} kelime`, "mint")),
    data.exam_estimate ? el("p", { class: "muted" }, `Tahmini sınav karşılığı: ${data.exam_estimate}`) : null,
    el("h2", {}, "Sıradaki adımın"),
    next
      ? el("div", { class: "callout tone-mint" },
          el("p", {}, `${next.level}: ${next.title}`),
          el("a", { class: "button", href: `/uniteler/${next.id}/` }, "Üniteyi çalış"))
      : el("p", {}, "Açık ünitelerin hepsini bitirdin. Kelime tekrarı veya konuşma pratiği yapabilirsin."),
    el("p", { class: "quick-links" },
      el("a", { class: "button button-quiet", href: "/kelimeler/" }, "Kelime tekrarı"),
      el("a", { class: "button button-quiet", href: "/konusma/" }, "Konuşma pratiği")),
  );
} catch (error) {
  fail(root, error);
}
