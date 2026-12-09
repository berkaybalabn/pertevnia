/** Küçük DOM yardımcıları. Veriler her zaman metin olarak eklenir, HTML olarak değil. */
export function el(tag, props = {}, ...children) {
  const node = document.createElement(tag);
  for (const [key, value] of Object.entries(props)) {
    if (value === undefined || value === null || value === false) continue;
    if (key.startsWith("on")) node.addEventListener(key.slice(2), value);
    else if (key === "class") node.className = value;
    else node.setAttribute(key, value === true ? "" : value);
  }
  node.append(...children.flat(Infinity).filter((child) => child !== null && child !== undefined && child !== false));
  return node;
}

export const button = (label, onclick, extra = "") =>
  el("button", { type: "button", class: `button ${extra}`.trim(), onclick }, label);

const csrf = () => document.cookie.match(/(?:^|; )csrftoken=([^;]+)/)?.[1] ?? "";

export async function api(path, data) {
  const options = data === undefined
    ? {}
    : {
        method: "POST",
        headers: { "Content-Type": "application/json", "X-CSRFToken": csrf() },
        body: JSON.stringify(data),
      };
  let response;
  try {
    response = await fetch(`/api/${path}`, options);
  } catch {
    throw new Error("Bağlantı kurulamadı. İnternetini kontrol et.");
  }
  if (response.status === 401) {
    location.href = "/hesap/giris/";
  }
  const payload = await response.json().catch(() => ({}));
  if (!response.ok) throw new Error(payload.error || "Bir şeyler ters gitti. Sayfayı yenileyip tekrar dene.");
  return payload;
}

export function toast(message, tone = "mint") {
  const node = el("div", { class: `toast tone-${tone}`, role: "status" }, message);
  document.body.append(node);
  setTimeout(() => node.remove(), 3500);
}

export const celebratePoints = (points) => points && toast(`+${points} puan`, "butter");

export function confetti() {
  const layer = el("div", { class: "confetti", "aria-hidden": "true" });
  for (let i = 0; i < 40; i++) {
    layer.append(el("i", { style: `left:${Math.random() * 100}%;animation-delay:${Math.random() * 0.5}s` }));
  }
  document.body.append(layer);
  setTimeout(() => layer.remove(), 2600);
}

/** Düğmeyi işlem bitene dek kilitler; hatayı bildirim olarak gösterir. */
export async function busy(control, task) {
  control.disabled = true;
  control.classList.add("is-busy");
  try {
    return await task();
  } catch (error) {
    toast(error.message, "peach");
  } finally {
    control.disabled = false;
    control.classList.remove("is-busy");
  }
}

export function show(root, ...children) {
  root.replaceChildren(...children.flat(Infinity).filter(Boolean));
}

export function fail(root, error) {
  show(root, el("p", { class: "form-error" }, error.message));
}

export function tabs(entries) {
  const body = el("div", { class: "tab-body" });
  const bar = el("div", { class: "tabs", role: "tablist" });
  const select = (index) => {
    [...bar.children].forEach((tab, i) => tab.setAttribute("aria-selected", String(i === index)));
    show(body, entries[index][1]());
  };
  entries.forEach(([label], index) =>
    bar.append(el("button", { type: "button", role: "tab", onclick: () => select(index) }, label)),
  );
  select(0);
  return { node: el("div", {}, bar, body), select };
}
