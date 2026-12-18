# Perhitungan Manual — Gaussian Mixture Model (GMM) dengan Algoritma EM

Contoh kecil: 6 data 1 dimensi, 2 komponen Gaussian, **1 iterasi EM** (E-step + M-step),
lalu cek bahwa log-likelihood naik. Angkanya **sama** dengan output `python main.py` bagian A.

**Alat:** kalkulator ilmiah (`eˣ`, `ln`, `√`). Simpan 6 desimal saat menghitung, bulatkan 4 desimal di akhir.

---

## 1. Rumus

- Fungsi kepadatan normal: N(x | μ, σ²) = 1/√(2πσ²) · e^( −(x−μ)² / (2σ²) )
- Model campuran: p(x) = π₁·N(x|μ₁,σ₁²) + π₂·N(x|μ₂,σ₂²)
- **E-step** (responsibilitas): γ_ik = π_k·N(x_i|μ_k,σ_k²) / p(x_i)
- **M-step**:
  - N_k = Σ_i γ_ik
  - μ_k = Σ_i γ_ik·x_i / N_k
  - σ_k² = Σ_i γ_ik·(x_i − μ_k)² / N_k   (pakai μ_k yang baru)
  - π_k = N_k / n
- **Log-likelihood**: ln L = Σ_i ln p(x_i)

---

## 2. Soal

Data harga (misal dalam ratusan juta rupiah): x = 2, 3, 4, 6, 7, 9 (n = 6)

Parameter awal: μ₁ = 3, μ₂ = 7, σ₁² = σ₂² = 2, π₁ = π₂ = 0,5.

---

## 3. E-step

### 3a. Konstanta

1/√(2π·2) = 1/√12,566371 = 1/3,544908 = **0,282095**

Jadi N(x | μ, 2) = 0,282095 · e^( −(x−μ)²/4 )

### 3b. Nilai N dan e-pangkat

| x | (x−3)²/4 | e^(−…) | N(x\|3,2) | (x−7)²/4 | e^(−…) | N(x\|7,2) |
|---|---|---|---|---|---|---|
| 2 | 0,25 | 0,778801 | 0,219696 | 6,25 | 0,001930 | 0,000545 |
| 3 | 0 | 1 | 0,282095 | 4 | 0,018316 | 0,005167 |
| 4 | 0,25 | 0,778801 | 0,219696 | 2,25 | 0,105399 | 0,029733 |
| 6 | 2,25 | 0,105399 | 0,029733 | 0,25 | 0,778801 | 0,219696 |
| 7 | 4 | 0,018316 | 0,005167 | 0 | 1 | 0,282095 |
| 9 | 9 | 0,000123 | 0,000035 | 1 | 0,367879 | 0,103777 |

### 3c. Responsibilitas γ

π·N = 0,5 × N. Lalu γ = (π·N) / jumlah.

| i | x | π₁N₁ | π₂N₂ | p(x) = jumlah | γ_i1 | γ_i2 |
|---|---|---|---|---|---|---|
| 1 | 2 | 0,109848 | 0,000272 | 0,110120 | **0,9975** | **0,0025** |
| 2 | 3 | 0,141047 | 0,002583 | 0,143631 | **0,9820** | **0,0180** |
| 3 | 4 | 0,109848 | 0,014866 | 0,124714 | **0,8808** | **0,1192** |
| 4 | 6 | 0,014866 | 0,109848 | 0,124714 | **0,1192** | **0,8808** |
| 5 | 7 | 0,002583 | 0,141047 | 0,143631 | **0,0180** | **0,9820** |
| 6 | 9 | 0,000017 | 0,051888 | 0,051906 | **0,0003** | **0,9997** |

Contoh baris 3: γ₃₁ = 0,109848 / 0,124714 = 0,8808 → x = 4 "88% milik komponen 1".

---

## 4. M-step

### 4a. N_k, Σγx dan μ baru

| i | x | γ_i1·x | γ_i2·x |
|---|---|---|---|
| 1 | 2 | 1,9951 | 0,0049 |
| 2 | 3 | 2,9460 | 0,0540 |
| 3 | 4 | 3,5232 | 0,4768 |
| 4 | 6 | 0,7152 | 5,2848 |
| 5 | 7 | 0,1259 | 6,8741 |
| 6 | 9 | 0,0030 | 8,9970 |
| **Σ** | | **9,3084** | **21,6916** |

N₁ = Σγ_i1 = 0,9975 + 0,9820 + 0,8808 + 0,1192 + 0,0180 + 0,0003 = **2,9979**
N₂ = 6 − 2,9979 = **3,0021**

μ₁ = 9,3084 / 2,9979 = **3,1050**
μ₂ = 21,6916 / 3,0021 = **7,2254**

### 4b. Varians baru

Agar hasil tidak bergeser karena pembulatan, pakai γ dengan 6 desimal
(γ₁ = 0,997527 ; 0,982014 ; 0,880797 ; 0,119203 ; 0,017986 ; 0,000335).

