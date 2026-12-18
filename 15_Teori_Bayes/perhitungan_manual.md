# Perhitungan Manual — Teori Bayes

> Di daftar tugas tertulis "Teori Bayer"; yang dimaksud adalah **Teorema Bayes**.

Teorema Bayes menghitung peluang sebuah hipotesis H (misalnya penyakit) setelah melihat bukti E
(misalnya gejala):

**P(H | E) = P(E | H) × P(H) / P(E)**, dengan **P(E) = Σ P(E | Hₖ) × P(Hₖ)**

Ada dua latihan: (1) prosedur nilai Bayes seperti di jurnal, (2) teorema Bayes klasik untuk memilih
penyakit. Semua angka **sama** dengan output `python main.py` bagian A.

---

## Latihan 1 — Prosedur nilai Bayes seperti jurnal

Pasien memilih dua gejala dari satu penyakit. Nilai peluang dari pakar:
**G04 = 0,9** dan **G12 = 0,7**.

**Langkah 1 — jumlahkan nilai gejala**

S = 0,9 + 0,7 = **1,6**

**Langkah 2 — peluang awal tiap gejala P(Hᵢ) = nilai / S**

- P(H₁) = 0,9 / 1,6 = **0,562500**
- P(H₂) = 0,7 / 1,6 = **0,437500**

**Langkah 3 — P(E) = Σ P(Hᵢ) × P(E | Hᵢ)**

P(E) = 0,5625 × 0,9 + 0,4375 × 0,7 = 0,50625 + 0,30625 = **0,812500**

**Langkah 4 — Teorema Bayes P(Hᵢ | E) = P(E | Hᵢ) × P(Hᵢ) / P(E)**

- P(H₁ | E) = 0,9 × 0,5625 / 0,8125 = 0,50625 / 0,8125 = **0,623077**
- P(H₂ | E) = 0,7 × 0,4375 / 0,8125 = 0,30625 / 0,8125 = **0,376923**

(Cek: 0,623077 + 0,376923 = 1 ✓)

**Langkah 5 — nilai Bayes = Σ P(E | Hᵢ) × P(Hᵢ | E)**

Nilai Bayes = 0,9 × 0,623077 + 0,7 × 0,376923 = 0,560769 + 0,263846 = **0,824615 ≈ 82,46%**

Artinya sistem yakin ±82% pada penyakit tersebut berdasarkan dua gejala itu. (Di jurnal angka seperti ini
ditulis dibulatkan.)

---

## Latihan 2 — Teorema Bayes klasik: penyakit mana yang paling mungkin?

Ada 3 penyakit dengan peluang awal (prior) dan peluang gejala:

| Penyakit | P(P) | P(G1 \| P) | P(G2 \| P) |
|---|---|---|---|
| P1 | 0,5 | 0,8 | 0,7 |
| P2 | 0,3 | 0,3 | 0,9 |
| P3 | 0,2 | 0,6 | 0,2 |

Pasien mengalami **G1 dan G2**. Dengan asumsi gejala saling bebas:
P(G1, G2 | P) = P(G1 | P) × P(G2 | P).

**Langkah 1 — pembilang Bayes**

- P1: 0,5 × 0,8 × 0,7 = **0,280000**
- P2: 0,3 × 0,3 × 0,9 = **0,081000**
- P3: 0,2 × 0,6 × 0,2 = **0,024000**

**Langkah 2 — P(E)**

P(E) = 0,28 + 0,081 + 0,024 = **0,385000**

**Langkah 3 — peluang akhir (posterior)**

- P(P1 | G1, G2) = 0,28 / 0,385 = **0,727273**
- P(P2 | G1, G2) = 0,081 / 0,385 = **0,210390**
- P(P3 | G1, G2) = 0,024 / 0,385 = **0,062338**

Penyakit paling mungkin: **P1 (72,73%)**.

**Pembaruan bertahap (cara kerja sistem pakar saat gejala diisi satu per satu)**

Setelah G1 saja: P(G1) = 0,5 × 0,8 + 0,3 × 0,3 + 0,2 × 0,6 = 0,4 + 0,09 + 0,12 = **0,61**

- P(P1 | G1) = 0,4 / 0,61 = **0,655738**
- P(P2 | G1) = 0,09 / 0,61 = **0,147541**
- P(P3 | G1) = 0,12 / 0,61 = **0,196721**

Hasil ini menjadi prior baru, lalu dikalikan P(G2 | P):

- P1: 0,655738 × 0,7 = 0,459016
- P2: 0,147541 × 0,9 = 0,132787
- P3: 0,196721 × 0,2 = 0,039344
- jumlah = 0,631148 → posterior = 0,459016/0,631148 = **0,727273**; 0,132787/0,631148 = **0,210390**;
  0,039344/0,631148 = **0,062338**

Sama dengan perhitungan sekaligus ✓. Inilah yang digambar pada grafik `bayes_03`: setiap gejala baru
memperbarui peluang.

---

## Cocokkan dengan output program

```
   2) P(G04) = 0.9 / 1.6000 = 0.562500
   3) P(E) = 0.562500 x 0.9 + 0.437500 x 0.7 = 0.812500
   4) P(G04|E) = 0.9 x 0.562500 / 0.812500 = 0.623077
   5) nilai Bayes = 0.9 x 0.623077 + 0.7 x 0.376923 = 0.824615  (82.46%)
   P(E) = 0.280000 + 0.081000 + 0.024000 = 0.385000
   P(P1|G1,G2) = 0.280000 / 0.385000 = 0.727273
   P(P|G1) = 0.655738, 0.147541, 0.196721
```

> Catatan: contoh ini hanya latihan matematika, bukan untuk mendiagnosis penyakit sungguhan.
