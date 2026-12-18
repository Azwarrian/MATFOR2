# 01 — Fuzzy Gaussian Mixture Model (FGMM)

## Jurnal yang dipakai

| | |
|---|---|
| **Judul** | Multispectral Image Segmentation Based on a Fuzzy Clustering Algorithm Combined with Tsallis Entropy and a Gaussian Mixture Model |
| **Penulis** | Yan Xu, Ruizhi Chen, Yu Li, Peng Zhang, Jie Yang, Xuemei Zhao, Mengyun Liu, Dewen Wu |
| **Jurnal** | *Remote Sensing* (MDPI), Vol. 11, No. 23, Artikel 2772, tahun 2019 |
| **Link (open access)** | https://www.mdpi.com/2072-4292/11/23/2772 |
| **DOI** | https://doi.org/10.3390/rs11232772 |
| **Akses** | Terbuka untuk umum (lisensi Creative Commons CC BY) |

## Ringkasan jurnal

Penelitian ini membuat algoritma segmentasi citra multispektral (citra satelit dengan beberapa band)
yang menggabungkan *fuzzy clustering* dengan *Gaussian Mixture Model*. Jarak antara piksel dan klaster
tidak lagi memakai jarak Euclid, tetapi **negatif logaritma dari komponen Gaussian berbobot**, sehingga
bentuk dan lebar tiap klaster (kovarians) ikut diperhitungkan. Kelunakan keanggotaan diatur lewat
**entropi Tsallis** (parameter q). Bobot tiap komponen diambil dari **Hidden Markov Random Field (HMRF)**,
yaitu memakai label piksel tetangga, sehingga hasil segmentasi tahan terhadap noise. Algoritma diuji
pada citra simulasi dan citra multispektral asli dan dibandingkan dengan algoritma lain.

## Rumus inti

```
d_ij  = -ln( w_ij · N(x_i | v_j, Σ_j) )
      = (p/2)·ln(2π) + ½·ln|Σ_j| + ½·(x_i − v_j)ᵀ Σ_j⁻¹ (x_i − v_j) − ln w_ij

u_ij  = [1 + (q−1)·d_ij]^(−1/(q−1))  /  Σ_k [1 + (q−1)·d_ik]^(−1/(q−1))

v_j   = Σ_i u_ij^q · x_i / Σ_i u_ij^q
Σ_j   = Σ_i u_ij^q · (x_i − v_j)(x_i − v_j)ᵀ / Σ_i u_ij^q
w_ij  = exp(−b·U_ij) / Σ_k exp(−b·U_ik)      (U_ij = jumlah tetangga yang labelnya ≠ j)
```

## Isi folder

| File | Isi |
|---|---|
| `main.py` | Implementasi FGMM dari nol (numpy) + studi kasus segmentasi citra + 6 grafik |
| `perhitungan_manual.md` | Langkah hitung manual 1 iterasi (angka sama dengan output program) |
| `grafik/` | Grafik hasil `main.py` (otomatis dibuat ulang setiap program dijalankan) |

## Cara menjalankan

```bash
pip install numpy matplotlib
python main.py
```

Bagian A di layar = contoh kecil yang sama dengan `perhitungan_manual.md`.
Bagian B = studi kasus segmentasi citra 3 band (Hijau, Merah, NIR) dengan 3 kelas: Air, Vegetasi, Lahan terbangun.

## Penjelasan grafik (kenapa FGMM membantu topik jurnal)

| Grafik | Yang ditunjukkan |
|---|---|
| `fgmm_01_contoh_manual.png` | Kiri: komponen Gaussian awal (titik-titik) dan akhir (garis) untuk contoh manual. Kanan: derajat keanggotaan fuzzy u₁(x), u₂(x) — data di tengah (x = 5) punya keanggotaan ganda. |
| `fgmm_02_pengaruh_q.png` | Parameter q mengatur kelunakan keanggotaan. q mendekati 1 ≈ GMM biasa; q besar = makin fuzzy. |
| `fgmm_03_hasil_segmentasi.png` | Citra ber-noise, ground truth, dan hasil FCM, GMM, FGMM+HMRF. FCM & GMM menghasilkan bintik-bintik salah label; FGMM+HMRF hampir bersih. |
| `fgmm_04_perbandingan_akurasi.png` | Akurasi piksel: FCM 91,7%, GMM 94,0%, FGMM+HMRF (metode jurnal) 99,7%. Tanpa prior spasial FGMM tidak stabil, jadi HMRF adalah bagian penting metode jurnal. |
| `fgmm_05_peta_keanggotaan.png` | Peta derajat keanggotaan tiap kelas (0–1). Inilah keluaran "fuzzy" yang tidak dimiliki clustering keras seperti K-Means. |
| `fgmm_06_konvergensi.png` | Perubahan pusat klaster per iterasi (skala log) — algoritma cepat stabil. |

## Catatan penting

- Data citra pada studi kasus adalah **data simulasi** (dibuat oleh program), bukan data asli jurnal,
  karena data asli jurnal tidak disertakan. Polanya meniru kasus di jurnal: citra multispektral ber-noise.
- Nilai q = 1,1 dan b = 0,6 dipilih untuk data simulasi ini. Pada data berskala besar, q yang terlalu besar
  membuat keanggotaan terlalu lunak sehingga klaster "menyatu"; itulah alasan q dipilih dekat 1.
- Istilah *Fuzzy Gaussian Mixture Model* juga dipakai oleh Ju & Liu (Pattern Recognition, 2012), namun
  artikel itu tidak terbuka untuk umum, sehingga dipilih artikel MDPI di atas yang open access dan memakai
  konsep yang sama (keanggotaan fuzzy + komponen Gaussian).
