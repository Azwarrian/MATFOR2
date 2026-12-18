# 21 — Strassen (Perkalian Matriks Cepat)

## Jurnal yang dipakai

| | |
|---|---|
| **Judul** | Discovering faster matrix multiplication algorithms with reinforcement learning |
| **Penulis** | Alhussein Fawzi, Matej Balog, Aja Huang, Thomas Hubert, Bernardino Romera-Paredes, Mohammadamin Barekatain, Alexander Novikov, Francisco J. R. Ruiz, Julian Schrittwieser, Grzegorz Swirszcz, David Silver, Demis Hassabis, Pushmeet Kohli |
| **Jurnal** | *Nature*, Vol. 610, hlm. 47–53, 2022 |
| **DOI** | https://doi.org/10.1038/s41586-022-05172-4 |
| **Versi terbuka (gratis, PubMed Central)** | https://pmc.ncbi.nlm.nih.gov/articles/PMC9534758/ |

## Ringkasan jurnal

Jurnal ini memakai pembelajaran penguatan (AlphaTensor) untuk mencari algoritma perkalian matriks yang
memakai lebih sedikit perkalian. Perkalian matriks ditulis sebagai tensor, dan setiap algoritma adalah
dekomposisi tensor tersebut. Algoritma Strassen (7 perkalian untuk 2×2) menjadi titik awal pembanding.
AlphaTensor menemukan kembali algoritma yang sudah dikenal dan menemukan yang lebih baik, misalnya
perkalian 4×4 dengan 47 perkalian dalam aritmetika modulo 2 (Strassen dua tingkat: 49).

## Rumus inti

```
M1 = (A11 + A22)(B11 + B22)   M5 = (A11 + A12)B22
M2 = (A21 + A22)B11           M6 = (A21 − A11)(B11 + B12)
M3 = A11(B12 − B22)           M7 = (A12 − A22)(B21 + B22)
M4 = A22(B21 − B11)
C11 = M1 + M4 − M5 + M7,  C12 = M3 + M5,  C21 = M2 + M4,  C22 = M1 − M2 + M3 + M6
T(n) = 7T(n/2) + O(n²) → O(n^log₂7) = O(n^2,807)
```

## Isi folder

| File | Isi |
|---|---|
| `main.py` | Strassen 2×2 dan rekursif, perkalian blok biasa (pembanding), hitungan perkalian, dekomposisi tensor rank 7, uji waktu, 5 grafik |
| `perhitungan_manual.md` | Contoh 2×2 dihitung tangan: M1–M7, C, cek cara biasa, tabel jumlah perkalian |
| `grafik/` | Grafik hasil program |

## Cara menjalankan

```bash
pip install numpy matplotlib
python main.py
```

## Penjelasan grafik (kenapa Strassen membantu topik jurnal)

| Grafik | Yang ditunjukkan |
|---|---|
| `str_01_contoh_manual.png` | Nilai M1–M7 dan matriks A, B, C contoh manual. |
| `str_02_jumlah_perkalian.png` | Banyak perkalian n³ vs n^2,807: untuk n = 4096 Strassen penuh hanya ±20% perkalian cara biasa. |
| `str_03_dekomposisi_tensor.png` | Tensor perkalian 2×2 dan faktor U, V, W Strassen (rank 7), cara pandang yang dipakai AlphaTensor. |
| `str_04_waktu_rekursif.png` | Waktu nyata Strassen vs blok biasa: rasio turun dari ±1,6 (n = 128) ke ±1,2 (n = 1024) di komputer pembuat. |
| `str_05_hasil_alphatensor.png` | Matriks 4×4: 64 (biasa), 49 (Strassen), 47 (AlphaTensor, modulo 2). |

## Catatan

- Pada ukuran yang diuji (n ≤ 1024), Strassen dengan Python masih sedikit lebih lambat karena tambahan
  penjumlahan dan panggilan fungsi, tetapi selisihnya mengecil saat n membesar. Karena itu praktiknya
  memakai cara hibrida: Strassen untuk blok besar, perkalian biasa untuk blok kecil (lihat juga folder
  `13_Matrix_Chain_Multiplication`).
- Waktu bergantung pada komputer yang menjalankan.
