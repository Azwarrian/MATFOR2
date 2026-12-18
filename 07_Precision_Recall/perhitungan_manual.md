# Perhitungan Manual — Precision dan Recall

Contoh: satu kata kunci dicari di perpustakaan digital. Sistem menampilkan 10 dokumen teratas.
Setelah dinilai, urutan relevansinya: **R R N R R N R N N R** (R = relevan, N = tidak relevan).
Di seluruh koleksi sebenarnya ada **8 dokumen relevan**. Angka di bawah **sama** dengan output
`python main.py` bagian A.

---

## 1. Rumus

| Istilah | Arti |
|---|---|
| TP (true positive) | dokumen relevan yang terambil |
| FP (false positive) | dokumen tidak relevan yang terambil |
| FN (false negative) | dokumen relevan yang **tidak** terambil |

- **Precision = TP / (TP + FP)** → "dari yang ditampilkan, berapa yang benar?"
- **Recall = TP / (TP + FN)** → "dari semua yang relevan, berapa yang berhasil ditemukan?"
- **F1 = 2·P·R / (P + R)** → rata-rata harmonik keduanya
- **P@k, R@k** = precision/recall bila pengguna hanya membaca k dokumen teratas
- **Average Precision (AP) = (1/jumlah relevan) · Σ P@k** pada setiap posisi dokumen relevan

---

## 2. Langkah 1 — Hitung TP, FP, FN

- Terambil = 10 dokumen
- TP = jumlah R = **6**
- FP = jumlah N = 10 − 6 = **4**
- FN = relevan di koleksi − TP = 8 − 6 = **2**

## 3. Langkah 2 — Precision, Recall, F1

- Precision = 6 / (6 + 4) = 6/10 = **0,6000** (60%)
- Recall = 6 / (6 + 2) = 6/8 = **0,7500** (75%)
- F1 = 2 · 0,6 · 0,75 / (0,6 + 0,75) = 0,9 / 1,35 = **0,6667**

## 4. Langkah 3 — Tabel P@k dan R@k

P@k = (relevan s.d. k) / k   R@k = (relevan s.d. k) / 8

| k | dokumen | relevan s.d. k | P@k | R@k |
|---|---|---|---|---|
| 1 | R | 1 | 1/1 = 1,0000 | 1/8 = 0,1250 |
| 2 | R | 2 | 2/2 = 1,0000 | 2/8 = 0,2500 |
| 3 | N | 2 | 2/3 = 0,6667 | 0,2500 |
| 4 | R | 3 | 3/4 = 0,7500 | 3/8 = 0,3750 |
| 5 | R | 4 | 4/5 = 0,8000 | 4/8 = 0,5000 |
| 6 | N | 4 | 4/6 = 0,6667 | 0,5000 |
| 7 | R | 5 | 5/7 = 0,7143 | 5/8 = 0,6250 |
| 8 | N | 5 | 5/8 = 0,6250 | 0,6250 |
| 9 | N | 5 | 5/9 = 0,5556 | 0,6250 |
| 10 | R | 6 | 6/10 = 0,6000 | 6/8 = 0,7500 |

Pola penting: makin banyak dokumen dibaca, **recall naik** tetapi **precision cenderung turun** (trade-off).

## 5. Langkah 4 — Average Precision

Ambil P@k hanya di baris yang dokumennya R (k = 1, 2, 4, 5, 7, 10):

AP = (1,0000 + 1,0000 + 0,7500 + 0,8000 + 0,7143 + 0,6000) / 8 = 4,8643 / 8 = **0,6080**

(Dibagi 8 = semua dokumen relevan di koleksi, karena 2 dokumen relevan tidak pernah ditemukan.)

## 6. Langkah 5 — Precision terinterpolasi 11 titik

P_interp(r) = precision terbesar pada recall ≥ r.

| recall r | 0,0 | 0,1 | 0,2 | 0,3 | 0,4 | 0,5 | 0,6 | 0,7 | 0,8 | 0,9 | 1,0 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| P_interp | 1 | 1 | 1 | 0,8 | 0,8 | 0,8 | 0,7143 | 0,6 | 0 | 0 | 0 |

Rata-rata 11 titik = (1+1+1+0,8+0,8+0,8+0,7143+0,6+0+0+0)/11 = 6,7143/11 = **0,6104**

## 7. Langkah 6 — Rata-rata beberapa kata kunci (cara jurnal)

Jurnal menguji 10 kata kunci lalu merata-ratakan precision dan recall. Contoh 3 kata kunci:

| kata kunci | P | R |
|---|---|---|
| 1 | 0,6000 | 0,7500 |
| 2 | 0,9000 | 0,6000 |
| 3 | 1,0000 | 0,9000 |
| **rata-rata** | (0,6+0,9+1,0)/3 = **0,8333** | (0,75+0,6+0,9)/3 = **0,7500** |

Jurnal memperoleh precision 92,37% dan recall 80,79% → precision > recall, artinya hasil yang
ditampilkan sudah tepat, tetapi masih ada dokumen relevan yang belum ditemukan. Simulasi di program
menghasilkan pola serupa (precision 89,69%, recall 80,52%).

## 8. Cocokkan dengan output program

```
Precision = 6/10 = 0.6000   Recall = 6/8 = 0.7500   F1 = 0.6667
Average Precision (AP) = (1.0000 + 1.0000 + 0.7500 + 0.8000 + 0.7143 + 0.6000) / 8 = 0.6080
   rata-rata 11 titik = 0.6104
   rata-rata P = 0.8333, rata-rata R = 0.7500
```
