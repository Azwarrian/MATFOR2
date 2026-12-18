# 14 — Kombinatorial (Keamanan & Kompleksitas Password)

## Jurnal yang dipakai

| | |
|---|---|
| **Judul** | Analisis Kombinatorik Dalam Menentukan Keamanan dan Kompleksitas Password dengan Penerapan Teori Kombinatorik |
| **Penulis** | Arnah Ritonga, Bobby Putra Delon Togatorop, Herdita Br Ginting, Klara Manila Laoli, Monica Tri Yuni Sinaga, Rina Intan Amelia, Widya Kartini Pangaribuan (Universitas Negeri Medan) |
| **Jurnal** | *Katalis Pendidikan: Jurnal Ilmu Pendidikan dan Matematika*, Vol. 2, No. 2, hlm. 49–64, 2025 |
| **Link** | https://journal.lpkd.or.id/index.php/Katalis/article/view/1463 |
| **DOI** | https://doi.org/10.62383/katalis.v2i2.1463 |

## Ringkasan jurnal

Jurnal ini memakai teori kombinatorik untuk menghitung banyaknya kemungkinan kombinasi karakter password
dengan panjang dan jenis karakter berbeda (huruf kecil, huruf besar, angka, simbol). Kesimpulannya, password
huruf kecil kurang dari 8 karakter bisa ditebak dalam hitungan detik, sedangkan password minimal
12 karakter campuran huruf besar-kecil, angka, dan simbol butuh lebih dari satu juta tahun dengan brute force.

## Rumus inti

```
N = n^L                    (aturan perkalian, karakter boleh berulang)
P(n, r) = n! / (n − r)!    (permutasi)
C(n, r) = n! / (r!(n − r)!) (kombinasi)
|A ∪ B| = |A| + |B| − |A ∩ B|  (inklusi–eksklusi)
H = L · log2(n) bit,  waktu = N / kecepatan tebakan
```

## Isi folder

| File | Isi |
|---|---|
| `main.py` | Hitungan kombinatorik dengan bilangan bulat eksak, cek inklusi–eksklusi dengan enumerasi, tabel waktu brute force, 5 grafik |
| `perhitungan_manual.md` | Aturan perkalian, waktu brute force, entropi, permutasi, kombinasi, inklusi–eksklusi dihitung tangan |
| `grafik/` | Grafik hasil program |

## Cara menjalankan

```bash
pip install numpy matplotlib
python main.py
```

## Penjelasan grafik (kenapa kombinatorik membantu topik jurnal)

| Grafik | Yang ditunjukkan |
|---|---|
| `komb_01_waktu_vs_panjang.png` | Waktu brute force naik eksponensial terhadap panjang untuk 4 himpunan karakter. |
| `komb_02_tabel_waktu_crack.png` | Tabel waktu (4–16 karakter): 8 huruf kecil ±21 detik, 12 karakter lengkap ±1,5 juta tahun. |
| `komb_03_panjang_vs_jenis_karakter.png` | +1 karakter = × 26 kemungkinan; entropi 12 huruf kecil (56,4 bit) > 8 karakter lengkap (52,4 bit). |
| `komb_04_inklusi_eksklusi.png` | Aturan "minimal 1 huruf & 1 angka" menyisakan 75,52% dari 62⁸ password. |
| `komb_05_kecepatan_penyerang.png` | Walau penyerang 10¹² tebakan/detik, password 12 karakter lengkap tetap ribuan tahun. |

## Catatan

- Kecepatan 10¹⁰ tebakan per detik adalah **asumsi program** (serangan offline dengan GPU); jurnal tidak
  menyebut angka kecepatan. Waktu yang ditampilkan adalah kasus terburuk; rata-ratanya setengah.
- Perhitungan ini untuk password **acak**. Password yang mudah ditebak (nama, tanggal lahir, kata kamus)
  jauh lebih cepat ditebak daripada angka di tabel.
