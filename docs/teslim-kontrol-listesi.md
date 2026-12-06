# Teslim Kontrol Listesi

Ders PDF'indeki her istek ve bu depoda karşılığı. `[ ]` olanları kendin yapıp işaretle.

## Depoda hazır olanlar

| PDF isteği | Karşılığı |
|---|---|
| Çalışan uygulama (3-5 fonksiyon) | `app/` (5 fonksiyon) |
| En az 3 otomatik test | `tests/` (15 test) |
| CI Pipeline | `.github/workflows/ci.yml` |
| Docker | `Dockerfile`, `.dockerignore` |
| CD | `ci.yml` içindeki `deploy` işi + `render.yaml` |
| Monitoring & Logging | `/health`, stdout logları |
| README.md | `README.md` |
| docs/architecture.md | `docs/architecture.md` |
| Kanban görev detayları (Description, Acceptance Criteria, Evidence) | `docs/kanban-kartlari.csv` |
| Project_Links.txt | `Project_Links.txt` (3 adres boş) |

## Senin yapman gerekenler

- [ ] Eski taslak dosyaları depodan kaldırıp bu projeyi yüklemek (aşağıda)
- [ ] En az 2 feature branch ve PR/merge kaydı oluşturmak
- [ ] Testlerin yerelde ve Actions'ta geçtiğini görmek (yeşil çalışma)
- [ ] Docker'ı yerelde build edip çalıştırmak (Docker Desktop gerekir)
- [ ] Render'da servisi kurmak, `RENDER_DEPLOY_HOOK` secret'ını eklemek
- [ ] Trello'da kartlara Description / Acceptance Criteria / Evidence yazmak (CSV'den kopyala)
- [ ] Project_Links.txt ve README'deki 2 boş adresi doldurmak
- [ ] Haftalık Kanban ekran görüntülerini almak, Evidence zip'ini hazırlamak
- [ ] Final_Project_Report.pdf (4-6 sayfa) ve sunum

Kanban geçmişi gerçek ilerlemeyi yansıtmalı. Kartları işi yaptıkça taşı ve her hafta ekran görüntüsü al.

## Git: eski dosyaları yeni projeyle değiştirme

Aşağıdakiler CMD'de, depo klasöründe çalıştırılır. Her özellik ayrı branch'te gelişir, PR ile `develop`'a birleşir. Böylece "en az 2 feature branch + merge kaydı" şartı doğal olarak sağlanır.

**1) Eski taslağı temizle (develop üzerinde)**

```
git checkout develop
git rm -r database docs README.md .gitignore
git commit -m "chore: eski taslak dosyalar kaldırıldı"
git push
```

**2) Yeni projeyi parça parça ekle**

Zip'ten çıkan dosyaları depo klasörüne kopyala. Her adımda sadece ilgili dosyaları ekle:

```
git checkout -b feature/kitap-uye-yonetimi
git add app wsgi.py requirements.txt .gitignore README.md
git commit -m "feat: Flask iskeleti, kitap ve üye yönetimi eklendi"
git push -u origin feature/kitap-uye-yonetimi
```

GitHub'da **Compare & pull request** → base: `develop` → **Create pull request** → **Merge pull request**.

Sonra develop'ı güncelleyip sıradaki branch'i aç:

```
git checkout develop
git pull
git checkout -b feature/testler
git add tests pytest.ini requirements-dev.txt
git commit -m "test: kitap, ödünç, iade ve API birim testleri eklendi"
git push -u origin feature/testler
```

Aynı şekilde: `feature/ci-pipeline` (`.github`), `feature/docker` (`Dockerfile`, `.dockerignore`, `render.yaml`), `feature/dokumanlar` (`docs`, `Project_Links.txt`).

Not: Ödünç/iade kodu `app/services.py` içinde kitap koduyla aynı dosyada olduğu için hepsi ilk branch'le gelir. İkinci özellik branch'i olarak testleri kullanabilirsin. Kendi iş akışına göre farklı bölebilirsin.

**3) develop → main**

GitHub'da `develop` → `main` için PR aç ve merge et. `main`'e push, CI'daki deploy adımını tetikler.

## Render kurulumu (özet)

1. render.com → GitHub ile giriş → **New > Web Service** → depoyu seç → **Runtime: Docker** → **Free** plan.
2. **Health Check Path:** `/health`
3. **Settings > Deploy Hook** adresini kopyala.
4. GitHub depo → **Settings > Secrets and variables > Actions > New repository secret**: ad `RENDER_DEPLOY_HOOK`, değer o adres.
5. Render'da **Auto-Deploy** kapalı olsun (dağıtımı Actions tetikler).
