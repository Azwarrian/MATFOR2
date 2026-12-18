# Perhitungan Manual — Discrete Fourier Transform (DFT)

Tiga latihan kecil: (1) DFT 1-D 4 titik langsung dari rumus, (2) DFT balik (IDFT) untuk mengecek,
(3) DFT 2-D blok citra 2×2 lalu **menyisipkan 1 bit watermark** dan mengekstraknya.
Semua angka **sama** dengan output `python main.py` bagian A.

**Alat:** cukup kertas; ingat j² = −1 dan e^(−jπ/2) = −j.

---

## 1. Rumus

- DFT: **X[k] = Σₙ x[n] · e^(−j2πkn/N)**, k = 0, 1, …, N−1
- IDFT: **x[n] = (1/N) Σ_k X[k] · e^(+j2πkn/N)**
- DFT 2-D: **F(u,v) = Σₓ Σᵧ f(x,y) · e^(−j2π(ux/M + vy/N))**
- Magnitudo: |a + bj| = √(a² + b²)

Untuk N = 4: e^(−j2π/4) = e^(−jπ/2) = cos 90° − j sin 90° = **−j**. Pangkat-pangkatnya: (−j)⁰ = 1,
(−j)¹ = −j, (−j)² = −1, (−j)³ = j.

**Matriks DFT 4 titik** (baris k, kolom n, isi = (−j)^(k·n)):

```
| 1   1   1   1 |
| 1  −j  −1   j |
| 1  −1   1  −1 |
| 1   j  −1  −j |
```

---

## 2. Latihan 1 — DFT 1-D, x = [1, 2, 3, 4]

| k | Perhitungan | X[k] | \|X[k]\| |
|---|---|---|---|
| 0 | 1·1 + 2·1 + 3·1 + 4·1 | **10** | 10 |
| 1 | 1·1 + 2·(−j) + 3·(−1) + 4·(j) = 1 − 2j − 3 + 4j | **−2 + 2j** | √(4+4) = **2,8284** |
| 2 | 1·1 + 2·(−1) + 3·1 + 4·(−1) = 1 − 2 + 3 − 4 | **−2** | **2** |
| 3 | 1·1 + 2·(j) + 3·(−1) + 4·(−j) = 1 + 2j − 3 − 4j | **−2 − 2j** | **2,8284** |

Komponen frekuensi 0 (X[0] = 10) adalah jumlah semua sampel; komponen lain menggambarkan perubahan sinyal.

## 3. Latihan 2 — IDFT (cek balik)

Ambil n = 1: x[1] = ¼ · [X[0]·1 + X[1]·j + X[2]·(−1) + X[3]·(−j)]

- X[1]·j = (−2 + 2j)·j = −2j + 2j² = −2 − 2j
- X[2]·(−1) = 2
- X[3]·(−j) = (−2 − 2j)(−j) = 2j + 2j² = −2 + 2j

x[1] = ¼ · [10 + (−2 − 2j) + 2 + (−2 + 2j)] = ¼ · 8 = **2** ✓ (sama dengan sampel asli).
Dengan cara yang sama x[0] = 1, x[2] = 3, x[3] = 4.

---

## 4. Latihan 3 — DFT 2-D blok citra 2×2

Blok citra **f = [[1, 2], [3, 4]]** (baris x = 0, 1; kolom y = 0, 1).
Untuk M = N = 2: e^(−jπ) = −1, jadi **F(u,v) = Σ f(x,y) · (−1)^(ux + vy)**.

| (u,v) | Perhitungan | F(u,v) |
|---|---|---|
| (0,0) | 1 + 2 + 3 + 4 | **10** |
| (0,1) | 1 − 2 + 3 − 4 | **−2** |
| (1,0) | 1 + 2 − 3 − 4 | **−4** |
| (1,1) | 1 − 2 − 3 + 4 | **0** |

## 5. Menyisipkan 1 bit watermark (bit = 1)

Aturan contoh: tambahkan α = 4 ke koefisien F(1,1).

F'(0,0) = 10, F'(0,1) = −2, F'(1,0) = −4, **F'(1,1) = 0 + 4 = 4**

Kembali ke citra (IDFT 2-D): f'(x,y) = ¼ · [F'(0,0) + F'(0,1)(−1)ʸ + F'(1,0)(−1)ˣ + F'(1,1)(−1)^(x+y)]

| (x,y) | Perhitungan | f'(x,y) | f asli | selisih |
|---|---|---|---|---|
| (0,0) | ¼(10 − 2 − 4 + 4) = ¼·8 | **2** | 1 | +1 |
| (0,1) | ¼(10 + 2 − 4 − 4) = ¼·4 | **1** | 2 | −1 |
| (1,0) | ¼(10 − 2 + 4 − 4) = ¼·8 | **2** | 3 | −1 |
| (1,1) | ¼(10 + 2 + 4 + 4) = ¼·20 | **5** | 4 | +1 |

Blok ber-watermark **f' = [[2, 1], [2, 5]]**. Setiap piksel hanya berubah ±1 (= α/4): perubahan kecil
tersebar ke **semua** piksel, bukan menumpuk di satu piksel. Itulah sebabnya watermark domain frekuensi
sulit terlihat dan sulit dihapus.

## 6. Ekstraksi

Hitung lagi F'(1,1) dari f': 2 − 1 − 2 + 5 = **4**. Bandingkan dengan F(1,1) asli = 0:
4 − 0 = 4 > 0 → **bit = 1** ✓

---

## 7. Hubungan dengan jurnal & program

Jurnal menyisipkan watermark ke koefisien frekuensi (DCT dan DFT), lalu mengekstrak dan mengukur
**korelasi** antara watermark asli dan hasil ekstraksi. Program `main.py` melakukan hal yang sama pada
citra 128×128: 256 bit logo "UAS" disisipkan di magnitudo DFT frekuensi tengah. Hasilnya:
PSNR 36,05 dB (tidak terlihat), korelasi 1,00 setelah geser/blur/kecerahan dan 0,91 setelah noise,
sedangkan penyisipan langsung di piksel (LSB) rusak (korelasi ≈ 0) setelah noise, geser, atau blur.

## 8. Cocokkan dengan output program

```
    X[1] = 1*(1.0000) + 2*(-1.0000j) + 3*(-1.0000) + 4*(1.0000j) = -2.0000+2.0000j   |X[1]| = 2.8284
(2) IDFT kembali ke sinyal: ['1.0000', '2.0000', '3.0000', '4.0000']
    F(0,0) = 10.0000   F(0,1) = -2.0000   F(1,0) = -4.0000   F(1,1) = 0.0000
    citra ber-watermark f' = IDFT2(F') = [[2.0, 1.0], [2.0, 5.0]]
(5) Ekstraksi: F'(1,1) - F(1,1) = 4.0000 - 0.0000 = 4.0000 > 0  -> bit = 1
```
