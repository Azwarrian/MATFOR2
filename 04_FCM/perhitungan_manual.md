# Perhitungan Manual — Fuzzy C-Means (FCM)

Contoh: 6 data (2 indikator), c = 2 klaster, pembobot m = 2, **iterasi pertama** dihitung lengkap.
Hasilnya **sama** dengan output `python main.py` bagian A.

**Alat:** kalkulator biasa. Simpan 6 desimal saat menghitung.

---

## 1. Rumus (m = 2)

1. Pusat klaster: **V_kj = Σᵢ (u_ik² · x_ij) / Σᵢ u_ik²**
2. Jarak kuadrat: **d_ik² = (x_i1 − V_k1)² + (x_i2 − V_k2)²**
3. Fungsi objektif: **P_t = Σᵢ Σ_k d_ik² · u_ik²**
4. Keanggotaan baru (m = 2): **u_ik = (1/d_ik²) / Σ_j (1/d_ij²)**
5. Berhenti bila |P_t − P_(t−1)| < ξ (ξ = 0,00001) atau iterasi > MaxIter.
6. Validitas: **PCI = (1/n) Σᵢ Σ_k u_ik²** (makin dekat 1 makin tegas pengelompokannya).

---

## 2. Soal

| Data | x₁ | x₂ | u_i1 awal | u_i2 awal |
|---|---|---|---|---|
| 1 | 1 | 2 | 0,7 | 0,3 |
| 2 | 2 | 1 | 0,6 | 0,4 |
| 3 | 2 | 3 | 0,8 | 0,2 |
| 4 | 7 | 8 | 0,3 | 0,7 |
| 5 | 8 | 7 | 0,2 | 0,8 |
| 6 | 8 | 9 | 0,4 | 0,6 |

(Matriks keanggotaan awal biasanya diisi acak dengan syarat tiap baris berjumlah 1.)

---

## 3. Langkah 1 — Hitung u² dan u²·x

| i | u_i1² | u_i1²·x₁ | u_i1²·x₂ | u_i2² | u_i2²·x₁ | u_i2²·x₂ |
|---|---|---|---|---|---|---|
| 1 | 0,49 | 0,49 | 0,98 | 0,09 | 0,09 | 0,18 |
| 2 | 0,36 | 0,72 | 0,36 | 0,16 | 0,32 | 0,16 |
| 3 | 0,64 | 1,28 | 1,92 | 0,04 | 0,08 | 0,12 |
| 4 | 0,09 | 0,63 | 0,72 | 0,49 | 3,43 | 3,92 |
| 5 | 0,04 | 0,32 | 0,28 | 0,64 | 5,12 | 4,48 |
| 6 | 0,16 | 1,28 | 1,44 | 0,36 | 2,88 | 3,24 |
| **Σ** | **1,78** | **4,72** | **5,70** | **1,78** | **11,92** | **12,10** |

## 4. Langkah 2 — Pusat klaster

V₁ = (4,72/1,78 ; 5,70/1,78) = **(2,651685 ; 3,202247)**
V₂ = (11,92/1,78 ; 12,10/1,78) = **(6,696629 ; 6,797753)**

## 5. Langkah 3 — Jarak kuadrat ke pusat

Contoh data 1 ke V₁: (1 − 2,651685)² + (2 − 3,202247)² = 2,728063 + 1,445398 = **4,173461**
Contoh data 1 ke V₂: (1 − 6,696629)² + (2 − 6,797753)² = 32,451582 + 23,018434 = **55,470016**

| i | d_i1² | d_i1²·u_i1² | d_i2² | d_i2²·u_i2² |
|---|---|---|---|---|
| 1 | 4,1735 | 4,1735×0,49 = 2,0450 | 55,4700 | 55,4700×0,09 = 4,9923 |
| 2 | 5,2746 | ×0,36 = 1,8989 | 55,6723 | ×0,16 = 8,9076 |
| 3 | 0,4656 | ×0,64 = 0,2980 | 36,4813 | ×0,04 = 1,4593 |
| 4 | 41,9263 | ×0,09 = 3,7734 | 1,5374 | ×0,49 = 0,7533 |
| 5 | 43,0274 | ×0,04 = 1,7211 | 1,7397 | ×0,64 = 1,1134 |
| 6 | 62,2184 | ×0,16 = 9,9549 | 6,5487 | ×0,36 = 2,3575 |
| **Σ** | | **19,6913** | | **19,5834** |

## 6. Langkah 4 — Fungsi objektif

P₁ = 19,6913 + 19,5834 = **39,2746** (program: 39.2746)

Karena P₀ = 0, |P₁ − P₀| = 39,2746 > ξ → **lanjut iterasi**.

## 7. Langkah 5 — Keanggotaan baru

u_i1 = (1/d_i1²) / (1/d_i1² + 1/d_i2²)

| i | 1/d_i1² | 1/d_i2² | jumlah | u_i1 | u_i2 |
|---|---|---|---|---|---|
| 1 | 0,2396 | 0,0180 | 0,2576 | **0,9300** | **0,0700** |
| 2 | 0,1896 | 0,0180 | 0,2076 | **0,9135** | **0,0865** |
| 3 | 2,1478 | 0,0274 | 2,1752 | **0,9874** | **0,0126** |
| 4 | 0,0239 | 0,6504 | 0,6743 | **0,0354** | **0,9646** |
| 5 | 0,0232 | 0,5748 | 0,5981 | **0,0389** | **0,9611** |
| 6 | 0,0161 | 0,1527 | 0,1688 | **0,0952** | **0,9048** |

Contoh baris 1: 0,239610 / 0,257638 = 0,9300.

Keanggotaan langsung menjadi lebih tegas: data 1–3 condong ke klaster 1, data 4–6 ke klaster 2.

---

## 8. Iterasi berikutnya

Ulangi langkah 1–5 memakai u yang baru. Program berhenti pada **iterasi ke-5** karena |P₅ − P₄| < 0,00001:

- P akhir = **5,2592**
- V₁ = (1,6628 ; 1,9971), V₂ = (7,6620 ; 8,0019)
- u_i1 akhir = 0,9946 ; 0,9865 ; 0,9808 ; 0,0067 ; 0,0169 ; 0,0123
- Klaster: data 1, 2, 3 → **klaster 1**; data 4, 5, 6 → **klaster 2**
- PCI = (Σ semua u²)/6 = **0,9757** (sangat tegas karena dua kelompok terpisah jauh)

---

## 9. Hubungan dengan jurnal

Jurnal JASIE memakai langkah yang sama untuk 38 kab/kota di Jawa Timur berdasarkan indikator
kesejahteraan, mencoba c = 3 sampai 10, dan memilih c = 3 karena PCI terbaik (0,531075).
Program `main.py` mengulang prosedur itu pada data simulasi 38 wilayah (5 indikator):
PCI terbesar juga di c = 3, lalu wilayah dikelompokkan menjadi sejahtera tinggi/sedang/rendah.

## 10. Cocokkan dengan output program

```
   V1 = (2.651685, 3.202247)
   V2 = (6.696629, 6.797753)
 i |      d1^2  d1^2*u1^2 |      d2^2  d2^2*u2^2
 1 |    4.1735     2.0450 |   55.4700     4.9923
Langkah 4 - fungsi objektif P1 = 39.2746
 1 |   0.2396   0.0180   0.2576 | 0.9300 0.0700
Konvergen (5 iterasi, xi = 1e-5): P = 5.2592
```
