export const canSpeak = "speechSynthesis" in window;

// macOS'un şaka ve robot sesleri: hiçbir zaman kullanılmaz.
const NOVELTY = /^(albert|bad news|bahh|bells|boing|bubbles|cellos|deranged|fred|good news|hysterical|jester|junior|kathy|organ|pipe organ|ralph|superstar|trinoids|whisper|wobble|zarvox)\b/i;
// Yapay tınlayan Eloquence sesleri: yalnızca başka seçenek yoksa.
const ROBOTIC = /^(eddy|flo|grandma|grandpa|reed|rocko|sandy|shelley)\b/i;
// Bilinen düzgün sesler, tercih sırasıyla. Cihazdaki sesler ağ üzerindekilerden önce gelir.
const PREFERRED = {
  "en-GB": [/^daniel/i, /^kate/i, /^serena/i, /sonia|libby|ryan/i, /google uk english/i],
  "en-US": [/^samantha/i, /^ava/i, /aria|jenny|guy/i, /google us english/i],
  "de-DE": [/^anna/i, /^petra/i, /^markus/i, /katja|conrad/i, /google deutsch/i],
};

const normalize = (lang) => lang.replace("_", "-").toLowerCase();

function score(voice, lang) {
  const preferred = PREFERRED[lang] ?? [];
  const rank = preferred.findIndex((pattern) => pattern.test(voice.name));
  let points = rank === -1 ? 0 : 100 - rank;
  if (normalize(voice.lang) === lang.toLowerCase()) points += 200; // aksan, isimden önemli
  if (/premium|enhanced|natural|neural|geliştirilmiş/i.test(voice.name)) points += 50;
  if (ROBOTIC.test(voice.name)) points -= 500;
  if (voice.localService) points += 1;
  return points;
}

/** İstenen dile ait en iyi sesi döner; o dilde ses yoksa null. Başka dile asla düşmez. */
export function pickVoice(voices, lang) {
  const prefix = lang.slice(0, 2).toLowerCase();
  const candidates = voices.filter(
    (voice) => normalize(voice.lang).startsWith(prefix) && !NOVELTY.test(voice.name),
  );
  return candidates.sort((a, b) => score(b, lang) - score(a, lang))[0] ?? null;
}

// Ses listesi tarayıcıda sonradan yüklenir; boşken okutmak sistem sesine (Türkçe) düşer.
function loadVoices() {
  const ready = speechSynthesis.getVoices();
  if (ready.length) return Promise.resolve(ready);
  return new Promise((resolve) => {
    const done = () => {
      clearTimeout(timer);
      speechSynthesis.removeEventListener("voiceschanged", done);
      resolve(speechSynthesis.getVoices());
    };
    const timer = setTimeout(done, 2000);
    speechSynthesis.addEventListener("voiceschanged", done);
  });
}

if (canSpeak) loadVoices();

let current = null; // Referans tutulmazsa Chrome nesneyi silip bitiş olayını yutabiliyor.
let latestRequest = 0;
let cancelledAt = -Infinity;
const SETTLE_MS = 200;

export async function speak(text, lang, { rate = 0.92, onEnd, onMissingVoice } = {}) {
  if (!canSpeak) return;
  const request = ++latestRequest;
  if (speechSynthesis.speaking || speechSynthesis.pending) {
    speechSynthesis.cancel();
    cancelledAt = performance.now();
  }

  // Liste hazırsa beklemeden okunur: iOS sesi yalnızca tıklama anında başlatır.
  let voices = speechSynthesis.getVoices();
  if (!voices.length) voices = await loadVoices();
  // Chrome, cancel() hemen ardından gelen konuşmayı yutabiliyor.
  const settle = SETTLE_MS - (performance.now() - cancelledAt);
  if (settle > 0) await new Promise((resolve) => setTimeout(resolve, settle));
  if (request !== latestRequest) {
    onEnd?.();
    return;
  }

  const voice = pickVoice(voices, lang);
  if (!voice) {
    onEnd?.();
    onMissingVoice?.();
    return;
  }
  current = new SpeechSynthesisUtterance(text);
  current.voice = voice;
  current.lang = voice.lang;
  current.rate = rate;
  // Motor konuşmayı hiç başlatmazsa düğme animasyonda takılı kalmasın.
  const watchdog = setTimeout(() => onEnd?.(), 4000);
  current.onstart = () => clearTimeout(watchdog);
  current.onend = current.onerror = () => {
    clearTimeout(watchdog);
    onEnd?.();
  };
  speechSynthesis.resume(); // duraklatılmış kalan motoru uyandırır
  speechSynthesis.speak(current);
}
