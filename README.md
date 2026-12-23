# Kütüphane Ödünç Kitap Sistemi

Küçük bir kütüphanenin kitap, üye ve ödünç/iade işlemlerini yöneten, **Flask + SQLite** ile yazılmış mini bir web uygulaması. Proje, *Modern Yazılım Mühendisliği – Bulut ve DevOps* dersi kapsamında Git, otomatik test, CI/CD, Docker ve bulut dağıtımı süreçlerini uçtan uca uygulamak için geliştirilmiştir.

## Bağlantılar

| | Bağlantı |
|---|---|
| GitHub deposu | https://github.com/yagmurgoceden/kutuphane-odunc-kitap-sistemi |
| Kanban panosu (GitHub Projects) | https://github.com/users/yagmurgoceden/projects/1 |
| Canlı uygulama (Cloud) | https://kutuphane-odunc-kitap-sistemi.onrender.com |
| CI/CD pipeline | https://github.com/yagmurgoceden/kutuphane-odunc-kitap-sistemi/actions |

## Temel fonksiyonlar

1. **Kitap ekleme:** ISBN, ad, yazar ve adet ile kitap kaydı (aynı ISBN ikinci kez eklenemez).
2. **Kitap arama / listeleme:** Başlık, yazar veya ISBN'e göre arama.
3. **Üye ekleme:** Ad ve e-posta ile üye kaydı (e-posta benzersizdir).
4. **Ödünç verme:** Stok ve üye limiti kontrol edilir, son teslim tarihi otomatik hesaplanır.
5. **İade alma ve ceza hesabı:** İade sonrası stok artar, geç iadede gecikme cezası hesaplanır.

## Fonksiyonel gereksinimler

| Kod | Gereksinim |
|---|---|
| FR-1 | Sistem, ISBN, başlık, yazar ve adet bilgisiyle yeni kitap eklemeyi sağlamalıdır. |
| FR-2 | Sistem, aynı ISBN'li ikinci kitabın eklenmesini engellemelidir. |
| FR-3 | Sistem, kitapları başlık, yazar veya ISBN'e göre aramayı sağlamalıdır. |
| FR-4 | Sistem, ad ve benzersiz e-posta ile üye eklemeyi sağlamalıdır. |
| FR-5 | Sistem, müsait kopyası olmayan kitabın ödünç verilmesini engellemelidir. |
| FR-6 | Sistem, bir üyenin aynı anda en fazla 3 kitap almasına izin vermelidir. |
| FR-7 | Sistem, ödünç verirken son teslim tarihini otomatik (14 gün) hesaplamalıdır. |
| FR-8 | Sistem, iade işleminde stoğu artırmalı ve geç iadede gün başına 2 TL ceza hesaplamalıdır. |
| FR-9 | Sistem, `/health` uç noktasıyla uygulama ve veritabanı durumunu bildirmelidir. |

İş kuralları `app/services.py` başındaki sabitlerle değiştirilebilir (`LOAN_DAYS`, `MAX_ACTIVE_LOANS`, `DAILY_FEE`).

## Kurulum ve çalıştırma

### 1) Yerelde (Python 3.12)

```bash
git clone https://github.com/yagmurgoceden/kutuphane-odunc-kitap-sistemi.git
cd kutuphane-odunc-kitap-sistemi
python -m venv .venv
.venv\Scripts\activate          # Windows  (Mac/Linux: source .venv/bin/activate)
pip install -r requirements-dev.txt
python wsgi.py
```

Tarayıcıda http://localhost:5000 adresini aç.

### 2) Testleri çalıştırma

```bash
pytest -v
```

### 3) Docker ile

```bash
docker build -t kutuphane-app .
docker run -p 8000:8000 kutuphane-app
```

Tarayıcıda http://localhost:8000 adresini aç. Verinin container silinse de kalması için: `docker run -p 8000:8000 -v kutuphane-data:/data kutuphane-app`

## API uç noktaları

| Metot | Yol | Açıklama |
|---|---|---|
| GET | `/` | Web arayüzü |
| GET | `/health` | Sağlık kontrolü (JSON) |
| GET | `/books?q=...` | Kitap arama / listeleme |
| POST | `/books` | Kitap ekle: `{"isbn","title","author","copies"}` |
| GET / POST | `/members` | Üye listele / ekle: `{"name","email"}` |
| GET | `/loans?active=1` | Ödünçleri listele |
| POST | `/loans` | Ödünç ver: `{"book_id","member_id"}` |
| POST | `/loans/<id>/return` | İade al |

## DevOps süreci

| Bileşen | Nasıl yapıldı |
|---|---|
| Sürüm kontrolü | Git + GitHub; `main`, `develop` ve `feature/*` branch'leri, Pull Request ile birleştirme |
| Otomatik test | `pytest`, 16 test (`tests/`) |
| CI | GitHub Actions: `.github/workflows/ci.yml` (test → docker build → deploy) |
| Docker | `Dockerfile` (python:3.12-slim + gunicorn) |
| CD / Cloud | Render üzerinde Docker olarak çalışır, `main`'e push sonrası deploy hook ile otomatik dağıtılır (`render.yaml`) |
| Monitoring & Logging | `/health` uç noktası, stdout logları (Render > Logs), Render health check |
| Proje takibi | GitHub Projects Kanban panosu (Todo / In Progress / Done) |

Ayrıntılı mimari: [docs/architecture.md](docs/architecture.md)

## Klasör yapısı

```
├── app/
│   ├── __init__.py      Uygulama fabrikası, loglama, hata yönetimi
│   ├── routes.py        HTTP uç noktaları
│   ├── services.py      İş kuralları (stok, limit, ceza)
│   ├── db.py            SQLite bağlantısı ve şema
│   └── templates/index.html
├── tests/               Birim ve API testleri
├── docs/                architecture.md, Kanban kart detayları, teslim kontrol listesi
├── .github/workflows/ci.yml
├── Dockerfile
├── render.yaml
└── wsgi.py
```

## Bilinen sınırlar

- Ücretsiz Render planında disk kalıcı değildir; uygulama yeniden başladığında SQLite verisi sıfırlanabilir. Bu yüzden veritabanı boş açıldığında örnek veriler otomatik yüklenir (`app/seed.py`; kapatmak için `SEED_DEMO_DATA=0`).
- Kullanıcı girişi ve ceza ödeme sistemi bu projenin kapsamı dışındadır.
