# Perhitungan Manual — Logaritma (Transformasi Log pada Citra Gelap)

Transformasi log mengubah setiap piksel r menjadi s dengan rumus:

**s = c × log(1 + r)**, dengan **c = 255 / log(1 + 255)**

Angka 1 ditambahkan supaya r = 0 tidak menghasilkan log 0 (tidak terdefinisi). Konstanta c dipilih agar
piksel paling terang (r = 255) tetap 255. Semua angka di bawah **sama** dengan output `python main.py` bagian A.

---

## 1. Data: citra gelap 3 × 3

```
r = | 0    5   10 |
    | 20  30   40 |
    | 60  80  100 |
```

Semua nilai ≤ 100 dari rentang 0–255, sehingga citra tampak gelap.

## 2. Menghitung konstanta c (pakai log10)

log10(256) = **2,408240**

c = 255 / 2,408240 = **105,886458**

> Di kalkulator: `255 ÷ log(256)`.

## 3. Menghitung setiap piksel

s = 105,886458 × log10(1 + r), lalu dibulatkan ke bilangan bulat terdekat (piksel harus bulat).

| r | 1 + r | log10(1 + r) | s = c × log10(1 + r) | Dibulatkan |
|---|---|---|---|---|
| 0 | 1 | 0,000000 | 0,0000 | **0** |
| 5 | 6 | 0,778151 | 82,3957 | **82** |
| 10 | 11 | 1,041393 | 110,2694 | **110** |
| 20 | 21 | 1,322219 | 140,0051 | **140** |
| 30 | 31 | 1,491362 | 157,9150 | **158** |
| 40 | 41 | 1,612784 | 170,7720 | **171** |
| 60 | 61 | 1,785330 | 189,0423 | **189** |
| 80 | 81 | 1,908485 | 202,0827 | **202** |
| 100 | 101 | 2,004321 | 212,2305 | **212** |

Contoh satu baris: r = 5 → log10(6) = 0,778151 → 105,886458 × 0,778151 = 82,3957 → **82**.

## 4. Citra hasil

```
s = | 0    82  110 |
    | 140 158  171 |
    | 189 202  212 |
```

Rata-rata kecerahan:

- Sebelum: (0 + 5 + 10 + 20 + 30 + 40 + 60 + 80 + 100) / 9 = 345 / 9 = **38,3333**
- Sesudah: (0 + 82 + 110 + 140 + 158 + 171 + 189 + 202 + 212) / 9 = 1264 / 9 = **140,4444**

## 5. Kenapa log cocok untuk citra gelap?

Bandingkan perbedaan antar piksel sebelum dan sesudah:

| Pasangan piksel | Beda sebelum | Beda sesudah | Artinya |
|---|---|---|---|
| r = 0 dan r = 5 (sangat gelap) | 5 | 82 − 0 = **82** | diregangkan 16 kali → detail gelap terlihat |
| r = 80 dan r = 100 (lebih terang) | 20 | 212 − 202 = **10** | dimampatkan |

Secara kalkulus, kemiringan kurva (turunan) adalah:

**ds/dr = c / ((1 + r) × ln 10)**, dengan ln 10 = 2,302585

| r | Perhitungan | ds/dr | Arti |
|---|---|---|---|
| 0 | 105,886458 / (1 × 2,302585) | **45,9859** | 1 tingkat gelap jadi ±46 tingkat |
| 50 | 105,886458 / (51 × 2,302585) | **0,9017** | hampir tidak berubah |
| 200 | 105,886458 / (201 × 2,302585) | **0,2288** | nada terang dimampatkan |

Kemiringan = 1 ketika 1 + r = 45,9859 → **r ≈ 45**. Jadi piksel yang lebih gelap dari ±45 diregangkan,
piksel yang lebih terang dimampatkan. Itulah sebabnya log membantu citra gelap.

## 6. Basis log tidak berpengaruh

Pakai logaritma natural (ln):

- c' = 255 / ln 256 = 255 / 5,545177 = **45,985904**
- s(5) = 45,985904 × ln 6 = 45,985904 × 1,791759 = **82,3957** → sama dengan hasil log10.

Ini karena sifat perubahan basis: log_b(x) = ln x / ln b, sehingga
c × log_b(1 + r) = 255 × ln(1 + r) / ln 256 untuk basis apa pun.

## 7. Cocokkan dengan output program

```
c = 255 / log10(1 + 255) = 255 / 2.408240 = 105.886458
     5     6   0.778151        82.3957           82
   100   101   2.004321       212.2305          212
Rata-rata kecerahan: sebelum = 38.3333, sesudah = 140.4444
Kemiringan ds/dr di r =   0: ... = 45.9859
Cek basis lain (ln): c' = 255 / ln256 = 45.985904; s(5) = c' x ln 6 = 82.3957
```
