# Perhitungan Manual — NDVI (Normalized Difference Vegetation Index)

Contoh citra mini 3×3 piksel (Landsat 8: Band 5 = NIR, Band 4 = Red, nilai reflektan 0–1).
Hasilnya **sama** dengan output `python main.py` bagian A.

---

## 1. Rumus

**NDVI = (NIR − Red) / (NIR + Red)**

Daun hijau memantulkan kuat sinar inframerah dekat (NIR) dan menyerap sinar merah (Red) untuk
fotosintesis, sehingga NDVI vegetasi tinggi. Air memantulkan NIR sangat sedikit → NDVI negatif.

Ambang klasifikasi yang dipakai:

| NDVI | Kelas |
|---|---|
| < 0 | Air / awan |
| 0 – < 0,2 | Non-vegetasi (bangunan, tanah) |
| 0,2 – < 0,4 | Vegetasi jarang |
| ≥ 0,4 | Vegetasi rapat |

Luas 1 piksel Landsat = 30 m × 30 m = **900 m²**.

---

## 2. Soal

| | kolom 1 | kolom 2 | kolom 3 |
|---|---|---|---|
| **NIR** baris 1 | 0,45 | 0,40 | 0,30 |
| **NIR** baris 2 | 0,35 | 0,50 | 0,20 |
| **NIR** baris 3 | 0,25 | 0,15 | 0,05 |
| **Red** baris 1 | 0,05 | 0,10 | 0,10 |
| **Red** baris 2 | 0,15 | 0,10 | 0,20 |
| **Red** baris 3 | 0,15 | 0,10 | 0,10 |

---

## 3. Langkah 1 — Hitung NDVI tiap piksel

| Piksel | NIR − Red | NIR + Red | NDVI | Kelas |
|---|---|---|---|---|
| (1,1) | 0,45 − 0,05 = 0,40 | 0,50 | 0,40/0,50 = **0,8000** | Vegetasi rapat |
| (1,2) | 0,40 − 0,10 = 0,30 | 0,50 | **0,6000** | Vegetasi rapat |
| (1,3) | 0,30 − 0,10 = 0,20 | 0,40 | **0,5000** | Vegetasi rapat |
| (2,1) | 0,35 − 0,15 = 0,20 | 0,50 | **0,4000** | Vegetasi rapat (≥ 0,4) |
| (2,2) | 0,50 − 0,10 = 0,40 | 0,60 | **0,6667** | Vegetasi rapat |
| (2,3) | 0,20 − 0,20 = 0,00 | 0,40 | **0,0000** | Non-vegetasi |
| (3,1) | 0,25 − 0,15 = 0,10 | 0,40 | **0,2500** | Vegetasi jarang |
| (3,2) | 0,15 − 0,10 = 0,05 | 0,25 | **0,2000** | Vegetasi jarang (≥ 0,2) |
| (3,3) | 0,05 − 0,10 = −0,05 | 0,15 | **−0,3333** | Air / awan |

## 4. Langkah 2 — Hitung jumlah piksel & luas

| Kelas | Jumlah piksel | Luas |
|---|---|---|
| Air / awan | 1 | 900 m² |
| Non-vegetasi | 1 | 900 m² |
| Vegetasi jarang | 2 | 1.800 m² |
| Vegetasi rapat | 5 | 4.500 m² |

**Luas vegetasi** (NDVI ≥ 0,2) = 7 piksel × 900 m² = **6.300 m²**

## 5. Langkah 3 — Perubahan luas antar tahun (seperti jurnal 2015 → 2020)

Pada tahun berikutnya, piksel (2,3) ditanami pohon: NIR = 0,40, Red = 0,10.

NDVI baru (2,3) = (0,40 − 0,10)/(0,40 + 0,10) = 0,30/0,50 = **0,6000** → Vegetasi rapat.

Luas vegetasi baru = 8 × 900 = **7.200 m²**

Perubahan = 7.200 − 6.300 = **+900 m²**
Laju perubahan = 900 / 6.300 × 100% = **+14,29%**

(Jurnal melaporkan luas vegetasi Kota Bogor naik 4,46 km² atau laju perubahan 14,4% dari 2015 ke 2020.)

## 6. Langkah 4 — Kenapa NDVI dipakai, bukan nilai NIR saja

Misalkan piksel (1,1) tertutup bayangan sehingga kedua band turun setengahnya:
NIR = 0,225, Red = 0,025.

NDVI = (0,225 − 0,025)/(0,225 + 0,025) = 0,200/0,250 = **0,8000** → **tetap sama**.

Karena NDVI adalah **rasio**, faktor terang-gelap (iluminasi) saling menghilangkan:
(k·NIR − k·Red)/(k·NIR + k·Red) = (NIR − Red)/(NIR + Red). Jadi citra tahun berbeda (cahaya berbeda)
tetap bisa dibandingkan. Grafik `ndvi_05_kenapa_ndvi.png` menunjukkan NDVI memisahkan vegetasi paling jelas.

---

## 7. Tambahan: tentang NDFI

Pada daftar tugas tertulis **NDFI/NDVI**. NDFI (*Normalized Difference Fraction Index*) dipakai untuk
mendeteksi kerusakan hutan dan dihitung dari fraksi hasil *spectral mixture analysis*:

NDFI = (GV_shade − (NPV + Soil)) / (GV_shade + NPV + Soil), dengan GV_shade = GV / (1 − Shade)

(GV = vegetasi hijau, NPV = vegetasi tidak fotosintetik, Soil = tanah, Shade = bayangan; nilai −1 s.d. 1.)
Bentuknya sama-sama "selisih dibagi jumlah" seperti NDVI. Contoh: GV = 0,6, NPV = 0,1, Soil = 0,1,
Shade = 0,2 → GV_shade = 0,6/0,8 = 0,75 → NDFI = (0,75 − 0,2)/(0,75 + 0,2) = 0,55/0,95 = **0,5789**.
Jurnal yang dipilih di folder ini memakai **NDVI**.

## 8. Cocokkan dengan output program

```
   (1,1): (0.45 - 0.05) / (0.45 + 0.05) = 0.40 / 0.50 = 0.8000  -> Vegetasi rapat
   (3,3): (0.05 - 0.10) / (0.05 + 0.10) = -0.05 / 0.15 = -0.3333  -> Air/awan
Piksel vegetasi (NDVI >= 0,2) = 7 -> luas = 7 x 900 m2 = 6300 m2
Perubahan luas = 7200 - 6300 = 900 m2 = 14.29% dari luas awal
   NDVI = (0.225 - 0.025) / (0.225 + 0.025) = 0.8000  (tetap sama)
```
