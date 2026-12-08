# pertevnia

İngilizce ve Almanca için kişisel dil öğrenme uygulaması (Django). Mimari ve kararlar: `CLAUDE.md`.

## Yerelde çalıştırma

`.env.example` dosyasını `.env` olarak kopyalayıp doldur; `DATABASE_URL` boşsa SQLite kullanılır.

```bash
.venv/bin/python manage.py migrate
.venv/bin/python manage.py seed_curriculum
.venv/bin/python manage.py runserver
```

## Canlıya alma (Supabase + Vercel)

1. Supabase panelinde veritabanı parolasını belirle ve **Transaction pooler** (port 6543) bağlantı adresini al.
2. Proje kökünde `.env.prod` dosyası oluştur (git'e girmez), tek satır: `DATABASE_URL=...`
3. Tabloları kur ve müfredatı yükle (şema veya içerik değiştikçe yeniden):

```bash
ENV_FILE=.env.prod .venv/bin/python manage.py migrate
```

```bash
ENV_FILE=.env.prod .venv/bin/python manage.py seed_curriculum
```

4. Vercel'de GitHub deposunu içe aktar. Ortam değişkenleri: `SECRET_KEY` (yereldekinden farklı), `DATABASE_URL`,
   `AI_PROVIDER`, `AI_API_KEY`. `DEBUG` ekleme.
   İleride e-posta için: `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD` ve doğrulama istenirse `EMAIL_VERIFICATION=True`.
