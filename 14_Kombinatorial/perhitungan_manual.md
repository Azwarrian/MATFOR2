# Perhitungan Manual — Kombinatorial (Keamanan Password)

Kombinatorik menghitung **banyaknya kemungkinan** tanpa harus mendaftar satu per satu. Untuk password,
makin banyak kemungkinan, makin lama penyerang menebak dengan brute force. Semua angka di bawah **sama**
dengan output `python main.py` bagian A (program memakai format Indonesia: titik = ribuan, koma = desimal).

Ukuran himpunan karakter: huruf kecil **26**, huruf besar **26**, angka **10**, simbol **32**
→ semuanya **94**.

Asumsi kecepatan penyerang: **10¹⁰ tebakan per detik** (serangan offline dengan GPU). Waktu yang dihitung
adalah kasus terburuk (semua kemungkinan dicoba); rata-ratanya setengah.

---

## 1. Aturan perkalian (karakter boleh berulang)

Setiap posisi password punya n pilihan, ada L posisi → **N = n × n × … × n = n^L**

| Password | Rumus | Jumlah kemungkinan N |
|---|---|---|
| PIN 4 angka | 10⁴ | **10.000** |
| 8 huruf kecil | 26⁸ | **208.827.064.576** |
| 8 karakter lengkap | 94⁸ | **6.095.689.385.410.816** |
| 12 karakter lengkap | 94¹² | **475.920.314.814.253.376.475.136** |

Cara menghitung 26⁸ di buku: 26² = 676 → 26⁴ = 676² = 456.976 → 26⁸ = 456.976² = 208.827.064.576.

## 2. Waktu brute force (terburuk) = N / 10¹⁰

| Password | Perhitungan | Waktu |
|---|---|---|
| PIN 4 angka | 10.000 / 10¹⁰ = 0,000001 detik | **< 1 detik** |
| 8 huruf kecil | 208.827.064.576 / 10¹⁰ = 20,8827 detik | **±21 detik** |
| 8 karakter lengkap | 6.095.689.385.410.816 / 10¹⁰ = 609.568,9385 detik ÷ 86.400 = 7,0552 hari | **±7,1 hari** |
| 12 karakter lengkap | 4,7592 × 10¹³ detik ÷ 31.536.000 detik/tahun = 1.509.133 tahun | **±1,5 juta tahun** |

(1 hari = 24 × 3600 = 86.400 detik; 1 tahun = 365 × 86.400 = 31.536.000 detik.)

Hasil ini sesuai jurnal: password huruf kecil pendek dapat ditebak **dalam hitungan detik**, sedangkan
password ≥ 12 karakter campuran butuh **lebih dari 1 juta tahun**.

## 3. Entropi password

**H = L × log2(n)** bit (log2(n) = ln n / ln 2)

| Password | Perhitungan | H |
|---|---|---|
| PIN 4 angka | 4 × log2(10) = 4 × 3,321928 | **13,2877 bit** |
| 8 huruf kecil | 8 × log2(26) = 8 × 4,700440 | **37,6035 bit** |
| 8 karakter lengkap | 8 × log2(94) = 8 × 6,554589 | **52,4367 bit** |
| 12 karakter lengkap | 12 × log2(94) = 12 × 6,554589 | **78,6551 bit** |

Setiap tambahan 1 bit = jumlah kemungkinan **2 kali lipat**.

## 4. Permutasi (karakter tidak boleh berulang)

8 huruf kecil yang semuanya berbeda:

P(26, 8) = 26! / (26 − 8)! = 26 × 25 × 24 × 23 × 22 × 21 × 20 × 19

Langkah: 26 × 25 = 650 → × 24 = 15.600 → × 23 = 358.800 → × 22 = 7.893.600 → × 21 = 165.765.600
→ × 20 = 3.315.312.000 → × 19 = **62.990.928.000**

Dibanding 26⁸ = 208.827.064.576, aturan "tidak boleh berulang" justru mengurangi kemungkinan
208.827.064.576 / 62.990.928.000 = **3,3152 kali**. Jadi melarang pengulangan tidak membuat password lebih aman.

## 5. Kombinasi

Password 8 karakter berisi **tepat 3 angka** dan 5 huruf kecil.

1. Pilih posisi untuk 3 angka: C(8, 3) = 8! / (3! × 5!) = (8 × 7 × 6) / (3 × 2 × 1) = 336 / 6 = **56**
2. Isi 3 posisi angka: 10³ = 1.000
3. Isi 5 posisi huruf: 26⁵ = 11.881.376

Jumlah = 56 × 1.000 × 11.881.376 = **665.357.056.000**

## 6. Inklusi–eksklusi (aturan "minimal 1 huruf dan 1 angka")

Contoh kecil: karakter {a, b, c, 1, 2}, panjang 3.

- Semua password: 5³ = **125**
- Hanya huruf (tanpa angka): 3³ = **27**
- Hanya angka (tanpa huruf): 2³ = **8**

Password yang memuat minimal 1 huruf **dan** minimal 1 angka = 125 − 27 − 8 = **90**

(Kedua kelompok yang dibuang tidak beririsan, karena password tidak mungkin sekaligus "hanya huruf" dan
"hanya angka".) Program mengecek dengan mendaftar ke-125 password satu per satu dan mendapat 90 juga.

Penerapan pada password 8 karakter huruf + angka (62 karakter):
62⁸ − 52⁸ − 10⁸ = 218.340.105.584.896 − 53.459.728.531.456 − 100.000.000 = **164.880.277.053.440**
(75,52% dari semua kemungkinan).

## 7. Kesimpulan hitungan

Menambah **panjang** menaikkan kemungkinan secara eksponensial (× n per karakter), sedangkan menambah
jenis karakter hanya menaikkan basisnya. 16 huruf kecil (26¹⁶ ≈ 4,4 × 10²²) jauh lebih aman daripada
8 karakter lengkap (94⁸ ≈ 6,1 × 10¹⁵).

## 8. Cocokkan dengan output program

```
   8 huruf kecil       : 26^8 = 208.827.064.576
                         waktu terburuk = 208.827.064.576 / 10^10 = 20,8827 detik = 21 detik
                         entropi = 8 x log2(26) = 8 x 4,700440 = 37,6035 bit
   cek 12 karakter: 47.592.031.481.425 detik / 31.536.000 detik per tahun = 1.509.133 tahun
   P(26, 8) = 26!/18! = 26x25x24x23x22x21x20x19 = 62.990.928.000
   jumlah = C(8,3) x 10^3 x 26^5 = 56 x 1000 x 11.881.376 = 665.357.056.000
   minimal 1 huruf DAN minimal 1 angka = 125 - 27 - 8 = 90
```
