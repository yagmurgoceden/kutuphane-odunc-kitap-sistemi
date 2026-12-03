-- Örnek (deneme) verisi. ISBN'ler, şifre hash'leri ve kişiler kurgusaldır.
-- Gerçek uygulamada şifreler bcrypt gibi bir algoritmayla hash'lenmelidir.
USE kutuphane;

INSERT INTO kategori (ad) VALUES ('Roman'), ('Bilim'), ('Bilgisayar'), ('Tarih');

INSERT INTO yazar (ad_soyad) VALUES
 ('Oğuz Atay'), ('Sabahattin Ali'), ('George Orwell'), ('Robert C. Martin'), ('Yuval Noah Harari');

INSERT INTO kitap (isbn, baslik, yayinevi, basim_yili, kategori_id, toplam_adet, mevcut_adet) VALUES
 ('978-0-00-000001-1', 'Tutunamayanlar',      'Örnek Yayınevi', 2019, 1, 3, 3),
 ('978-0-00-000002-8', 'Kürk Mantolu Madonna','Örnek Yayınevi', 2020, 1, 2, 2),
 ('978-0-00-000003-5', '1984',                'Örnek Yayınevi', 2018, 1, 4, 4),
 ('978-0-00-000004-2', 'Temiz Kod',           'Örnek Yayınevi', 2021, 3, 2, 2),
 ('978-0-00-000005-9', 'Sapiens',             'Örnek Yayınevi', 2022, 4, 3, 3);

INSERT INTO kitap_yazar (kitap_id, yazar_id) VALUES (1,1), (2,2), (3,3), (4,4), (5,5);

INSERT INTO uye (ad_soyad, eposta, sifre_hash, telefon) VALUES
 ('Ayşe Yılmaz', 'ayse@ornek.com', 'ORNEK_HASH_1', '0500 000 00 01'),
 ('Mehmet Demir','mehmet@ornek.com','ORNEK_HASH_2', '0500 000 00 02'),
 ('Zeynep Kaya', 'zeynep@ornek.com','ORNEK_HASH_3', '0500 000 00 03');

INSERT INTO gorevli (ad_soyad, eposta, sifre_hash, rol) VALUES
 ('Kütüphane Görevlisi', 'gorevli@ornek.com', 'ORNEK_HASH_G1', 'GOREVLI'),
 ('Sistem Yöneticisi',   'yonetici@ornek.com','ORNEK_HASH_Y1', 'YONETICI');

-- Bir aktif ödünç ve geç iade edilmiş bir ödünç + cezası
INSERT INTO odunc (kitap_id, uye_id, gorevli_id, odunc_tarihi, son_teslim_tarihi, iade_tarihi, durum) VALUES
 (3, 1, 1, '2026-11-25', '2026-12-09', NULL,         'ODUNCTE'),
 (1, 2, 1, '2026-10-01', '2026-10-15', '2026-10-20', 'IADE_EDILDI');
UPDATE kitap SET mevcut_adet = mevcut_adet - 1 WHERE kitap_id = 3;

INSERT INTO ceza (odunc_id, gecikme_gun, tutar, odendi_mi) VALUES (2, 5, 10.00, TRUE);
