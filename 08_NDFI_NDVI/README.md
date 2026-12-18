# 08 — NDFI / NDVI (Normalized Difference Vegetation Index)

## Jurnal yang dipakai

| | |
|---|---|
| **Judul** | Analisis Perubahan Luas Lahan Hijau di Kota Bogor dengan Citra Landsat 8 Menggunakan Normalized Difference Vegetation Index |
| **Penulis** | Asep Denih, Irma Anggraeni, Runanto |
| **Jurnal** | *Jurnal Teknologi Informasi dan Ilmu Komputer (JTIIK)*, Universitas Brawijaya, Vol. 11, No. 6, Desember 2024 |
| **DOI / link** | https://doi.org/10.25126/jtiik.1168771 (mengarah ke https://jtiik.ub.ac.id/index.php/jtiik/article/view/8771) |
| **Indeks DOAJ (open access)** | https://doaj.org/article/8bdb2f203e464ebebc63c8b3f363dadb |

## Ringkasan jurnal

Penelitian ini menganalisis perubahan luas lahan hijau Kota Bogor dari 2015 sampai 2020 memakai citra
Landsat 8 *Collection 2 Level 2* (path 122, row 45). Dari 137 citra dipilih 7 citra bebas awan, lalu nilai
NDVI dihitung untuk memisahkan wilayah vegetasi dan non-vegetasi dengan klasifikasi berbasis ambang batas.
Hasilnya, luas vegetasi Kota Bogor bertambah 4,46 km² (laju perubahan 14,4%), dengan kenaikan terbesar di
Kecamatan Bogor Selatan.

## Rumus inti

```
NDVI = (NIR − Red) / (NIR + Red)        (Landsat 8: NIR = Band 5, Red = Band 4)
Luas = jumlah piksel × 900 m²           (1 piksel Landsat = 30 m × 30 m)
Perubahan (%) = (Luas_2020 − Luas_2015) / Luas_2015 × 100
```

## Isi folder

| File | Isi |
|---|---|
| `main.py` | Perhitungan NDVI, klasifikasi ambang, luas & perubahan 2015–2020 pada citra simulasi, 6 grafik |
| `perhitungan_manual.md` | Citra 3×3 dihitung tangan (NDVI, kelas, luas, perubahan, sifat rasio) + penjelasan NDFI |
| `grafik/` | Grafik hasil program |

## Cara menjalankan

```bash
pip install numpy matplotlib
python main.py
```

## Penjelasan grafik (kenapa NDVI membantu topik jurnal)

| Grafik | Yang ditunjukkan |
|---|---|
| `ndvi_01_contoh_manual.png` | Band NIR, Red, nilai NDVI, dan kelas tiap piksel dari contoh manual. |
| `ndvi_02_komposit_false_color.png` | Komposit false color (NIR-R-G) 2015 & 2020; vegetasi tampak merah. |
| `ndvi_03_peta_ndvi_dan_perubahan.png` | Peta NDVI kedua tahun dan peta selisih; wilayah selatan makin hijau (mirip temuan Bogor Selatan di jurnal). |
| `ndvi_04_luas_per_kelas.png` | Peta kelas 2020 dan luas tiap kelas; vegetasi naik dari 20,83 menjadi 23,29 km² (+11,8%). |
| `ndvi_05_kenapa_ndvi.png` | Dengan variasi terang-gelap, Red saja atau NIR saja tumpang tindih; NDVI memisahkan vegetasi paling jelas (daya pisah d = 4,14). |
| `ndvi_06_histogram_ndvi.png` | Sebaran NDVI bergeser ke nilai lebih tinggi pada 2020. |

## Tentang NDFI

Daftar tugas menulis **NDFI/NDVI**. Folder ini memakai **NDVI** sesuai jurnal. NDFI (*Normalized Difference
Fraction Index*) adalah indeks lain berbentuk "selisih dibagi jumlah" yang dihitung dari fraksi vegetasi hijau,
vegetasi kering, tanah, dan bayangan, biasa dipakai untuk degradasi hutan. Rumus dan satu contoh hitungnya
ada di bagian 7 `perhitungan_manual.md`.

## Catatan

- Citra pada studi kasus adalah **citra simulasi** yang meniru reflektan Band 4 & 5 Landsat 8, bukan citra
  asli Kota Bogor. Ambang kelas (0; 0,2; 0,4) adalah ambang umum NDVI, bukan nilai dari jurnal.
- Halaman JTIIK kadang memblokir akses otomatis, tetapi bisa dibuka biasa di browser; artikelnya juga
  terdaftar di DOAJ (open access).
