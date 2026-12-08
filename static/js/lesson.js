/** Busuu/Duolingo tarzı tek ekranlı ders oynatıcısı. */
import { button, el, show } from "./dom.js";
import { listenPair } from "./components.js";

const shuffle = (items) => {
  const copy = [...items];
  for (let i = copy.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [copy[i], copy[j]] = [copy[j], copy[i]];
  }
  return copy;
};
export { shuffle };

/**
 * steps: [{ node, check?, ready?, cta?, onShow? }]
 * check(): Promise<{ correct, answer?, explanation? }> — varsa önce "Kontrol et" gösterilir.
 */
export function playLesson(root, { title, steps, onFinish, onExit }) {
  let index = -1;
  let checked = null;

  const bar = el("div", { class: "lesson-progress", role: "progressbar", "aria-label": "Ders ilerlemesi", "aria-valuemin": 0, "aria-valuemax": 100 },
    el("span"));
  const exit = el("button", { type: "button", class: "lesson-exit", "aria-label": "Dersten çık" }, "×");
  exit.addEventListener("click", () => leave());
  const stage = el("div", { class: "lesson-stage", "aria-live": "polite" });
  const sheet = el("div", { class: "lesson-sheet", hidden: true, role: "status" });
  const action = button("Devam", () => advance(), "lesson-action");
  const footer = el("div", { class: "lesson-footer" }, sheet, el("div", { class: "lesson-footer-inner" }, action));
  const shell = el("section", { class: "lesson", "aria-label": title },
    el("header", { class: "lesson-top" }, exit, bar), stage, footer);

  document.body.classList.add("in-lesson");
  show(root, shell);
  window.scrollTo({ top: 0 });

  const step = () => steps[index];

  function refresh() {
    const current = step();
    if (checked) {
      action.textContent = "Devam";
      action.disabled = false;
    } else if (current.check) {
      action.textContent = "Kontrol et";
      action.disabled = !(current.ready?.() ?? true);
    } else {
      action.textContent = current.cta ?? "Devam";
      action.disabled = !(current.ready?.() ?? true);
    }
  }

  function go(next) {
    index = next;
    checked = null;
    sheet.hidden = true;
    sheet.className = "lesson-sheet";
    const percent = Math.round((index / steps.length) * 100);
    bar.firstChild.style.width = `${percent}%`;
    bar.setAttribute("aria-valuenow", percent);
    const node = el("div", { class: "lesson-step" }, step().node);
    show(stage, node);
    step().onShow?.(refresh);
    refresh();
    window.scrollTo({ top: 0, behavior: "smooth" });
    node.querySelector("input, button.choice, textarea")?.focus({ preventScroll: true });
  }

  async function advance() {
    const current = step();
    if (current.check && !checked) {
      action.disabled = true;
      try {
        checked = await current.check();
      } catch (error) {
        refresh();
        showSheet({ correct: false, message: error.message });
        checked = null;
        return;
      }
      showSheet(checked);
      refresh();
      return;
    }
    if (index + 1 < steps.length) {
      go(index + 1);
    } else {
      bar.firstChild.style.width = "100%";
      await onFinish?.();
    }
  }

  function showSheet(result) {
    const lines = [];
    if (result.message) lines.push(el("p", {}, result.message));
    else {
      lines.push(el("strong", {}, result.correct ? pick(["Harika!", "Doğru!", "Çok iyi!"]) : "Doğru cevap:"));
      if (!result.correct && result.answer) lines.push(el("p", { class: "sheet-answer" }, result.answer));
      if (result.explanation) lines.push(el("p", {}, result.explanation));
    }
    sheet.className = `lesson-sheet ${result.correct ? "is-right" : "is-wrong"}`;
    show(sheet, lines);
    sheet.hidden = false;
  }

  function leave() {
    document.removeEventListener("keydown", onKey);
    document.body.classList.remove("in-lesson");
    onExit?.();
  }

  function onKey(event) {
    if (event.key !== "Enter" || event.shiftKey || action.disabled) return;
    if (event.target.matches("textarea, button")) return;
    event.preventDefault();
    action.click();
  }
  document.addEventListener("keydown", onKey);

  go(0);
  return { leave, refresh, replaceSteps: (more) => steps.push(...more) };
}

const pick = (items) => items[Math.floor(Math.random() * items.length)];

/** Çoktan seçmeli ya da yazmalı soru adımı. check(value) bir sonuç döner. */
export function questionStep({ prompt, sub, audio, options = [], language, check, placeholder }) {
  let value = "";
  let onChange = () => {};
  let body;
  if (options.length) {
    const choices = options.map((option) => {
      const node = el("button", { type: "button", class: "choice", lang: language }, option);
      node.addEventListener("click", () => {
        choices.forEach((c) => c.classList.toggle("is-picked", c === node));
        value = option;
        onChange();
      });
      return node;
    });
    body = el("div", { class: "choices" }, choices);
  } else {
    const input = el("input", { type: "text", class: "answer", autocomplete: "off", autocapitalize: "off", spellcheck: "false", lang: language, placeholder: placeholder ?? "Cevabını yaz", "aria-label": "Cevabın" });
    input.addEventListener("input", () => { value = input.value.trim(); onChange(); });
    body = input;
  }
  const node = el("div", { class: "q-step" },
    sub ? el("p", { class: "q-sub" }, sub) : null,
    el("h2", { class: "q-prompt" }, prompt),
    audio ? listenPair(audio, language) : null,
    body);
  return {
    node,
    ready: () => Boolean(value),
    onShow: (refresh) => { onChange = refresh; },
    check: async () => {
      const result = await check(value);
      node.querySelectorAll(".choice, input").forEach((c) => { c.disabled = true; });
      node.querySelectorAll(".choice").forEach((c) => {
        if (c.textContent === value) c.classList.add(result.correct ? "is-right" : "is-wrong");
        if (!result.correct && c.textContent === result.answer) c.classList.add("is-answer");
      });
      return result;
    },
    value: () => value,
  };
}
