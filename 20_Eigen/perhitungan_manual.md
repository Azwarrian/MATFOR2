# Perhitungan Manual — Eigen (Nilai & Vektor Eigen pada AHP)

Pada Analytical Hierarchy Process (AHP), bobot kriteria adalah **vektor eigen utama** w dari matriks
perbandingan berpasangan A:

**A × w = λmax × w**

λmax (nilai eigen terbesar) dipakai untuk menguji konsistensi penilaian. Semua angka di bawah **sama**
dengan output `python main.py` bagian A.

---

## 1. Data: matriks perbandingan 3 kriteria

Kriteria 1 dinilai 3 kali lebih penting dari kriteria 2, 5 kali lebih penting dari kriteria 3, dan
kriteria 2 dua kali lebih penting dari kriteria 3. Kebalikannya diisi 1/nilai:

```
A = |  1    3    5  |
    | 1/3   1    2  |
    | 1/5  1/2   1  |
```

## 2. Cara normalisasi (dipakai jurnal)

**Langkah 1 — jumlah tiap kolom**

- Kolom 1: 1 + 0,333333 + 0,2 = **1,533333**
- Kolom 2: 3 + 1 + 0,5 = **4,5**
- Kolom 3: 5 + 2 + 1 = **8**

**Langkah 2 — bagi setiap elemen dengan jumlah kolomnya, lalu rata-ratakan tiap baris**

| Baris | Kolom 1 | Kolom 2 | Kolom 3 | Rata-rata = w |
|---|---|---|---|---|
| 1 | 1/1,533333 = 0,652174 | 3/4,5 = 0,666667 | 5/8 = 0,625 | **0,647947** |
| 2 | 0,333333/1,533333 = 0,217391 | 1/4,5 = 0,222222 | 2/8 = 0,25 | **0,229871** |
| 3 | 0,2/1,533333 = 0,130435 | 0,5/4,5 = 0,111111 | 1/8 = 0,125 | **0,122182** |

Bobot: kriteria 1 = 64,79%, kriteria 2 = 22,99%, kriteria 3 = 12,22% (jumlah = 1).

## 3. Nilai eigen maksimum λmax

Hitung A × w:

- Baris 1: 1 × 0,647947 + 3 × 0,229871 + 5 × 0,122182 = 0,647947 + 0,689613 + 0,610910 = **1,948470**
- Baris 2: 0,333333 × 0,647947 + 1 × 0,229871 + 2 × 0,122182 = 0,215982 + 0,229871 + 0,244364 = **0,690217**
- Baris 3: 0,2 × 0,647947 + 0,5 × 0,229871 + 1 × 0,122182 = 0,129589 + 0,114936 + 0,122182 = **0,366707**

Bagi dengan w:

- 1,948470 / 0,647947 = **3,007145**
- 0,690217 / 0,229871 = **3,002627**
- 0,366707 / 0,122182 = **3,001318**

λmax = (3,007145 + 3,002627 + 3,001318) / 3 = **3,003697**

## 4. Uji konsistensi

- CI = (λmax − n) / (n − 1) = (3,003697 − 3) / 2 = **0,001848**
- RI untuk n = 3 adalah **0,58**
- CR = CI / RI = 0,001848 / 0,58 = **0,003187** ≤ 0,1 → penilaian **konsisten**

(Jika penilaian benar-benar konsisten, λmax = n = 3. Makin jauh λmax dari n, makin tidak konsisten.)

## 5. Cek dengan persamaan karakteristik det(A − λI) = 0

Untuk matriks resiprokal 3 × 3 dengan a12 = 3, a13 = 5, a23 = 2:

det(A − λI) = (1 − λ)³ − 3(1 − λ) + a12·a23/a13 + a13/(a12·a23)
= (1 − λ)³ − 3(1 − λ) + 6/5 + 5/6
= (1 − λ)³ − 3(1 − λ) + **2,033333**

Coba λ = 3,003695 → x = 1 − λ = −2,003695:

- x³ = −8,044422
- −3x = 6,011085
- x³ − 3x + 2,033333 = −8,044422 + 6,011085 + 2,033333 = −0,000004 ≈ **0** ✓

Jadi λmax yang tepat = **3,003695** (cara normalisasi memberi 3,003697, hampir sama). Dua nilai eigen lain
adalah bilangan kompleks −0,0018 ± 0,1053i.

## 6. Metode pangkat (power method)

Mulai w₀ = (1/3, 1/3, 1/3), lalu ulangi w_baru = A × w / jumlah(A × w):

| Iterasi | Jumlah A × w | w |
|---|---|---|
| 1 | 4,677778 | (0,641330; 0,237530; 0,121140) |
| 2 | 3,021378 | (0,648585; 0,229560; 0,121855) |
| 3 | 3,002358 | (0,648337; 0,229641; 0,122021) |
| 4 | 3,003675 | (0,648329; 0,229651; 0,122020) |

Contoh iterasi 1: A × w₀ = (9/3; 3,333333/3; 1,7/3) = (3; 1,111111; 0,566667), jumlah = 4,677778,
w₁ = (3; 1,111111; 0,566667) / 4,677778 = (0,641330; 0,237530; 0,121140).

Setelah konvergen: w = (0,648329; 0,229651; 0,122020) dan jumlah A × w → λmax = 3,003695. Bobot dari cara
normalisasi (0,647947; 0,229871; 0,122182) hampir sama dengan vektor eigen eksak ini.

## 7. Penerapan pada jurnal

Jurnal memakai cara normalisasi pada matriks 4 × 4 (pekerjaan orang tua, rumah tinggal, ekonomi,
pendidikan) dan memperoleh bobot ekonomi 0,4389, rumah tinggal 0,2743, pendidikan 0,1854, pekerjaan
orang tua 0,1014, λmax = 4,0323, CI = 0,0108, CR = 0,0119. Program menghitung ulang matriks jurnal dan
mendapat angka yang sama (λmax 4,0322 dan CI 0,0107 karena pembulatan).

## 8. Cocokkan dengan output program

```
   0.652174  0.666667  0.625000   -> w1 = 0.647947
lambda_max = 3.003697
CI = (3.003697 - 3)/2 = 0.001848;  CR = CI/0.58 = 0.003187  -> konsisten (<= 0.1)
   akar real: lambda_max = 3.003695
   iterasi 1: A w = jumlah 4.677778 -> w = 0.641330, 0.237530, 0.121140
```
