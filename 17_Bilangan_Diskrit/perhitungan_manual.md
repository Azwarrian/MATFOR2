# Perhitungan Manual — Bilangan Diskrit (Variabel Acak Diskrit: Poisson & Antrian)

**Bilangan/variabel acak diskrit** hanya bernilai 0, 1, 2, … (dapat dicacah). Contohnya banyak penumpang
yang datang ke loket dalam 5 menit, atau banyak orang yang sedang mengantre. Jurnal memodelkan kedatangan
penumpang dengan **distribusi Poisson** dan loket dengan **model antrian M/M/1 dan M/M/2**. Semua angka di
bawah **sama** dengan output `python main.py` bagian A.

---

## 1. Distribusi Poisson

**P(X = k) = e^(−λ) × λ^k / k!**, dengan rata-rata = varians = λ

Misalkan rata-rata **λ = 3 penumpang per 5 menit**. e^(−3) = **0,049787**

| k | Perhitungan | P(X = k) |
|---|---|---|
| 0 | 0,049787 × 1 / 1 | **0,049787** |
| 1 | 0,049787 × 3 / 1 | **0,149361** |
| 2 | 0,049787 × 9 / 2 | **0,224042** |
| 3 | 0,049787 × 27 / 6 | **0,224042** |
| 4 | 0,049787 × 81 / 24 | **0,168031** |
| 5 | 0,049787 × 243 / 120 | **0,100819** |
| ≥ 6 | 1 − 0,916082 | **0,083918** |

Contoh pertanyaan:

- Peluang paling banyak 2 orang datang: P(X ≤ 2) = 0,049787 + 0,149361 + 0,224042 = **0,423190**
- Peluang lebih dari 4 orang: P(X > 4) = 1 − (0,049787 + 0,149361 + 0,224042 + 0,224042 + 0,168031)
  = 1 − 0,815263 = **0,184737**

## 2. Uji kecocokan: apakah data kedatangan berdistribusi Poisson?

Hasil pengamatan 50 interval @ 5 menit:

| k (orang) | 0 | 1 | 2 | 3 | 4 | 5 | ≥ 6 |
|---|---|---|---|---|---|---|---|
| O (frekuensi) | 2 | 7 | 11 | 12 | 9 | 5 | 4 |

**Langkah 1 — taksir λ** (kelompok ≥ 6 dihitung 6):
Σ k × O = 0×2 + 1×7 + 2×11 + 3×12 + 4×9 + 5×5 + 6×4 = 0 + 7 + 22 + 36 + 36 + 25 + 24 = 150
λ̂ = 150 / 50 = **3**

**Langkah 2 — frekuensi harapan E = 50 × P(X = k)**:
2,4894; 7,4681; 11,2021; 11,2021; 8,4016; 5,0409; 4,1959

**Langkah 3 — gabungkan kelompok yang E-nya kecil (< 5)**, lalu hitung (O − E)² / E:

| Kelompok | O | E | (O − E)² / E |
|---|---|---|---|
| 0–1 | 9 | 9,9574 | (9 − 9,9574)² / 9,9574 = **0,092056** |
| 2 | 11 | 11,2021 | (11 − 11,2021)² / 11,2021 = **0,003646** |
| 3 | 12 | 11,2021 | (12 − 11,2021)² / 11,2021 = **0,056834** |
| 4 | 9 | 8,4016 | (9 − 8,4016)² / 8,4016 = **0,042626** |
| ≥ 5 | 9 | 9,2368 | (9 − 9,2368)² / 9,2368 = **0,006073** |
| **χ²** | | | **0,201234** |

**Langkah 4 — bandingkan**: derajat bebas = 5 kelompok − 1 − 1 (λ ditaksir) = 3.
Nilai kritis χ²(0,05; 3) = 7,815. Karena 0,2012 < 7,815, **data cocok dengan distribusi Poisson**.

## 3. Model antrian satu loket (M/M/1)

λ = 3 per 5 menit = **36 orang/jam**, kecepatan layan μ = **40 orang/jam** (rata-rata 1,5 menit per orang).

- Utilisasi: ρ = λ/μ = 36/40 = **0,9** (loket sibuk 90% waktu)
- Peluang ada n orang (diskrit): Pₙ = (1 − ρ)ρⁿ → P₀ = **0,1**, P₁ = 0,1 × 0,9 = **0,09**,
  P₂ = 0,1 × 0,81 = **0,081**
- L = ρ / (1 − ρ) = 0,9 / 0,1 = **9 orang** di sistem
- Lq = ρ² / (1 − ρ) = 0,81 / 0,1 = **8,1 orang** mengantre
- W = 1 / (μ − λ) = 1/4 jam = **15 menit** di sistem
- Wq = λ / (μ(μ − λ)) = 36 / (40 × 4) = 0,225 jam = **13,5 menit** mengantre

## 4. Model antrian dua loket (M/M/2)

r = λ/μ = **0,9**, ρ = r/2 = **0,45**

**P₀** = [ r⁰/0! + r¹/1! + r² / (2! × (1 − ρ)) ]⁻¹
= [ 1 + 0,9 + 0,81 / (2 × 0,55) ]⁻¹ = [ 1,9 + 0,736364 ]⁻¹ = 1 / 2,636364 = **0,379310**

**Lq** = P₀ × r² × ρ / (2! × (1 − ρ)²) = 0,379310 × 0,81 × 0,45 / (2 × 0,3025)
= 0,138259 / 0,605 = **0,228527 orang**

- Wq = Lq / λ = 0,228527 / 36 = 0,006348 jam = **0,3809 menit**
- W = Wq + 1/μ = 0,006348 + 0,025 = 0,031348 jam = **1,8809 menit**
- L = λ × W = 36 × 0,031348 = **1,128527 orang**

## 5. Kesimpulan hitungan

| Ukuran | 1 loket | 2 loket |
|---|---|---|
| Utilisasi ρ | 0,90 | 0,45 |
| Orang mengantre Lq | 8,1 | 0,23 |
| Waktu antre Wq | 13,5 menit | 0,38 menit |
| Waktu di sistem W | 15 menit | 1,88 menit |

Menambah satu loket memangkas waktu antre dari 13,5 menit menjadi kurang dari setengah menit. Dengan
asumsi biaya di program (petugas Rp50.000/jam, waktu tunggu Rp30.000/jam per orang), total biaya
terkecil ada pada **2 loket**, sama dengan kesimpulan jurnal (M/M/2 optimal).

## 6. Cocokkan dengan output program

```
    P(X = 3) = e^-3 x 3^3 / 3! = 0.049787 x 27 / 6 = 0.224042
    P(X <= 2) = 0.049787 + 0.149361 + 0.224042 = 0.423190
    chi-kuadrat = 0.201234, db = 5 - 1 - 1 = 3, nilai kritis 5% = 7.815
           Wq = lambda/(mu(mu-lambda)) = 36/(40x4) = 0.2250 jam = 13.50 menit
           P0 = [1 + 0.90 + 0.90^2/(2! x (1-0.45))]^-1 = [1.900000 + 0.736364]^-1 = 0.379310
           Lq = P0 r^2 rho / (2! (1-rho)^2) = 0.379310 x 0.8100 x 0.45 / (2 x 0.3025) = 0.228527
```
