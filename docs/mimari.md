# Mimari ve Veri Modeli Tasarımı

> Kanban kartı: **Mimari ve veri modeli tasarımı** (3/3)

## 1. Katmanlı mimari (Checklist 3/3)

```mermaid
flowchart TD
    A[Sunum Katmanı<br/>Arayüz: giriş, kitap, üye, ödünç ekranları] --> B[İş Mantığı Katmanı<br/>Servisler: ödünç kuralları, ceza hesabı, yetkilendirme]
    B --> C[Veri Erişim Katmanı<br/>Repository / DAO: SQL sorguları]
    C --> D[(Veritabanı<br/>MySQL / MariaDB)]
```

| Katman | Sorumluluk | Örnek |
|---|---|---|
| Sunum | Kullanıcıyla etkileşim, form ve listeler | Kitap listesi sayfası |
| İş mantığı | Kuralların uygulanması | "Stok yoksa ödünç verme", "gecikme cezası hesapla" |
| Veri erişimi | Veritabanı okuma/yazma | `KitapRepository.bulBaslikIle()` |
| Veritabanı | Verinin kalıcı saklanması | `schema.sql` |

Kural: Sunum katmanı veritabanına doğrudan erişmez; her istek iş mantığı katmanından geçer.

## 2. ER diyagramı (Checklist 1/3)

```mermaid
erDiagram
    KATEGORI ||--o{ KITAP : "icerir"
    KITAP ||--o{ KITAP_YAZAR : "sahiptir"
    YAZAR ||--o{ KITAP_YAZAR : "yazar"
    UYE ||--o{ ODUNC : "alir"
    KITAP ||--o{ ODUNC : "odunc verilir"
    GOREVLI ||--o{ ODUNC : "isler"
    ODUNC ||--o| CEZA : "dogurabilir"

    KATEGORI {
        int kategori_id PK
        varchar ad UK
    }
    YAZAR {
        int yazar_id PK
        varchar ad_soyad
    }
    KITAP {
        int kitap_id PK
        varchar isbn UK
        varchar baslik
        varchar yayinevi
        smallint basim_yili
        int kategori_id FK
        int toplam_adet
        int mevcut_adet
    }
    KITAP_YAZAR {
        int kitap_id PK
        int yazar_id PK
    }
    UYE {
        int uye_id PK
        varchar ad_soyad
        varchar eposta UK
        varchar sifre_hash
        varchar telefon
        date uyelik_baslangic
        enum durum
    }
    GOREVLI {
        int gorevli_id PK
        varchar ad_soyad
        varchar eposta UK
        varchar sifre_hash
        enum rol
    }
    ODUNC {
        int odunc_id PK
        int kitap_id FK
        int uye_id FK
        int gorevli_id FK
        date odunc_tarihi
        date son_teslim_tarihi
        date iade_tarihi
        enum durum
    }
    CEZA {
        int ceza_id PK
        int odunc_id FK
        int gecikme_gun
        decimal tutar
        boolean odendi_mi
    }
```

## 3. Tablo ilişkileri (Checklist 2/3)

| İlişki | Tür | Açıklama |
|---|---|---|
| Kategori → Kitap | 1 – N | Bir kategoride çok kitap olur, bir kitap tek kategoridedir |
| Kitap ↔ Yazar | N – N | Bir kitabın birden çok yazarı, bir yazarın birden çok kitabı olabilir. `kitap_yazar` ara tablosu kullanılır |
| Üye → Ödünç | 1 – N | Bir üye zaman içinde birçok kez ödünç alır |
| Kitap → Ödünç | 1 – N | Bir kitap zaman içinde birçok kez ödünç verilir |
| Görevli → Ödünç | 1 – N | Her işlemi bir görevli yapar (kim verdi izlenebilsin) |
| Ödünç → Ceza | 1 – 0..1 | Yalnızca geç iade edilen ödünçte ceza oluşur |

## 4. Tasarım kararları

- **Üye ve görevli ayrı tablolar:** Üyenin telefon, üyelik durumu gibi alanları var; görevlinin rolü var. Ayrı tutmak sade bir yapı sağlar.
- **`mevcut_adet` ayrı alan:** Stok kontrolü hızlı olur. `CHECK` kısıtıyla negatif veya toplamı aşan değer engellenir.
- **Ödünç geçmişi silinmez:** İade edilince `iade_tarihi` doldurulur, kayıt kalır (raporlar için gerekli).
- **Ceza ayrı tablo:** Ceza ödendi/ödenmedi durumu bağımsız takip edilir.
