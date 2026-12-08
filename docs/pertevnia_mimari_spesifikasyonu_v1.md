# Pertevnia — Kişisel Dil Öğrenme Platformu (v1 Mimari & Uygulama Spesifikasyonu)

## 1. Proje Vizyonu ve Marka Kimliği
**Pertevnia** (*"Pertev"* — ışık, aydınlanma; *"-nia"* — akademi/diyar), **İngilizce (EN)** ve **Almanca (DE)** dillerinde günlük disiplinli çalışmayı sağlayan, piyasadaki oyunlaştırma gürültüsünden arındırılmış, **Cambridge Dictionary** derinliğinde sözlük altyapısına ve aktif konuşma pratiğine sahip kişisel bir web uygulamasıdır.

* **Sürüm Stratejisi:** Bu doküman **v1 (Günlük Çalışma Motoru)** kapsamını tanımlar. Veritabanı modelleri ve API yapısı, **v2'de eklenecek IELTS / Goethe Sınav Stüdyosu (Exam Lab)** modülüne göç (migration) kırmadan entegre olacak şekilde esnek tasarlanmıştır.
* **Maliyet Hedefi:** Sıfır sabit maliyet (Vercel Hobby + Supabase Free Tier + Tarayıcı yerleşik Web Speech API + Ücretsiz katman LLM API).

---

## 2. Teknoloji Yığını (Tech Stack)
* **Backend:** Python 3.11+, Django 5.x (JSON döndüren Django Views & geleneksel template rendering hibrit yapısı)
* **Frontend:** Saf HTML5, Modern CSS3 (CSS Variables, Grid/Flexbox, Responsive), Vanilla JavaScript (ES6+ Modüller) — *Harici JS framework'ü (React/Vue vb.) kesinlikle kullanılmayacaktır.*
* **Veritabanı:** Supabase (PostgreSQL)
* **Deployment & Statik Dosyalar:** Vercel (`@vercel/python` runtime) + `whitenoise`
* **Ses & Telaffuz (TTS/STT):** Tarayıcı yerleşik `window.speechSynthesis` (TTS) ve `window.SpeechRecognition` / `webkitSpeechRecognition` (STT)
* **AI Değerlendirme (Speaking & Yazılı Cevap Analizi):** Google Gemini API (Free Tier) veya Groq API (sunucu tarafında güvenli `.env` üzerinden)

---

## 3. Dizin Yapısı (Monorepo)
```text
pertevnia/
├── vercel.json                 # Vercel serverless yönlendirme ve build ayarları
├── requirements.txt            # Django, psycopg[binary], whitenoise, dj-database-url, requests, python-dotenv
├── manage.py
├── CLAUDE.md                   # Bu mimari doküman
├── config/                     # Django ana proje ayarları
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── core/                       # Ana uygulama (Üniteler, Sözlük, Okuma, Speaking, Sınavlar)
│   ├── management/
│   │   └── commands/
│   │       └── seed_curriculum.py  # Başlangıç müfredatı ve Cambridge kelime verisi yükleyici
│   ├── migrations/
│   ├── services/
│   │   ├── ai_coach.py         # Speaking geri bildirimi ve serbest cevap değerlendirme servisi
│   │   └── adaptive_test.py    # Adaptif seviye belirleme algoritması
│   ├── admin.py
│   ├── models.py
│   ├── views.py
│   └── urls.py
├── templates/                  # Django HTML şablonları
│   ├── base.html               # Pertevnia ortak navigasyon, dil seçici (EN/DE), tema ve ses yardımcıları
│   ├── dashboard.html          # Günlük çalışma özeti, aktif ünite ve streak takibi
│   ├── placement_test.html     # Adaptif Seviye Tespit ve Hızlı Seviye Atlama Sınavı ekranı
│   ├── unit_detail.html        # Hikayeleştirilmiş konu anlatımı + Cambridge kelime kartları + Ünite sınavı
│   ├── vocabulary_hub.html     # Tüm ünitelerin Cambridge sözlüğü + Flashcard / "Kendini Test Et" modu
│   ├── reading_hub.html        # Seviyeli okuma parçaları, tıklanabilir kelime çevirisi ve anlama soruları
│   └── speaking_lab.html       # Çift modlu Speaking (Senaryo Koçu + Karşılıklı Diyalog)
└── static/
    ├── css/
    │   └── main.css            # Pertevnia editoryal tasarım sistemi (Light/Dark mod destekli)
    └── js/
        ├── speech.js           # TTS (İngilizce UK/US & Almanca telaffuz) ve STT (Mikrofon) yöneticisi
        ├── unit_engine.js      # Ünite içi interaktif alıştırmalar ve geçiş sınavı akışı
        ├── vocab_trainer.js    # Flashcard, aralıklı tekrar (SRS) ve yazma/dinleme testleri
        └── speaking_app.js     # Gerçek zamanlı konuşma/sohbet arayüzü
```

