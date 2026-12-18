# Perhitungan Manual — Eliminasi Gauss dengan Substitusi Balik

Eliminasi Gauss mengubah sistem persamaan linear menjadi bentuk **segitiga atas** dengan operasi baris
elementer, lalu solusi dicari dari persamaan paling bawah ke atas (**substitusi balik**). Semua angka di
bawah **sama** dengan output `python main.py` bagian A.

---

## 1. Sistem persamaan

```
2x +  y + 3z = 19
 x + 2y +  z = 12
3x +  y + 2z = 17
```

Matriks diperbesar [A | b]:

```
R1: |  2   1   3 | 19 |
R2: |  1   2   1 | 12 |
R3: |  3   1   2 | 17 |
```

## 2. Eliminasi maju — kolom 1 (pivot a11 = 2)

**R2 ← R2 − (1/2) × R1** (pengali m21 = 1/2 = 0,5)

- 1 − 0,5 × 2 = 0
- 2 − 0,5 × 1 = 1,5
- 1 − 0,5 × 3 = −0,5
- 12 − 0,5 × 19 = 12 − 9,5 = 2,5

R2 = [0  1,5  −0,5 | 2,5]

**R3 ← R3 − (3/2) × R1** (pengali m31 = 1,5)

- 3 − 1,5 × 2 = 0
- 1 − 1,5 × 1 = −0,5
- 2 − 1,5 × 3 = 2 − 4,5 = −2,5
- 17 − 1,5 × 19 = 17 − 28,5 = −11,5

R3 = [0  −0,5  −2,5 | −11,5]

## 3. Eliminasi maju — kolom 2 (pivot a22 = 1,5)

**R3 ← R3 − (−0,5 / 1,5) × R2 = R3 + (1/3) × R2** (pengali m32 = −0,333333)

- −0,5 + (1/3) × 1,5 = −0,5 + 0,5 = 0
- −2,5 + (1/3) × (−0,5) = −2,5 − 0,166667 = −2,666667 (= −8/3)
- −11,5 + (1/3) × 2,5 = −11,5 + 0,833333 = −10,666667 (= −32/3)

R3 = [0  0  −2,666667 | −10,666667]

Matriks segitiga atas:

```
| 2    1      3        |  19         |
| 0    1,5   −0,5      |   2,5       |
| 0    0     −2,666667 | −10,666667  |
```

## 4. Substitusi balik

- Baris 3: −2,666667 z = −10,666667 → z = −10,666667 / −2,666667 = **4**
- Baris 2: 1,5 y − 0,5 z = 2,5 → y = (2,5 + 0,5 × 4) / 1,5 = 4,5 / 1,5 = **3**
- Baris 1: 2x + y + 3z = 19 → x = (19 − 3 − 3 × 4) / 2 = 4 / 2 = **2**

**Solusi: x = 2, y = 3, z = 4**

## 5. Cek

- 2(2) + 3 + 3(4) = 4 + 3 + 12 = **19** ✓
- 2 + 2(3) + 4 = 2 + 6 + 4 = **12** ✓
- 3(2) + 3 + 2(4) = 6 + 3 + 8 = **17** ✓

Bonus: determinan A = hasil kali diagonal segitiga atas = 2 × 1,5 × (−2,666667) = **−8**.
Karena determinan ≠ 0, solusinya tunggal (tiga bidang berpotongan di satu titik (2, 3, 4)).

## 6. Catatan pivoting

Jika pivot (elemen diagonal yang dipakai membagi) bernilai 0 atau sangat kecil, eliminasi bisa gagal atau
tidak akurat. Pivoting parsial menukar baris agar pivot adalah nilai mutlak terbesar di kolom itu. Pada
contoh ini hasilnya sama (x = 2, y = 3, z = 4) dengan atau tanpa pivoting.

## 7. Cocokkan dengan output program

```
   R2 <- R2 - (0.500000) x R1: [1.000000, 2.000000, 1.000000, 12.000000] -> [0.000000, 1.500000, -0.500000, 2.500000]
   R3 <- R3 - (1.500000) x R1: [3.000000, 1.000000, 2.000000, 17.000000] -> [0.000000, -0.500000, -2.500000, -11.500000]
   R3 <- R3 - (-0.333333) x R2: [0.000000, -0.500000, -2.500000, -11.500000] -> [0.000000, 0.000000, -2.666667, -10.666667]
   z = -10.666667 / -2.666667 = 4.000000
   y = (2.500000 - (-0.500000) x 4.000000) / 1.500000 = 3.000000
Solusi: x = 2.0000, y = 3.0000, z = 4.0000
```
