# 12 — Eksponensial (Single Exponential Smoothing)

## Jurnal yang dipakai

| | |
|---|---|
| **Judul** | Forecasting Metode Single Exponential Smoothing dalam Meramalkan Penjualan Barang |
| **Penulis** | Deni Reskianto, Mula Agung Barata, Sahri |
| **Jurnal** | *Jurnal Informatika Polinema (JIP)*, Vol. 9, No. 4, hlm. 435–444, 2023 |
| **Link** | https://jurnal.polinema.ac.id/index.php/jip/article/view/3966 |
| **DOI** | https://doi.org/10.33795/jip.v9i4.1405 |

## Ringkasan jurnal

Jurnal ini meramalkan penjualan barang (kasur, lemari, meja, kursi) di sebuah toko perlengkapan di
Bojonegoro dengan Single Exponential Smoothing memakai data Januari 2019 – Januari 2023. Nilai α dipilih
berdasarkan MAPE terkecil. Hasil di abstrak: kasur α = 0,3 (ramalan 23,65; MAD 3,18; MSE 18,97;
MAPE 14,68%), lemari α = 0,2 (ramalan 18,35; MAPE 16,60%), meja α = 0,3 (ramalan 25,80; MAPE 17,44%).

## Rumus inti

```
F(t+1) = α·X(t) + (1 − α)·F(t),   F(1) = X(1)
       = Σ α(1 − α)^k · X(t−k) + (1 − α)^t · F(1)     ← bobot meluruh eksponensial
MAD = rata-rata |e|,  MSE = rata-rata e²,  MAPE = rata-rata |e|/X × 100%,  e = X − F
```

## Isi folder

| File | Isi |
|---|---|
| `main.py` | SES dari nol, pemilihan α dengan MAPE, peramalan 4 produk Jan 2019 – Jan 2023 (simulasi), 5 grafik |
| `perhitungan_manual.md` | Data 8 bulan dihitung tangan: F(t), galat, MAD, MSE, MAPE, bobot eksponensial, pemilihan α |
| `grafik/` | Grafik hasil program |

## Cara menjalankan

```bash
pip install numpy matplotlib
python main.py
```

## Penjelasan grafik (kenapa eksponensial membantu topik jurnal)

| Grafik | Yang ditunjukkan |
|---|---|
| `eks_01_contoh_manual.png` | Data aktual vs ramalan contoh manual dan bobot α(1−α)^k yang meluruh. |
| `eks_02_bobot_eksponensial.png` | Bobot untuk α = 0,1/0,3/0,5/0,9: α besar cepat melupakan data lama. |
| `eks_03_peramalan_4_produk.png` | Ramalan Feb 2023: kasur 23,64 (α 0,3), lemari 18,35 (α 0,2), meja 25,68 (α 0,3), kursi 27,48 (α 0,2). |
| `eks_04_mape_vs_alpha.png` | Kurva MAPE terhadap α; titik terendah = α yang dipilih (cara jurnal). |
| `eks_05_respons_alpha_dan_perbandingan.png` | α kecil halus tetapi lambat saat penjualan naik; SES jauh lebih baik dari ramalan naif. |

## Catatan

- Data penjualan 4 produk adalah **data simulasi** yang dibuat mirip hasil jurnal (α terbaik dan ramalan
  kasur/lemari/meja hampir sama dengan jurnal), bukan data asli toko. Nilai MAD/MSE simulasi tidak persis
  sama dengan jurnal.
- Galat dihitung mulai bulan ke-2 karena F(1) = X(1).
