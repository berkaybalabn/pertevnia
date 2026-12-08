const root = document.documentElement;

document.querySelector("[data-theme-toggle]")?.addEventListener("click", () => {
  const dark = root.dataset.theme
    ? root.dataset.theme === "dark"
    : matchMedia("(prefers-color-scheme: dark)").matches;
  root.dataset.theme = dark ? "light" : "dark";
  try { localStorage.setItem("theme", root.dataset.theme); } catch (e) { /* gizli pencere */ }
});

// Karşılama sayfasındaki kelime destesi
const deck = document.querySelector("[data-deck]");
if (deck) {
  const { canSpeak, speak } = await import("./speech.js");
  if (canSpeak) {
    deck.querySelectorAll("[data-speak]").forEach((control) => {
      control.hidden = false;
      control.addEventListener("click", () => {
        control.classList.add("is-speaking");
        speak(control.dataset.speak, control.dataset.lang, {
          onEnd: () => control.classList.remove("is-speaking"),
          onMissingVoice: () => {
            control.textContent = "Bu dil için ses yok";
            setTimeout(() => (control.textContent = "Dinle"), 3000);
          },
        });
      });
    });
  }
  const cards = [...deck.querySelectorAll(".word-card")];
  let index = 0;
  const next = () => {
    const leaving = cards[index];
    leaving.classList.remove("is-active");
    leaving.classList.add("is-leaving");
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
