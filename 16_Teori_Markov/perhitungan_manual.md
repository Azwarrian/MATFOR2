# Perhitungan Manual — Teori Markov (Rantai Markov)

Rantai Markov memodelkan perpindahan pelanggan antar merek. Peluang pindah hanya bergantung pada merek
sekarang (sifat Markov). Semua angka di bawah **sama** dengan output `python main.py` bagian A.

Rumus:

```
π(t+1) = π(t) × P          (π = vektor baris pangsa pasar, P = matriks transisi)
steady state: π = π × P  dan  π1 + π2 + π3 = 1
```

---

## 1. Data

Tiga merek: Netflix (N), Disney+ (D), Lainnya (L).

Matriks transisi P (baris = merek sekarang, kolom = merek periode berikutnya):

| dari \ ke | N | D | L | Jumlah |
|---|---|---|---|---|
| **N** | 0,8 | 0,1 | 0,1 | 1 |
| **D** | 0,2 | 0,7 | 0,1 | 1 |
| **L** | 0,1 | 0,2 | 0,7 | 1 |

Contoh membaca: pelanggan Disney+ periode ini, 20% pindah ke Netflix, 70% tetap, 10% pindah ke merek lain.

Pangsa pasar awal: **π(0) = (0,4; 0,3; 0,3)**

## 2. Pangsa pasar periode 1

Kalikan vektor baris π(0) dengan **kolom** P:

- N: 0,4 × 0,8 + 0,3 × 0,2 + 0,3 × 0,1 = 0,32 + 0,06 + 0,03 = **0,41**
- D: 0,4 × 0,1 + 0,3 × 0,7 + 0,3 × 0,2 = 0,04 + 0,21 + 0,06 = **0,31**
- L: 0,4 × 0,1 + 0,3 × 0,1 + 0,3 × 0,7 = 0,04 + 0,03 + 0,21 = **0,28**

π(1) = (0,41; 0,31; 0,28) → jumlah tetap 1 ✓

## 3. Pangsa pasar periode 2 dan 3

π(2):

- N: 0,41 × 0,8 + 0,31 × 0,2 + 0,28 × 0,1 = 0,328 + 0,062 + 0,028 = **0,418**
- D: 0,41 × 0,1 + 0,31 × 0,7 + 0,28 × 0,2 = 0,041 + 0,217 + 0,056 = **0,314**
- L: 0,41 × 0,1 + 0,31 × 0,1 + 0,28 × 0,7 = 0,041 + 0,031 + 0,196 = **0,268**

π(3):

- N: 0,418 × 0,8 + 0,314 × 0,2 + 0,268 × 0,1 = 0,3344 + 0,0628 + 0,0268 = **0,4240**
- D: 0,418 × 0,1 + 0,314 × 0,7 + 0,268 × 0,2 = 0,0418 + 0,2198 + 0,0536 = **0,3152**
- L: 0,418 × 0,1 + 0,314 × 0,1 + 0,268 × 0,7 = 0,0418 + 0,0314 + 0,1876 = **0,2608**

## 4. Steady state (keseimbangan jangka panjang)

Misalkan π = (π1, π2, π3) tidak berubah lagi: π = π × P.

Persamaan kolom 1: π1 = 0,8π1 + 0,2π2 + 0,1π3 → 0,2π1 − 0,2π2 − 0,1π3 = 0 → ×10:

**(i) 2π1 − 2π2 − π3 = 0**

Persamaan kolom 2: π2 = 0,1π1 + 0,7π2 + 0,2π3 → −0,1π1 + 0,3π2 − 0,2π3 = 0 → ×10:

**(ii) −π1 + 3π2 − 2π3 = 0**

Syarat jumlah: **(iii) π1 + π2 + π3 = 1**

Penyelesaian:

1. Dari (i): π3 = 2π1 − 2π2
2. Masukkan ke (ii): −π1 + 3π2 − 2(2π1 − 2π2) = 0 → −5π1 + 7π2 = 0 → **π2 = 5π1/7**
3. π3 = 2π1 − 2 × 5π1/7 = 14π1/7 − 10π1/7 = **4π1/7**
4. Masukkan ke (iii): π1 + 5π1/7 + 4π1/7 = 16π1/7 = 1 → **π1 = 7/16**

Hasil: **π1 = 7/16 = 0,4375**, **π2 = 5/16 = 0,3125**, **π3 = 4/16 = 0,25**

Cek kolom 3: 0,1 × 0,4375 + 0,1 × 0,3125 + 0,7 × 0,25 = 0,04375 + 0,03125 + 0,175 = 0,25 ✓

Artinya dalam jangka panjang Netflix memegang 43,75% pasar, Disney+ 31,25%, merek lain 25%, berapa pun
pangsa awalnya.

## 5. Hubungan dengan nilai eigen

Steady state adalah **vektor eigen kiri** P untuk nilai eigen λ = 1. Program menghitung nilai eigen P =
1; 0,6; 0,6. Nilai eigen kedua (0,6) menunjukkan kecepatan menuju keseimbangan: selisih π(t) dengan
steady state mengecil kira-kira 0,6ᵗ. Pada contoh ini π(t) yang dibulatkan 4 desimal sudah sama dengan
steady state mulai periode 16.

## 6. Cocokkan dengan output program

```
pi(1):
   Netflix : 0.4000x0.8 + 0.3000x0.2 + 0.3000x0.1 = 0.4100
pi(3):
   Netflix : 0.4180x0.8 + 0.3140x0.2 + 0.2680x0.1 = 0.4240
   hasil: pi1 = 7/16, pi2 = 5/16, pi3 = 4/16
   = 0.4375, 0.3125, 0.2500
Cek metode eigen: nilai eigen P = [1.  0.6 0.6], vektor eigen kiri (lambda=1) dinormalisasi = [0.4375 0.3125 0.25  ]
```
