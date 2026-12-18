# 17 — Bilangan Diskrit (Variabel Acak Diskrit: Distribusi Poisson & Model Antrian)

## Jurnal yang dipakai

| | |
|---|---|
| **Judul** | Aplikasi Model Antrian pada Optimalisasi Pelayanan PT KAI Stasiun Lempuyangan Yogyakarta |
| **Penulis** | Kris Suryowati, Maria Titah JP, Etika Permata Sari |
| **Jurnal** | *Epsilon: Jurnal Matematika Murni dan Terapan*, Vol. 12, No. 1, hlm. 11–20, 2018 |
| **Link** | https://ppjp.ulm.ac.id/journals/index.php/epsilon/article/view/201 |
| **DOI** | https://doi.org/10.20527/epsilon.v12i1.201 |

## Ringkasan jurnal

Jurnal ini menganalisis antrian di loket pembelian tiket jarak jauh, check-in, dan mesin cetak tiket
mandiri di Stasiun Lempuyangan, terutama saat akhir pekan. Kedatangan penumpang berdistribusi **Poisson**
(variabel acak diskrit: banyak orang per interval), sedangkan waktu antar kedatangan dan waktu layanan
berdistribusi eksponensial. Loket tiket awalnya dimodelkan M/M/1, dan hasil simulasi menunjukkan
**M/M/2 (dua loket)** paling optimal.

## Rumus inti

```
Poisson: P(X = k) = e^(−λ) λ^k / k!,  E[X] = Var[X] = λ
Uji χ² = Σ (O − E)² / E
M/M/1:  ρ = λ/μ, Pₙ = (1 − ρ)ρⁿ, L = ρ/(1 − ρ), Wq = λ/(μ(μ − λ))
M/M/c:  P₀ = [Σ rⁿ/n! + r^c/(c!(1 − ρ))]⁻¹,  Lq = P₀ r^c ρ / (c!(1 − ρ)²)
```

## Isi folder

| File | Isi |
|---|---|
| `main.py` | PMF Poisson, uji kecocokan χ², rumus M/M/1 dan M/M/c, simulasi antrian 10.000 jam, analisis biaya, 5 grafik |
| `perhitungan_manual.md` | Peluang Poisson, uji χ² 50 interval, kinerja M/M/1 dan M/M/2 dihitung tangan |
| `grafik/` | Grafik hasil program |

## Cara menjalankan

```bash
pip install numpy matplotlib
python main.py
```

## Penjelasan grafik (kenapa distribusi diskrit membantu topik jurnal)

| Grafik | Yang ditunjukkan |
|---|---|
| `disk_01_distribusi_poisson.png` | PMF dan CDF Poisson λ = 3 (bertangga karena diskrit). |
| `disk_02_uji_kecocokan_poisson.png` | Frekuensi amatan vs harapan (χ² = 0,2012 < 7,815) dan kedatangan simulasi yang cocok dengan rumus Poisson. |
| `disk_03_orang_dalam_sistem.png` | Banyak orang di loket selama 4 jam: 1 loket menumpuk sampai belasan orang, 2 loket hampir selalu ≤ 3. |
| `disk_04_kinerja_antrian.png` | Waktu antre teori vs simulasi (13,5 → 0,38 menit) dan distribusi diskrit Pₙ. |
| `disk_05_jumlah_loket_optimal.png` | Total biaya per jam terkecil pada 2 loket, sesuai kesimpulan jurnal. |

## Catatan

- "Bilangan diskrit" di sini diartikan sebagai **variabel acak diskrit** (nilai 0, 1, 2, …) karena itulah
  bagian jurnal yang memakai bilangan diskrit: banyak kedatangan per interval dan banyak orang dalam antrian.
- λ = 36/jam, μ = 40/jam, data 50 interval, dan biaya loket/menunggu adalah **angka simulasi/asumsi**;
  jurnal tidak memuat angka-angka ini di abstraknya.
