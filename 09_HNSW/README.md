# 09 — HNSW (Hierarchical Navigable Small World)

## Jurnal yang dipakai

| | |
|---|---|
| **Judul** | Efficient and Robust Approximate Nearest Neighbor Search Using Hierarchical Navigable Small World Graphs |
| **Penulis** | Yu. A. Malkov, D. A. Yashunin |
| **Jurnal** | *IEEE Transactions on Pattern Analysis and Machine Intelligence (TPAMI)*, Vol. 42, No. 4, hlm. 824–836, 2020 |
| **DOI** | https://doi.org/10.1109/TPAMI.2018.2889473 |
| **Versi terbuka (gratis, PDF lengkap)** | https://arxiv.org/abs/1603.09320 |

## Ringkasan jurnal

Jurnal ini memperkenalkan HNSW, metode pencarian tetangga terdekat perkiraan (*approximate nearest neighbor*)
berbasis graf berlapis. Setiap elemen diberi lapisan maksimum secara acak dengan peluang yang meluruh
eksponensial, sehingga lapisan atas berisi sedikit titik dengan sambungan jarak jauh (mirip *skip list*).
Pencarian dimulai dari lapisan teratas secara *greedy* lalu turun ke lapisan 0. Penulis menunjukkan
kompleksitas pencarian kira-kira logaritmik dan kinerja yang unggul dibanding metode graf lain. HNSW kini
menjadi dasar banyak *vector database* (FAISS, Milvus, pgvector, dll).

## Rumus inti

```
Lapisan elemen baru : l = ⌊ −ln(U) · m_L ⌋ ,  U ~ Uniform(0,1),  m_L = 1 / ln(M)
Peluang             : P(l ≥ k) = M^(−k)
Jarak (program)     : d(a, b) = Σ (a_i − b_i)²   (Euclid kuadrat)
Recall@k            : |hasil HNSW ∩ hasil brute force| / k
```

## Isi folder

| File | Isi |
|---|---|
| `main.py` | Implementasi HNSW dari nol (insert, heuristik pemilihan tetangga, search_layer, k-NN) + studi kasus pencarian vektor, 5 grafik |
| `perhitungan_manual.md` | Rumus lapisan + satu pencarian pada graf 8 titik dihitung tangan (jarak kuadrat, jalur, cek brute force) |
| `grafik/` | Grafik hasil program |

## Cara menjalankan

```bash
pip install numpy matplotlib
python main.py
```

## Penjelasan grafik (kenapa HNSW membantu topik jurnal)

| Grafik | Yang ditunjukkan |
|---|---|
| `hnsw_01_graf_contoh_manual.png` | Graf 8 titik per lapisan dan jalur pencarian query q = (6, 2): A → E → F. |
| `hnsw_02_lapisan_dan_jalur_pencarian.png` | 400 titik 2D: lapisan 2 (19 titik) melompat jauh, lapisan 0 (400 titik) menyelesaikan pencarian di sekitar query. |
| `hnsw_03_hitung_jarak_vs_N.png` | Brute force naik lurus dengan N, HNSW hampir datar (±310 hitung jarak untuk N = 4.000). |
| `hnsw_04_recall_vs_ef.png` | Parameter ef mengatur ketepatan: ef 10 → 56,5%, ef 40 → 89,1%, ef 160 → 99,4%. |
| `hnsw_05_sebaran_lapisan.png` | Jumlah titik per lapisan sesuai teori N·M^(−l) (meluruh eksponensial). |

## Catatan

- Vektor 32 dimensi pada studi kasus adalah **data simulasi** berkelompok (mirip vektor *embedding*),
  bukan dataset dari jurnal. Angka recall bergantung pada data dan parameter (M = 8, efConstruction = 64).
- Program memakai heuristik pemilihan tetangga (Algoritma 4 di jurnal); tanpa heuristik ini recall
  pada data berkelompok turun jauh.
