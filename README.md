# MATFOR2
Pengerjaan UAS Matematika Informatika Azwar Riansyah

# UAS Matematika Informatika II — 25 Rumus/Algoritma, Jurnal, Program Python, dan Perhitungan Manual

Setiap algoritma ada di satu folder dan berisi:

| File | Isi |
|---|---|
| `README.md` | Identitas jurnal + **link jurnal (open access)**, ringkasan jurnal, rumus inti, penjelasan tiap grafik |
| `main.py` | Implementasi Python (ditulis dari nol, hanya memakai numpy + matplotlib) + grafik |
| `perhitungan_manual.md` | Langkah hitung tangan untuk dicoba di buku tulis; angkanya **sama** dengan output program |
| `grafik/` | Grafik PNG hasil `main.py` |
| `output_program.txt` | Salinan teks keluaran `main.py` untuk mencocokkan hitungan manual |

Setiap `main.py` terdiri dari **BAGIAN A** (contoh kecil yang sama persis dengan perhitungan manual) dan
**BAGIAN B** (studi kasus sesuai topik jurnal + grafik yang menjelaskan mengapa algoritma itu membantu).

## Cara menjalankan

```bash
pip install -r requirements.txt        # numpy dan matplotlib
python run_all.py                      # jalankan ke-25 program (±1 menit), grafik & output tersimpan
cd 15_Teori_Bayes && python main.py    # atau jalankan satu folder saja (grafik juga tampil di layar)
```

## Daftar algoritma dan jurnal

| No | Folder | Jurnal | Link |
|---|---|---|---|
| 1 | `01_Fuzzy_Gaussian_Mixture_Model` | Xu dkk. (2019), segmentasi citra multispektral dengan fuzzy clustering + Tsallis entropy + GMM, *Remote Sensing* | https://www.mdpi.com/2072-4292/11/23/2772 |
| 2 | `02_Gaussian_Mixture_Model` | Raditya dkk. (2022), segmentasi harga rumah dengan GMM, *Jurnal RESTI* | https://jurnal.iaii.or.id/index.php/RESTI/article/view/4459 |
| 3 | `03_PCA` | Pratiwi & Harjoko (2013), pengenalan wajah dengan PCA, *IJEIS* | https://journal.ugm.ac.id/ijeis/article/view/3892 |
| 4 | `04_FCM` | Dani dkk. (2022), Fuzzy C-Means pengelompokan kabupaten/kota Jawa Timur, *JASIE* | https://jurnal.unmuhjember.ac.id/index.php/JASIE/article/view/18822 |
| 5 | `05_FFT` | Suroqoh & Hariyono (2026), identifikasi suara dengan FFT, *Transmisi* | https://ejournal.undip.ac.id/index.php/transmisi/article/view/74120 |
| 6 | `06_DFT` | Solikhin dkk. (2022), watermarking dengan DCT dan DFT, *Jurnal Sistem Cerdas* | https://apic.id/jurnal/index.php/jsc/article/view/192 |
| 7 | `07_Precision_Recall` | Prabowo (2021), recall & precision sistem temu kembali perpustakaan ISI Yogyakarta, *Media Pustakawan* | https://ejournal.perpusnas.go.id/mp/article/view/1087 |
| 8 | `08_NDFI_NDVI` | Denih dkk. (2024), perubahan lahan hijau Kota Bogor dengan NDVI Landsat 8, *JTIIK* | https://doi.org/10.25126/jtiik.1168771 |
| 9 | `09_HNSW` | Malkov & Yashunin (2020), pencarian tetangga terdekat dengan HNSW, *IEEE TPAMI* | https://arxiv.org/abs/1603.09320 |
| 10 | `10_MMR` | Mustaqhfiri dkk. (2011), peringkasan berita otomatis dengan MMR, *MATICS* | https://ejournal.uin-malang.ac.id/index.php/saintek/article/view/1578 |
| 11 | `11_Logaritma` | Adhinata dkk. (2020), peningkatan kualitas citra digital gelap, *E-Komtek* | https://jurnal.politeknik-kebumen.ac.id/E-KOMTEK/article/view/373 |
| 12 | `12_Eksponensial` | Reskianto dkk. (2023), Single Exponential Smoothing peramalan penjualan, *JIP* | https://jurnal.polinema.ac.id/index.php/jip/article/view/3966 |
| 13 | `13_Matrix_Chain_Multiplication` | Thota dkk. (2025), optimasi matrix chain multiplication + Strassen, *F1000Research* | https://f1000research.com/articles/14-341 |
| 14 | `14_Kombinatorial` | Ritonga dkk. (2025), kombinatorik untuk keamanan password, *Katalis Pendidikan* | https://journal.lpkd.or.id/index.php/Katalis/article/view/1463 |
| 15 | `15_Teori_Bayes` | Agustin dkk. (2024), Teorema Bayes untuk sistem pakar penyakit kulit, *JUTIF* | https://jutif.if.unsoed.ac.id/index.php/jurnal/article/view/1363 |
| 16 | `16_Teori_Markov` | Permatasari & Tarigan (2024), rantai Markov perpindahan merek platform streaming, *Jurnal SainTek* | https://jurnal.ut.ac.id/index.php/saintek/article/view/10038 |
| 17 | `17_Bilangan_Diskrit` | Suryowati dkk. (2018), model antrian (Poisson) loket PT KAI Lempuyangan, *Epsilon* | https://ppjp.ulm.ac.id/journals/index.php/epsilon/article/view/201 |
| 18 | `18_Bilangan_Continuous` | Mardiani (2018), estimasi waktu proyek perangkat lunak dengan PERT, *@is The Best* | https://ojs.unikom.ac.id/index.php/aisthebest/article/view/1523 |
| 19 | `19_Matriks` | Sholahudin & Asmunin (2020), Hill cipher untuk citra berwarna, *JINACS* | https://ejournal.unesa.ac.id/index.php/jinacs/article/view/36670 |
| 20 | `20_Eigen` | Iflakhah & Hafiyusholeh (2021), AHP (nilai/vektor eigen) seleksi beasiswa Bidikmisi, *AXIOM* | https://jurnal.uinsu.ac.id/index.php/axiom/article/view/8837 |
| 21 | `21_Strassen` | Fawzi dkk. (2022), AlphaTensor: algoritma perkalian matriks lebih cepat, *Nature* | https://pmc.ncbi.nlm.nih.gov/articles/PMC9534758/ |
| 22 | `22_Vektor` | Cuaca dkk. (2018), Vector Space Model untuk kemiripan dokumen, *JIKSI* | https://journal.untar.ac.id/index.php/jiksi/article/view/2592 |
| 23 | `23_Eliminasi_Gauss` | Yusuf dkk. (2024), aplikasi eliminasi Gauss dengan substitusi balik, *Jurnal Ilmiah FIFO* | https://publikasi.mercubuana.ac.id/index.php/fifo/article/view/26043 |
| 24 | `24_Log_Likelihood` | Mukhlis dkk. (2026), regresi logistik biner (MLE) ketepatan waktu kehadiran, *Epsilon* | https://ppjp.ulm.ac.id/journals/index.php/epsilon/article/view/19847 |
| 25 | `25_Log_Multivariate` | Patil & Kale (2023), Gaussian univariat & multivariat untuk deteksi anomali, *IJACSA* | https://thesai.org/Publications/ViewPaper?Volume=14&Issue=3&Code=IJACSA&SerialNo=82 |

