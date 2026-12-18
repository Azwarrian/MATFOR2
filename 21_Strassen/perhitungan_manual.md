# Perhitungan Manual — Algoritma Strassen

Perkalian dua matriks 2 × 2 cara biasa butuh **8 perkalian**. Strassen menemukan cara dengan **7
perkalian** (ditambah lebih banyak penjumlahan). Jika diterapkan berulang pada blok matriks besar,
kompleksitasnya turun dari O(n³) menjadi O(n^log₂7) ≈ O(n^2,807). Semua angka di bawah **sama** dengan
output `python main.py` bagian A.

---

## 1. Data

```
A = | 1  3 |      B = | 6  8 |
    | 7  5 |          | 4  2 |
```

A11 = 1, A12 = 3, A21 = 7, A22 = 5; B11 = 6, B12 = 8, B21 = 4, B22 = 2.

## 2. Tujuh perkalian Strassen

| | Rumus | Perhitungan | Hasil |
|---|---|---|---|
| M1 | (A11 + A22)(B11 + B22) | (1 + 5)(6 + 2) = 6 × 8 | **48** |
| M2 | (A21 + A22) × B11 | (7 + 5) × 6 = 12 × 6 | **72** |
| M3 | A11 × (B12 − B22) | 1 × (8 − 2) = 1 × 6 | **6** |
| M4 | A22 × (B21 − B11) | 5 × (4 − 6) = 5 × (−2) | **−10** |
| M5 | (A11 + A12) × B22 | (1 + 3) × 2 = 4 × 2 | **8** |
| M6 | (A21 − A11)(B11 + B12) | (7 − 1)(6 + 8) = 6 × 14 | **84** |
| M7 | (A12 − A22)(B21 + B22) | (3 − 5)(4 + 2) = (−2) × 6 | **−12** |

## 3. Menyusun hasil C

- C11 = M1 + M4 − M5 + M7 = 48 + (−10) − 8 + (−12) = **18**
- C12 = M3 + M5 = 6 + 8 = **14**
- C21 = M2 + M4 = 72 + (−10) = **62**
- C22 = M1 − M2 + M3 + M6 = 48 − 72 + 6 + 84 = **66**

```
C = | 18  14 |
    | 62  66 |
```

## 4. Cek dengan cara biasa (8 perkalian)

- C11 = 1 × 6 + 3 × 4 = 6 + 12 = **18** ✓
- C12 = 1 × 8 + 3 × 2 = 8 + 6 = **14** ✓
- C21 = 7 × 6 + 5 × 4 = 42 + 20 = **62** ✓
- C22 = 7 × 8 + 5 × 2 = 56 + 10 = **66** ✓

## 5. Hitungan banyak operasi

| | Perkalian | Penjumlahan/pengurangan |
|---|---|---|
| Cara biasa 2 × 2 | 8 | 4 |
| Strassen 2 × 2 | **7** | 18 |

Untuk angka biasa, hemat 1 perkalian tidak terasa. Tetapi jika A dan B adalah matriks besar yang dibagi
menjadi 4 blok, setiap "perkalian" adalah perkalian matriks blok yang mahal, sedangkan penjumlahan blok
murah. Dengan rekursi:

| Ukuran n | Cara biasa n³ | Strassen penuh 7^(log₂ n) | Hemat |
|---|---|---|---|
| 2 | 8 | 7 | 12,5% |
| 4 | 64 | 7 × 7 = 49 | 23,4% |
| 64 | 262.144 | 7⁶ = 117.649 | 55,1% |
| 1024 | 1.073.741.824 | 7¹⁰ = 282.475.249 | 73,7% |

Contoh n = 4: cara biasa 4³ = 64 perkalian. Strassen: 7 perkalian blok 2 × 2, dan tiap blok dikerjakan
lagi dengan Strassen (7 perkalian) → 7 × 7 = 49.

## 6. Hubungan dengan jurnal

Jurnal (AlphaTensor) memandang perkalian matriks sebagai **tensor**, dan setiap algoritma sebagai cara
menulis tensor itu menjadi jumlah suku sederhana; banyaknya suku = banyaknya perkalian. Strassen adalah
dekomposisi dengan 7 suku (rank 7) untuk matriks 2 × 2. AlphaTensor menemukan cara perkalian 4 × 4 dengan
**47** perkalian dalam aritmetika modulo 2, lebih sedikit dari Strassen dua tingkat (**49**).

## 7. Cocokkan dengan output program

```
   M1 = (1 + 5)(6 + 2) = 6 x 8 = 48
   M6 = (7 - 1)(6 + 8) = 6 x 14 = 84
   C11 = M1 + M4 - M5 + M7 = 48 + (-10) - 8 + (-12) = 18
   C22 = M1 - M2 + M3 + M6 = 48 - 72 + 6 + 84 = 66
   Cek cara biasa (8 perkalian): [[18, 14], [62, 66]] -> sama: True
```
