import { canSpeak, speak } from "./speech.js";

const root = document.documentElement;

if (canSpeak) {
  document.querySelectorAll("[data-speak]").forEach((button) => {
    button.hidden = false;
    button.addEventListener("click", () => {
      button.classList.add("is-speaking");
      speak(button.dataset.speak, button.dataset.lang, {
        onEnd: () => button.classList.remove("is-speaking"),
        onMissingVoice: () => {
          button.textContent = "Bu dil için ses yok";
          setTimeout(() => (button.textContent = "Dinle"), 3000);
        },
      });
    });
  });
}

document.querySelector("[data-theme-toggle]")?.addEventListener("click", () => {
  const dark = root.dataset.theme
    ? root.dataset.theme === "dark"
    : matchMedia("(prefers-color-scheme: dark)").matches;
  root.dataset.theme = dark ? "light" : "dark";
  try { localStorage.setItem("theme", root.dataset.theme); } catch (e) { /* gizli pencere */ }
});

const deck = document.querySelector("[data-deck]");
if (deck) {
  const cards = [...deck.querySelectorAll(".word-card")];
  let index = 0;
  const next = () => {
    cards[index].classList.remove("is-active");
    cards[index].classList.add("is-leaving");
    const leaving = cards[index];
    setTimeout(() => leaving.classList.remove("is-leaving"), 600);
    index = (index + 1) % cards.length;
    cards[index].classList.add("is-active");
  };
  deck.querySelector("[data-deck-next]").addEventListener("click", next);
  // Hareket azaltma açıksa veya kullanıcı karta bakıyorsa kendiliğinden değişmez.
  if (!matchMedia("(prefers-reduced-motion: reduce)").matches) {
    setInterval(() => {
      if (!deck.matches(":hover, :focus-within")) next();
    }, 4500);
  }
}