Identitas lengkap (penulis, volume, halaman, DOI) ada di `README.md` tiap folder.

## Cara memahami beberapa nama di daftar tugas

| Di daftar tugas | Diartikan sebagai |
|---|---|
| Teori Bayer | **Teorema Bayes** |
| NDFI/NDVI | **NDVI** (sesuai jurnal); NDFI dijelaskan dan dicontohkan di folder 08 |
| Logaritma | Transformasi logaritma s = c·log(1 + r) pada citra gelap |
| Eksponensial | Single exponential smoothing (bobot meluruh eksponensial) |
| Bilangan Diskrit | Variabel acak **diskrit**: distribusi Poisson dan model antrian |
| Bilangan Continuous | Variabel acak **kontinu**: durasi PERT dan distribusi normal |
| Matriks | Perkalian dan invers matriks modulo 256 (Hill cipher) |
| Eigen | Nilai dan vektor eigen pada AHP |
| Vektor | Dokumen sebagai vektor, perkalian titik, cosinus sudut |
| Log Multivariate | Log-densitas distribusi normal multivariat |

## Catatan penting

- **Data studi kasus.** Dataset asli jurnal umumnya tidak dipublikasikan, sehingga BAGIAN B memakai
  **data simulasi** yang dibuat mirip konteks jurnal. Setiap grafik dengan data simulasi diberi catatan
  "SIMULASI" di bawahnya. Angka contoh manual (BAGIAN A) tidak memakai data acak dan selalu sama.
- **Mencocokkan hitungan tangan.** Simpan 6 angka di belakang koma selama menghitung, lalu bandingkan
  dengan `output_program.txt` (bagian A) atau bagian "Cocokkan dengan output program" di setiap manual.
  Selisih di angka terakhir karena pembulatan itu wajar.
- **Folder 13.** Angka contoh di jurnal Matrix Chain Multiplication (m[1,4] = 20500, urutan A1(A2(A3A4)))
  berbeda dengan hasil pemrograman dinamis standar; hitungan ulang yang diperiksa dengan brute force
  memberi 8500 dengan urutan (A1A2)(A3A4). Penjelasannya ada di manual folder 13.
- **Folder 15** adalah latihan matematika, bukan alat diagnosis medis.
- Waktu eksekusi pada beberapa grafik (folder 13, 21, 23) bergantung pada komputer yang menjalankan.

