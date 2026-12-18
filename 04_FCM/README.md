# 04 — Fuzzy C-Means (FCM)

## Jurnal yang dipakai

| | |
|---|---|
| **Judul** | Implementasi Algoritma Fuzzy C-Means untuk Pengelompokan Kabupaten atau Kota di Jawa Timur Berdasarkan Tingkat Kesejahteraan |
| **Penulis** | Umar Dani, Hardian Oktavianto, Habibatul Azizah Al Faruq |
| **Jurnal** | *JASIE (Jurnal Aplikasi Sistem Informasi dan Elektronika)*, Vol. 4, No. 2, hlm. 78–84, 2022 |
| **Link (open access)** | https://jurnal.unmuhjember.ac.id/index.php/JASIE/article/view/18822 |
| **PDF** | https://jurnal.unmuhjember.ac.id/index.php/JASIE/article/view/18822/4655 |
| **DOI** | https://doi.org/10.32528/jasie.v4i2.18822 |

## Ringkasan jurnal

Penelitian ini mengelompokkan 38 kabupaten/kota di Jawa Timur berdasarkan tingkat kesejahteraan
(data 2018–2019) dengan Fuzzy C-Means. Jumlah klaster 3 sampai 10 diuji, dan **3 klaster** dipilih karena
nilai *Partition Coefficient Index* (PCI) paling baik, yaitu 0,531075. Ketiga klaster beranggotakan 8, 13,
dan 17 wilayah. Pengelompokan ini membantu pemerintah melihat wilayah mana yang perlu diprioritaskan.

## Rumus inti

```
V_kj = Σᵢ u_ik^m x_ij / Σᵢ u_ik^m                 (pusat klaster)
P_t  = Σᵢ Σ_k d_ik² u_ik^m                         (fungsi objektif)
u_ik = (d_ik²)^(−1/(m−1)) / Σ_j (d_ij²)^(−1/(m−1)) (keanggotaan)
PCI  = (1/n) Σᵢ Σ_k u_ik²                          (validitas klaster)
```

## Isi folder

| File | Isi |
|---|---|
| `main.py` | FCM dari nol, pemilihan c dengan PCI, 6 grafik |
| `perhitungan_manual.md` | Iterasi pertama FCM dihitung tangan (pusat, jarak, P, keanggotaan) |
| `grafik/` | Grafik hasil program |

## Cara menjalankan

```bash
pip install numpy matplotlib
python main.py
```

## Penjelasan grafik (kenapa FCM membantu topik jurnal)

| Grafik | Yang ditunjukkan |
|---|---|
| `fcm_01_contoh_manual.png` | Pie tiap titik = porsi keanggotaan u₁/u₂; jejak pusat klaster per iterasi; fungsi objektif P turun. |
| `fcm_02_pci_vs_c.png` | PCI untuk c = 3..10 (seperti jurnal); PCI terbesar di c = 3. |
| `fcm_03_konvergensi.png` | P_t turun dan stabil — FCM berhenti otomatis saat perubahannya < ξ. |
| `fcm_04_matriks_keanggotaan.png` | Derajat keanggotaan 38 wilayah ke 3 klaster. Beberapa wilayah punya keanggotaan terbagi. |
| `fcm_05_profil_klaster.png` | Ciri tiap klaster (IPM, kemiskinan, lama sekolah, dll.) untuk menamai klaster. |
| `fcm_06_peta_klaster.png` | Peta 2D wilayah; wilayah "perbatasan" (u maks < 0,6) ditandai. Inilah kelebihan fuzzy dibanding K-Means: kita tahu wilayah mana yang hasilnya ragu. |

## Catatan

- Nilai indikator 38 wilayah adalah **data simulasi** (nama W01–W38), bukan data BPS/jurnal, karena tabel
  data asli tidak tersedia di halaman jurnal. Indikator yang dipakai adalah indikator kesejahteraan umum:
  persentase penduduk miskin, IPM, pengangguran terbuka, rata-rata lama sekolah, pengeluaran per kapita.
- Data distandarisasi (z-score) sebelum FCM agar indikator berskala besar tidak mendominasi jarak.
