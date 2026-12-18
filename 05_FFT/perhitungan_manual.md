# Perhitungan Manual — Fast Fourier Transform (FFT) Radix-2

Contoh: FFT **8 titik** dengan metode *decimation in time* (DIT) memakai diagram kupu-kupu (butterfly).
Hasilnya **sama** dengan output `python main.py` bagian A dan sama dengan DFT biasa.

**Alat:** kalkulator; ingat j² = −1.

---

## 1. Rumus

- DFT: X[k] = Σₙ x[n]·W_N^(kn), dengan W_N = e^(−j2π/N)
- **Butterfly FFT**: pecah sampel genap (E) dan ganjil (O), lalu

  **X[k] = E[k] + W_N^k · O[k]**
  **X[k + N/2] = E[k] − W_N^k · O[k]**

- Frekuensi bin: f_k = k · fs / N
- Faktor twiddle untuk N = 8:

| W | nilai | dari mana |
|---|---|---|
| W₈⁰ | 1 | e⁰ |
| W₈¹ | 0,7071 − 0,7071j | cos 45° − j sin 45° |
| W₈² | −j | cos 90° − j sin 90° |
| W₈³ | −0,7071 − 0,7071j | cos 135° − j sin 135° |
| W₄¹ = W₈² | −j | |

---

## 2. Soal

Sinyal 8 sampel (fs = 800 Hz): **x = [4, 2, 0, −2, −4, −2, 0, 2]**

Tentukan X[k] dan frekuensi dominannya.

---

## 3. Langkah 1 — Urutan bit-reversal

| n | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| biner n | 000 | 001 | 010 | 011 | 100 | 101 | 110 | 111 |
| dibalik | 000 | 100 | 010 | 110 | 001 | 101 | 011 | 111 |
| indeks baru | 0 | 4 | 2 | 6 | 1 | 5 | 3 | 7 |

Input FFT = [x0, x4, x2, x6, x1, x5, x3, x7] = **[4, −4, 0, 0, 2, −2, −2, 2]**

## 4. Langkah 2 — Tahap 1 (butterfly 2 titik, W = 1)

Pasangan (a, b) → (a + b, a − b):

| pasangan | a | b | a + b | a − b |
|---|---|---|---|---|
| 1 | 4 | −4 | 0 | 8 |
| 2 | 0 | 0 | 0 | 0 |
| 3 | 2 | −2 | 0 | 4 |
| 4 | −2 | 2 | 0 | −4 |

Hasil tahap 1 = **[0, 8, 0, 0, 0, 4, 0, −4]**

## 5. Langkah 3 — Tahap 2 (butterfly 4 titik, W₄⁰ = 1, W₄¹ = −j)

Kelompok A = [0, 8, 0, 0] dan kelompok B = [0, 4, 0, −4]. Pasangkan elemen ke-k dengan ke-(k+2):

Kelompok A:
- k = 0: 0 + 1·0 = 0 ; 0 − 1·0 = 0
- k = 1: 8 + (−j)·0 = 8 ; 8 − (−j)·0 = 8
→ [0, 8, 0, 8]

Kelompok B:
- k = 0: 0 + 1·0 = 0 ; 0 − 0 = 0
- k = 1: 4 + (−j)·(−4) = 4 + 4j ; 4 − (−j)·(−4) = 4 − 4j
→ [0, 4 + 4j, 0, 4 − 4j]

Hasil tahap 2 = **[0, 8, 0, 8, 0, 4+4j, 0, 4−4j]**

## 6. Langkah 4 — Tahap 3 (butterfly 8 titik)

E = [0, 8, 0, 8] (4 elemen pertama), O = [0, 4+4j, 0, 4−4j] (4 elemen terakhir).

| k | W₈ᵏ · O[k] | X[k] = E[k] + W·O | X[k+4] = E[k] − W·O |
|---|---|---|---|
| 0 | 1 · 0 = 0 | 0 + 0 = **0** | X[4] = **0** |
| 1 | (0,7071 − 0,7071j)(4 + 4j) = 0,7071·(4 + 4j − 4j − 4j²) = 0,7071·8 = 5,6569 | 8 + 5,6569 = **13,6569** | X[5] = 8 − 5,6569 = **2,3431** |
| 2 | (−j) · 0 = 0 | 0 + 0 = **0** | X[6] = **0** |
| 3 | (−0,7071 − 0,7071j)(4 − 4j) = −0,7071·(4 − 4j + 4j − 4j²) = −0,7071·8 = −5,6569 | 8 − 5,6569 = **2,3431** | X[7] = 8 + 5,6569 = **13,6569** |

(Ingat −4j² = −4·(−1) = +4.)

## 7. Hasil

| k | X[k] | \|X[k]\| | f = k·800/8 |
|---|---|---|---|
| 0 | 0 | 0 | 0 Hz |
| 1 | 13,6569 | **13,6569** | **100 Hz** |
| 2 | 0 | 0 | 200 Hz |
| 3 | 2,3431 | 2,3431 | 300 Hz |
| 4 | 0 | 0 | 400 Hz (Nyquist) |
| 5 | 2,3431 | 2,3431 | 500 Hz (cermin k = 3) |
| 6 | 0 | 0 | 600 Hz |
| 7 | 13,6569 | 13,6569 | 700 Hz (cermin k = 1) |

Hanya k = 0..N/2 yang bermakna (di atas fs/2 hanyalah cermin). **Frekuensi dominan = 100 Hz**
(rentang suara pria pada contoh jurnal: suara pria berfrekuensi dominan paling rendah).

## 8. Cek dengan DFT biasa (k = 1)

Karena x simetris (x[n] = x[8−n]), X[1] = Σ x[n]·cos(2π·n/8):
= 4·1 + 2·0,7071 + 0·0 + (−2)(−0,7071) + (−4)(−1) + (−2)(−0,7071) + 0·0 + 2·0,7071
= 4 + 1,4142 + 1,4142 + 4 + 1,4142 + 1,4142 = **13,6569** ✓ sama dengan FFT.

## 9. Kenapa FFT lebih cepat

| | DFT langsung | FFT |
|---|---|---|
| perkalian kompleks (N = 8) | N² = 64 | (N/2)·log₂N = 4·3 = 12 |
| N = 4096 (dipakai program) | 16.777.216 | 24.576 |

Di program, untuk N = 4096 FFT ±200 kali lebih cepat daripada DFT langsung (lihat `fft_05_kecepatan_dft_vs_fft.png`).

## 10. Cocokkan dengan output program

```
x setelah bit-reversal     : [4, -4, 0, 0, 2, -2, -2, 2]
tahap 1 (butterfly 2 titik, W2^0 = 1):
   [0.0000, 8.0000, 0.0000, 0.0000, 0.0000, 4.0000, 0.0000, -4.0000]
tahap 2 (butterfly 4 titik, W4^0 = 1, W4^1 = -j):
   [0.0000, 8.0000, 0.0000, 8.0000, 0.0000, 4.0000+4.0000j, 0.0000, 4.0000-4.0000j]
tahap 3 (butterfly 8 titik, W8^k):
   [0.0000, 13.6569, 0.0000, 2.3431, 0.0000, 2.3431, 0.0000, 13.6569]
Frekuensi dominan (k = 1..N/2) = k 1 -> 100 Hz
Perkalian kompleks: DFT = N^2 = 64,  FFT = (N/2)*log2(N) = 12
```
