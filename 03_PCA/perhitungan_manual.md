# Perhitungan Manual — Principal Component Analysis (PCA)

Contoh 5 data berdimensi 2 (bayangkan 1 "wajah" hanya punya 2 piksel). Semua angka sama dengan
output `python main.py` bagian A. Langkahnya persis langkah eigenface di jurnal, hanya ukurannya kecil.

**Alat:** kalkulator (akar kuadrat). Simpan 6 desimal saat menghitung.

---

## 1. Soal

| Data | x₁ | x₂ |
|---|---|---|
| 1 | 1 | 2 |
| 2 | 2 | 3 |
| 3 | 3 | 3 |
| 4 | 4 | 5 |
| 5 | 5 | 7 |

Tentukan komponen utama (PC1, PC2), persentase variansi, skor PC1, dan rekonstruksi 1 komponen.

---

## 2. Langkah 1 — Rata-rata (di eigenface: "wajah rata-rata" Ψ)

x̄₁ = (1+2+3+4+5)/5 = 15/5 = **3**
x̄₂ = (2+3+3+5+7)/5 = 20/5 = **4**

## 3. Langkah 2 — Pusatkan data (Φᵢ = xᵢ − x̄)

| Data | Φ₁ = x₁ − 3 | Φ₂ = x₂ − 4 | Φ₁² | Φ₂² | Φ₁·Φ₂ |
|---|---|---|---|---|---|
| 1 | −2 | −2 | 4 | 4 | 4 |
| 2 | −1 | −1 | 1 | 1 | 1 |
| 3 | 0 | −1 | 0 | 1 | 0 |
| 4 | 1 | 1 | 1 | 1 | 1 |
| 5 | 2 | 3 | 4 | 9 | 6 |
| **Σ** | 0 | 0 | **10** | **16** | **12** |

## 4. Langkah 3 — Matriks kovarians (dibagi n − 1 = 4)

s₁₁ = 10/4 = 2,5   s₂₂ = 16/4 = 4   s₁₂ = s₂₁ = 12/4 = 3

```
C = | 2,5   3 |
    |  3    4 |
```

## 5. Langkah 4 — Nilai eigen: det(C − λI) = 0

(2,5 − λ)(4 − λ) − 3·3 = 0
10 − 2,5λ − 4λ + λ² − 9 = 0
**λ² − 6,5λ + 1 = 0**

Rumus ABC: λ = [6,5 ± √(6,5² − 4·1)] / 2 = [6,5 ± √(42,25 − 4)] / 2 = [6,5 ± √38,25] / 2

√38,25 = 6,184658

- **λ₁ = (6,5 + 6,184658)/2 = 6,342329**
- **λ₂ = (6,5 − 6,184658)/2 = 0,157671**

Cek: λ₁ + λ₂ = 6,5 = jejak C (2,5 + 4) ✓ dan λ₁·λ₂ = 1 = det C (2,5·4 − 9) ✓

## 6. Langkah 5 — Vektor eigen: (C − λI)·e = 0

**Untuk λ₁ = 6,342329:**

(2,5 − 6,342329)·a + 3·b = 0 → −3,842329·a + 3·b = 0 → b = 1,280776·a

Ambil a = 1 → (1 ; 1,280776). Panjang = √(1² + 1,280776²) = √2,640388 = 1,624927

**e₁ = (1/1,624927 ; 1,280776/1,624927) = (0,615412 ; 0,788205)**

**Untuk λ₂:** tegak lurus e₁ → **e₂ = (−0,788205 ; 0,615412)**

Cek: C·e₁ = (2,5·0,615412 + 3·0,788205 ; 3·0,615412 + 4·0,788205) = (3,903147 ; 4,999058)
λ₁·e₁ = 6,342329·(0,615412 ; 0,788205) = (3,903147 ; 4,999058) ✓ sama.

(Catatan: −e₁ juga vektor eigen yang sah. Program memilih tanda sehingga komponen terbesar positif.)

## 7. Langkah 6 — Persentase variansi yang dijelaskan

PC1 = 6,342329 / 6,5 × 100% = **97,57%**    PC2 = 0,157671 / 6,5 × 100% = **2,43%**

Artinya 2 dimensi bisa diringkas menjadi **1 dimensi** dengan kehilangan informasi hanya 2,43%.

## 8. Langkah 7 — Skor PC1 (proyeksi): zᵢ = Φᵢ · e₁

| Data | Φ | Perhitungan | zᵢ |
|---|---|---|---|
| 1 | (−2, −2) | −2·0,615412 + (−2)·0,788205 | **−2,807235** |
| 2 | (−1, −1) | −0,615412 − 0,788205 | **−1,403618** |
| 3 | (0, −1) | 0 − 0,788205 | **−0,788205** |
| 4 | (1, 1) | 0,615412 + 0,788205 | **1,403618** |
| 5 | (2, 3) | 1,230824 + 2,364615 | **3,595441** |

Cek: variansi skor = (2,807235² + 1,403618² + 0,788205² + 1,403618² + 3,595441²)/4
= (7,880568 + 1,970143 + 0,621267 + 1,970143 + 12,927196)/4 = 25,369317/4 = **6,342329 = λ₁** ✓

## 9. Langkah 8 — Rekonstruksi dari 1 komponen: x̂ = x̄ + z·e₁

Contoh data 1: x̂ = (3 ; 4) + (−2,807235)·(0,615412 ; 0,788205) = (3 − 1,727606 ; 4 − 2,212677)
= **(1,2724 ; 1,7873)** (asli: 1 ; 2)

| Data | Rekonstruksi | Asli |
|---|---|---|
| 1 | (1,2724 ; 1,7873) | (1 ; 2) |
| 2 | (2,1362 ; 2,8937) | (2 ; 3) |
| 3 | (2,5149 ; 3,3787) | (3 ; 3) |
| 4 | (3,8638 ; 5,1063) | (4 ; 5) |
| 5 | (5,2127 ; 6,8339) | (5 ; 7) |

Hasil rekonstruksi dekat dengan data asli walau hanya memakai 1 angka per data.

---

## 10. Hubungan dengan eigenface di jurnal

| Contoh manual | Eigenface (jurnal) |
|---|---|
| 1 data = 2 angka | 1 wajah = 1024 angka (32×32 piksel) |
| rata-rata (3 ; 4) | wajah rata-rata Ψ |
| e₁, e₂ | **eigenface** (vektor eigen kovarians, bisa ditampilkan sebagai gambar) |
| skor z | bobot ω = Uᵀ(Γ − Ψ) |
| pengenalan | cari bobot latih dengan jarak Euclid terkecil (nearest neighbor) |

Karena kovarians wajah berukuran 1024×1024 (besar), jurnal/Turk–Pentland memakai trik:
hitung vektor eigen v dari L = AᵀA (berukuran M×M, M = jumlah foto), lalu eigenface u = A·v.
Program `main.py` memakai trik yang sama.

---

## 11. Cocokkan dengan output program

```
Langkah 4 - persamaan karakteristik: lambda^2 - 6.5000 lambda + 1.0000 = 0
             lambda1 = 6.342329   lambda2 = 0.157671
             vektor eigen e1 = (0.615412, 0.788205)
             vektor eigen e2 = (-0.788205, 0.615412)
Langkah 5 - variansi dijelaskan: PC1 = 97.57%, PC2 = 2.43%
             data 1: (-2)*0.615412 + (-2)*0.788205 = -2.807235
             data 5: (+2)*0.615412 + (+3)*0.788205 = 3.595441
```
