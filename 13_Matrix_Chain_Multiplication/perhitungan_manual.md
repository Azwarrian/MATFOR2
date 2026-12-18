# Perhitungan Manual — Matrix Chain Multiplication

Mengalikan matriks berukuran (a × b) dengan (b × c) membutuhkan **a × b × c perkalian skalar**.
Pada rantai A1·A2·A3·A4, hasil kalinya sama untuk semua cara memberi kurung, tetapi jumlah perkalian skalar
berbeda. Pemrograman dinamis (DP) mencari urutan termurah. Semua angka di bawah **sama** dengan output
`python main.py` bagian A.

Rumus DP:

```
m[i,i] = 0
m[i,j] = min ( m[i,k] + m[k+1,j] + p(i−1) × p(k) × p(j) )   untuk k = i, …, j−1
s[i,j] = k yang memberi nilai minimum
```

---

## 1. Data (contoh dari jurnal)

p = [10, 30, 5, 60, 20] → p0 = 10, p1 = 30, p2 = 5, p3 = 60, p4 = 20

| Matriks | Ukuran |
|---|---|
| A1 | 10 × 30 |
| A2 | 30 × 5 |
| A3 | 5 × 60 |
| A4 | 60 × 20 |

## 2. Rantai panjang 2

| m[i,j] | Perhitungan | Hasil |
|---|---|---|
| m[1,2] | p0 × p1 × p2 = 10 × 30 × 5 | **1500** |
| m[2,3] | p1 × p2 × p3 = 30 × 5 × 60 | **9000** |
| m[3,4] | p2 × p3 × p4 = 5 × 60 × 20 | **6000** |

## 3. Rantai panjang 3

**m[1,3]** (A1·A2·A3):

- k = 1: m[1,1] + m[2,3] + p0 × p1 × p3 = 0 + 9000 + 10 × 30 × 60 = 0 + 9000 + 18000 = 27000
- k = 2: m[1,2] + m[3,3] + p0 × p2 × p3 = 1500 + 0 + 10 × 5 × 60 = 1500 + 3000 = **4500** ← minimum

m[1,3] = **4500**, s[1,3] = **2**

**m[2,4]** (A2·A3·A4):

- k = 2: m[2,2] + m[3,4] + p1 × p2 × p4 = 0 + 6000 + 30 × 5 × 20 = 6000 + 3000 = **9000** ← minimum
- k = 3: m[2,3] + m[4,4] + p1 × p3 × p4 = 9000 + 0 + 30 × 60 × 20 = 9000 + 36000 = 45000

m[2,4] = **9000**, s[2,4] = **2**

## 4. Rantai panjang 4

**m[1,4]** (A1·A2·A3·A4):

- k = 1: m[1,1] + m[2,4] + p0 × p1 × p4 = 0 + 9000 + 10 × 30 × 20 = 9000 + 6000 = 15000
- k = 2: m[1,2] + m[3,4] + p0 × p2 × p4 = 1500 + 6000 + 10 × 5 × 20 = 7500 + 1000 = **8500** ← minimum
- k = 3: m[1,3] + m[4,4] + p0 × p3 × p4 = 4500 + 0 + 10 × 60 × 20 = 4500 + 12000 = 16500

m[1,4] = **8500**, s[1,4] = **2**

## 5. Tabel hasil

Tabel m:

| | j = 1 | j = 2 | j = 3 | j = 4 |
|---|---|---|---|---|
| i = 1 | 0 | 1500 | 4500 | **8500** |
| i = 2 | – | 0 | 9000 | 9000 |
| i = 3 | – | – | 0 | 6000 |
| i = 4 | – | – | – | 0 |

Tabel s:

| | j = 2 | j = 3 | j = 4 |
|---|---|---|---|
| i = 1 | 1 | 2 | 2 |
| i = 2 | – | 2 | 2 |
| i = 3 | – | – | 3 |

## 6. Membaca urutan kurung dari tabel s

- s[1,4] = 2 → pisah menjadi (A1·A2) dan (A3·A4)
- s[1,2] = 1 → (A1·A2) tidak perlu dipisah lagi
- s[3,4] = 3 → (A3·A4) tidak perlu dipisah lagi

Urutan optimal: **((A1 × A2) × (A3 × A4))**

Cek biaya: A1·A2 = 10 × 30 × 5 = 1500 (hasil 10 × 5); A3·A4 = 5 × 60 × 20 = 6000 (hasil 5 × 20);
(10 × 5)·(5 × 20) = 10 × 5 × 20 = 1000. Total = 1500 + 6000 + 1000 = **8500** ✓

## 7. Cek dengan menghitung semua urutan (brute force)

Untuk 4 matriks ada bilangan Catalan C3 = 5 cara memberi kurung:

| Urutan | Perhitungan | Total |
|---|---|---|
| (A1(A2(A3A4))) | 6000 + 30×5×20 + 10×30×20 = 6000 + 3000 + 6000 | 15000 |
| (A1((A2A3)A4)) | 9000 + 30×60×20 + 10×30×20 = 9000 + 36000 + 6000 | 51000 |
| **((A1A2)(A3A4))** | 1500 + 6000 + 10×5×20 = 1500 + 6000 + 1000 | **8500** |
| ((A1(A2A3))A4) | 9000 + 10×30×60 + 10×60×20 = 9000 + 18000 + 12000 | 39000 |
| (((A1A2)A3)A4) | 1500 + 10×5×60 + 10×60×20 = 1500 + 3000 + 12000 | 16500 |

Nilai terkecil memang **8500**, sama dengan DP. Urutan terburuk (51000) 6 kali lebih mahal.

## 8. Catatan tentang angka di jurnal

Jurnal memakai contoh p = [10, 30, 5, 60, 20] yang sama dan nilai m[1,2] = 1500, m[2,3] = 9000,
m[3,4] = 6000 sama dengan perhitungan di atas. Namun jurnal menuliskan m[1,3] = 13500, m[2,4] = 18000,
m[1,4] = 20500 dan urutan (A1 × (A2 × (A3 × A4))) dengan total 15000. Jika dihitung ulang dengan rumus DP
yang sama (dan dicek dengan brute force pada tabel bagian 7), hasilnya m[1,3] = 4500, m[2,4] = 9000,
m[1,4] = **8500** dengan urutan **((A1 × A2) × (A3 × A4))**. Program juga menghitung jumlah perkalian
yang benar-benar terjadi saat mengalikan matriks dan hasilnya sama (8500). Jadi gunakan angka 8500 untuk
latihan, dan sebutkan perbedaan ini jika dosen menanyakan jurnalnya.

## 9. Cocokkan dengan output program

```
   m[1,4]:
      k = 1: m[1,1] + m[2,4] + p0 x p1 x p4 = 0 + 9000 + 10 x 30 x 20 = 15000
      k = 2: m[1,2] + m[3,4] + p0 x p2 x p4 = 1500 + 6000 + 10 x 5 x 20 = 8500
      k = 3: m[1,3] + m[4,4] + p0 x p3 x p4 = 4500 + 0 + 10 x 60 x 20 = 16500
Biaya minimum m[1,4] = 8500, urutan optimal = ((A1 x A2) x (A3 x A4))
```