| i | x | γ_i1 · (x − 3,1050)² | γ_i2 · (x − 7,2254)² |
|---|---|---|---|
| 1 | 2 | 0,997527 × 1,2211 = 1,2180 | 0,002473 × 27,3046 = 0,0675 |
| 2 | 3 | 0,982014 × 0,0110 = 0,0108 | 0,017986 × 17,8538 = 0,3211 |
| 3 | 4 | 0,880797 × 0,8010 = 0,7055 | 0,119203 × 10,4031 = 1,2401 |
| 4 | 6 | 0,119203 × 8,3809 = 0,9990 | 0,880797 × 1,5016 = 1,3226 |
| 5 | 7 | 0,017986 × 15,1709 = 0,2729 | 0,982014 × 0,0508 = 0,0499 |
| 6 | 9 | 0,000335 × 34,7508 = 0,0117 | 0,999665 × 3,1493 = 3,1482 |
| **Σ** | | **3,2179** | **6,1494** |

σ₁² = 3,2179 / 2,9979 = **1,0734**
σ₂² = 6,1494 / 3,0021 = **2,0483**

### 4c. Bobot baru

π₁ = 2,9979 / 6 = **0,4996**   π₂ = 3,0021 / 6 = **0,5004**

---

## 5. Cek log-likelihood (harus naik)

**Sebelum iterasi** (pakai kolom p(x) di tabel 3c):

ln L = ln 0,110120 + ln 0,143631 + ln 0,124714 + ln 0,124714 + ln 0,143631 + ln 0,051906
= (−2,2062) + (−1,9405) + (−2,0817) + (−2,0817) + (−1,9405) + (−2,9583) = **−13,2090**

**Sesudah iterasi** (pakai μ, σ², π baru). Contoh x = 3:

- N(3 | 3,1050 ; 1,0734) = 1/√(2π·1,0734) · e^(−(3−3,1050)²/(2·1,0734)) = 0,385061 · e^(−0,005136) = 0,383088
- N(3 | 7,2254 ; 2,0483) = 0,278749 · e^(−17,854005/4,0966) = 0,278749 · e^(−4,358250) = 0,003568
- p(3) = 0,4996·0,383088 + 0,5004·0,003568 = 0,191391 + 0,001786 = **0,193177** (program: 0,193192;
  beda di digit ke-5 karena program memakai parameter tanpa pembulatan)

| x | p(x) baru | ln p(x) baru |
|---|---|---|
| 2 | 0,109113 | −2,2154 |
| 3 | 0,193192 | −1,6441 |
| 4 | 0,143486 | −1,9415 |
| 6 | 0,100553 | −2,2971 |
| 7 | 0,137918 | −1,9811 |
| 9 | 0,064659 | −2,7386 |
| **Σ** | | **−12,8178** |

**−12,8178 > −13,2090** → log-likelihood **naik**. Inilah jaminan algoritma EM: setiap iterasi
tidak pernah menurunkan ln L. Program mengulang sampai konvergen (7 iterasi):
μ = [2,9800 ; 7,2551], σ² = [0,6669 ; 1,7853], π = [0,4885 ; 0,5115], ln L = −12,6718.

---

## 6. Cocokkan dengan output program

```
 i   x |  N(x|3,2)  N(x|7,2) |    pi*N1    pi*N2   jumlah |  gamma1  gamma2
 1   2 |  0.219696  0.000545 | 0.109848 0.000272 0.110120 |  0.9975  0.0025
 ...
   N_k = SUM gamma          = [2.9979, 3.0021]
   SUM gamma*x              = [9.3084, 21.6916]
   mu baru                  = [3.1050, 7.2254]
   SUM gamma*(x-mu_baru)^2  = [3.2179, 6.1494]
   sigma^2 baru             = [1.0734, 2.0483]
   pi baru                  = [0.4996, 0.5004]
Log-likelihood sebelum iterasi : ln L = -13.2090
Log-likelihood sesudah iterasi : ln L = -12.8178   (naik -> model makin cocok)
```

---

## 7. Pemahaman

- **GMM vs K-Means:** K-Means memberi label keras dan menganggap klaster berbentuk bulat.
  GMM memberi **probabilitas** (γ) dan tiap klaster punya varians/kovarians sendiri (bisa lonjong).
- **Hubungan dengan jurnal:** jurnal RESTI memakai GMM + EM untuk membagi harga rumah DKI Jakarta
  menjadi 3 segmen (low, mid, high profile) dan mengoptimalkan parameter lewat log-likelihood.
  Pada data simulasi di `main.py`, BIC (berbasis log-likelihood) juga memilih K = 3.
- **Kenapa pakai log?** Perkalian banyak probabilitas kecil cepat menjadi 0 di komputer (underflow);
  logaritma mengubah perkalian menjadi penjumlahan yang stabil.
