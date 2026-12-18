# Perhitungan Manual — Eksponensial (Single Exponential Smoothing)

Single Exponential Smoothing (SES) meramalkan penjualan bulan depan dari penjualan bulan ini dan ramalan
bulan ini:

**F(t+1) = α × X(t) + (1 − α) × F(t)**, dengan **F(1) = X(1)** dan 0 < α < 1

Disebut **eksponensial** karena bobot data lama mengecil seperti α(1 − α)^k. Semua angka di bawah **sama**
dengan output `python main.py` bagian A.

---

## 1. Data

Penjualan kasur 8 bulan: **X = 20, 24, 22, 26, 23, 25, 21, 24**, dengan **α = 0,3** (jadi 1 − α = 0,7).

## 2. Menghitung ramalan satu per satu

| t | X(t) | F(t) = 0,3 × X(t−1) + 0,7 × F(t−1) | F(t) |
|---|---|---|---|
| 1 | 20 | F1 = X1 | **20** |
| 2 | 24 | 0,3 × 20 + 0,7 × 20 = 6 + 14 | **20** |
| 3 | 22 | 0,3 × 24 + 0,7 × 20 = 7,2 + 14 | **21,2** |
| 4 | 26 | 0,3 × 22 + 0,7 × 21,2 = 6,6 + 14,84 | **21,44** |
| 5 | 23 | 0,3 × 26 + 0,7 × 21,44 = 7,8 + 15,008 | **22,808** |
| 6 | 25 | 0,3 × 23 + 0,7 × 22,808 = 6,9 + 15,9656 | **22,8656** |
| 7 | 21 | 0,3 × 25 + 0,7 × 22,8656 = 7,5 + 16,00592 | **23,50592** |
| 8 | 24 | 0,3 × 21 + 0,7 × 23,50592 = 6,3 + 16,454144 | **22,754144** |

**Ramalan bulan ke-9:**
F9 = 0,3 × 24 + 0,7 × 22,754144 = 7,2 + 15,927901 = **23,127901 ≈ 23 unit**

## 3. Galat (dihitung mulai t = 2)

e(t) = X(t) − F(t)

| t | X | F | e | \|e\| | e² | \|e\| / X |
|---|---|---|---|---|---|---|
| 2 | 24 | 20 | 4 | 4 | 16 | 0,166667 |
| 3 | 22 | 21,2 | 0,8 | 0,8 | 0,64 | 0,036364 |
| 4 | 26 | 21,44 | 4,56 | 4,56 | 20,7936 | 0,175385 |
| 5 | 23 | 22,808 | 0,192 | 0,192 | 0,036864 | 0,008348 |
| 6 | 25 | 22,8656 | 2,1344 | 2,1344 | 4,555663 | 0,085376 |
| 7 | 21 | 23,50592 | −2,50592 | 2,50592 | 6,279635 | 0,119330 |
| 8 | 24 | 22,754144 | 1,245856 | 1,245856 | 1,552157 | 0,051911 |
| **Jumlah** | | | | **15,438176** | **49,857920** | **0,643379** |

Ada 7 galat, jadi:

- **MAD** = 15,438176 / 7 = **2,205454**
- **MSE** = 49,857920 / 7 = **7,122560**
- **MAPE** = 0,643379 / 7 × 100% = **9,1911%**

## 4. Kenapa disebut "eksponensial"?

Jika rumus F diuraikan terus:

F9 = α·X8 + α(1−α)·X7 + α(1−α)²·X6 + … + α(1−α)⁷·X1 + (1−α)⁸·F1

| k | Data | Bobot α(1 − α)^k |
|---|---|---|
| 0 | X8 = 24 | 0,3 × 0,7⁰ = **0,300000** |
| 1 | X7 = 21 | 0,3 × 0,7¹ = **0,210000** |
| 2 | X6 = 25 | 0,3 × 0,7² = **0,147000** |
| 3 | X5 = 23 | 0,3 × 0,7³ = **0,102900** |
| 4 | X4 = 26 | 0,3 × 0,7⁴ = **0,072030** |
| 5 | X3 = 22 | 0,3 × 0,7⁵ = **0,050421** |
| 6 | X2 = 24 | 0,3 × 0,7⁶ = **0,035295** |
| 7 | X1 = 20 | 0,3 × 0,7⁷ = **0,024706** |
| sisa | F1 = 20 | 0,7⁸ = **0,057648** |

Jumlah semua bobot = **1**. Cek:

0,3×24 + 0,21×21 + 0,147×25 + 0,1029×23 + 0,07203×26 + 0,050421×22 + 0,035295×24 + 0,024706×20 + 0,057648×20

= 7,2 + 4,41 + 3,675 + 2,3667 + 1,87278 + 1,109262 + 0,84708 + 0,49412 + 1,15296 = **23,127902** ≈ F9 ✓

(beda 0,000001 karena bobot dibulatkan 6 desimal)

Bulan terbaru diberi bobot paling besar, bulan lama makin kecil secara eksponensial. Karena itu ramalan
mengikuti pola terbaru tetapi tidak ikut naik-turun acak.

## 5. Memilih α (cara jurnal)

Jurnal mencoba beberapa α lalu memilih α dengan **MAPE terkecil**. Untuk data contoh ini, program
menghitung:

| α | 0,1 | 0,2 | 0,3 | 0,4 | 0,5 | 0,6 | 0,7 | 0,8 | 0,9 |
|---|---|---|---|---|---|---|---|---|---|
| MAPE (%) | 11,5862 | 10,2211 | 9,1911 | **8,9836** | 9,0864 | 9,7724 | 10,5271 | 11,3649 | 12,3088 |

Pada data 8 bulan ini α terbaik adalah 0,4 (MAPE 8,98%), sedikit lebih baik dari α = 0,3. Kamu bisa
mengulang langkah 2–3 dengan α = 0,4 untuk latihan. Pada studi kasus 49 bulan (bagian B), α terbaik
untuk kasur adalah 0,3, sama dengan jurnal.

## 6. Cocokkan dengan output program

```
 4     26   21.440000 = 0.3x22 + 0.7x21.200000         4.560000  4.560000  20.793600  0.175385
Ramalan bulan ke-9: F9 = 0.3x24 + 0.7x22.754144 = 23.127901
Jumlah |e| = 15.438176  -> MAD  = 15.438176 / 7 = 2.205454
Jumlah e^2 = 49.857920  -> MSE  = 49.857920 / 7 = 7.122560
Jumlah |e|/X = 0.643379 -> MAPE = 0.643379 / 7 x 100% = 9.1911%
```