---

## 4. Vercel + Supabase Kritik Altyapı Kuralları
Claude Code kurulum yaparken aşağıdaki serverless gereksinimlerini **kesinlikle** uygulamalıdır:

1. **Veritabanı Bağlantı Havuzu (Supabase):**
   * Vercel serverless fonksiyonları her istekte yeni bağlantı açtığı için Supabase'in **Transaction Pooler (Port 6543)** URL'si kullanılmalıdır.
   * `settings.py` içinde `dj_database_url` yapılandırmasında `conn_max_age=0` ve `disable_server_side_cursors=True` ayarlanmalıdır.
2. **Statik Dosya Yönetimi:**
   * `MIDDLEWARE` listesinde `SecurityMiddleware` hemen ardından `whitenoise.middleware.WhiteNoiseMiddleware` yer almalıdır.
   * `STATIC_ROOT = BASE_DIR / "staticfiles"` ve `STORAGES` ayarında `CompressedManifestStaticFilesStorage` kullanılmalıdır.
3. **`vercel.json` Yapılandırması:**
   * Tüm istekleri `config/wsgi.py` dosyasına yönlendiren `@vercel/python` yapılandırması oluşturulmalıdır.
4. **Ortam Değişkenleri (`.env`):**
   * `SECRET_KEY`, `DEBUG`, `DATABASE_URL`, `AI_API_KEY`, `AI_PROVIDER` (`gemini` veya `groq`), `ALLOWED_HOSTS=.vercel.app,localhost,127.0.0.1`

---

## 5. Veritabanı Şeması (`core/models.py`)
Hem v1 özelliklerini eksiksiz çalıştıracak hem de v2 IELTS/Goethe modülünü karşılayacak veri modelleri:

### 5.1. Kullanıcı Profili ve Dil İlerlemesi (`LanguageProfile`)
* `user`: ForeignKey (Django `User` — tek kullanıcı veya çoklu kullanıcı destekli)
* `language`: CharField (`'en'` | `'de'`)
* `current_level`: CharField (`'A1'`, `'A2'`, `'B1'`, `'B2'`, `'C1'`)
* `estimated_exam_score`: CharField (Örn: `"IELTS 5.5 - 6.0"` veya `"Goethe B1"`, nullable)
* `daily_goal_minutes`: IntegerField (Varsayılan: `15`)
* `streak_count`: IntegerField (Varsayılan: `0`)
* `last_studied_date`: DateField (nullable)

### 5.2. Ünite Yapısı (`Unit`)
* `language`: CharField (`'en'` | `'de'`)
* `level`: CharField (`'A1'`, `'A2'`, `'B1'`, `'B2'`, `'C1'`)
* `order`: IntegerField (Seviye içi sıra numarası)
* `title`: CharField (Örn: `"Kentsel Dönüşüm ve Mimari Hafıza"`)
* `theme_tag`: CharField (v2 sınav modülü eşleşmesi için konu etiketi)
* `story_content`: TextField (Abartısız, doğal diyalog veya kısa anlatı içine yedirilmiş konu anlatımı — Markdown/HTML destekli)
* `grammar_notes`: JSONField (Anlatımdaki dilbilgisi yapılarının sade özetleri ve formülleri)
* `is_checkpoint`: BooleanField (Seviye sonu atlama bloğu işareti)

### 5.3. Cambridge Seviyesinde Sözlük (`VocabularyItem`)
Basit çeviri yerine derinlikli sözlük kartı verisi:
* `unit`: ForeignKey (`Unit`, related_name=`'vocabularies'`)
* `language`: CharField (`'en'` | `'de'`)
* `word`: CharField (Kelime veya kalıp)
* `ipa`: CharField (Fonetik okunuş, örn: `/prɪˈsɪp.ɪ.təs/`)
* `part_of_speech`: CharField (Örn: `adjective`, `noun [C]`, `phrasal verb`, `der/die/das + Nomen`)
* `german_meta`: JSONField (Almanca için özel alan: `{"article": "der", "plural": "die Verträge", "auxiliary": "hat", "past_participle": "unterschrieben"}` — İngilizce için boş `{}`)
* `cefr_level`: CharField (`'A1'`..`'C1'`)
* `definition_target`: TextField (Hedef dilde Cambridge tarzı açık ve net tanım)
* `translation_tr`: CharField (Kısa, bağlamsal Türkçe karşılık)
* `examples`: JSONField (En az 2 doğal örnek cümle ve Türkçe çevirileri)
* `collocations`: JSONField (Eşdizimlilikler, örn: `["precipitous decline", "precipitous drop"]`)
* `usage_note`: TextField (Resmi/günlük kullanım farkı veya sık yapılan hata uyarısı)

