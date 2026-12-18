# Perhitungan Manual — Log Likelihood (MLE Regresi Logistik Biner)

Pada regresi logistik biner, peluang kejadian (misalnya mahasiswa datang tepat waktu, y = 1) adalah

**p = 1 / (1 + e^(−(b0 + b1·x)))**

Parameter b dicari dengan **Maximum Likelihood Estimation (MLE)**: pilih b yang membuat
**log-likelihood** paling besar:

**LL(b) = Σ [ yᵢ ln(pᵢ) + (1 − yᵢ) ln(1 − pᵢ) ]**

Semua angka di bawah **sama** dengan output `python main.py` bagian A.

---

## 1. Data

| i | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| x | 0 | 1 | 1 | 2 | 3 | 4 |
| y | 1 | 1 | 1 | 0 | 1 | 0 |

## 2. Log-likelihood awal (b0 = 0, b1 = 0)

Semua z = 0 → p = 1/(1 + e⁰) = **0,5**. Setiap suku = ln(0,5) = −0,693147.

LL(0, 0) = 6 × (−0,693147) = **−4,158883**

## 3. Iterasi Newton-Raphson ke-1

Rumus: b_baru = b + I⁻¹ U, dengan U = Xᵀ(y − p) dan I = Xᵀ W X, W = p(1 − p).

**Skor U** (y − p = 0,5; 0,5; 0,5; −0,5; 0,5; −0,5):

- U₀ = Σ (y − p) = 0,5 + 0,5 + 0,5 − 0,5 + 0,5 − 0,5 = **1**
- U₁ = Σ x(y − p) = 0 + 0,5 + 0,5 − 1 + 1,5 − 2 = **−0,5**

**Matriks informasi I** (W = 0,5 × 0,5 = 0,25 untuk semua data):

- Σ W = 6 × 0,25 = **1,5**
- Σ W x = 0,25 × (0 + 1 + 1 + 2 + 3 + 4) = 0,25 × 11 = **2,75**
- Σ W x² = 0,25 × (0 + 1 + 1 + 4 + 9 + 16) = 0,25 × 31 = **7,75**

```
I = | 1,5   2,75 |       det(I) = 1,5 × 7,75 − 2,75² = 11,625 − 7,5625 = 4,0625
    | 2,75  7,75 |
I⁻¹ = (1/4,0625) × |  7,75  −2,75 |
                   | −2,75   1,5  |
```

**Langkah** = I⁻¹ U:

- Δb0 = (7,75 × 1 − 2,75 × (−0,5)) / 4,0625 = (7,75 + 1,375) / 4,0625 = 9,125 / 4,0625 = **2,246154**
- Δb1 = (−2,75 × 1 + 1,5 × (−0,5)) / 4,0625 = (−2,75 − 0,75) / 4,0625 = −3,5 / 4,0625 = **−0,861538**

b(1) = (0 + 2,246154; 0 − 0,861538) = **(2,246154; −0,861538)**

## 4. Log-likelihood setelah iterasi 1

| x | y | z = 2,246154 − 0,861538x | p = 1/(1+e^−z) | suku |
|---|---|---|---|---|
| 0 | 1 | 2,246154 | 0,904318 | ln(0,904318) = −0,100574 |
| 1 | 1 | 1,384615 | 0,799731 | ln(0,799731) = −0,223480 |
| 1 | 1 | 1,384615 | 0,799731 | −0,223480 |
| 2 | 0 | 0,523077 | 0,627867 | ln(1 − 0,627867) = −0,988504 |
| 3 | 1 | −0,338462 | 0,416183 | ln(0,416183) = −0,876630 |
| 4 | 0 | −1,200000 | 0,231475 | ln(1 − 0,231475) = −0,263282 |

LL(b(1)) = −0,100574 − 0,223480 − 0,223480 − 0,988504 − 0,876630 − 0,263282 = **−2,675950**

LL naik dari −4,158883 menjadi −2,675950 → parameter baru lebih cocok dengan data.

## 5. Iterasi berikutnya (dihitung program dengan rumus yang sama)

| Iterasi | b0 | b1 | LL |
|---|---|---|---|
| 0 | 0 | 0 | −4,158883 |
| 1 | 2,246154 | −0,861538 | −2,675949 |
| 2 | 3,096641 | −1,167619 | −2,565240 |
| 3 | 3,334593 | −1,250591 | −2,560005 |
| 4 | 3,350406 | −1,256008 | −2,559985 |
| 5 | 3,350471 | −1,256030 | −2,559985 |

MLE: **b0 = 3,3505, b1 = −1,2560**, LL maksimum = **−2,559985**.
Odds ratio = e^(−1,2560) = **0,2848** (tiap x naik 1, odds y = 1 tinggal ±28%).

## 6. Uji rasio likelihood

G = 2 × [LL(model) − LL(tanpa prediktor)] = 2 × (−2,559985 − (−4,158883)) = 2 × 1,598898 = **3,1978**

Bandingkan dengan χ²(db = 1; α = 0,05) = 3,841. Karena 3,1978 < 3,841 (p = 0,0737), pengaruh x **belum
signifikan** — wajar karena datanya hanya 6. Pada studi kasus 35 mahasiswa (bagian B program) diperoleh
G = 14,19 dengan db = 3 dan p = 0,0027, sehingga model signifikan, mirip dengan jurnal (p = 0,003).

## 7. Cocokkan dengan output program

```
LL pada b = (0, 0): semua p = 0.5 -> LL = 6 x ln(0.5) = 6 x -0.693147 = -4.158883
   U = X^T (y - p) = [ 1.  -0.5]
   I = X^T W X = [[1.5, 2.75], [2.75, 7.75]], det(I) = 4.062500
   langkah = I^-1 U = [ 2.246154 -0.861538]
   b(1) = [ 2.246154 -0.861538], LL(b(1)) = -2.675949
Uji rasio likelihood: G = 2 x (-2.559985 - (-4.158883)) = 3.1978; chi2(1; 0.05) = 3.841 -> p = 0.0737 (tidak signifikan)
```

> Selisih −2,675950 (tangan) vs −2,675949 (program) karena pembulatan 6 desimal di tiap suku.
