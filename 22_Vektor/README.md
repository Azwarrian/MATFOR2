# 22 — Vektor (Vector Space Model untuk Kemiripan Dokumen)

## Jurnal yang dipakai

| | |
|---|---|
| **Judul** | Pembuatan Aplikasi Penentuan Tingkat Kemiripan antar Dokumen Teks Menggunakan Metode Vector Space Model |
| **Penulis** | Alfine Candra Cuaca, Lely Hiryanto, Tri Sutrisno (Universitas Tarumanagara) |
| **Jurnal** | *Jurnal Ilmu Komputer dan Sistem Informasi (JIKSI)*, Vol. 6, No. 1, hlm. 17, 2018 |
| **Link** | https://journal.untar.ac.id/index.php/jiksi/article/view/2592 |
| **PDF** | https://journal.untar.ac.id/index.php/jiksi/article/download/2592/1608/6044 |
| **DOI** | https://doi.org/10.24912/jiksi.v6i1.2592 |

## Ringkasan jurnal

Jurnal ini membuat aplikasi pendeteksi kemiripan antar dokumen teks dengan Vector Space Model. Bobot kata
dihitung dengan TF-IDF, lalu dihitung perkalian titik (dot product) dokumen pembanding dengan setiap dokumen
uji dan dengan dirinya sendiri, kemudian sudutnya dihitung dengan cosine similarity untuk mendapat nilai dan
persentase kemiripan. Pengujian memakai skripsi 21 mahasiswa yang dibagi per bab (bab I, III, IV, V), dan
metode ini tidak terpengaruh oleh urutan kata.

## Rumus inti

```
w = tf × log10(N/df)
cos θ = (D0 · Di) / (|D0| |Di|),   |D| = √(D · D),   θ = arccos(cos θ)
```

## Isi folder

| File | Isi |
|---|---|
| `main.py` | TF-IDF, perkalian titik, panjang vektor, cosine, sudut; studi kasus 21 dokumen simulasi dengan 5 kasus penjiplakan, 5 grafik |
| `perhitungan_manual.md` | 4 dokumen pendek dihitung tangan: idf, vektor, panjang, dot product, cosine, sudut, tingkat kemiripan |
| `grafik/` | Grafik hasil program |

## Cara menjalankan

```bash
pip install numpy matplotlib
python main.py
```

## Penjelasan grafik (kenapa vektor membantu topik jurnal)

| Grafik | Yang ditunjukkan |
|---|---|
| `vek_01_contoh_manual.png` | Vektor TF-IDF 4 dokumen dan sudut antar vektor (D1 70,08°, D2 0°, D3 90°). |
| `vek_02_matriks_kemiripan.png` | Matriks kemiripan 21 dokumen; pasangan jiplakan menonjol (97%, 82%, 61%, 38%, 27%). |
| `vek_03_sebaran_kemiripan.png` | Pasangan biasa rata-rata ±1% (maks 19%), jauh dari pasangan jiplakan. |
| `vek_04_porsi_salinan_vs_kemiripan.png` | Makin banyak kata yang disalin, makin tinggi kemiripan (salin 70% → ±78%). |
| `vek_05_pengaruh_urutan_kata.png` | Mengacak urutan kata: VSM tetap 100%, ukuran berbasis urutan turun ke 5%. |

## Catatan

- 21 dokumen pada studi kasus adalah **teks simulasi** (kata berupa kode kata umum, istilah topik, dan
  istilah khusus dokumen) dengan kasus penjiplakan buatan, bukan skripsi asli dari jurnal.
- Batas tingkat kemiripan (< 30% rendah, 30–70% sedang, > 70% tinggi) dipakai program sebagai pedoman
  pengelompokan.
- Kelebihan "tidak terpengaruh urutan kata" juga berarti VSM tidak bisa membedakan kalimat yang katanya sama
  tetapi maknanya berbeda.
