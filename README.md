# Kütüphane Ödünç Kitap Sistemi

Kütüphane kitaplarının, üyelerin ve ödünç verme / iade işlemlerinin yönetildiği bir yazılım projesi.

## Proje hakkında

Sistemde iki ana kullanıcı vardır:

- **Görevli:** Kitap ve üye kayıtlarını yönetir, ödünç verir, iade alır, geciken kitapları ve cezaları takip eder.
- **Üye:** Kitap arar, kendi ödünç geçmişini ve cezalarını görür.

Ayrıntılı gereksinimler için: [docs/gereksinimler.md](docs/gereksinimler.md)

## Özellikler

| Özellik | Durum |
|---|---|
| Gereksinim analizi | ✅ Tamamlandı |
| Mimari ve veri modeli | ✅ Tamamlandı |
| Veritabanı | ✅ Tamamlandı |
| Kitap yönetimi (ekle, sil, güncelle, listele) | 🔄 Devam ediyor |
| Üye yönetimi | ⏳ Planlandı |
| Giriş ve yetkilendirme | ⏳ Planlandı |
| Kitap arama ve filtreleme | ⏳ Planlandı |
| Ödünç verme ve iade | ⏳ Planlandı |
| Gecikme ve ceza takibi | ⏳ Planlandı |
| Raporlar | ⏳ Planlandı |

## Kullanılan teknolojiler

| Alan | Teknoloji |
|---|---|
| Veritabanı | MySQL 8 / MariaDB 10.5+ |
| Sürüm kontrolü | Git + GitHub |
| Proje takibi | Trello (Kanban) |
| Diyagramlar | Mermaid (GitHub'da otomatik görünür) |
| Uygulama dili / framework | _Henüz seçilmedi: buraya yazılacak_ |

## Kurulum

### Gereksinimler

- MySQL 8 veya MariaDB 10.5+
- Git

### Adımlar

1. Depoyu klonla:
   ```bash
   git clone <depo-adresi>
   cd kutuphane-odunc-kitap-sistemi
   ```
2. Veritabanını oluştur:
   ```bash
   mysql -u root -p < database/schema.sql
   ```
3. (İsteğe bağlı) Örnek veriyi yükle:
   ```bash
   mysql -u root -p < database/ornek_veri.sql
   ```
4. Kurulumu kontrol et:
   ```bash
   mysql -u root -p -e "USE kutuphane; SHOW TABLES;"
   ```
   Şu 8 tablo görünmelidir: `ceza`, `gorevli`, `kategori`, `kitap`, `kitap_yazar`, `odunc`, `uye`, `yazar`.

## Klasör yapısı

```
kutuphane-odunc-kitap-sistemi/
├── README.md
├── .gitignore
├── docs/
│   ├── gereksinimler.md   Gereksinim analizi
│   ├── mimari.md          Katmanlı mimari, ER diyagramı
│   └── git-is-akisi.md    Branch ve commit kuralları
└── database/
    ├── schema.sql         Tablo yapısı
    └── ornek_veri.sql     Deneme verisi
```

## Katkı kuralları

Branch ve commit düzeni için: [docs/git-is-akisi.md](docs/git-is-akisi.md)
