# 15 — Teori Bayes (Teorema Bayes)

> Di daftar tugas tertulis **"Teori Bayer"**; folder ini mengartikannya sebagai **Teorema Bayes**.

## Jurnal yang dipakai

| | |
|---|---|
| **Judul** | Implementation of Bayes Theorem Algorithm for Web-Based Expert Systems for Diagnosis of Human Skin Diseases |
| **Penulis** | Yoga Handoko Agustin, Fitri Nuraeni, Anisa Devisa Putri (Institut Teknologi Garut) |
| **Jurnal** | *Jurnal Teknik Informatika (JUTIF)*, Vol. 5, No. 1, hlm. 191–199, 2024 |
| **Link** | https://jutif.if.unsoed.ac.id/index.php/jurnal/article/view/1363 |
| **DOI** | https://doi.org/10.52436/1.jutif.2024.5.1.1363 |

## Ringkasan jurnal

Jurnal ini membangun sistem pakar berbasis web untuk membantu dokter umum di sebuah puskesmas di Garut
mendiagnosis penyakit kulit. Sistem memakai Teorema Bayes untuk menghitung kemungkinan penyakit dari
gejala yang dipilih, mencakup 14 penyakit kulit dan 26 gejala, dikembangkan dengan metode ESDLC. Dari 30
pengujian, hasil sistem sama dengan diagnosis pakar pada 25 kasus (akurasi 83,3%).

## Rumus inti

```
P(H|E) = P(E|H) · P(H) / P(E),     P(E) = Σ P(E|Hₖ) · P(Hₖ)
Nilai Bayes (prosedur sistem pakar): P(Hᵢ) = P(E|Hᵢ)/ΣP(E|H) → P(Hᵢ|E) → Σ P(E|Hᵢ)·P(Hᵢ|E)
```

## Isi folder

| File | Isi |
|---|---|
| `main.py` | Prosedur nilai Bayes 5 langkah + Teorema Bayes untuk memberi peringkat 14 penyakit dari 26 gejala (basis pengetahuan simulasi), 5 grafik |
| `perhitungan_manual.md` | Latihan 1: nilai Bayes dua gejala (0,824615). Latihan 2: Teorema Bayes 3 penyakit dan pembaruan bertahap |
| `grafik/` | Grafik hasil program |

## Cara menjalankan

```bash
pip install numpy matplotlib
python main.py
```

## Penjelasan grafik (kenapa Teorema Bayes membantu topik jurnal)

| Grafik | Yang ditunjukkan |
|---|---|
| `bayes_01_contoh_manual.png` | Langkah prosedur jurnal (P(Hᵢ), P(Hᵢ\|E), nilai Bayes 0,8246) dan prior → posterior pada contoh 3 penyakit. |
| `bayes_02_basis_pengetahuan.png` | Basis pengetahuan 14 × 26: nilai P(gejala \| penyakit) dari "pakar". |
| `bayes_03_pembaruan_posterior.png` | Satu pasien: setiap gejala baru memperbarui peluang hingga penyakit sebenarnya 99,7%. |
| `bayes_04_akurasi.png` | 2000 pasien simulasi: Teorema Bayes 91,8% vs sekadar menghitung gejala cocok 81,3%; peluang Bayes tinggi saat benar, rendah saat salah. |
| `bayes_05_matriks_kebingungan.png` | Penyakit mana yang sering tertukar. |

## Catatan

- Penyakit dan gejala diberi kode (P01–P14, G01–G26) dan nilai peluangnya **disimulasikan**, bukan data
  dari jurnal. Pada uji 30 kasus simulasi program memperoleh 30/30 benar; angka ini tidak bisa
  dibandingkan langsung dengan 83,3% di jurnal karena datanya berbeda.
- Studi kasus memakai asumsi gejala saling bebas (naive Bayes) dan peluang awal sama untuk semua penyakit.
- **Program ini hanya latihan matematika, bukan alat diagnosis medis.**
