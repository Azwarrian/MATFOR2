# 10 — MMR (Maximum Marginal Relevance)

## Jurnal yang dipakai

| | |
|---|---|
| **Judul** | Peringkasan Teks Otomatis Berita Berbahasa Indonesia Menggunakan Metode Maximum Marginal Relevance |
| **Penulis** | Muchammad Mustaqhfiri, Zainal Abidin, Ririen Kusumawati (UIN Maulana Malik Ibrahim Malang) |
| **Jurnal** | *MATICS: Jurnal Ilmu Komputer dan Teknologi Informasi*, Vol. 4, No. 4, 2011 |
| **Link** | https://ejournal.uin-malang.ac.id/index.php/saintek/article/view/1578 |
| **DOI** | 10.18860/mat.v0i0.1578 |

## Ringkasan jurnal

Jurnal ini membuat peringkasan otomatis berita online berbahasa Indonesia. Teks diproses dengan lima tahap
(pemecahan kalimat, case folding, tokenizing, filtering, stemming), lalu diberi bobot TF-IDF, dihitung
relevansinya terhadap query dan kemiripan antarkalimat, kemudian kalimat ringkasan dipilih dengan MMR agar
tidak terjadi redundansi. Pengujian pada 30 artikel berita dibandingkan dengan ringkasan manual dan
menghasilkan rata-rata recall 60%, precision 77%, dan f-measure 66%.

## Rumus inti

```
idf(t)   = log10(N / df(t)),   w(t, s) = tf × idf
cos(a,b) = (a · b) / (|a| |b|)
MMR(Si)  = λ · cos(Si, Q) − (1 − λ) · max_{Sj ∈ ringkasan} cos(Si, Sj)
```

Program memakai **judul berita sebagai query Q** dan **λ = 0,7** (nilai yang umum dipakai pada peringkasan
berita; abstrak jurnal tidak menyebut nilai λ).

## Isi folder

| File | Isi |
|---|---|
| `main.py` | Preprocessing, TF-IDF, cosine, MMR dari nol + studi kasus 30 berita simulasi, 5 grafik |
| `perhitungan_manual.md` | Contoh 4 kalimat dihitung tangan: idf, TF-IDF, panjang vektor, cosine, 3 iterasi MMR, precision/recall |
| `grafik/` | Grafik hasil program |

## Cara menjalankan

```bash
pip install numpy matplotlib
python main.py
```

## Penjelasan grafik (kenapa MMR membantu topik jurnal)

| Grafik | Yang ditunjukkan |
|---|---|
| `mmr_01_contoh_manual.png` | Matriks cosine contoh manual dan skor MMR iterasi 1–2: S2 (pengulangan S1) kalah oleh S3. |
| `mmr_02_pilihan_kalimat_satu_berita.png` | Satu berita: relevansi saja memilih 4 kalimat "kerusakan" yang mirip (2 dari 4 aspek), MMR mencakup 4 aspek. |
| `mmr_03_matriks_kemiripan_kalimat.png` | Kalimat dalam aspek yang sama saling mirip (blok gelap), inilah sumber redundansi. |
| `mmr_04_perbandingan_metode.png` | Rata-rata 30 berita: MMR P 71,7% / R 93,3% / F 81,0%, relevansi saja F 64,9%, lead F 62,9%; redundansi MMR jauh lebih kecil. |
| `mmr_05_pengaruh_lambda.png` | λ terlalu besar → ringkasan berulang, λ terlalu kecil → kalimat tidak relevan ikut terpilih; daerah tengah paling baik. |

## Catatan

- Studi kasus memakai **30 berita simulasi** (6 topik, tiap berita 4 aspek penting + kalimat pengisi) yang
  sudah dalam bentuk kata dasar, bukan 30 artikel asli dari jurnal. Karena itu angka precision/recall tidak
  sama dengan jurnal; yang ditunjukkan adalah perbandingan dengan dan tanpa MMR.
- Penilaian di program: kalimat ringkasan dianggap benar jika membawa aspek penting yang belum ada di
  ringkasan (kalimat yang mengulang tidak dihitung), mirip cara penilai manusia.
