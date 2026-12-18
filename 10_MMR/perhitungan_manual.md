# Perhitungan Manual — MMR (Maximum Marginal Relevance)

MMR memilih kalimat ringkasan **satu per satu**. Kalimat yang dipilih harus **relevan dengan judul**
tetapi **tidak mirip** dengan kalimat yang sudah masuk ringkasan, sehingga ringkasan tidak berulang.
Semua angka di bawah **sama** dengan output `python main.py` bagian A.

Rumus yang dipakai:

```
idf(t)   = log10( N / df(t) )            N = jumlah kalimat, df(t) = jumlah kalimat yang memuat kata t
w(t, s)  = tf(t, s) × idf(t)
cos(a,b) = (a · b) / ( |a| × |b| ),       |a| = √(a1² + a2² + …)
MMR(Si)  = λ × cos(Si, Q) − (1 − λ) × max cos(Si, Sj)   (Sj = kalimat yang sudah dipilih)
λ = 0,7
```

---

## 1. Data

Judul berita (query Q): **"Banjir Jakarta"**

Isi berita:
> Banjir merendam Jakarta. Banjir di Jakarta merendam rumah. Warga Jakarta mulai mengungsi.
> Bantuan dikirim untuk korban banjir.

## 2. Preprocessing (5 tahap seperti jurnal)

1. **Pemecahan kalimat** (dipisah tanda titik) → 4 kalimat.
2. **Case folding** → semua huruf kecil.
3. **Tokenizing** → dipecah per kata.
4. **Filtering** → buang stopword: *di, mulai, untuk*.
5. **Stemming** → ambil kata dasar: merendam → rendam, mengungsi → ungsi, bantuan → bantu, dikirim → kirim.

| Kalimat | Teks asli | Hasil preprocessing |
|---|---|---|
| S1 | Banjir merendam Jakarta | banjir, rendam, jakarta |
| S2 | Banjir di Jakarta merendam rumah | banjir, jakarta, rendam, rumah |
| S3 | Warga Jakarta mulai mengungsi | warga, jakarta, ungsi |
| S4 | Bantuan dikirim untuk korban banjir | bantu, kirim, korban, banjir |
| Q | Banjir Jakarta | banjir, jakarta |

## 3. Menghitung idf (N = 4 kalimat)

| Kata | Ada di kalimat | df | idf = log10(4/df) |
|---|---|---|---|
| banjir | S1, S2, S4 | 3 | log10(1,3333) = **0,124939** |
| rendam | S1, S2 | 2 | log10(2) = **0,301030** |
| jakarta | S1, S2, S3 | 3 | **0,124939** |
| rumah, warga, ungsi, bantu, kirim, korban | 1 kalimat | 1 | log10(4) = **0,602060** |

> Di kalkulator: log10(4/3) → tekan `log(1.333333)` = 0,124939.

## 4. Bobot TF-IDF

Setiap kata muncul sekali (tf = 1), jadi bobot = idf. Kata yang tidak ada bobotnya 0.

| | banjir | rendam | jakarta | rumah | warga | ungsi | bantu | kirim | korban |
|---|---|---|---|---|---|---|---|---|---|
| Q | 0,124939 | 0 | 0,124939 | 0 | 0 | 0 | 0 | 0 | 0 |
| S1 | 0,124939 | 0,301030 | 0,124939 | 0 | 0 | 0 | 0 | 0 | 0 |
| S2 | 0,124939 | 0,301030 | 0,124939 | 0,602060 | 0 | 0 | 0 | 0 | 0 |
| S3 | 0 | 0 | 0,124939 | 0 | 0,602060 | 0,602060 | 0 | 0 | 0 |
| S4 | 0,124939 | 0 | 0 | 0 | 0 | 0 | 0,602060 | 0,602060 | 0,602060 |

## 5. Panjang vektor

Kuadrat yang sering dipakai: 0,124939² = 0,015610 · 0,301030² = 0,090619 · 0,602060² = 0,362476

| Vektor | Jumlah kuadrat | Panjang |
|---|---|---|
| Q | 0,015610 + 0,015610 = 0,031219 | **0,176690** |
| S1 | 0,015610 + 0,090619 + 0,015610 = 0,121838 | **0,349054** |
| S2 | 0,121838 + 0,362476 = 0,484314 | **0,695927** |
| S3 | 0,015610 + 0,362476 + 0,362476 = 0,740562 | **0,860559** |
| S4 | 0,015610 + 3 × 0,362476 = 1,103038 | **1,050256** |

## 6. Cosine similarity kalimat dengan judul

Perkalian titik hanya dari kata yang sama-sama ada:

- cos(S1, Q) = (banjir + jakarta) = 0,031219 / (0,349054 × 0,176690) = 0,031219 / 0,061674 = **0,506197**
- cos(S2, Q) = 0,031219 / (0,695927 × 0,176690) = 0,031219 / 0,122963 = **0,253892**
- cos(S3, Q) = (jakarta) 0,015610 / (0,860559 × 0,176690) = 0,015610 / 0,152052 = **0,102660**
- cos(S4, Q) = (banjir) 0,015610 / (1,050256 × 0,176690) = 0,015610 / 0,185570 = **0,084118**

## 7. Cosine similarity antar kalimat

