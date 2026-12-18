# 06 — Discrete Fourier Transform (DFT)

## Jurnal yang dipakai

| | |
|---|---|
| **Judul** | Analisis Watermarking Menggunakan Metode Discrete Cosine Transform (DCT) dan Discrete Fourier Transform (DFT) |
| **Penulis** | Mukhammad Solikhin, Yohanssen Pratama, Purnama Pasaribu, Josua Rumahorbo, Bona Simanullang (Institut Teknologi Del) |
| **Jurnal** | *Jurnal Sistem Cerdas* (APIC), Vol. 5, No. 3, hlm. 155–170, 2022 |
| **Link (open access)** | https://apic.id/jurnal/index.php/jsc/article/view/192 |
| **PDF** | https://apic.id/jurnal/index.php/jsc/article/download/192/114 |
| **DOI** | https://doi.org/10.37396/jsc.v5i3.192 |

## Ringkasan jurnal

Penelitian ini membandingkan dua metode *digital image watermarking* di domain frekuensi, yaitu DCT dan DFT.
Watermark disisipkan ke koefisien frekuensi citra, kemudian diekstrak, dan kemiripan antara citra asli dan
hasil diukur dengan **korelasi**. Pengujian memakai MATLAB pada 30 citra (biner, grayscale, berwarna; format
JPG, PNG, BMP). Hasilnya, DCT lebih baik untuk citra RGB, DFT lebih baik untuk citra biner, dan untuk kedua
metode watermark yang tidak terlihat (*invisible*) adalah pilihan yang baik.

## Rumus inti

```
X[k]   = Σₙ x[n] e^(−j2πkn/N)                     (DFT 1-D)
x[n]   = (1/N) Σ_k X[k] e^(+j2πkn/N)              (IDFT)
F(u,v) = Σₓ Σᵧ f(x,y) e^(−j2π(ux/M + vy/N))       (DFT 2-D = W_M · f · W_Nᵀ)
|F'(u,v)| = rata-rata |F| tetangga ± δ            (sisip bit 1 / 0 di frekuensi tengah)
r = Σ(a−ā)(b−b̄) / √(Σ(a−ā)² Σ(b−b̄)²)             (korelasi watermark)
```

## Isi folder

| File | Isi |
|---|---|
| `main.py` | DFT/IDFT 1-D & 2-D dari definisi (matriks DFT), watermarking citra, uji serangan, 5 grafik |
| `perhitungan_manual.md` | DFT 4 titik, IDFT, DFT 2-D 2×2, sisip & ekstrak 1 bit watermark |
| `grafik/` | Grafik hasil program |

## Cara menjalankan

```bash
pip install numpy matplotlib
python main.py
```

## Penjelasan grafik (kenapa DFT membantu topik jurnal)

| Grafik | Yang ditunjukkan |
|---|---|
| `dft_01_contoh_manual.png` | Contoh manual: sinyal, \|X[k]\|, dan blok 2×2 sebelum/sesudah watermark (piksel hanya berubah ±1). |
| `dft_02_spektrum_dft.png` | Citra host dan spektrum log\|F(u,v)\|; titik oranye = posisi frekuensi tengah tempat bit disisipkan. |
| `dft_03_citra_berwatermark.png` | Citra asli vs ber-watermark (PSNR 36 dB, tidak terlihat mata) dan pola selisih yang tersebar halus. |
| `dft_04_ekstraksi_serangan.png` | Logo hasil ekstraksi setelah serangan (noise, kecerahan, geser, blur): metode DFT tetap terbaca, LSB rusak. |
| `dft_05_korelasi_ketahanan.png` | Korelasi watermark asli vs ekstraksi untuk DFT dan LSB pada tiap serangan. |

## Catatan

- Citra host dan logo watermark dibuat oleh program (**sintetis**). Logo dibuat biner karena jurnal
  menyimpulkan DFT bekerja paling baik pada citra biner.
- DFT dihitung langsung dari definisinya (perkalian matriks DFT), lalu dicek sama dengan FFT numpy.
- Skema penyisipan di program (magnitudo terhadap rata-rata tetangga) adalah versi sederhana untuk
  pembelajaran; detail skema di jurnal dapat berbeda.
