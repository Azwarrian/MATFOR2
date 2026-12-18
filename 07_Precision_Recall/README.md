# 07 — Precision & Recall

## Jurnal yang dipakai

| | |
|---|---|
| **Judul** | Efektivitas Sistem Temu Kembali Informasi Perpustakaan Digital Institut Seni Indonesia (ISI) Yogyakarta dalam Tinjauan Recall dan Precision |
| **Penulis** | Thoriq Tri Prabowo |
| **Jurnal** | *Media Pustakawan* (Perpustakaan Nasional RI), Vol. 28, No. 1, hlm. 37–48, 2021 |
| **Link (open access)** | https://ejournal.perpusnas.go.id/mp/article/view/1087 |
| **DOI** | https://doi.org/10.37014/medpus.v28i1.1087 |

## Ringkasan jurnal

Penelitian ini mengukur efektivitas sistem temu kembali informasi (pencarian) perpustakaan digital ISI
Yogyakarta memakai **recall dan precision**. Sepuluh kata kunci bertema desain interior dipilih secara
purposif lalu dicari di portal digilib. Hasilnya precision 92,37% dan recall 80,79%; karena precision lebih
tinggi dari recall, sistem dinilai cukup efektif: dokumen yang ditampilkan sebagian besar relevan, walau
masih ada dokumen relevan yang belum terambil.

## Rumus inti

```
Precision = TP / (TP + FP)
Recall    = TP / (TP + FN)
F1        = 2·P·R / (P + R)
P@k = (relevan di k teratas)/k ,  R@k = (relevan di k teratas)/(total relevan)
AP  = (1/total relevan) · Σ P@k   (k = posisi dokumen relevan)
```

## Isi folder

| File | Isi |
|---|---|
| `main.py` | Perhitungan P, R, F1, P@k, AP, interpolasi 11 titik + simulasi 10 kata kunci + 5 grafik |
| `perhitungan_manual.md` | Contoh 1 kata kunci dihitung tangan + rata-rata beberapa kata kunci |
| `grafik/` | Grafik hasil program |

## Cara menjalankan

```bash
pip install numpy matplotlib
python main.py
```

## Penjelasan grafik (kenapa precision & recall membantu topik jurnal)

| Grafik | Yang ditunjukkan |
|---|---|
| `pr_01_contoh_manual.png` | P@k turun dan R@k naik saat makin banyak dokumen dibaca; kurva precision-recall contoh manual. |
| `pr_02_per_kata_kunci.png` | Precision & recall untuk 10 kata kunci desain interior (seperti jurnal) beserta rata-ratanya. |
| `pr_03_tradeoff_ambang.png` | Menaikkan ambang membuat precision naik tetapi recall turun; F1 membantu memilih ambang seimbang. |
| `pr_04_kurva_pr_dua_sistem.png` | Kurva PR membandingkan dua sistem pencarian (AP lebih tinggi = lebih baik). |
| `pr_05_akurasi_menyesatkan.png` | Akurasi biasa tetap ~98% walau recall anjlok, karena dokumen relevan hanya sedikit. Inilah alasan sistem temu kembali dinilai dengan precision & recall, bukan akurasi. |

## Catatan

- Koleksi 2.000 dokumen dan skor kecocokan adalah **data simulasi**, dikalibrasi agar hasil rata-ratanya
  mendekati angka jurnal (P ±90%, R ±80%). Ini bukan data portal digilib ISI.
