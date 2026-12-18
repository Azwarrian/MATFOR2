# Perhitungan Manual — Vektor (Vector Space Model)

Pada Vector Space Model (VSM), setiap dokumen diubah menjadi **vektor**: setiap kata adalah satu sumbu,
dan nilainya adalah bobot TF-IDF. Kemiripan dua dokumen = **cosinus sudut** antara dua vektornya.
Semua angka di bawah **sama** dengan output `python main.py` bagian A.

```
idf(t) = log10(N / df(t)),   w = tf × idf
D0 · Di = Σ w0k × wik                      (perkalian titik)
|D| = √(D · D)                             (panjang vektor)
cos θ = (D0 · Di) / (|D0| × |Di|)          (kemiripan)
θ = arccos(cos θ)
Tingkat: < 30% rendah, 30–70% sedang, > 70% tinggi
```

---

## 1. Data (sudah dalam bentuk kata dasar)

| Dokumen | Isi |
|---|---|
| D0 (pembanding) | sistem informasi akademik berbasis web |
| D1 | sistem informasi akademik berbasis android |
| D2 | web berbasis akademik informasi sistem (kata D0 dengan urutan dibalik) |
| D3 | aplikasi kasir toko berbasis android |

## 2. Bobot idf (N = 4 dokumen)

| Kata | Muncul di | df | idf = log10(4/df) |
|---|---|---|---|
| sistem, informasi, akademik | D0, D1, D2 | 3 | log10(1,333333) = **0,124939** |
| berbasis | D0, D1, D2, D3 | 4 | log10(1) = **0** |
| web | D0, D2 | 2 | log10(2) = **0,301030** |
| android | D1, D3 | 2 | **0,301030** |
| aplikasi, kasir, toko | D3 | 1 | log10(4) = **0,602060** |

"berbasis" muncul di semua dokumen sehingga bobotnya 0 (tidak membedakan dokumen).

## 3. Vektor TF-IDF (tf = 1 untuk kata yang ada)

| | sistem | informasi | akademik | berbasis | web | android | aplikasi | kasir | toko |
|---|---|---|---|---|---|---|---|---|---|
| D0 | 0,124939 | 0,124939 | 0,124939 | 0 | 0,301030 | 0 | 0 | 0 | 0 |
| D1 | 0,124939 | 0,124939 | 0,124939 | 0 | 0 | 0,301030 | 0 | 0 | 0 |
| D2 | 0,124939 | 0,124939 | 0,124939 | 0 | 0,301030 | 0 | 0 | 0 | 0 |
| D3 | 0 | 0 | 0 | 0 | 0 | 0,301030 | 0,602060 | 0,602060 | 0,602060 |

D2 menghasilkan vektor yang **sama persis** dengan D0 karena VSM tidak memperhatikan urutan kata.

## 4. Panjang vektor

Kuadrat: 0,124939² = 0,015610; 0,301030² = 0,090619; 0,602060² = 0,362476

- |D0|² = 3 × 0,015610 + 0,090619 = 0,137448 → |D0| = **0,370740**
- |D1|² = 3 × 0,015610 + 0,090619 = 0,137448 → |D1| = **0,370740**
- |D2| = |D0| = **0,370740**
- |D3|² = 0,090619 + 3 × 0,362476 = 1,178048 → |D3| = **1,085379**

## 5. Perkalian titik dan cosine

**D0 vs D1** (kata yang sama-sama berbobot: sistem, informasi, akademik):

D0 · D1 = 3 × 0,124939 × 0,124939 = 3 × 0,015610 = **0,046829**
cos θ = 0,046829 / (0,370740 × 0,370740) = 0,046829 / 0,137448 = **0,340704 = 34,07%** → **sedang**
θ = arccos(0,340704) = **70,08°**

**D0 vs D2**:

D0 · D2 = 0,137448 → cos θ = 0,137448 / 0,137448 = **1 = 100%** → **tinggi**, θ = **0°**

**D0 vs D3**: tidak ada kata berbobot yang sama → D0 · D3 = **0** → cos θ = **0%** → **rendah**, θ = **90°**

## 6. Kesimpulan

| Dokumen uji | cos θ | Sudut | Tingkat kemiripan |
|---|---|---|---|
| D1 | 34,07% | 70,08° | sedang |
| D2 | 100% | 0° | tinggi (meski urutan kata diubah) |
| D3 | 0% | 90° | rendah |

Makin kecil sudutnya, makin mirip dokumennya. Karena VSM hanya melihat kata dan bobotnya, menukar urutan
kata (D2) tidak bisa mengelabui pendeteksi kemiripan.

## 7. Cocokkan dengan output program

```
   |D0| = sqrt(0.137448) = 0.370740
   D0 . D1 = 0.046829;  cos = 0.046829 / (0.370740 x 0.370740) = 0.340704 = 34.07% (sedang), sudut = 70.08 derajat
   D0 . D2 = 0.137448;  cos = 0.137448 / (0.370740 x 0.370740) = 1.000000 = 100.00% (tinggi), sudut = 0.00 derajat
   D0 . D3 = 0.000000;  cos = 0.000000 / (0.370740 x 1.085379) = 0.000000 = 0.00% (rendah), sudut = 90.00 derajat
```

> arccos dihitung dengan tombol cos⁻¹ di kalkulator (mode derajat).
