import { api, el, fail, show, tabs } from "./dom.js";

const root = document.getElementById("app");

function board(data) {
  if (!data.top.length) return el("p", {}, "Henüz puan kazanan yok. İlk sen ol.");
  const row = (entry) => el("tr", { class: entry.me ? "is-me" : null },
    el("td", {}, entry.rank), el("td", {}, entry.username), el("td", {}, entry.points));
  const outside = data.me && !data.top.some((e) => e.me) ? row(data.me) : null;
  return el("table", { class: "board" },
    el("thead", {}, el("tr", {}, el("th", {}, "Sıra"), el("th", {}, "Kullanıcı"), el("th", {}, "Puan"))),
    el("tbody", {}, data.top.map(row), outside));
}

try {
  const data = await api("leaderboard/");
  show(root, tabs([["Bu hafta", () => board(data.week)], ["Tüm zamanlar", () => board(data.all_time)]]).node);
} catch (error) {
  fail(root, error);
}
