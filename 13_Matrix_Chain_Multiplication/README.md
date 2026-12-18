# 13 — Matrix Chain Multiplication

## Jurnal yang dipakai

| | |
|---|---|
| **Judul** | Hybrid optimization technique for matrix chain multiplication using Strassen's algorithm |
| **Penulis** | Srinivasarao Thota, Thulasi Bikku, Rakshitha T |
| **Jurnal** | *F1000Research*, Vol. 14, artikel 341, 2025 (versi 2, open access) |
| **Link** | https://f1000research.com/articles/14-341 |
| **DOI** | https://doi.org/10.12688/f1000research.162848.2 |

## Ringkasan jurnal

Jurnal ini membahas cara mempercepat perkalian rantai matriks. Urutan kurung terbaik dicari dengan
pemrograman dinamis (memoization) agar jumlah perkalian skalar minimum, lalu perkalian matriks yang besar
(n ≥ 128) dikerjakan dengan algoritma Strassen, sedangkan yang kecil dengan perkalian biasa. Contoh yang
dipakai adalah rantai 4 matriks dengan p = [10, 30, 5, 60, 20].

## Rumus inti

```
biaya (a × b)(b × c) = a · b · c perkalian skalar
m[i,j] = min_{i ≤ k < j} ( m[i,k] + m[k+1,j] + p(i−1) · p(k) · p(j) ),   m[i,i] = 0
jumlah urutan kurung = bilangan Catalan C(n−1);  DP = O(n³)
```

## Isi folder

| File | Isi |
|---|---|
| `main.py` | DP bottom-up dari nol, pembacaan urutan kurung, cek brute force semua urutan, penghitung perkalian saat mengalikan, uji waktu nyata, 5 grafik |
| `perhitungan_manual.md` | Contoh jurnal dihitung tangan: tabel m dan s, urutan optimal, 5 urutan brute force, catatan perbedaan angka jurnal |
| `grafik/` | Grafik hasil program |

## Cara menjalankan

```bash
pip install numpy matplotlib
python main.py
```

## Penjelasan grafik (kenapa algoritma ini membantu topik jurnal)

| Grafik | Yang ditunjukkan |
|---|---|
| `mcm_01_tabel_dp.png` | Tabel m dan s hasil DP; m[1,4] = 8500. |
| `mcm_02_lima_urutan_kurung.png` | Kelima urutan kurung: 8500 s.d. 51000 perkalian skalar untuk hasil yang sama. |
| `mcm_03_pohon_urutan_optimal.png` | Pohon urutan optimal ((A1A2)(A3A4)) beserta biaya tiap perkalian. |
| `mcm_04_biaya_vs_waktu_nyata.png` | Rantai p = [20, 2000, 20, 2000, 20]: urutan optimal 1,6 juta perkalian (±0,1 ms) vs terburuk 160,8 juta (±13 ms). |
| `mcm_05_dp_vs_bruteforce.png` | Jumlah urutan (Catalan) meledak eksponensial, DP hanya ±n³/6 langkah; pada rantai acak 12 matriks urutan kiri-ke-kanan (median) ±4,5 kali lebih mahal. |

## Catatan

- Pada contoh jurnal, nilai m[1,3], m[2,4], m[1,4] yang tertulis (13500, 18000, 20500) dan urutan
  A1(A2(A3A4)) berbeda dengan hasil DP standar. Hitung ulang di folder ini (dicek dengan brute force dan
  dengan menghitung perkalian yang benar-benar terjadi) memberi **m[1,4] = 8500** dengan urutan
  **((A1A2)(A3A4))**. Rincian ada di bagian 8 `perhitungan_manual.md`.
- Waktu pada grafik 4 bergantung pada komputer yang menjalankan; yang penting perbandingannya.
- Bagian Strassen dari jurnal dibahas di folder `21_Strassen`.
