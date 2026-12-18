# 20 — Eigen (Nilai & Vektor Eigen pada AHP)

## Jurnal yang dipakai

| | |
|---|---|
| **Judul** | Sistem Pendukung Keputusan Penerimaan Beasiswa Bidikmisi di UINSA dengan Menggunakan Analytical Hierarchy Process (AHP) |
| **Penulis** | Mila Iflakhah, Moh. Hafiyusholeh (UIN Sunan Ampel Surabaya) |
| **Jurnal** | *AXIOM: Jurnal Pendidikan dan Matematika*, Vol. 10, No. 2, hlm. 188–201, 2021 |
| **Link** | https://jurnal.uinsu.ac.id/index.php/axiom/article/view/8837 |
| **PDF (CORE)** | https://core.ac.uk/download/490594786.pdf |
| **DOI** | https://doi.org/10.30821/axiom.v10i2.8837 |

## Ringkasan jurnal

Jurnal ini membuat sistem pendukung keputusan untuk menyeleksi penerima beasiswa Bidikmisi di Fakultas
Sains dan Teknologi UINSA dengan AHP. Data angket diolah menjadi matriks perbandingan berpasangan, lalu
bobot kriteria dihitung sebagai **vektor eigen** dan konsistensinya diuji dengan **nilai eigen maksimum**.
Bobot kriteria yang diperoleh: ekonomi 0,4389, rumah tinggal 0,2743, pendidikan 0,1854, pekerjaan orang tua
0,1014 (λmax 4,0323; CR 0,0119), lalu dipakai untuk memeringkat pendaftar.

## Rumus inti

```
A·w = λmax·w                         (w = vektor eigen utama = bobot)
det(A − λI) = 0                      (persamaan karakteristik)
CI = (λmax − n)/(n − 1),  CR = CI/RI  (konsisten jika CR ≤ 0,1)
power method: w(k+1) = A·w(k) / Σ A·w(k)
```

## Isi folder

| File | Isi |
|---|---|
| `main.py` | AHP cara normalisasi, nilai/vektor eigen eksak, persamaan karakteristik, metode pangkat, uji konsistensi, matriks 4×4 jurnal, peringkat 39 pendaftar simulasi, 5 grafik |
| `perhitungan_manual.md` | Matriks 3×3 dihitung tangan: bobot, λmax, CI, CR, cek det(A − λI) = 0, metode pangkat |
| `grafik/` | Grafik hasil program |

## Cara menjalankan

```bash
pip install numpy matplotlib
python main.py
```

## Penjelasan grafik (kenapa eigen membantu topik jurnal)

| Grafik | Yang ditunjukkan |
|---|---|
| `eig_01_contoh_manual.png` | Metode pangkat konvergen ke vektor eigen; akar persamaan karakteristik λmax = 3,0037. |
| `eig_02_matriks_perbandingan.png` | Matriks perbandingan 4 kriteria dari jurnal. |
| `eig_03_bobot_kriteria.png` | Bobot program (normalisasi & vektor eigen eksak) sama dengan jurnal. |
| `eig_04_uji_konsistensi.png` | Hanya ±2,5% matriks 4×4 acak yang konsisten; matriks jurnal CR = 0,0119. |
| `eig_05_peringkat_pendaftar.png` | 39 pendaftar diperingkat dengan bobot eigen; 12 teratas menerima beasiswa. |

## Catatan

- Matriks perbandingan 4×4 dan bobot diambil dari jurnal; **skor 39 pendaftar adalah simulasi** (jurnal
  menyeleksi 39 pendaftar, tetapi data per pendaftar tidak dipakai di sini). Kuota 12 orang mengikuti
  hasil jurnal.
- Cara normalisasi (dipakai jurnal) adalah pendekatan; vektor eigen eksak sedikit berbeda (misalnya
  ekonomi 0,4405 vs 0,4389) tetapi urutan kriteria sama.
