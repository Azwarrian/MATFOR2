# 18 — Bilangan Continuous (Variabel Acak Kontinu: PERT & Distribusi Normal)

## Jurnal yang dipakai

| | |
|---|---|
| **Judul** | Analisis Estimasi Waktu Penyelesaian Proyek Perangkat Lunak Menggunakan Metode PERT |
| **Penulis** | Gentisya Tri Mardiani (Universitas Komputer Indonesia) |
| **Jurnal** | *@is The Best: Accounting Information Systems and Information Technology Business Enterprise*, Vol. 3, No. 2, hlm. 115–122, Desember 2018 |
| **Link** | https://ojs.unikom.ac.id/index.php/aisthebest/article/view/1523 |
| **PDF** | https://ojs.unikom.ac.id/index.php/aisthebest/article/download/1523/1045 |
| **DOI** | https://doi.org/10.34010/aisthebest.v3i2.1523 |

## Ringkasan jurnal

Jurnal ini membahas estimasi waktu penyelesaian proyek perangkat lunak. Karena durasi pekerjaan perangkat
lunak penuh ketidakpastian, satu nilai estimasi saja kurang tepat. Metode PERT memakai tiga estimasi
(optimis, paling mungkin, pesimis), menentukan jalur kritis, lalu menghitung **probabilitas** proyek selesai
dalam waktu tertentu dengan distribusi normal.

## Rumus inti

```
te = (a + 4m + b)/6,   σ = (b − a)/6
TE = Σ te (jalur kritis),  σ_T² = Σ σ² (jalur kritis)
Z = (Td − TE)/σ_T,  P(T ≤ Td) = Φ(Z) = ½[1 + erf(Z/√2)]
```

## Isi folder

| File | Isi |
|---|---|
| `main.py` | PERT (te, varians, hitung maju-mundur, slack, jalur kritis), peluang normal, studi kasus proyek perangkat lunak 11 aktivitas + Monte Carlo 20.000 kali, 5 grafik |
| `perhitungan_manual.md` | Proyek 5 aktivitas dihitung tangan: te, σ², ES/EF/LS/LF, jalur kritis, peluang dengan tabel Z |
| `grafik/` | Grafik hasil program |

## Cara menjalankan

```bash
pip install numpy matplotlib
python main.py
```

## Penjelasan grafik (kenapa variabel kontinu membantu topik jurnal)

| Grafik | Yang ditunjukkan |
|---|---|
| `kont_01_contoh_manual.png` | Jaringan proyek contoh dengan jalur kritis, dan luas di bawah kurva normal = P(T ≤ 31) = 0,9332. |
| `kont_02_distribusi_durasi_aktivitas.png` | Durasi aktivitas sebagai variabel kontinu (Beta/PERT) yang condong ke kanan. |
| `kont_03_gantt_pert.png` | Jadwal Gantt: jalur kritis 50 hari, slack aktivitas tidak kritis. |
| `kont_04_simulasi_monte_carlo.png` | 20.000 simulasi: durasi proyek mendekati normal; indeks kritis tiap aktivitas. |
| `kont_05_peluang_vs_target.png` | Peluang selesai vs target: 50% di 50 hari, 90% di 54,8 hari, 95% di 56,1 hari. |

## Catatan

- Proyek 11 aktivitas dan estimasinya adalah **data simulasi**, bukan data proyek di jurnal.
- Monte Carlo memberi P(T ≤ 54 hari) = 0,82, sedikit lebih kecil dari rumus PERT (0,86), karena jalur
  "Coding backend" yang hampir kritis kadang menjadi lebih panjang (efek penggabungan jalur). Ini
  keterbatasan PERT yang hanya melihat satu jalur kritis.
- "Bilangan continuous" diartikan sebagai **variabel acak kontinu**: durasi aktivitas dan durasi proyek.
