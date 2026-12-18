# 02 — Gaussian Mixture Model (GMM)

## Jurnal yang dipakai

| | |
|---|---|
| **Judul** | House Prices Segmentation Using Gaussian Mixture Model-Based Clustering |
| **Penulis** | Muhammad Hafidh Raditya, Indwiarti, Aniq Atiqi Rohmawati (Telkom University) |
| **Jurnal** | *Jurnal RESTI (Rekayasa Sistem dan Teknologi Informasi)*, Vol. 6, No. 5, hlm. 866–871, 2022 |
| **Link (open access)** | https://jurnal.iaii.or.id/index.php/RESTI/article/view/4459 |
| **PDF** | https://jurnal.iaii.or.id/index.php/RESTI/article/download/4459/660 |
| **DOI** | https://doi.org/10.29207/resti.v6i5.4459 |

## Ringkasan jurnal

Penelitian ini membagi (mensegmentasi) harga rumah di DKI Jakarta memakai *GMM-based clustering*
yang parameternya dicari dengan algoritma **Expectation–Maximization (EM)**; EM bekerja dengan
memaksimalkan fungsi **log-likelihood**. Hasilnya tiga segmen: rumah *low-profile*, *mid-profile*, dan
*high-profile*, dengan nilai silhouette 0,60866 yang dinilai cukup baik. Segmentasi ini dimaksudkan
membantu calon pembeli memahami kelompok harga rumah.

## Rumus inti

```
p(x)      = Σ_k π_k · N(x | μ_k, Σ_k)
E-step    : γ_ik = π_k N(x_i|μ_k,Σ_k) / Σ_j π_j N(x_i|μ_j,Σ_j)
M-step    : N_k = Σ_i γ_ik,  μ_k = Σ_i γ_ik x_i / N_k,
            Σ_k = Σ_i γ_ik (x_i−μ_k)(x_i−μ_k)ᵀ / N_k,  π_k = N_k / n
ln L      = Σ_i ln( Σ_k π_k N(x_i | μ_k, Σ_k) )
BIC       = −2 ln L + p·ln n      (untuk memilih jumlah klaster)
```

## Isi folder

| File | Isi |
|---|---|
| `main.py` | GMM + EM dari nol (numpy), BIC, K-Means pembanding, silhouette, 6 grafik |
| `perhitungan_manual.md` | Satu iterasi EM dihitung tangan + cek log-likelihood naik |
| `grafik/` | Grafik hasil program |

## Cara menjalankan

```bash
pip install numpy matplotlib
python main.py
```

## Penjelasan grafik (kenapa GMM membantu topik jurnal)

| Grafik | Yang ditunjukkan |
|---|---|
| `gmm_01_contoh_manual.png` | Campuran 2 Gaussian sebelum/sesudah EM pada contoh manual, dan log-likelihood yang terus naik. |
| `gmm_02_segmentasi_rumah.png` | Tiga segmen harga rumah (rendah, menengah, tinggi) beserta elips kovarians. Segmen boleh berbentuk lonjong dan berukuran berbeda. |
| `gmm_03_kmeans_vs_gmm.png` | K-Means vs GMM. GMM lebih cocok dengan segmen sebenarnya (97,6% vs 95,6%) karena memperhitungkan bentuk sebaran. |
| `gmm_04_bic.png` | BIC terkecil di K = 3 → data memang paling cocok dibagi 3 segmen, sama dengan jumlah segmen di jurnal. |
| `gmm_05_loglikelihood.png` | EM selalu menaikkan log-likelihood sampai konvergen. |
| `gmm_06_probabilitas_keanggotaan.png` | GMM memberi probabilitas segmen untuk tiap rumah; rumah "ragu" (di perbatasan segmen) bisa ditandai. |

## Catatan

- Data rumah di studi kasus adalah **data simulasi** (log10 harga & luas bangunan), bukan data asli jurnal.
  Polanya dibuat mirip: tiga kelompok harga (± Rp 1 M, ± Rp 3 M, ± Rp 10 M).
- Silhouette K-Means sedikit lebih tinggi daripada GMM (0,606 vs 0,595) karena silhouette menyukai klaster
  bulat; tetapi GMM lebih tepat menebak segmen sebenarnya. Ini contoh bahwa satu metrik saja tidak cukup.
