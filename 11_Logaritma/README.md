# 11 — Logaritma (Transformasi Log untuk Citra Gelap)

## Jurnal yang dipakai

| | |
|---|---|
| **Judul** | Peningkatan Kualitas Citra pada Citra Digital Gelap |
| **Penulis** | Faisal Dharma Adhinata, Ariq Cahya Wardhana, Diovianto Putra Rakhmadani, Akhmad Jayadi |
| **Jurnal** | *Jurnal E-Komtek (Elektronika-Komputer-Teknik)*, Vol. 4, No. 2, hlm. 136–144, 2020 |
| **Link** | https://jurnal.politeknik-kebumen.ac.id/E-KOMTEK/article/view/373 |
| **DOI** | https://doi.org/10.37339/e-komtek.v4i2.373 |

## Ringkasan jurnal

Jurnal ini membandingkan beberapa metode peningkatan kualitas citra untuk citra digital yang gelap:
transformasi negatif, **transformasi log**, contrast stretching, bit-plane slicing, dan histogram
equalization. Hasilnya, histogram equalization memberi tampilan terbaik karena menyebarkan histogram
lebih merata sehingga detail citra lebih mudah terlihat.

## Rumus inti

```
s = c · log(1 + r),     c = 255 / log(1 + 255)
ds/dr = c / ((1 + r) · ln 10)      (untuk log10)
```

## Isi folder

| File | Isi |
|---|---|
| `main.py` | Transformasi log + 4 metode pembanding dari jurnal (negatif, contrast stretching, bit-plane, HE) pada citra gelap simulasi, 6 grafik |
| `perhitungan_manual.md` | Citra 3×3 dihitung tangan: konstanta c, tiap piksel, rata-rata, turunan (kenapa nada gelap diregangkan), cek basis ln |
| `grafik/` | Grafik hasil program |

## Cara menjalankan

```bash
pip install numpy matplotlib
python main.py
```

## Penjelasan grafik (kenapa logaritma membantu topik jurnal)

| Grafik | Yang ditunjukkan |
|---|---|
| `log_01_contoh_manual.png` | Citra 3×3 sebelum/sesudah dan 9 titik contoh di kurva log. |
| `log_02_kurva_transformasi.png` | Kurva pemetaan semua metode; kemiringan log > 1 untuk r < 45 sehingga nada gelap diregangkan. |
| `log_03_hasil_citra.png` | Citra gelap simulasi setelah tiap metode; log dan HE memunculkan kembali rumah, pohon, tekstur. |
| `log_04_histogram.png` | Histogram citra gelap menumpuk di kiri; log dan HE menyebarkannya. |
| `log_05_perbandingan_metrik.png` | Piksel sangat gelap turun dari 69,2% menjadi 2,3% (log) dan 18,1% (HE); detail di daerah gelap naik dari 2,7 menjadi 16,9 (log) dan 21,8 (HE). |
| `log_06_log_untuk_rentang_lebar.png` | Contoh lain: log10(1 + \|F\|) membuat spektrum Fourier yang rentangnya sangat lebar bisa dilihat. |

## Catatan

- Citra pada studi kasus adalah **citra simulasi** (pemandangan buatan yang digelapkan), bukan citra dari
  jurnal. Ukuran "detail di daerah gelap" = rata-rata beda intensitas piksel bertetangga pada bagian yang
  aslinya gelap.
- Sesuai jurnal, HE memberi kontras dan detail paling besar, tetapi juga ikut memperkuat noise (langit
  tampak berbintik). Transformasi log lebih halus dan tidak bergantung pada histogram citra.
