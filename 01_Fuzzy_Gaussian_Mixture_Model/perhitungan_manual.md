# Perhitungan Manual — Fuzzy Gaussian Mixture Model (FGMM)

Contoh di bawah dibuat kecil (6 data, 2 klaster, 1 dimensi) supaya bisa dikerjakan di buku tulis.
Angka-angkanya **sama persis** dengan output `python main.py` bagian A.

**Alat:** kalkulator ilmiah (tombol `ln`, `eˣ`, `xʸ`).
**Aturan pembulatan:** simpan minimal 6 angka di belakang koma selama menghitung, bulatkan 4 desimal di hasil akhir.

---

## 1. Rumus yang dipakai (dari jurnal, untuk data 1 dimensi p = 1)

1. **Ketidakmiripan** data ke-i terhadap klaster ke-j (negatif log dari Gaussian berbobot):

   d_ij = ½·ln(2π) + ½·ln(σ_j²) + (x_i − v_j)² / (2σ_j²) − ln(w_j)

2. **Bilangan bantu** (fungsi q-eksponensial dari entropi Tsallis):

   a_ij = [1 + (q − 1)·d_ij]^( −1/(q−1) )

3. **Derajat keanggotaan fuzzy** (dinormalisasi per baris, jumlahnya selalu 1):

   u_ij = a_ij / (a_i1 + a_i2)

4. **Pembaruan parameter** (bobot = u_ij^q):

   v_j  = Σ u_ij^q · x_i / Σ u_ij^q
   σ_j² = Σ u_ij^q · (x_i − v_j)² / Σ u_ij^q
   w_j  = (Σ_i u_ij) / n

Catatan: di jurnal w_ij berasal dari Hidden Markov Random Field (HMRF, informasi tetangga piksel).
Untuk contoh 1-D tanpa tetangga ini, w_j cukup = rata-rata keanggotaan.

---

## 2. Soal

| i | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| x_i | 1 | 2 | 3 | 5 | 6 | 8 |

Parameter awal: v₁ = 2, v₂ = 7, σ₁² = σ₂² = 2, w₁ = w₂ = 0,5, dan q = 1,1.

Hitung **satu iterasi** FGMM: d, a, u, lalu v, σ², w yang baru.

---

## 3. Langkah 1 — Hitung konstanta

Karena σ₁² = σ₂² = 2 dan w₁ = w₂ = 0,5, bagian konstan d_ij sama untuk kedua klaster:

- ½·ln(2π) = ½·ln(6,283185) = ½ · 1,837877 = **0,918939**
- ½·ln(σ²) = ½·ln 2 = ½ · 0,693147 = **0,346574**
- −ln(w) = −ln 0,5 = **0,693147**

Konstanta total = 0,918939 + 0,346574 + 0,693147 = **1,958660**

Jadi pada iterasi ini: **d_ij = 1,958660 + (x_i − v_j)² / 4**   (karena 2σ² = 4)

---

## 4. Langkah 2 — Hitung d_ij

| i | x_i | (x_i−2)²/4 | d_i1 | (x_i−7)²/4 | d_i2 |
|---|---|---|---|---|---|
| 1 | 1 | 1/4 = 0,25 | 2,208660 | 36/4 = 9,00 | 10,958660 |
| 2 | 2 | 0/4 = 0,00 | 1,958660 | 25/4 = 6,25 | 8,208660 |
| 3 | 3 | 1/4 = 0,25 | 2,208660 | 16/4 = 4,00 | 5,958660 |
| 4 | 5 | 9/4 = 2,25 | 4,208660 | 4/4 = 1,00 | 2,958660 |
| 5 | 6 | 16/4 = 4,00 | 5,958660 | 1/4 = 0,25 | 2,208660 |
| 6 | 8 | 36/4 = 9,00 | 10,958660 | 1/4 = 0,25 | 2,208660 |

Contoh baris 1: d₁₁ = 1,958660 + 0,25 = 2,208660 → dibulatkan **2,2087**.

---

## 5. Langkah 3 — Hitung a_ij = (1 + 0,1·d_ij)^(−10)