| Pasangan | Kata yang sama | a · b | \|a\| × \|b\| | cos |
|---|---|---|---|---|
| S1, S2 | banjir, rendam, jakarta | 0,121838 | 0,242916 | **0,501566** |
| S1, S3 | jakarta | 0,015610 | 0,300382 | **0,051966** |
| S1, S4 | banjir | 0,015610 | 0,366596 | **0,042580** |
| S2, S3 | jakarta | 0,015610 | 0,598886 | **0,026065** |
| S2, S4 | banjir | 0,015610 | 0,730902 | **0,021357** |
| S3, S4 | – | 0 | – | **0** |

S1 dan S2 sangat mirip (0,5016) → isinya hampir sama.

## 8. Iterasi MMR (λ = 0,7)

**Iterasi 1** — ringkasan masih kosong, jadi suku hukuman = 0:

| Kalimat | 0,7 × cos(Si, Q) | − 0,3 × max | MMR |
|---|---|---|---|
| S1 | 0,7 × 0,506197 = 0,354338 | 0 | **0,354338** ← terbesar |
| S2 | 0,7 × 0,253892 = 0,177724 | 0 | 0,177724 |
| S3 | 0,7 × 0,102660 = 0,071862 | 0 | 0,071862 |
| S4 | 0,7 × 0,084118 = 0,058882 | 0 | 0,058882 |

→ pilih **S1**. Ringkasan = {S1}.

**Iterasi 2** — hukuman = 0,3 × cos(Si, S1):

| Kalimat | relevansi | hukuman | MMR |
|---|---|---|---|
| S2 | 0,177724 | 0,3 × 0,501566 = 0,150470 | 0,177724 − 0,150470 = **0,027254** |
| S3 | 0,071862 | 0,3 × 0,051966 = 0,015590 | 0,071862 − 0,015590 = **0,056272** ← terbesar |
| S4 | 0,058882 | 0,3 × 0,042580 = 0,012774 | 0,058882 − 0,012774 = **0,046108** |

→ pilih **S3**. Ringkasan = {S1, S3}.

**Iterasi 3** (jika ingin 3 kalimat) — hukuman = 0,3 × max(cos ke S1, cos ke S3):

| Kalimat | max cos | MMR |
|---|---|---|
| S2 | max(0,501566; 0,026065) = 0,501566 | 0,177724 − 0,150470 = **0,027254** |
| S4 | max(0,042580; 0) = 0,042580 | 0,058882 − 0,012774 = **0,046108** ← terbesar |

→ pilih **S4**. Ringkasan = {S1, S3, S4}.

## 9. Hasil

| Ringkasan 2 kalimat | Kalimat | Isi |
|---|---|---|
| **MMR** | S1, S3 | Banjir merendam Jakarta. Warga Jakarta mulai mengungsi. |
| Relevansi saja (λ = 1) | S1, S2 | Banjir merendam Jakarta. Banjir di Jakarta merendam rumah. ← berulang |

Tanpa MMR, kalimat kedua (S2) hanya mengulang S1. Dengan MMR, S2 "dihukum" karena mirip S1,
sehingga ringkasan memuat informasi baru (warga mengungsi). Pada ringkasan 3 kalimat, S2 tetap tidak
terpilih.

## 10. Cara menilai ringkasan (dipakai di bagian B)

Jurnal menilai ringkasan dengan precision, recall, dan f-measure. Di program, sebuah kalimat ringkasan
dianggap **benar** jika membawa aspek penting yang belum ada di ringkasan:

```
Precision = kalimat benar / jumlah kalimat ringkasan
Recall    = aspek penting yang tercakup / jumlah aspek penting (4)
F         = 2 × P × R / (P + R)
```

Contoh berita "gempa cianjur" (ringkasan 5 kalimat, grafik `mmr_02`):

| Metode | Aspek kalimat terpilih | P | R | F |
|---|---|---|---|---|
| Relevansi saja | kerusakan, kerusakan, susulan, kerusakan, kerusakan | 2/5 = 0,4000 | 2/4 = 0,5000 | 2×0,4×0,5/0,9 = **0,4444** |
| MMR λ = 0,7 | kerusakan, susulan, kerusakan, korban, kekuatan | 4/5 = 0,8000 | 4/4 = 1,0000 | 2×0,8×1/1,8 = **0,8889** |

## 11. Cocokkan dengan output program

```
   cos(S1, Q) = 0.031219 / (0.349054 x 0.176690) = 0.506197
   cos(S1, S2) = 0.121838 / (0.349054 x 0.695927) = 0.501566
   Iterasi 2:
      S2: 0.7 x 0.253892 - 0.3 x 0.501566 = 0.027254
      S3: 0.7 x 0.102660 - 0.3 x 0.051966 = 0.056272
      S4: 0.7 x 0.084118 - 0.3 x 0.042580 = 0.046108
      -> pilih S3
Ringkasan 2 kalimat MMR        : ['S1', 'S3']
```

> Simpan 6 angka di belakang koma selama menghitung, lalu cocokkan dengan program setelah dibulatkan
> ke 4 angka di belakang koma. Selisih kecil di angka ke-6 (misalnya 0,506194 vs 0,506197) wajar karena
> pembulatan di langkah sebelumnya.
