# Git İş Akışı

> Kanban kartı: **Git deposunun kurulması** (3/3)

## 1. Depoyu oluşturma (Checklist 1/3)

GitHub'da `kutuphane-odunc-kitap-sistemi` adında yeni bir depo oluştur (README ve .gitignore ekleme, hazırları bu klasörde var). Sonra proje klasöründe:

```bash
git init
git add .
git commit -m "chore: proje iskeleti, gereksinimler ve veritabanı şeması eklendi"
git branch -M main
git remote add origin https://github.com/<kullanici-adin>/kutuphane-odunc-kitap-sistemi.git
git push -u origin main
git checkout -b develop
git push -u origin develop
```

## 2. .gitignore (Checklist 2/3)

Depo kökündeki `.gitignore` dosyası hazırdır. En önemli kural: `.env` gibi şifre içeren dosyalar **asla** commitlenmez.

## 3. Branch kuralları (Checklist 3/3)

| Branch | Amaç | Kural |
|---|---|---|
| `main` | Teslim edilebilir, çalışan sürüm | Doğrudan commit atılmaz, yalnızca `develop`'tan birleştirilir |
| `develop` | Günlük geliştirmenin toplandığı yer | Feature branch'ler buraya birleşir |
| `feature/<ad>` | Tek bir özellik / Kanban kartı | Karttan açılır, bitince `develop`'a birleşir |
| `fix/<ad>` | Hata düzeltmesi | Aynı şekilde `develop`'a birleşir |

Örnek: `feature/kitap-yonetimi`, `feature/odunc-verme`, `fix/iade-tarihi-hatasi`

### Çalışma akışı

```bash
git checkout develop
git pull
git checkout -b feature/kitap-yonetimi
# ... çalış ...
git add .
git commit -m "feat: kitap ekleme formu eklendi"
git push -u origin feature/kitap-yonetimi
# GitHub'da Pull Request aç: feature/kitap-yonetimi -> develop
```

## Commit mesajı kuralı

Biçim: `tür: kısa açıklama` (Türkçe, geçmiş zaman)

| Tür | Ne zaman |
|---|---|
| `feat` | Yeni özellik |
| `fix` | Hata düzeltme |
| `docs` | Doküman değişikliği |
| `test` | Test ekleme |
| `refactor` | Davranışı değiştirmeyen kod düzenlemesi |
| `chore` | Ayar, yapılandırma, iskelet |

İyi örnek: `feat: ödünç verirken stok kontrolü eklendi`
Kötü örnek: `düzeltme`, `son hali`, `asdf`