### 5.4. Kelime Tekrar & Ustalaşma Takibi (`UserVocabProgress`)
* `user`: ForeignKey (`User`)
* `vocab`: ForeignKey (`VocabularyItem`)
* `mastery_level`: IntegerField (`0` = Yeni, `1` = Öğreniliyor, `2` = Pekiştirildi, `3` = Ustalaşıldı)
* `correct_count`: IntegerField (Varsayılan: `0`)
* `wrong_count`: IntegerField (Varsayılan: `0`)
* `next_review_at`: DateTimeField (Aralıklı tekrar zamanı)

### 5.5. Soru Havuzu (`Question` — v1 ve v2 Uyumlu)
* `unit`: ForeignKey (`Unit`, null=True, blank=True — Seviye tespit havuzu için null olabilir)
* `language`: CharField (`'en'` | `'de'`)
* `level`: CharField (`'A1'`..`'C1'`)
* `skill_type`: CharField (`'vocab'`, `'grammar'`, `'listening_dictation'`, `'reading_inference'`, `'speaking_prompt'`, `'exam_ielts_reading'` [v2 için ayrılmış])
* `prompt_text`: TextField (Soru metni veya konuşma yönergesi)
* `audio_script`: TextField (Dinleme/telaffuz sorularında Web Speech API'nin okuyacağı metin)
* `options`: JSONField (Çoktan seçmeli ise şıklar; açık uçlu veya konuşma ise `[]`)
* `correct_answer`: TextField (Doğru cevap veya AI değerlendirme kriteri)
* `explanation`: TextField (Cevap sonrası gösterilecek öğretici açıklama)

### 5.6. Okuma Parçaları (`ReadingPassage`)
* `language`: CharField (`'en'` | `'de'`)
* `level`: CharField (`'A1'`..`'C1'`)
* `unit`: ForeignKey (`Unit`, null=True, blank=True)
* `title`: CharField
* `content`: TextField (Paragraflar halinde metin)
* `estimated_minutes`: IntegerField
* `comprehension_questions`: JSONField (Metin sonu anlama soruları)

### 5.7. Kullanıcı İlerleme ve Speaking Geçmişi (`UserUnitProgress` & `SpeakingSession`)
* `UserUnitProgress`: `user`, `unit`, `story_read` (bool), `exam_score` (int), `speaking_completed` (bool), `is_completed` (bool — Kriter: `exam_score >= 80` ve `speaking_completed == True`).
* `SpeakingSession`: `user`, `language`, `level`, `mode` (`'coach'` | `'dialogue'`), `topic`, `transcript` (JSONField), `ai_feedback` (JSONField: gramer, kelime zenginliği, doğal alternatifler).

---

## 6. Çekirdek Modüller ve İş Mantığı

### 6.1. Profesyonel Adaptif Seviye Tespit & Hızlı Seviye Atlama Sınavı
* **Başlangıç Akışı:** Kullanıcı yeni bir dil (EN veya DE) seçtiğinde sistem ilk olarak seviye tespit sınavını önerir.
* **Adaptif Algoritma (`core/services/adaptive_test.py`):**
  1. Test **B1** seviyesinden başlar (toplam 12–15 adım).
  2. Kullanıcı arka arkaya 2 soruyu doğru yanıtladığında zorluk seviyesi bir üst basamağa (`B1 -> B2 -> C1`) çıkar; yanlış yaptığında bir alt basamağa (`B1 -> A2 -> A1`) iner.
  3. **Çok Boyutlu Ölçüm:** Sadece şık işaretleme değil; 1 adet kısa okuma çıkarımı, 1 adet dinleme/yazma (dictation) ve 1 adet mikro yazılı/sesli cevap içerir.
  4. **Sonuç:** Hesaplanan CEFR seviyesi `LanguageProfile.current_level` alanına kaydedilir ve o seviyeye kadar olan ünitelerin kilidi otomatik açılır.
* **Hızlı Seviye Atlama Sınavı:** Kullanıcı mevcut üniteleri tek tek bitirmeden bir üst seviyeye geçmek isterse, o seviyenin **Checkpoint Sınavı**na girer. **%85 ve üzeri** başarı sağladığında aradaki üniteler tamamlanmış sayılır ve üst seviye açılır.

### 6.2. Hikayeleştirilmiş Ünite ve Geçiş Sınavı Akışı
Her ünite 3 net aşamadan oluşur:
1. **Aşama 1 — Hikayeleştirilmiş Konu Anlatımı:** Konu, abartılı kurgulardan uzak, gerçek hayatın içinden akıcı bir kısa öykü veya diyalog içinde sunulur. Hedef kelimeler metin içinde vurgulanır; tıklandığında yan panelde veya popover'da Cambridge kartı açılır ve telaffuzu dinlenebilir. Hemen altında gramer özeti yer alır.
2. **Aşama 2 — Ünite Vocabulary Kartları:** Üniteye ait kelimeler IPA okunuşu, hedef dilde tanımı, collocation'ları ve sesli telaffuzuyla incelenir.
3. **Aşama 3 — Ünite Geçiş Sınavı (Gatekeeper):**
   * Dinleme-anlama, bağlam içinde kelime doldurma, cümle kurma ve **en az 1 sesli konuşma/telaffuz** sorusu içerir.
   * **Geçme Kriteri:** Testten en az **%80 puan** almak + konuşma görevini tamamlamak. Kriter sağlandığında ünite tamamlanır ve bir sonraki ünitenin kilidi açılır.

### 6.3. Bağımsız Vocabulary Hub ve "Kendini Test Et" Modu
* Tüm ünitelerin kelimeleri seviyeye ve üniteye göre filtrelenebilir; alfabetik veya öğrenme durumuna göre aranabilir.
* **Kendini Test Et (Active Recall Modu):**
  * **Mod A (Flashcard):** Ön yüzde kelime + sesli telaffuz; arka yüzde Cambridge tanımı, collocation ve örnek cümle. Kullanıcı *"Tekrar Et"*, *"Zor"* veya *"Biliyorum"* seçerek aralıklı tekrar (`next_review_at`) zamanını günceller.
  * **Mod B (Yazarak & Dinleyerek Test):** Hedef dildeki Cambridge tanımını veya sesli telaffuzu verip kullanıcıdan doğru kelimeyi yazmasını isteyen aktif hatırlama testi.

### 6.4. Seviyeli Okuma Parçaları (`Reading Hub`)
* A1'den C1'e kadar seviyelenmiş okuma metinleri bulunur.
* **İnteraktif Okuma Deneyimi:** Okuma sırasında kullanıcı bilmediği herhangi bir kelimeye tıkladığında anında kelime anlamını ve telaffuzunu görür; tek tıkla kendi çalışma listesine (`UserVocabProgress`) ekleyebilir.
* Metin sonunda 3–5 adet çıkarım ve kelime bilgisi sorusu bulunur.

### 6.5. Çift Modlu Speaking Lab (`Speaking Stüdyosu`)
Seviyeye göre (A1–C1) uyarlanmış iki çalışma modu aynı ekranda sekme olarak sunulur:
1. **Mod 1 — Senaryo & Soru Koçu:** Sistem seviyeye uygun bir soru veya gerçek hayat senaryosu verir (ör. *B1: "Uzaktan çalışmanın verimliliğe etkisini değerlendir"*). Kullanıcı mikrofonla konuşur (`SpeechRecognition` metne döker; mikrofon yoksa yazılı giriş yapılabilir). AI koç cevabı analiz ederek:
   * Gramer ve kelime düzeltmelerini,
   * Cevabın daha doğal/akıcı (native-like) versiyonunu,
   * Kullanabileceği üst seviye kalıpları sunar.
2. **Mod 2 — Karşılıklı Diyalog Simülasyonu:** Seçilen rolde (ör. *Almanya'da ev kiralama görüşmesi* veya *İngilizce iş mülakatı*) yapay zeka ile karşılıklı sesli/yazılı sohbet ilerler. Yapay zeka her turda hem diyaloğu sürdürür hem de kullanıcının cümlesindeki kritik hatalar için küçük ipucu balonları gösterir.

---

## 7. Pertevnia Görsel Kimliği ve UI/UX İlkeleri
* **Tasarım Dili:** Sakin, dikkat dağıtmayan, yüksek okunabilirliğe sahip editoryal tasarım (Cambridge Dictionary ve akademik yayıncılık estetiği).
* **Renk Paleti (CSS Variables):**
  * *Açık Mod (Varsayılan):* Sıcak kağıt beyazı arka plan (`#FAF9F6`), derin gece laciverti ana vurgu (`#1B2A4A`), sıcak kehribar/altın ışık vurgusu (`#C68B2C`), koyu antrasit metin (`#1E2024`).
  * *Koyu Mod:* Derin arduvaz arka plan (`#12151C`), yumuşak krem metin (`#EAE6DF`), sıcak altın vurgu (`#E0A948`).
* **Tipografi:** Başlıklarda ve okuma metinlerinde karakterli bir serif font (ör. `Newsreader` veya `Lora`), arayüz kontrollerinde ve fonetik/gramer etiketlerinde yüksek okunabilirlikli sans-serif (`Inter` / `Plus Jakarta Sans`) ve IPA transkripsiyonları için monospace (`JetBrains Mono`).
* **Üst Navigasyon Barı:**
  * Sol: **Pertevnia** amblemi + Aktif Dil Değiştirici (`[ EN | DE ]` — tek tıkla İngilizce ve Almanca çalışma ortamları arasında geçiş).
  * Orta: `Panel` | `Üniteler` | `Vocabulary` | `Okuma` | `Speaking`
  * Sağ: Aktif Seviye Rozeti (ör. `EN • B1`) + `Seviye Sınavı` butonu + Tema (Açık/Koyu) geçişi.
* **Web Speech API (`static/js/speech.js`) Standartları:**
  * İngilizce için `en-GB` ve `en-US` aksan seçimi, Almanca için `de-DE` net telaffuz hızı (`rate: 0.92` varsayılan, `0.75` yavaş dinleme butonu).
  * `SpeechRecognition` desteklemeyen tarayıcılar için otomatik olarak metin giriş kutusuna geçiş (graceful fallback).

---

## 8. Uygulama Adımları (Claude Code Çalışma Planı)
Claude Code bu projeyi inşa ederken aşağıdaki sırayı takip etmelidir:

1. **İskelet ve Yapılandırma:** `pertevnia` kök dizini altında Django projesini (`config` ve `core`), `requirements.txt`, `vercel.json`, `whitenoise` ve Supabase `DATABASE_URL` ayarlarını oluştur.
2. **Veri Modelleri ve Migration:** Bölüm 5'teki tüm modelleri `core/models.py` içinde tanımla ve veritabanı tablolarını oluştur.
3. **Zengin Başlangıç Verisi (`seed_curriculum.py`):** Hem **İngilizce** hem **Almanca** için A1, A2 ve B1 seviyelerini kapsayan örnek hikayeleştirilmiş üniteler, her ünite için en az 8–10 adet **gerçek Cambridge kalitesinde** kelime kartı (IPA, hedef dil tanımı, collocation'lar, Almanca artikeller dahil), adaptif seviye tespit soru havuzu ve seviyeli okuma parçaları ekleyen yönetim komutunu yaz ve çalıştır.
4. **Backend API & Servisler:** Adaptif seviye tespit motorunu (`adaptive_test.py`), AI speaking/cevap koçunu (`ai_coach.py`) ve tüm JSON endpoint'lerini yaz.
5. **Frontend Şablonları ve CSS/JS:** `base.html`, `main.css` (Pertevnia renk paleti ve tipografisiyle) ve tüm modül ekranlarını harici framework kullanmadan, mobil ve masaüstü uyumlu şekilde geliştir.
6. **Doğrulama:** Lokal sunucuda İngilizce ve Almanca akışlarını (Seviye testi -> Ünite anlatımı -> Kelime kartı -> Telaffuz -> Ünite geçiş sınavı -> Vocabulary test modu -> Speaking koçu) uçtan uca test et.

---

## 9. Gelecek Sürüm Notu (v2 — Sınav Stüdyosu Hazırlığı)
v1 tamamlanıp günlük kullanım oturduktan sonra eklenecek **v2 Exam Lab** güncellemesi için ayrılan mimari kancalar:
* `Unit.theme_tag` ve `Question.skill_type` alanları üzerinden her ünitenin sonuna **"IELTS / Goethe Sınav Modu"** sekmesi bağlanacaktır.
* Bu sekmede Split-Screen Reading (Paraphrase + metin vurgulama), tek dinlemeli Listening simülasyonu, 4 kriterli (Band puanlı) Writing değerlendiricisi ve kronometreli Part 1–2–3 Speaking modülü yer alacaktır.