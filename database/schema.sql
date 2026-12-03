-- Kütüphane Ödünç Kitap Sistemi – Veritabanı şeması (MySQL 8 / MariaDB 10.5+)
-- Kanban kartı: Veritabanının oluşturulması
-- Kullanım:  mysql -u root -p < database/schema.sql

DROP DATABASE IF EXISTS kutuphane;
CREATE DATABASE kutuphane CHARACTER SET utf8mb4 COLLATE utf8mb4_turkish_ci;
USE kutuphane;

CREATE TABLE kategori (
    kategori_id INT AUTO_INCREMENT PRIMARY KEY,
    ad          VARCHAR(60) NOT NULL UNIQUE
);

CREATE TABLE yazar (
    yazar_id INT AUTO_INCREMENT PRIMARY KEY,
    ad_soyad VARCHAR(100) NOT NULL
);

CREATE TABLE kitap (
    kitap_id     INT AUTO_INCREMENT PRIMARY KEY,
    isbn         VARCHAR(17)  NOT NULL UNIQUE,
    baslik       VARCHAR(200) NOT NULL,
    yayinevi     VARCHAR(100),
    basim_yili   SMALLINT,
    kategori_id  INT NOT NULL,
    toplam_adet  INT NOT NULL DEFAULT 1,
    mevcut_adet  INT NOT NULL DEFAULT 1,
    CONSTRAINT fk_kitap_kategori FOREIGN KEY (kategori_id) REFERENCES kategori(kategori_id),
    CONSTRAINT ck_kitap_adet CHECK (toplam_adet >= 0 AND mevcut_adet >= 0 AND mevcut_adet <= toplam_adet)
);

CREATE TABLE kitap_yazar (
    kitap_id INT NOT NULL,
    yazar_id INT NOT NULL,
    PRIMARY KEY (kitap_id, yazar_id),
    CONSTRAINT fk_ky_kitap FOREIGN KEY (kitap_id) REFERENCES kitap(kitap_id) ON DELETE CASCADE,
    CONSTRAINT fk_ky_yazar FOREIGN KEY (yazar_id) REFERENCES yazar(yazar_id)
);

CREATE TABLE uye (
    uye_id           INT AUTO_INCREMENT PRIMARY KEY,
    ad_soyad         VARCHAR(100) NOT NULL,
    eposta           VARCHAR(120) NOT NULL UNIQUE,
    sifre_hash       VARCHAR(255) NOT NULL,
    telefon          VARCHAR(20),
    uyelik_baslangic DATE NOT NULL DEFAULT (CURRENT_DATE),
    durum            ENUM('AKTIF','ASKIDA','PASIF') NOT NULL DEFAULT 'AKTIF'
);

CREATE TABLE gorevli (
    gorevli_id INT AUTO_INCREMENT PRIMARY KEY,
    ad_soyad   VARCHAR(100) NOT NULL,
    eposta     VARCHAR(120) NOT NULL UNIQUE,
    sifre_hash VARCHAR(255) NOT NULL,
    rol        ENUM('GOREVLI','YONETICI') NOT NULL DEFAULT 'GOREVLI'
);

CREATE TABLE odunc (
    odunc_id          INT AUTO_INCREMENT PRIMARY KEY,
    kitap_id          INT NOT NULL,
    uye_id            INT NOT NULL,
    gorevli_id        INT NOT NULL,
    odunc_tarihi      DATE NOT NULL DEFAULT (CURRENT_DATE),
    son_teslim_tarihi DATE NOT NULL,
    iade_tarihi       DATE NULL,
    durum             ENUM('ODUNCTE','IADE_EDILDI') NOT NULL DEFAULT 'ODUNCTE',
    CONSTRAINT fk_odunc_kitap   FOREIGN KEY (kitap_id)   REFERENCES kitap(kitap_id),
    CONSTRAINT fk_odunc_uye     FOREIGN KEY (uye_id)     REFERENCES uye(uye_id),
    CONSTRAINT fk_odunc_gorevli FOREIGN KEY (gorevli_id) REFERENCES gorevli(gorevli_id),
    CONSTRAINT ck_odunc_tarih   CHECK (son_teslim_tarihi >= odunc_tarihi)
);

CREATE TABLE ceza (
    ceza_id          INT AUTO_INCREMENT PRIMARY KEY,
    odunc_id         INT NOT NULL UNIQUE,
    gecikme_gun      INT NOT NULL,
    tutar            DECIMAL(8,2) NOT NULL,
    odendi_mi        BOOLEAN NOT NULL DEFAULT FALSE,
    olusturma_tarihi DATE NOT NULL DEFAULT (CURRENT_DATE),
    CONSTRAINT fk_ceza_odunc FOREIGN KEY (odunc_id) REFERENCES odunc(odunc_id),
    CONSTRAINT ck_ceza_deger CHECK (gecikme_gun > 0 AND tutar >= 0)
);

-- Arama performansı için indeksler
CREATE INDEX idx_kitap_baslik ON kitap(baslik);
CREATE INDEX idx_yazar_ad     ON yazar(ad_soyad);
CREATE INDEX idx_odunc_uye    ON odunc(uye_id, durum);
CREATE INDEX idx_odunc_kitap  ON odunc(kitap_id, durum);
