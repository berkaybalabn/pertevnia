# Pertevnia

Ana spesifikasyon: @docs/pertevnia_mimari_spesifikasyonu_v1.md

Aşağıdaki kararlar spesifikasyondan sonra alındı ve çelişki olursa geçerlidir.

## Kararlar
- E-posta + şifre ile herkese açık kayıt, benzersiz kullanıcı adı, e-posta doğrulama şimdilik kapalı (`EMAIL_VERIFICATION=True` ile açılır), parola sıfırlama (Gmail SMTP; yoksa konsol ve giriş ekranında bağlantı gizli).
- Güvenlik: 5 hatalı girişte 15 dk kilit; kayıt ve sıfırlamaya da sınır (sayaçlar veritabanında); kullanıcı başına günde 30 AI isteği; Supabase tablolarında RLS açık.
- Puan: ünite 100, checkpoint 200, zamanı gelen kelime tekrarında doğru 2, okuma 20, speaking 10 (günde en fazla 5). Aynı ünite ikinci kez puan vermez. Cevaplar sunucuda kontrol edilir.
- Liderlik tablosu (haftalık ve tüm zamanlar); yalnızca kullanıcı adı ve puan görünür.
- İçerik: EN ve DE için A1, A2, B1'de seviye başına 8 ünite (EN A1'de 9; son ünite checkpoint). Özgün yazılır, Cambridge'den kopyalanmaz; bir dilde aynı kelime iki ünitede yer almaz.
- Ünite başına 20–30 kelime ve 15 sınav sorusu; hikâyeler gerçekçi, tutarlı ve seviyeye uygun anlatılardır.
- Ünite 4 kısa dersle ilerler (Busuu/Duolingo tarzı, abartısız geçişler): 1) dilbilgisi (diyalog, kural, alıştırma) 2) kart kart kelimeler + mini sorular 3) parça parça hikâye 4) soru soru sınav + speaking. Şıkka dokununca cevap kontrol edilir (doğruda yumuşak ses); yanlış sorular dersin sonunda doğru bulunana kadar yeniden sorulur, sınav puanı ilk cevaplara göre.
- Okuma bölümü şimdilik kaldırıldı (sayfa ve API yok). İleride arka planda günlük parça çeken bir sistemle yeniden tasarlanacak; modeller, tohum verisi ve `ai_coach.define_word` bu yüzden duruyor.
- Speaking görevi yeterli uzunlukta cevapla (sesli veya yazılı) tamamlanır. Kayıt ekranında Gemini ücretsiz katmanının veri kullanımı belirtilir.
- Seviye testi B2/C1 çıkarsa "üniteler yakında" gösterilir.
- Hesaplar `accounts` uygulamasında (`accounts.User`), geri kalanı `core` içinde.

## Dilbilgisi standardı (onaylandı, Aralık 2026)
- Örnek: `docs/ornek_unite_en_a1_u1.md`. Diyalog, tablolu kural, IPA'lı 6 cümle, en az 8 alıştırma (boşluk doldurma + düzeltme). IPA yalnızca bu örnek cümlelerde gösterilir.
- Sıra: EN için Cambridge A1–B1, DE için Goethe. Kalan üniteler 5'erli paketlerle, her pakette hata raporuyla.
- EN A1'de 9 ünite var: yeni Ünite 1 (be, `core/curriculum/en/a1_hello.py`) eklendi, eskiler 2–9 oldu. Ünite kimliği (dil, seviye, theme_tag); sıra değişse de ilerleme korunur.

## Görsel yön (spesifikasyon §7'deki renklerin yerine geçer)
- Sade ama canlı pastel palet (lavanta, şeftali, nane, gök mavisi, tereyağı); tokenlar `static/css/main.css` içinde, açık ve koyu tema.
- Canlı, yaylı animasyonlar; `prefers-reduced-motion` her zaman gözetilir.
- Yazı tipleri: Newsreader, Plus Jakarta Sans.
- Arayüzde yazılı telaffuz (IPA) dilbilgisi örnek cümleleri dışında **gösterilmez** (spesifikasyondaki IPA ve JetBrains Mono maddelerinin yerine geçer); telaffuz yalnızca "Dinle" düğmesiyle verilir. `VocabularyItem.ipa` alanı modelde kalır.
- Kelime türü kısaltılmadan, kelimenin kendi dilinde yazılır (EN: noun, verb, adjective, adverb; DE: Substantiv (maskulin/feminin/neutral), Verb, Adjektiv, Adverb).

## Sonraya bırakılanlar
- Uzun metin (hikâye) seslendirmesi kaldırıldı; doğal bir sesle yeniden yapılacak (aday: Piper ile önceden üretilmiş ses dosyaları). Kelime ve cümle "Dinle" düğmeleri duruyor.
- Okuma bölümü: günlük parça çeken arka plan sistemi (BBC tam metni telifli; kullanımı serbest kaynak seçilmeli, EN için aday VOA Learning English).
- E-posta: Gmail uygulama parolası bağlanınca doğrulama (`EMAIL_VERIFICATION=True`) ve parola sıfırlama.

## Çalışma şekli
- Aşamalar: 1) iskelet 2) modeller + hesap sistemi 3) müfredat verisi 4) iş mantığı + AI 5) arayüz 6) Supabase + Vercel.
- Her aşama sonunda kullanıcı test eder; **onaydan sonra** commit ve push edilir.
- Yerelde SQLite, canlıda Supabase (proje `pertevnia`, Frankfurt). Canlı komutlar `ENV_FILE=.env.prod` ile; adımlar `README.md` içinde.
- Vercel Django'yu kendisi tanır (spesifikasyon §4.3'teki `builds` yapılandırması kullanılmaz); `vercel.json` yalnızca bölgeyi seçer. RLS her `migrate` sonrası otomatik açılır (`core/rls.py`).

## Komutlar
- Sunucu: `.venv/bin/python manage.py runserver`
- Test: `.venv/bin/python manage.py test`
- Müfredatı yükle (tekrarı güvenli): `.venv/bin/python manage.py seed_curriculum`; içerik ve biçim kuralları `core/curriculum/` içinde. Müfredattan çıkarılan kelime ve sorular veritabanından da silinir.
- Gemini anahtarını dene: `.venv/bin/python manage.py ai_check`

## Kod haritası
- İş kuralları `core/services/` (progress, srs, exams, adaptive_test, ai_coach); JSON uç noktaları `core/api.py` (`/api/...`).
- Checkpoint sınavı günde 3, seviye testi dil başına günde 5 kez; checkpoint doğru cevapları göstermez.
