# Perhitungan Manual — Matriks (Hill Cipher pada Citra)

Hill cipher mengenkripsi data dengan **perkalian matriks** lalu **modulo**. Untuk citra, nilai piksel
0–255 sehingga dipakai **modulo 256**. Semua angka di bawah **sama** dengan output `python main.py`
bagian A.

```
Enkripsi : C = K × P  (mod 256)
Dekripsi : P = K⁻¹ × C (mod 256),   K⁻¹ = det(K)⁻¹ × adj(K)  (mod 256)
```

---

## 1. Kunci

**K = [[3, 2], [5, 7]]**

## 2. Determinan dan syarat kunci

det(K) = 3 × 7 − 2 × 5 = 21 − 10 = **11**

Agar K punya invers modulo 256, FPB(det, 256) harus 1. Karena 256 = 2⁸, cukup det **ganjil**.
FPB(11, 256) = **1** ✓

## 3. Invers determinan: 11⁻¹ mod 256 (algoritma Euclid diperluas)

Bagi berulang:

```
256 = 23 × 11 + 3
 11 =  3 × 3  + 2
  3 =  1 × 2  + 1
  2 =  2 × 1  + 0
```

Mundur (nyatakan sisa 1 sebagai kombinasi 256 dan 11):

- 1 = 3 − 1 × 2
- 2 = 11 − 3 × 3 → 1 = 3 − (11 − 3 × 3) = 4 × 3 − 11
- 3 = 256 − 23 × 11 → 1 = 4 × (256 − 23 × 11) − 11 = 4 × 256 − 93 × 11

Jadi 11 × (−93) ≡ 1 (mod 256) → 11⁻¹ ≡ −93 + 256 = **163**

Cek: 11 × 163 = 1793 = 7 × 256 + **1** ✓

## 4. Adjoin dan invers kunci

adj(K) = [[d, −b], [−c, a]] = [[7, −2], [−5, 3]]

| Elemen | 163 × adj | mod 256 |
|---|---|---|
| K⁻¹[1,1] | 163 × 7 = 1141 | 1141 − 4 × 256 = **117** |
| K⁻¹[1,2] | 163 × (−2) = −326 | −326 + 2 × 256 = **186** |
| K⁻¹[2,1] | 163 × (−5) = −815 | −815 + 4 × 256 = **209** |
| K⁻¹[2,2] | 163 × 3 = 489 | 489 − 256 = **233** |

**K⁻¹ = [[117, 186], [209, 233]]**

Cek K × K⁻¹ (mod 256):

- [1,1]: 3 × 117 + 2 × 209 = 351 + 418 = 769 = 3 × 256 + **1**
- [1,2]: 3 × 186 + 2 × 233 = 558 + 466 = 1024 = 4 × 256 + **0**
- [2,1]: 5 × 117 + 7 × 209 = 585 + 1463 = 2048 = 8 × 256 + **0**
- [2,2]: 5 × 186 + 7 × 233 = 930 + 1631 = 2561 = 10 × 256 + **1**

Hasil = matriks identitas ✓

## 5. Enkripsi satu blok piksel

Blok 2 × 2 piksel (setiap **kolom** = pasangan piksel atas-bawah):

```
P = | 100  150 |
    | 200   50 |
```

| Elemen | Perhitungan | Hasil | mod 256 |
|---|---|---|---|
| C[1,1] | 3 × 100 + 2 × 200 | 700 | 700 − 2 × 256 = **188** |
| C[2,1] | 5 × 100 + 7 × 200 | 1900 | 1900 − 7 × 256 = **108** |
| C[1,2] | 3 × 150 + 2 × 50 | 550 | 550 − 2 × 256 = **38** |
| C[2,2] | 5 × 150 + 7 × 50 | 1100 | 1100 − 4 × 256 = **76** |

```
C = | 188   38 |
    | 108   76 |
```

## 6. Dekripsi

| Elemen | Perhitungan | Hasil | mod 256 |
|---|---|---|---|
| P[1,1] | 117 × 188 + 186 × 108 = 21996 + 20088 | 42084 | 42084 − 164 × 256 = **100** |
| P[2,1] | 209 × 188 + 233 × 108 = 39292 + 25164 | 64456 | 64456 − 251 × 256 = **200** |
| P[1,2] | 117 × 38 + 186 × 76 = 4446 + 14136 | 18582 | 18582 − 72 × 256 = **150** |
| P[2,2] | 209 × 38 + 233 × 76 = 7942 + 17708 | 25650 | 25650 − 100 × 256 = **50** |

Hasil dekripsi = [[100, 150], [200, 50]] = P asli ✓

## 7. Padding (modifikasi pada jurnal)

Piksel dipasangkan per dua baris. Jika tinggi citra ganjil (misalnya 201 baris), baris terakhir
digandakan sehingga menjadi 202 baris, lalu baris tambahan itu dibuang lagi setelah dekripsi.

## 8. Cocokkan dengan output program

```
      koefisien = -93 -> 11 x (-93) = 1 (mod 256) -> invers = -93 + 256 = 163
   K^-1 = [[117, 186], [209, 233]]
   C[1,1] = 3 x 100 + 2 x 200 = 700 mod 256 = 188
   Cipher C = [[188, 38], [108, 76]]
   P[1,1] = 117 x 188 + 186 x 108 = 42084 mod 256 = 100
   Hasil dekripsi = [[100, 150], [200, 50]] (sama dengan P: True)
```

> Cara cepat menghitung "mod 256": bagi dengan 256, ambil sisanya. Untuk bilangan negatif, tambahkan
> kelipatan 256 sampai hasilnya di antara 0 dan 255.
