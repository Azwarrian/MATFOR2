# Perhitungan Manual — Bilangan Continuous (Variabel Acak Kontinu: PERT & Distribusi Normal)

**Bilangan/variabel acak kontinu** bisa bernilai berapa saja dalam suatu selang, misalnya durasi proyek
28,37 minggu. Peluangnya dihitung dari **luas di bawah kurva** fungsi kepadatan, sehingga peluang tepat
satu nilai (misalnya P(T = 31)) adalah 0; yang dihitung selalu peluang suatu selang (P(T ≤ 31)).
Metode PERT pada jurnal memakai tiga estimasi waktu dan distribusi normal. Semua angka di bawah **sama**
dengan output `python main.py` bagian A.

Rumus:

```
te = (a + 4m + b) / 6          a = optimis, m = paling mungkin, b = pesimis
σ² = ((b − a) / 6)²
TE = Σ te jalur kritis,  σ²_T = Σ σ² jalur kritis
Z  = (Td − TE) / σ_T,   P(T ≤ Td) = Φ(Z)   (lihat tabel Z)
```

---

## 1. Data proyek (satuan minggu)

| Aktivitas | Pendahulu | a | m | b |
|---|---|---|---|---|
| A | – | 1 | 4 | 7 |
| B | A | 3 | 6 | 9 |
| C | B | 8 | 11 | 14 |
| D | B | 4 | 7 | 10 |
| E | C, D | 4 | 7 | 10 |

## 2. Waktu harapan dan varians tiap aktivitas

| Akt | te = (a + 4m + b)/6 | σ² = ((b − a)/6)² |
|---|---|---|
| A | (1 + 16 + 7)/6 = 24/6 = **4** | (6/6)² = **1** |
| B | (3 + 24 + 9)/6 = 36/6 = **6** | (6/6)² = **1** |
| C | (8 + 44 + 14)/6 = 66/6 = **11** | (6/6)² = **1** |
| D | (4 + 28 + 10)/6 = 42/6 = **7** | (6/6)² = **1** |
| E | (4 + 28 + 10)/6 = 42/6 = **7** | (6/6)² = **1** |

## 3. Hitung maju (ES = mulai paling awal, EF = ES + te)

- A: ES = 0, EF = 0 + 4 = **4**
- B: ES = 4, EF = 4 + 6 = **10**
- C: ES = 10, EF = 10 + 11 = **21**
- D: ES = 10, EF = 10 + 7 = **17**
- E: ES = max(EF C, EF D) = max(21, 17) = 21, EF = 21 + 7 = **28**

Durasi proyek **TE = 28 minggu**.

## 4. Hitung mundur (LF = selesai paling lambat, LS = LF − te) dan slack

- E: LF = 28, LS = 28 − 7 = **21**
- C: LF = LS E = 21, LS = 21 − 11 = **10**
- D: LF = LS E = 21, LS = 21 − 7 = **14**
- B: LF = min(LS C, LS D) = min(10, 14) = 10, LS = 10 − 6 = **4**
- A: LF = LS B = 4, LS = 4 − 4 = **0**

Slack = LS − ES: A = 0, B = 0, C = 0, **D = 14 − 10 = 4**, E = 0.

Aktivitas dengan slack 0 membentuk **jalur kritis A – B – C – E** (4 + 6 + 11 + 7 = 28 ✓).
Aktivitas D boleh terlambat sampai 4 minggu tanpa memundurkan proyek.

## 5. Sebaran durasi proyek

σ²_T = σ²_A + σ²_B + σ²_C + σ²_E = 1 + 1 + 1 + 1 = **4** → σ_T = √4 = **2 minggu**

Menurut teorema limit pusat, T (jumlah beberapa durasi acak) mendekati **distribusi normal**
T ~ Normal(28; 2²).

## 6. Peluang selesai tepat waktu

**a. Peluang selesai paling lambat 31 minggu**

Z = (31 − 28) / 2 = **1,5** → dari tabel Z: Φ(1,5) = **0,9332** (93,32%)

**b. Peluang selesai antara 26 dan 30 minggu**

Z₁ = (26 − 28)/2 = −1, Z₂ = (30 − 28)/2 = 1
P = Φ(1) − Φ(−1) = 0,8413 − 0,1587 = **0,6827** (68,27%)

**c. Jika target = TE = 28 minggu**

Z = 0 → Φ(0) = **0,5**. Target yang sama dengan TE hanya punya peluang 50% tepat waktu.

**d. Target dengan keyakinan 95%**

Dari tabel, Φ(Z) = 0,95 → Z ≈ 1,645.
T = TE + Z × σ_T = 28 + 1,645 × 2 = **31,29 minggu**

## 7. Cocokkan dengan output program

```
  C   8  11  14   (8+44+14)/6 = 11.00      ((14-8)/6)^2 = 1.0000     10.0  21.0  10.0  21.0   0.0
  D   4   7  10   (4+28+10)/6 =  7.00      ((10-4)/6)^2 = 1.0000     10.0  17.0  14.0  21.0   4.0
Jalur kritis: A - B - C - E, TE = 28.00 minggu
P(T <= 31): Z = (31 - 28) / 2 = 1.50 -> Phi(1.50) = 0.933193
P(26 <= T <= 30): Z1 = -1.00, Z2 = 1.00 -> Phi(1.00) - Phi(-1.00) = 0.841345 - 0.158655 = 0.682689
Target dengan keyakinan 95%: T = TE + Z x sigma = 28 + 1.6449 x 2 = 31.2897 minggu
```

> Tabel Z hanya 4 desimal, jadi hasil tangan 0,9332 dan 0,6827 sama dengan program setelah dibulatkan.
