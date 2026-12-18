# 03 — Principal Component Analysis (PCA)

## Jurnal yang dipakai

| | |
|---|---|
| **Judul** | Implementasi Pengenalan Wajah Menggunakan PCA (Principal Component Analysis) |
| **Penulis** | Dian Esti Pratiwi, Agus Harjoko (FMIPA Universitas Gadjah Mada) |
| **Jurnal** | *IJEIS (Indonesian Journal of Electronics and Instrumentation Systems)*, Vol. 3, No. 2, hlm. 175–184, 2013 |
| **Link (open access)** | https://journal.ugm.ac.id/ijeis/article/view/3892 |
| **PDF** | https://journal.ugm.ac.id/ijeis/article/view/3892/3181 |
| **DOI** | https://doi.org/10.22146/ijeis.3892 |

## Ringkasan jurnal

Penelitian ini membangun sistem pengenalan wajah dengan metode **eigenface**, yaitu pengenalan wajah
berbasis PCA. Citra wajah diproses awal, lalu dihitung wajah rata-rata, nilai eigen, dan vektor eigen.
Wajah latih diproyeksikan ke ruang PCA sehingga data yang disimpan menjadi jauh lebih ringkas. Saat
pengenalan, wajah masukan diproyeksikan dengan cara yang sama lalu dicocokkan dengan **nearest neighbor**
(jarak proyeksi terkecil). Pengujian pada 8 orang dengan ekspresi senyum dan netral menghasilkan tingkat
keberhasilan 82,81%; pencahayaan, jarak ke webcam, dan jumlah citra tersimpan memengaruhi akurasi.

## Rumus inti

```
x̄ = (1/n) Σ xᵢ                     (wajah rata-rata)
Φᵢ = xᵢ − x̄
C = (1/(n−1)) Σ Φᵢ Φᵢᵀ             (kovarians)
det(C − λI) = 0 ,  C·e = λ·e        (nilai & vektor eigen)
zᵢ = Eₖᵀ Φᵢ                         (proyeksi ke k komponen)
x̂ = x̄ + Eₖ zᵢ                       (rekonstruksi)
```

## Isi folder

| File | Isi |
|---|---|
| `main.py` | PCA dari nol + eigenface (trik AᵀA) + pengenalan nearest neighbor + 7 grafik |
| `perhitungan_manual.md` | PCA 2 dimensi dihitung tangan (persamaan karakteristik, vektor eigen, proyeksi) |
| `grafik/` | Grafik hasil program |

## Cara menjalankan

```bash
pip install numpy matplotlib
python main.py
```

## Penjelasan grafik (kenapa PCA membantu pengenalan wajah)

| Grafik | Yang ditunjukkan |
|---|---|
| `pca_01_contoh_manual.png` | Sumbu PC1 searah sebaran terbesar data; proyeksi data ke PC1. |
| `pca_02_dataset_wajah.png` | Dataset wajah sintetis 8 orang (netral & senyum, cahaya berbeda) — meniru skenario jurnal. |
| `pca_03_eigenface.png` | Wajah rata-rata dan 7 eigenface pertama beserta persentase variansinya. |
| `pca_04_variansi_kumulatif.png` | 20 komponen sudah menjelaskan 90% variansi dari 1024 piksel. |
| `pca_05_akurasi_vs_komponen.png` | Dengan hanya 4–5 eigenface akurasi sudah 100%, setara/lebih baik dari mencocokkan 1024 piksel mentah. |
| `pca_06_proyeksi_2d.png` | Di ruang eigen, foto orang yang sama (netral/senyum) berkumpul — inilah alasan nearest neighbor berhasil. |
| `pca_07_rekonstruksi.png` | Wajah bisa dibangun ulang dari sedikit bobot eigenface. |

## Catatan

- Wajah pada studi kasus adalah **gambar sintetis buatan program** (bukan foto orang asli, bukan data jurnal),
  agar program bisa dijalankan tanpa mengunduh dataset dan tanpa memakai foto pribadi.
- Akurasi data sintetis (100%) lebih tinggi dari jurnal (82,81%) karena wajah sintetis lebih sederhana
  dibanding foto webcam asli.
