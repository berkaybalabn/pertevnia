import { api, el, fail, show } from "./dom.js";
import { toneOf } from "./components.js";

const root = document.getElementById("app");

function unitItem(unit, index) {
  const state = unit.completed ? "Tamamlandı" : unit.unlocked ? "Açık" : "Kilitli";
  const content = [
    el("span", { class: "unit-level" }, String(unit.order)),
    el("span", { class: "unit-title" }, unit.checkpoint ? `${unit.title} (seviye sonu)` : unit.title),
    el("span", { class: "unit-state" }, state),
  ];
  return el("li", {}, unit.unlocked
    ? el("a", { class: `unit ${toneOf(index)}`, href: `/uniteler/${unit.id}/` }, content)
    : el("div", { class: "unit is-locked" }, content));
}

// Üniteleri seviyeye göre gruplar; her grubun başında kaç ünitenin bittiği yazar.
export function unitList(units) {
  if (!units.length) return el("p", {}, "Bu dilde henüz ünite yok.");
  const levels = [...new Set(units.map((unit) => unit.level))];
  return el("div", { class: "unit-groups" }, levels.map((level) => {
    const group = units.filter((unit) => unit.level === level);
    const done = group.filter((unit) => unit.completed).length;
    return el("section", { class: "unit-group" },
      el("h2", { class: "unit-group-title" }, level, el("small", {}, `${done} / ${group.length} tamamlandı`)),
      el("ol", { class: "unit-list" }, group.map(unitItem)));
  }));
}

if (location.pathname === "/uniteler/") {
  try {
    const data = await api(`overview/?language=${root.dataset.language}`);
    const upcoming = ["B2", "C1"].includes(data.level)
      ? el("p", { class: "notice" }, `${data.level} üniteleri yakında. Bu sırada alttaki ünitelerle tekrar yapabilirsin.`)
      : null;
    show(root, upcoming, unitList(data.units),
      el("p", {}, el("a", { href: "/seviye-testi/" }, "Üniteleri tek tek bitirmeden seviye atlamak için checkpoint sınavına gir")));
  } catch (error) {
    fail(root, error);
  }
}