Dengan q = 1,1: (q − 1) = 0,1 dan −1/(q − 1) = −10.

| i | 1 + 0,1·d_i1 | a_i1 | 1 + 0,1·d_i2 | a_i2 |
|---|---|---|---|---|
| 1 | 1,220866 | 0,135932 | 2,095866 | 0,000611456 |
| 2 | 1,195866 | 0,167176 | 1,820866 | 0,00249586 |
| 3 | 1,220866 | 0,135932 | 1,595866 | 0,00933332 |
| 4 | 1,420866 | 0,0298173 | 1,295866 | 0,0748858 |
| 5 | 1,595866 | 0,00933332 | 1,220866 | 0,135932 |
| 6 | 2,095866 | 0,000611456 | 1,220866 | 0,135932 |

Cara kalkulator: a₁₁ = 1,220866 `xʸ` (−10) = **0,135932**
(atau 1 ÷ 1,220866¹⁰ = 1 ÷ 7,356648 = 0,135932).

---

## 6. Langkah 4 — Hitung keanggotaan u_ij

u_i1 = a_i1 / (a_i1 + a_i2),  u_i2 = 1 − u_i1

| i | a_i1 + a_i2 | u_i1 | u_i2 |
|---|---|---|---|
| 1 | 0,136543 | 0,135932/0,136543 = **0,9955** | **0,0045** |
| 2 | 0,169672 | 0,167176/0,169672 = **0,9853** | **0,0147** |
| 3 | 0,145265 | 0,135932/0,145265 = **0,9357** | **0,0643** |
| 4 | 0,104703 | 0,029817/0,104703 = **0,2848** | **0,7152** |
| 5 | 0,145265 | 0,009333/0,145265 = **0,0643** | **0,9357** |
| 6 | 0,136543 | 0,000611/0,136543 = **0,0045** | **0,9955** |

Perhatikan data x = 5: ia "setengah" milik klaster 2 (0,7152) dan masih sedikit milik klaster 1 (0,2848).
Inilah sifat **fuzzy**: satu data boleh menjadi anggota beberapa klaster dengan derajat berbeda.

---

## 7. Langkah 5 — Bobot u^q (q = 1,1)

u^q = u^1,1 (kalkulator: u `xʸ` 1,1)

| i | x_i | u_i1^q | u_i1^q · x_i | u_i2^q | u_i2^q · x_i |
|---|---|---|---|---|---|
| 1 | 1 | 0,9951 | 0,9951 | 0,0026 | 0,0026 |
| 2 | 2 | 0,9838 | 1,9676 | 0,0096 | 0,0192 |
| 3 | 3 | 0,9296 | 2,7888 | 0,0488 | 0,1464 |
| 4 | 5 | 0,2512 | 1,2560 | 0,6916 | 3,4580 |
| 5 | 6 | 0,0488 | 0,2928 | 0,9296 | 5,5776 |
| 6 | 8 | 0,0026 | 0,0208 | 0,9951 | 7,9608 |
| **Σ** | | **3,2111** | **7,3211** | **2,6774** | **17,1645** |

(Selisih 0,0001 pada jumlah boleh terjadi karena pembulatan; program memakai angka penuh.)

---

## 8. Langkah 6 — Pusat klaster baru v_j

v₁ = 7,3211 / 3,2111 = **2,2799**
v₂ = 17,1645 / 2,6774 = **6,4110**

---

## 9. Langkah 7 — Varians baru σ_j²

| i | x_i | (x_i − 2,2799)² | u_i1^q·(…) | (x_i − 6,4110)² | u_i2^q·(…) |
|---|---|---|---|---|---|
| 1 | 1 | 1,6383 | 1,6302 | 29,2789 | 0,0763 |
| 2 | 2 | 0,0784 | 0,0771 | 19,4569 | 0,1877 |
| 3 | 3 | 0,5185 | 0,4820 | 11,6349 | 0,5681 |
| 4 | 5 | 7,3987 | 1,8583 | 1,9909 | 1,3770 |
| 5 | 6 | 13,8388 | 0,6757 | 0,1689 | 0,1570 |
| 6 | 8 | 32,7190 | 0,0853 | 2,5249 | 2,5125 |
| **Σ** | | | **4,8086** | | **4,8787** |

