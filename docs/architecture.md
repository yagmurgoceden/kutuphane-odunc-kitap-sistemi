# Mimari ve Veri Modeli

## Genel bakış

Uygulama, tek bir Flask servisinden oluşan basit bir katmanlı yapıdır. Veri SQLite dosyasında tutulur. Servis bir Docker container'ı içinde çalışır ve Render üzerinde yayınlanır.

```mermaid
flowchart LR
    U[Tarayıcı / API istemcisi] --> R[routes.py<br/>HTTP uç noktaları]
    R --> S[services.py<br/>İş kuralları]
    S --> D[(SQLite<br/>library.db)]
    R -. loglar .-> L[stdout]
    L --> C[Render Logs / docker logs]
```

| Katman | Dosya | Sorumluluk |
|---|---|---|
| Sunum | `app/templates/index.html`, `app/routes.py` | Arayüz ve HTTP isteklerini karşılama, JSON dönme |
| İş mantığı | `app/services.py` | Stok kontrolü, üye limiti, son teslim tarihi, ceza hesabı |
| Veri | `app/db.py` | SQLite bağlantısı ve tablo şeması |
| Altyapı | `app/__init__.py` | Yapılandırma, loglama, hata yönetimi |

İş kuralları Flask'a bağlı olmadığı için `tests/test_services.py` içinde doğrudan test edilir.

## Veri modeli

```mermaid
erDiagram
    BOOKS ||--o{ LOANS : "ödünç verilir"
    MEMBERS ||--o{ LOANS : "alır"
    BOOKS {
        int id PK
        text isbn UK
        text title
        text author
        int total_copies
        int available_copies
    }
    MEMBERS {
        int id PK
        text name
        text email UK
    }
    LOANS {
        int id PK
        int book_id FK
        int member_id FK
        text loan_date
        text due_date
        text return_date
        real fee
    }
```

- `available_copies` her zaman `0 ≤ available_copies ≤ total_copies` aralığındadır (veritabanı `CHECK` kısıtı).
- `return_date` boşsa ödünç hâlâ aktiftir.
- `fee` iade anında hesaplanır: `max(0, iade_tarihi - son_teslim) × 2 TL`.

## Dağıtım mimarisi

```mermaid
flowchart LR
    Dev[Geliştirici] -->|git push| GH[GitHub]
    GH --> CI[GitHub Actions<br/>test → docker build]
    CI -->|main branch + deploy hook| RD[Render]
    RD --> C[Docker container<br/>gunicorn + Flask]
    C -->|/health| RD
```

1. Kod GitHub'a `feature/*` branch'inde gönderilir, Pull Request ile `develop`'a, oradan `main`'e birleştirilir.
2. Her push'ta GitHub Actions testleri çalıştırır ve Docker image'ını build edip `/health` ile doğrular.
3. `main`'e push edildiğinde son adım Render deploy hook'unu çağırır (CD).
4. Render, Dockerfile'dan image üretir ve çalıştırır; `/health` ile uygulamanın ayakta olduğunu izler.

## İzleme ve loglama

- Uygulama logları stdout'a yazılır (zaman, seviye, mesaj). İstek başına `METOT YOL -> durum (süre ms)` satırı düşer.
- İş olayları loglanır: kitap/üye eklendi, ödünç verildi, iade alındı. İş kuralı ihlalleri `WARNING`, beklenmeyen hatalar `ERROR` olarak yazılır.
- `/health` uç noktası veritabanına `SELECT 1` atar; sorun varsa `503` döner.
- Log seviyesi `LOG_LEVEL` ortam değişkeniyle değiştirilebilir.
