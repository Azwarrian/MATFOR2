# 23 — Eliminasi Gauss (dengan Substitusi Balik)

## Jurnal yang dipakai

| | |
|---|---|
| **Judul** | Pengembangan Aplikasi untuk Solusi Persamaan Linear Menggunakan Metode Eliminasi Gauss dengan Substitusi Terbalik |
| **Penulis** | Mohamad Yusuf, Agil Dwiki Yudistira, Sebastianus Lukito, Alhamdi Rifai, Ridho Pangestu (Universitas Mercu Buana) |
| **Jurnal** | *Jurnal Ilmiah FIFO*, Vol. 16, No. 1, hlm. 11–24, 2024 |
| **Link** | https://publikasi.mercubuana.ac.id/index.php/fifo/article/view/26043 |
| **PDF** | https://publikasi.mercubuana.ac.id/index.php/fifo/article/download/26043/8236 |
| **DOI** | https://doi.org/10.22441/fifo.2024.v16i1.002 |

## Ringkasan jurnal

Jurnal ini mengembangkan aplikasi web (TypeScript dan Next.js) yang menyelesaikan sistem persamaan linear
dengan metode eliminasi Gauss dan substitusi balik. Matriks diubah menjadi bentuk segitiga atas agar
persamaan lebih teratur, lalu solusinya dihitung mundur. Tujuannya menyajikan langkah penyelesaian secara
interaktif sehingga lebih mudah dipahami.

## Rumus inti

```
Eliminasi maju : m_ik = a_ik / a_kk,  R_i ← R_i − m_ik R_k   (pivoting parsial: |a_kk| terbesar)
Substitusi balik: x_n = b_n / a_nn,   x_i = (b_i − Σ_{j>i} a_ij x_j) / a_ii
Biaya           : ±(2/3) n³ operasi
```

## Isi folder

| File | Isi |
|---|---|
| `main.py` | Eliminasi Gauss + substitusi balik dari nol (dengan/tanpa pivoting), langkah tercetak, uji stabilitas, kompleksitas, aplikasi interpolasi, 5 grafik |
| `perhitungan_manual.md` | Sistem 3 persamaan dihitung tangan sampai x = 2, y = 3, z = 4, plus determinan |
| `grafik/` | Grafik hasil program |

## Cara menjalankan

```bash
pip install numpy matplotlib
python main.py
```

## Penjelasan grafik (kenapa eliminasi Gauss membantu topik jurnal)

| Grafik | Yang ditunjukkan |
|---|---|
| `gauss_01_langkah_eliminasi.png` | Matriks [A \| b] di setiap tahap: nol muncul di bawah diagonal (seperti tampilan langkah di aplikasi jurnal). |
| `gauss_02_tiga_bidang.png` | Arti geometris: solusi adalah titik potong tiga bidang, (2, 3, 4). |
| `gauss_03_pentingnya_pivoting.png` | Pivot sangat kecil membuat hasil tanpa pivoting salah total (galat 1), pivoting tetap tepat. |
| `gauss_04_kompleksitas.png` | Banyak operasi mengikuti (2/3)n³; waktu program dibandingkan numpy, solusi keduanya sama. |
| `gauss_05_aplikasi_interpolasi.png` | Aplikasi: 5 titik data suhu → sistem 5 persamaan → kurva polinomial yang melalui semua titik. |

## Catatan

- Sistem acak pada uji kompleksitas dan data suhu pada contoh interpolasi adalah **data simulasi**.
- Program ditulis dalam Python (bukan aplikasi web seperti di jurnal), tetapi langkah algoritmanya sama.
