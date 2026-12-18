# 24 — Log Likelihood (MLE pada Regresi Logistik Biner)

## Jurnal yang dipakai

| | |
|---|---|
| **Judul** | Faktor-faktor yang Berkaitan dengan Ketepatan Waktu Kehadiran Mahasiswa Tadris Matematika: Regresi Logistik Biner |
| **Penulis** | Akhmad Mukhlis, Darul Ulum, Moh. Zainal Arifandi, Bintana Inashlahatul Ummah |
| **Jurnal** | *Epsilon: Jurnal Matematika Murni dan Terapan*, Vol. 20, No. 2, hlm. 222–240, Desember 2026 |
| **Link** | https://ppjp.ulm.ac.id/journals/index.php/epsilon/article/view/19847 |
| **PDF** | https://ppjp.ulm.ac.id/journals/index.php/epsilon/article/download/19847/pdf |
| **DOI** | https://doi.org/10.20527/epsilon.v20i2.19847 |

## Ringkasan jurnal

Jurnal ini menganalisis faktor internal dan eksternal yang berkaitan dengan ketepatan waktu kehadiran
mahasiswa Tadris Matematika memakai regresi logistik biner. Dari 42 mahasiswa, 35 kuesioner lengkap
dianalisis. Parameter ditaksir dengan **Maximum Likelihood Estimation (MLE)**, yaitu memaksimumkan
log-likelihood. Model akhir berisi tiga prediktor dan signifikan secara keseluruhan menurut uji
**Likelihood Ratio** (p = 0,003). Kebiasaan menunda persiapan sebelum berangkat berkaitan signifikan dengan
ketepatan waktu (p = 0,028; OR = 0,196; IK 95% 0,046–0,842).

## Rumus inti

```
p = 1/(1 + e^−(b0 + b1x1 + …))
LL(b) = Σ [y ln p + (1 − y) ln(1 − p)]
Newton-Raphson: b ← b + (XᵀWX)⁻¹ Xᵀ(y − p),  W = p(1 − p)
G = 2[LL(model) − LL(konstanta)] ~ χ²(db),   OR = e^b,   z = b/SE
```

## Isi folder

| File | Isi |
|---|---|
| `main.py` | Log-likelihood, Newton-Raphson MLE dari nol, SE, uji Wald, uji rasio likelihood (χ² dihitung sendiri), odds ratio, 5 grafik |
| `perhitungan_manual.md` | 6 data dihitung tangan: LL awal, skor, matriks informasi, iterasi 1, LL baru, tabel iterasi, uji G |
| `grafik/` | Grafik hasil program |

## Cara menjalankan

```bash
pip install numpy matplotlib
python main.py
```

## Penjelasan grafik (kenapa log-likelihood membantu topik jurnal)

| Grafik | Yang ditunjukkan |
|---|---|
| `ll_01_contoh_manual.png` | Kurva logistik membaik tiap iterasi; permukaan log-likelihood dan jalur Newton-Raphson menuju puncak (MLE). |
| `ll_02_konvergensi_mle.png` | 35 mahasiswa: LL naik lalu stabil dalam 6 iterasi; koefisien menuju nilai MLE. |
| `ll_03_uji_rasio_likelihood.png` | G = 14,19 jauh di kanan batas kritis 7,815 (db 3), p = 0,0027 (jurnal p = 0,003). |
| `ll_04_odds_ratio.png` | Odds ratio dan IK 95%: menunda persiapan OR = 0,174 (signifikan, < 1). |
| `ll_05_peluang_prediksi.png` | Peluang tepat waktu menurun dengan jarak dan saat mahasiswa menunda persiapan. |

## Catatan

- Data 35 mahasiswa pada studi kasus adalah **data simulasi** yang dibuat mirip hasil jurnal (uji LR
  p ≈ 0,003 dan OR menunda persiapan ≈ 0,2). Dua prediktor lain (jarak tempuh, kendaraan pribadi) adalah
  contoh program; nama prediktor lain di jurnal bisa berbeda.
- Contoh manual hanya 6 data sehingga uji G belum signifikan; ini wajar untuk sampel sangat kecil.