σ₁² = 4,8086 / 3,2111 = **1,4975**
σ₂² = 4,8787 / 2,6774 = **1,8222**

---

## 10. Langkah 8 — Bobot (prior) baru w_j

Σ u_i1 = 0,9955 + 0,9853 + 0,9357 + 0,2848 + 0,0643 + 0,0045 = 3,2701
Σ u_i2 = 6 − 3,2701 = 2,7299

w₁ = 3,2701 / 6 = **0,5450**
w₂ = 2,7299 / 6 = **0,4550**

---

## 11. Ringkasan hasil iterasi ke-1

| Parameter | Awal | Setelah iterasi 1 |
|---|---|---|
| v₁, v₂ | 2 ; 7 | **2,2799 ; 6,4110** |
| σ₁², σ₂² | 2 ; 2 | **1,4975 ; 1,8222** |
| w₁, w₂ | 0,5 ; 0,5 | **0,5450 ; 0,4550** |

Langkah 2–8 diulang dengan parameter baru sampai perubahan v sangat kecil.
Program melakukannya otomatis dan konvergen di **v = [1,9019 ; 5,9368]**,
σ² = [0,6580 ; 2,7595], w = [0,4307 ; 0,5693], dengan label akhir **[1, 1, 1, 2, 2, 2]**
(x = 1, 2, 3 masuk klaster 1; x = 5, 6, 8 masuk klaster 2).

---

## 12. Cocokkan dengan output program

```
 i    x |      d_i1      d_i2 |        a_i1        a_i2 |    u_i1    u_i2
 1    1 |    2.2087   10.9587 |    0.135932 0.000611456 |  0.9955  0.0045
 2    2 |    1.9587    8.2087 |    0.167176  0.00249586 |  0.9853  0.0147
 3    3 |    2.2087    5.9587 |    0.135932  0.00933332 |  0.9357  0.0643
 4    5 |    4.2087    2.9587 |   0.0298173   0.0748858 |  0.2848  0.7152
 5    6 |    5.9587    2.2087 |  0.00933332    0.135932 |  0.0643  0.9357
 6    8 |   10.9587    2.2087 | 0.000611456    0.135932 |  0.0045  0.9955
   SUM u^q        = [3.2111, 2.6774]
   SUM u^q * x    = [7.3211, 17.1645]
   v baru         = [2.2799, 6.4110]
   SUM u^q*(x-v)^2 = [4.8086, 4.8787]
   sigma^2 baru   = [1.4975, 1.8222]
   w baru         = [0.5450, 0.4550]
```

---

## 13. Pemahaman (untuk menjawab pertanyaan dosen)

- **Kenapa memakai −ln Gaussian sebagai jarak?** Karena Gaussian memperhitungkan varians (lebar)
  tiap klaster. Klaster yang lebar "memaafkan" jarak yang lebih jauh; jarak Euclid biasa (FCM) tidak bisa.
- **Apa peran q?** q mengatur kelunakan keanggotaan. Saat q → 1, rumus a_ij berubah menjadi e^(−d_ij),
  yaitu responsibilitas GMM biasa (EM). Makin besar q, keanggotaan makin lunak (lihat grafik
  `fgmm_02_pengaruh_q.png`).
- **Kenapa membantu topik jurnal (segmentasi citra)?** Piksel ber-noise di batas objek punya keanggotaan
  ganda; prior HMRF (w_ij dari tetangga) "menarik" piksel itu ke label tetangganya, sehingga peta
  segmentasi bersih (lihat `fgmm_03_hasil_segmentasi.png`).

## 14. Latihan mandiri (opsional)

Ulangi langkah 2–8 memakai parameter hasil iterasi 1 (v = 2,2799 ; 6,4110, σ² = 1,4975 ; 1,8222,
w = 0,5450 ; 0,4550). Ingat: sekarang konstanta d berbeda untuk tiap klaster karena σ² dan w berbeda.
