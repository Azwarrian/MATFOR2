# 25 — Log Multivariate (Log-Densitas Normal Multivariat untuk Deteksi Anomali)

## Jurnal yang dipakai

| | |
|---|---|
| **Judul** | Univariate and Multivariate Gaussian Models for Anomaly Detection in Multi Tenant Distributed Systems |
| **Penulis** | Pravin Ramdas Patil, Geetanjali Kale (Pune Institute of Computer Technology, India) |
| **Jurnal** | *International Journal of Advanced Computer Science and Applications (IJACSA)*, Vol. 14, No. 3, 2023 (mulai hlm. 703) |
| **Link** | https://thesai.org/Publications/ViewPaper?Volume=14&Issue=3&Code=IJACSA&SerialNo=82 |
| **PDF (open access)** | https://ftp.saiconference.com/Downloads/Volume14No3/Paper_82-Univariate_and_Multivariate_Gaussian_Models_for_Anomaly_Detection.pdf |
| **DOI** | https://doi.org/10.14569/IJACSA.2023.0140382 |

## Ringkasan jurnal

Jurnal ini membahas deteksi anomali/intrusi pada sistem terdistribusi multi-tenant (beberapa penyewa memakai
infrastruktur cloud yang sama). Model Gaussian univariat dan multivariat dilatih dari perilaku normal, lalu
data yang peluangnya sangat kecil dianggap anomali. Model multivariat memakai matriks kovarians sehingga
dapat menangkap hubungan antar fitur yang tidak terlihat bila fitur diperiksa satu per satu.

## Rumus inti

```
log p(x) = −(d/2) ln(2π) − ½ ln|Σ| − ½ (x − μ)ᵀ Σ⁻¹ (x − μ)        (multivariat)
log p(x) = Σⱼ [−½ ln(2πσⱼ²) − (xⱼ − μⱼ)²/(2σⱼ²)]                  (univariat)
anomali jika log p(x) < log ε,  ε dipilih agar F1 terbesar pada data validasi
```

## Isi folder

| File | Isi |
|---|---|
| `main.py` | Model Gaussian univariat & multivariat dari nol, log-densitas, pemilihan ambang dengan F1, studi kasus metrik VM, uji underflow, 5 grafik |
| `perhitungan_manual.md` | 5 data latih 2 fitur dihitung tangan: μ, Σ, \|Σ\|, Σ⁻¹, jarak Mahalanobis, log p titik A dan B (univariat vs multivariat) |
| `grafik/` | Grafik hasil program |

## Cara menjalankan

```bash
pip install numpy matplotlib
python main.py
```

## Penjelasan grafik (kenapa log multivariat membantu topik jurnal)

| Grafik | Yang ditunjukkan |
|---|---|
| `mv_01_contoh_manual.png` | Kontur log p: univariat berbentuk lingkaran/sumbu sejajar, multivariat berbentuk elips; B lolos univariat tetapi tertangkap multivariat. |
| `mv_02_data_vm_dan_batas.png` | Metrik CPU–jaringan VM: batas multivariat mengikuti korelasi, anomali "pola janggal" berada di luar elips. |
| `mv_03_sebaran_log_p.png` | Sebaran log p normal vs anomali dan ambang log ε pada kedua model. |
| `mv_04_kinerja_deteksi.png` | Data uji: F1 univariat 48,7% vs multivariat 92,7%; pola janggal terdeteksi 7% vs 90%. |
| `mv_05_kenapa_memakai_log.png` | Hasil kali peluang menjadi 0 (underflow) mulai ±120 fitur, jumlah log tetap terhitung. |

## Catatan

- Metrik VM (CPU, memori, jaringan, disk I/O) beserta anomalinya adalah **data simulasi**, bukan dataset
  jurnal; angka precision/recall tidak sama dengan jurnal.
- Kovarians memakai pembagi n (taksiran MLE); hasil dengan pembagi n − 1 sedikit berbeda.
