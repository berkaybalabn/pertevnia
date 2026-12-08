export const canSpeak = "speechSynthesis" in window;

const Recognition = window.SpeechRecognition || window.webkitSpeechRecognition;
export const canListen = Boolean(Recognition);

export function accent() {
  try { return localStorage.getItem("accent") === "en-US" ? "en-US" : "en-GB"; } catch { return "en-GB"; }
}

export const voiceFor = (language) => (language === "de" ? "de-DE" : accent());

/** Mikrofonu dinler; tanınan metni parça parça verir. Durdurmak için dönen nesnenin stop() işlevi. */
export function listen(language, { onText, onEnd, onError }) {
  const recognition = new Recognition();
  recognition.lang = voiceFor(language);
  recognition.continuous = true;
  recognition.interimResults = false;
  recognition.onresult = (event) => {
    for (let i = event.resultIndex; i < event.results.length; i++) {
      if (event.results[i].isFinal) onText(event.results[i][0].transcript.trim());
    }
  };
  recognition.onerror = (event) => onError?.(event.error);
  recognition.onend = () => onEnd?.();
  recognition.start();
  return recognition;
}

// macOS'un şaka ve robot sesleri: hiçbir zaman kullanılmaz.
const NOVELTY = /^(albert|bad news|bahh|bells|boing|bubbles|cellos|deranged|fred|good news|hysterical|jester|junior|kathy|organ|pipe organ|ralph|superstar|trinoids|whisper|wobble|zarvox)\b/i;
// Yapay tınlayan Eloquence sesleri: yalnızca başka seçenek yoksa.
const ROBOTIC = /^(eddy|flo|grandma|grandpa|reed|rocko|sandy|shelley)\b/i;
// Bilinen düzgün sesler, tercih sırasıyla. Google'ın ağ sesleri, cihazın küçük boy seslerinden daha doğaldır.
const PREFERRED = {
  "en-GB": [/google uk english female/i, /google uk english/i, /sonia|libby|ryan/i, /^serena/i, /^kate/i, /^daniel/i],
  "en-US": [/google us english/i, /aria|jenny|guy/i, /^ava/i, /^samantha/i],
  "de-DE": [/google deutsch/i, /katja|conrad/i, /^petra/i, /^markus/i, /^anna/i],
};

const normalize = (lang) => lang.replace("_", "-").toLowerCase();

function score(voice, lang) {
  const preferred = PREFERRED[lang] ?? [];
  const rank = preferred.findIndex((pattern) => pattern.test(voice.name));
  let points = rank === -1 ? 0 : 100 - rank;
  if (normalize(voice.lang) === lang.toLowerCase()) points += 200; // aksan, isimden önemli
  if (/premium|enhanced|natural|neural|geliştirilmiş/i.test(voice.name)) points += 150; // yüksek kaliteli ses her şeyden iyi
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

// Nokta içeren kısaltmalar cümle sonu sayılmaz; "am 3. Mai" gibi sıra sayıları da.
const ABBREVIATION = /(?:\b(?:Mr|Mrs|Ms|Dr|Prof|St|Hr|Fr|Nr|ca|bzw|usw|etc|e\.g|i\.e|[A-Za-z])|\d)\.$/;
const MAX_CHUNK = 180;

/** Metni cümle cümle böler. Uzun tek parça, motorun kelime yutmasına ve yarıda kesmesine yol açar. */
export function splitSentences(text) {
  const sentences = [];
  let pending = "";
  for (const part of text.trim().split(/(?<=[.!?…]["“”’»)]?)\s+(?![a-zäöüß])/)) {
    pending = pending ? `${pending} ${part}` : part;
    if (ABBREVIATION.test(part)) continue;
    sentences.push(pending);
    pending = "";
  }
  if (pending) sentences.push(pending);
  // Çok uzun cümleler virgül, noktalı virgül veya tire yerinden ikiye ayrılır.
  return sentences.flatMap((sentence) =>
    sentence.length > MAX_CHUNK ? sentence.split(/(?<=[,;:—–])\s+/).reduce(joinShort, []) : [sentence]);
}

function joinShort(chunks, part) {
  const last = chunks[chunks.length - 1];
  if (last && last.length + part.length < MAX_CHUNK) chunks[chunks.length - 1] = `${last} ${part}`;
  else chunks.push(part);
  return chunks;
}

let current = null; // Referans tutulmazsa Chrome nesneyi silip bitiş olayını yutabiliyor.
let latestRequest = 0;
let cancelledAt = -Infinity;
const SETTLE_MS = 200;
const PAUSE_MS = 320; // cümleler arası nefes
export const NORMAL_RATE = 0.88;
export const SLOW_RATE = 0.7;

export async function speak(text, lang, { rate = NORMAL_RATE, onEnd, onMissingVoice } = {}) {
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

  const queue = splitSentences(text);
  const next = () => {
    const sentence = queue.shift();
    if (sentence === undefined || request !== latestRequest) {
      onEnd?.();
      return;
    }
    current = new SpeechSynthesisUtterance(sentence);
    current.voice = voice;
    current.lang = voice.lang;
    current.rate = rate;
    // Motor konuşmayı hiç başlatmazsa düğme animasyonda takılı kalmasın.
    const watchdog = setTimeout(() => onEnd?.(), 4000);
    current.onstart = () => clearTimeout(watchdog);
    current.onend = () => {
      clearTimeout(watchdog);
      setTimeout(next, queue.length ? PAUSE_MS : 0);
    };
    current.onerror = () => {
      clearTimeout(watchdog);
      onEnd?.();
    };
    speechSynthesis.resume(); // duraklatılmış kalan motoru uyandırır
    speechSynthesis.speak(current);
  };
  next();
}
