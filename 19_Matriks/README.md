# 19 — Matriks (Hill Cipher untuk Citra Berwarna)

## Jurnal yang dipakai

| | |
|---|---|
| **Judul** | Implementasi Algoritma Hill Cipher untuk Proses Enkripsi dan Dekripsi Citra Berwarna dengan Modifikasi Padding |
| **Penulis** | Sholahudin, Asmunin (Universitas Negeri Surabaya) |
| **Jurnal** | *JINACS (Journal of Informatics and Computer Science)*, Vol. 1, No. 4, hlm. 228–234, 2020 |
| **Link** | https://ejournal.unesa.ac.id/index.php/jinacs/article/view/36670 |
| **PDF** | https://ejournal.unesa.ac.id/index.php/jinacs/article/download/36670/32518 |
| **DOI** | https://doi.org/10.26740/jinacs.v1n04.p228-234 |

## Ringkasan jurnal

Jurnal ini membuat aplikasi pengamanan citra berwarna dengan algoritma kriptografi Hill cipher. Nilai
piksel tiap kanal warna dikelompokkan dalam blok, dikalikan dengan matriks kunci 2×2 modulo 256 untuk
enkripsi, dan dikalikan dengan invers matriks kunci untuk dekripsi. Modifikasi padding dipakai agar citra
yang ukurannya tidak genap tetap bisa diproses dan dikembalikan utuh.

## Rumus inti

```
C = K·P (mod 256),   P = K⁻¹·C (mod 256)
K⁻¹ = det(K)⁻¹ · adj(K) (mod 256),   syarat FPB(det K, 256) = 1
```

## Isi folder

| File | Isi |
|---|---|
| `main.py` | Determinan, Euclid diperluas, invers matriks modulo 256, enkripsi/dekripsi citra RGB dengan padding, analisis histogram, entropi, korelasi, 5 grafik |
| `perhitungan_manual.md` | Kunci 2×2 dan satu blok piksel dihitung tangan: det, 11⁻¹ = 163, K⁻¹, enkripsi, dekripsi |
| `grafik/` | Grafik hasil program |

## Cara menjalankan

```bash
pip install numpy matplotlib
python main.py
```

## Penjelasan grafik (kenapa matriks membantu topik jurnal)

| Grafik | Yang ditunjukkan |
|---|---|
| `mat_01_contoh_manual.png` | Blok 2×2 asli → cipher → hasil dekripsi (kembali sama). |
| `mat_02_enkripsi_dekripsi_citra.png` | Citra asli, terenkripsi, didekripsi kunci benar (sama persis, MSE 0), didekripsi kunci salah (acak). |
| `mat_03_histogram.png` | Histogram tiap kanal: entropi naik dari ±6,8–7,2 bit menjadi ±7,9 bit. |
| `mat_04_korelasi_piksel_tetangga.png` | Korelasi piksel bertetangga turun dari 0,98 menjadi −0,21. |
| `mat_05_nilai_piksel_sebelum_sesudah.png` | Nilai piksel yang halus berubah menjadi acak setelah perkalian matriks modulo 256. |

## Catatan

- Citra uji adalah **citra simulasi** buatan program, bukan citra dari jurnal.
- Kelemahan yang terlihat di grafik 2: pada area berwarna rata, pasangan piksel yang sama selalu
  menghasilkan cipher yang sama, sehingga garis bentuk objek masih samar terlihat. Ini sifat Hill cipher
  dengan blok kecil; mengubah 1 piksel asli juga hanya mengubah 2 piksel cipher. Karena itu Hill cipher
  cocok untuk belajar konsep matriks, tetapi aplikasi nyata memakai algoritma yang lebih kuat (misalnya AES).
