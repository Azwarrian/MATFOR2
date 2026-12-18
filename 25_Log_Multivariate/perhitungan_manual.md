# Perhitungan Manual — Log Multivariate (Log-Densitas Distribusi Normal Multivariat)

Distribusi normal multivariat memperhitungkan **korelasi** antar fitur lewat matriks kovarians Σ.
Log-densitasnya:

**log p(x) = −(d/2) ln(2π) − ½ ln|Σ| − ½ (x − μ)ᵀ Σ⁻¹ (x − μ)**

Model univariat (fitur dianggap bebas) hanya menjumlahkan log-densitas tiap fitur:

**log p(x) = Σⱼ [ −½ ln(2πσⱼ²) − (xⱼ − μⱼ)² / (2σⱼ²) ]**

Data dengan log p(x) kecil (di bawah ambang log ε) dianggap anomali. Semua angka di bawah **sama** dengan
output `python main.py` bagian A.

---

## 1. Data latih (2 fitur, d = 2)

(2, 2), (3, 4), (4, 4), (5, 6), (6, 9)

## 2. Rata-rata

μ₁ = (2 + 3 + 4 + 5 + 6)/5 = 20/5 = **4**
μ₂ = (2 + 4 + 4 + 6 + 9)/5 = 25/5 = **5**

## 3. Matriks kovarians (pembagi n = 5, seperti MLE)

Selisih x − μ: (−2, −3), (−1, −1), (0, −1), (1, 1), (2, 4)

| | d₁² | d₂² | d₁d₂ |
|---|---|---|---|
| (−2, −3) | 4 | 9 | 6 |
| (−1, −1) | 1 | 1 | 1 |
| (0, −1) | 0 | 1 | 0 |
| (1, 1) | 1 | 1 | 1 |
| (2, 4) | 4 | 16 | 8 |
| **Jumlah** | **10** | **28** | **16** |

var(x₁) = 10/5 = **2**; var(x₂) = 28/5 = **5,6**; cov(x₁, x₂) = 16/5 = **3,2**

```
Σ = | 2    3,2 |
    | 3,2  5,6 |
```

Korelasi = 3,2 / √(2 × 5,6) = 3,2 / 3,3466 = 0,956 → x₁ dan x₂ hampir selalu naik bersama.

## 4. Determinan dan invers

|Σ| = 2 × 5,6 − 3,2² = 11,2 − 10,24 = **0,96**;  ln|Σ| = ln 0,96 = **−0,040822**

Σ⁻¹ = (1/0,96) × [[5,6, −3,2], [−3,2, 2]] = **[[5,833333, −3,333333], [−3,333333, 2,083333]]**

ln(2π) = ln 6,283185 = **1,837877**

## 5. Titik A = (5, 6)

d = x − μ = (1, 1)

**Jarak Mahalanobis kuadrat:**
dᵀ Σ⁻¹ d = 5,833333 × 1² + 2 × (−3,333333) × (1 × 1) + 2,083333 × 1²
= 5,833333 − 6,666667 + 2,083333 = **1,25**

**Log-densitas multivariat:**
log p(A) = −ln(2π) − ½ ln|Σ| − ½ × 1,25 = −1,837877 + 0,020411 − 0,625 = **−2,442466**

**Log-densitas univariat** (σ₁² = 2, σ₂² = 5,6):

- fitur 1: −½ ln(2π × 2) − (5 − 4)²/(2 × 2) = −½ × 2,531024 − 0,25 = −1,265512 − 0,25 = **−1,515512**
- fitur 2: −½ ln(2π × 5,6) − (6 − 5)²/(2 × 5,6) = −½ × 3,560643 − 0,089286 = −1,780322 − 0,089286 = **−1,869608**
- jumlah = **−3,385120**

## 6. Titik B = (6, 3)

d = (2, −2)

dᵀ Σ⁻¹ d = 5,833333 × 4 + 2 × (−3,333333) × (2 × (−2)) + 2,083333 × 4
= 23,333333 + 26,666667 + 8,333333 = **58,333333**

log p(B) multivariat = −1,837877 + 0,020411 − ½ × 58,333333 = −1,837877 + 0,020411 − 29,166667 = **−30,984133**

Univariat:

- fitur 1: −1,265512 − (6 − 4)²/4 = −1,265512 − 1 = **−2,265512**
- fitur 2: −1,780322 − (3 − 5)²/11,2 = −1,780322 − 0,357143 = **−2,137465**
- jumlah = **−4,402977**

## 7. Perbandingan

| Titik | log p univariat | log p multivariat |
|---|---|---|
| A (5, 6) | −3,3851 | −2,4425 |
| B (6, 3) | −4,4030 | **−30,9841** |

Menurut model univariat, B hanya sedikit kurang wajar dibanding A. Menurut model multivariat, B sangat
tidak wajar karena **melawan korelasi**: x₁ di atas rata-rata tetapi x₂ di bawah rata-rata, padahal data
latih menunjukkan keduanya naik bersama. Inilah alasan jurnal memakai model Gaussian multivariat untuk
mendeteksi anomali yang tidak terlihat jika fitur diperiksa satu per satu.

Kenapa memakai log? p(B) = e^(−30,98) = 3,5 × 10⁻¹⁴, angka yang sangat kecil. Untuk banyak fitur, perkalian
peluang bisa menjadi 0 di komputer (underflow), sedangkan penjumlahan log tetap aman.

## 8. Cocokkan dengan output program

```
|S| = 2.0 x 5.6 - 3.2^2 = 0.9600;  ln|S| = -0.040822
S^-1 = (1/0.96) x [[5.6, -3.2], [-3.2, 2.0]] = [[5.833333, -3.333333], [-3.333333, 2.083333]]
   d^T S^-1 d = 5.833333 x 1 + 2 x (-3.333333) x 1 + 2.083333 x 1 = 1.250000
   log p multivariat = ... = -2.442466
   log p univariat = (-1.515512) + (-1.869608) = -3.385120
   d^T S^-1 d = 5.833333 x 4 + 2 x (-3.333333) x -4 + 2.083333 x 4 = 58.333333
   log p multivariat = ... = -30.984133
   log p univariat = (-2.265512) + (-2.137465) = -4.402977
```
