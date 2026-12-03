# Gereksinim Analizi – Kütüphane Ödünç Kitap Sistemi

> Kanban kartı: **Gereksinimlerin belirlenmesi** (3/3)
> Not: Ödünç süresi, kitap limiti ve ceza tutarı **varsayılan değerlerdir**; hocanın/projenin kurallarına göre değiştirilebilir.

## 1. Amaç ve kapsam

Sistem, bir kütüphanedeki kitapların, üyelerin ve ödünç verme/iade işlemlerinin dijital ortamda yönetilmesini sağlar. Görevli kitap ve üye kayıtlarını yönetir, ödünç/iade işlemlerini yapar; üye kitap arayabilir ve kendi ödünç geçmişini görebilir.

## 2. Kullanıcı rolleri (Checklist 1/3)

| Rol | Kim? | Yapabilecekleri |
|---|---|---|
| **Üye** | Kütüphaneden kitap alan kişi | Giriş yapar, kitap arar/filtreler, kendi ödünç geçmişini ve cezalarını görür |
| **Görevli** | Kütüphane çalışanı | Kitap ve üye ekler/günceller/siler, ödünç verir, iade alır, ceza takibi yapar, rapor görür |
| **Yönetici** | Görevli yetkisine ek olarak sistem yöneticisi | Görevli hesaplarını yönetir |

## 3. Fonksiyonel gereksinimler (Checklist 2/3)

| Kod | Gereksinim | Rol | Öncelik |
|---|---|---|---|
| FR-01 | Sistem, kullanıcının e-posta ve şifresiyle giriş yapmasını sağlamalıdır | Tümü | Yüksek |
| FR-02 | Sistem, rolüne göre kullanıcıya yalnızca yetkili olduğu ekranları göstermelidir | Tümü | Yüksek |
| FR-03 | Görevli yeni kitap ekleyebilmelidir (ISBN, başlık, yazar, kategori, adet) | Görevli | Yüksek |
| FR-04 | Görevli kitap bilgilerini güncelleyebilmelidir | Görevli | Yüksek |
| FR-05 | Görevli kitabı silebilmelidir (ödünçte olan kitap silinemez) | Görevli | Orta |
| FR-06 | Kullanıcı kitapları listeleyebilmelidir | Tümü | Yüksek |
| FR-07 | Kullanıcı kitapları başlık, yazar, ISBN ve kategoriye göre arayıp filtreleyebilmelidir | Tümü | Yüksek |
| FR-08 | Görevli yeni üye kaydı oluşturabilmelidir | Görevli | Yüksek |
| FR-09 | Görevli üye bilgilerini güncelleyebilmeli, üyeyi askıya alabilmelidir | Görevli | Orta |
| FR-10 | Görevli bir üyeye kitap ödünç verebilmelidir | Görevli | Yüksek |
| FR-11 | Sistem, stokta (mevcut adet) olmayan kitabın ödünç verilmesini engellemelidir | Sistem | Yüksek |
| FR-12 | Sistem, ödünç verirken son teslim tarihini otomatik hesaplamalıdır | Sistem | Yüksek |
| FR-13 | Sistem, bir üyenin aynı anda alabileceği kitap sayısını sınırlamalıdır | Sistem | Orta |
| FR-14 | Görevli iade işlemi yapabilmelidir; iade sonrası mevcut adet artmalıdır | Görevli | Yüksek |
| FR-15 | Sistem, geç iade durumunda gecikme gününü ve ceza tutarını hesaplamalıdır | Sistem | Orta |
| FR-16 | Üye kendi ödünç geçmişini ve cezalarını görebilmelidir | Üye | Orta |
| FR-17 | Görevli geciken kitapları listeleyebilmelidir | Görevli | Orta |
| FR-18 | Sistem, en çok ödünç alınan kitaplar gibi temel raporları sunmalıdır | Görevli | Düşük |

### İş kuralları (varsayılan)

| Kural | Değer |
|---|---|
| Ödünç süresi | 14 gün |
| Bir üyenin aynı anda alabileceği kitap | 3 |
| Gecikme cezası | Gün başına 2,00 TL |
| Cezası ödenmemiş üye | Yeni kitap alamaz |

## 4. Fonksiyonel olmayan gereksinimler (Checklist 3/3)

| Kod | Kategori | Gereksinim |
|---|---|---|
| NFR-01 | Güvenlik | Şifreler veritabanında düz metin değil, hash (ör. bcrypt) olarak saklanmalıdır |
| NFR-02 | Güvenlik | Rol bazlı erişim kontrolü sunucu tarafında da yapılmalıdır |
| NFR-03 | Güvenlik | SQL injection'a karşı parametreli sorgular kullanılmalıdır |
| NFR-04 | Performans | Kitap arama sonuçları normal koşullarda 2 saniye içinde gelmelidir |
| NFR-05 | Kullanılabilirlik | Arayüz, teknik bilgisi olmayan bir görevli tarafından yardımsız kullanılabilmelidir |
| NFR-06 | Bütünlük | Mevcut adet hiçbir zaman negatif olmamalı ve toplam adedi aşmamalıdır |
| NFR-07 | Bakım | Kod katmanlı yapıda yazılmalı, Git ile sürüm kontrolü yapılmalıdır |
| NFR-08 | Taşınabilirlik | Kurulum adımları README dosyasında eksiksiz anlatılmalıdır |
| NFR-09 | Dil | Arayüz Türkçe olmalıdır |
