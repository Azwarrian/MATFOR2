# 05 — Fast Fourier Transform (FFT)

## Jurnal yang dipakai

| | |
|---|---|
| **Judul** | Sistem Identifikasi Suara Berbasis Analisis Sinyal Wicara Menggunakan Algoritma Fast Fourier Transform |
| **Penulis** | Khidru Fawzan Suroqoh, Joko Hariyono (Universitas Sebelas Maret) |
| **Jurnal** | *Transmisi: Jurnal Ilmiah Teknik Elektro*, Vol. 28, No. 3, hlm. 133–139, 2026 |
| **Link (open access)** | https://ejournal.undip.ac.id/index.php/transmisi/article/view/74120 |
| **PDF** | https://ejournal.undip.ac.id/index.php/transmisi/article/view/74120/pdf |
| **DOI** | https://doi.org/10.14710/transmisi.28.3.133-139 |

## Ringkasan jurnal

Penelitian ini mengidentifikasi suara manusia berdasarkan **frekuensi dominan** yang dihitung dengan FFT di
MATLAB. Data berasal dari rekaman langsung di ruang kedap suara dan rekaman eksternal yang sudah terkompresi
(dikirim lewat WhatsApp). Suara pria memiliki frekuensi dominan lebih rendah daripada wanita, dan suara anak
paling tinggi. Sistem mencapai akurasi 96,66% dalam membedakan suara berdasarkan rentang frekuensi, tetapi
akurasi menurun pada rekaman terkompresi karena spektrum frekuensinya berubah.

## Rumus inti

```
X[k] = Σₙ x[n] · e^(−j2πkn/N)                    (DFT)
X[k]       = E[k] + W_N^k · O[k]                  (butterfly FFT)
X[k + N/2] = E[k] − W_N^k · O[k]
f_k = k · fs / N                                  (frekuensi bin)
Operasi: DFT ~ N²,  FFT ~ (N/2)·log₂N
```

## Isi folder

| File | Isi |
|---|---|
| `main.py` | FFT radix-2 iteratif dari nol + DFT pembanding + identifikasi suara + 5 grafik |
| `perhitungan_manual.md` | FFT 8 titik lengkap: bit-reversal, 3 tahap butterfly, frekuensi dominan |
| `grafik/` | Grafik hasil program |

## Cara menjalankan

```bash
pip install numpy matplotlib
python main.py
```

## Penjelasan grafik (kenapa FFT membantu topik jurnal)

| Grafik | Yang ditunjukkan |
|---|---|
| `fft_01_contoh_manual.png` | Sinyal contoh, diagram butterfly 3 tahap, dan spektrum \|X[k]\| (puncak di 100 Hz). |
| `fft_02_sinyal_waktu.png` | Suara pria, wanita, anak di domain waktu — frekuensinya tidak terlihat jelas. |
| `fft_03_spektrum.png` | Setelah FFT, puncak spektrum langsung menunjukkan frekuensi dominan tiap suara. |
| `fft_04_identifikasi_suara.png` | 30 rekaman: rekaman jernih 100% benar; rekaman "terkompresi" turun ke 66,7% — pola yang sama dengan temuan jurnal (FFT sensitif terhadap kompresi). |
| `fft_05_kecepatan_dft_vs_fft.png` | Jumlah operasi dan waktu nyata DFT vs FFT; untuk N = 4096, FFT ratusan kali lebih cepat. |

## Catatan

- Sinyal suara adalah **sinyal sintetis** (nada dasar + harmonik + noise), bukan rekaman jurnal.
- Batas klasifikasi 165 Hz dan 255 Hz adalah rentang tipikal literatur suara manusia, bukan angka dari jurnal.
- "Kompresi" disimulasikan sederhana (meredam frekuensi < 160 Hz + kuantisasi kasar) hanya untuk menunjukkan
  efeknya; ini bukan codec WhatsApp yang sebenarnya.
