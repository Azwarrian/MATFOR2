# Perhitungan Manual — HNSW (Hierarchical Navigable Small World)

HNSW adalah struktur graf berlapis untuk mencari **tetangga terdekat** dengan cepat (dipakai di
*vector database*, mesin rekomendasi, pencarian gambar/teks). Di sini kita hitung manual:
(1) rumus penentuan lapisan, (2) satu pencarian pada graf kecil 8 titik.
Semua angka **sama** dengan output `python main.py` bagian A.

---

## 1. Rumus penentuan lapisan

Setiap titik baru diberi lapisan maksimum:

**l = ⌊ −ln(U) · m_L ⌋**, dengan U acak antara 0 dan 1 dan **m_L = 1 / ln(M)**

Untuk M = 2: m_L = 1 / ln 2 = 1 / 0,693147 = **1,4427**

| U | −ln U | × 1,4427 | l = dibulatkan ke bawah |
|---|---|---|---|
| 0,9 | 0,105361 | 0,1520 | **0** |
| 0,4 | 0,916291 | 1,3219 | **1** |
| 0,2 | 1,609438 | 2,3219 | **2** |
| 0,1 | 2,302585 | 3,3219 | **3** |

Peluang sebuah titik mencapai lapisan ≥ k adalah M^(−k) → makin tinggi lapisan, makin sedikit titiknya
(lapisan atas = "jalan tol", lapisan 0 = "jalan kampung").

---

## 2. Graf contoh

8 titik dimasukkan berurutan (lapisan sudah ditentukan), M = 2 (lapisan 0 boleh 4 tetangga):

| Titik | A | B | C | D | E | F | G | H |
|---|---|---|---|---|---|---|---|---|
| Koordinat | (2,8) | (4,9) | (7,8) | (9,6) | (8,2) | (5,3) | (2,4) | (5,6) |
| Lapisan maks | 2 | 0 | 1 | 0 | 1 | 0 | 0 | 0 |

Daftar tetangga hasil konstruksi program:

| Lapisan | Sambungan |
|---|---|
| 2 | A (sendirian, **entry point**) |
| 1 | A–C, A–E, C–E |
| 0 | A: B,C,G · B: A,C,D · C: A,B,D,H · D: B,C,E · E: C,D,F · F: C,E,G,H · G: A,F · H: C,F |

Jarak yang dipakai: **jarak Euclid kuadrat** d = (x₁ − x₂)² + (y₁ − y₂)²
(urutan terdekat sama dengan jarak biasa, tetapi tanpa akar → mudah dihitung).

---

## 3. Soal pencarian

Cari 1 titik terdekat dari **q = (6, 2)** dengan **ef = 2** di lapisan 0.

## 4. Lapisan 2 (mulai dari entry point A)

d(A) = (6 − 2)² + (2 − 8)² = 16 + 36 = **52**

A tidak punya tetangga di lapisan 2 → titik terbaik tetap **A**, turun ke lapisan 1.

## 5. Lapisan 1 (greedy, ef = 1)

Tetangga A di lapisan 1: C dan E.

- d(C) = (6 − 7)² + (2 − 8)² = 1 + 36 = **37**
- d(E) = (6 − 8)² + (2 − 2)² = 4 + 0 = **4** ← paling dekat

Pindah ke **E** (4 < 52). Tetangga E di lapisan 1 (A, C) sudah dicek → berhenti. Turun ke lapisan 0 dari E.

## 6. Lapisan 0 (beam search, ef = 2)

Daftar hasil W (maksimal 2 titik terbaik) awalnya = {E (4)}.

**Kunjungi E**, hitung tetangganya C, D, F:

- d(C) = 37
- d(D) = (6 − 9)² + (2 − 6)² = 9 + 16 = **25**
- d(F) = (6 − 5)² + (2 − 3)² = 1 + 1 = **2**

W diperbarui menjadi 2 terbaik: **{F (2), E (4)}**. Kandidat yang belum dikunjungi: F (2), D (25), C (37).

**Kunjungi F** (2 ≤ jarak terjauh di W = 4), tetangga barunya G dan H:

- d(G) = (6 − 2)² + (2 − 4)² = 16 + 4 = **20** → tidak lebih kecil dari 4, tidak masuk W
- d(H) = (6 − 5)² + (2 − 6)² = 1 + 16 = **17** → tidak masuk W

Kandidat berikutnya D (25) > 4 → **pencarian berhenti**.

## 7. Hasil

Titik terdekat = **F (5, 3)** dengan jarak kuadrat **2** (jarak Euclid = √2 = 1,4142).

Jalur pencarian: **A (lapisan 2) → E (lapisan 1) → E → F (lapisan 0)**.

Cek brute force (hitung semua 8 titik):

| A | B | C | D | E | F | G | H |
|---|---|---|---|---|---|---|---|
| 52 | 53 | 37 | 25 | 4 | **2** | 20 | 17 |

Terdekat memang **F** ✓.

## 8. Berapa banyak perhitungan jarak?

Program mencatat **10** perhitungan jarak (titik masuk dihitung ulang di tiap lapisan), sedangkan
brute force 8. Pada data sekecil ini HNSW belum untung. Keuntungannya muncul saat data besar:
pada studi kasus 4.000 vektor (32 dimensi), HNSW hanya butuh ±310 perhitungan jarak per query
(±13 kali lebih sedikit) dengan recall@10 = 89%; dengan ef = 80 recall naik ke 96%.

## 9. Pemahaman

- **ef** = ukuran daftar kandidat di lapisan 0. Makin besar ef → makin teliti (recall naik), makin lambat.
- **Lapisan atas** membuat pencarian "melompat jauh" lebih dulu, sehingga jumlah langkah ≈ logaritmik
  terhadap jumlah data (seperti *skip list*).
- **Heuristik pemilihan tetangga** (Algoritma 4 di jurnal) memilih tetangga ke berbagai arah, sehingga
  graf tetap terhubung walau data berkelompok.

## 10. Cocokkan dengan output program

```
   lapisan 1: kunjungi A (d=52) -> hitung tetangga: C=37, E=4
   lapisan 0: kunjungi E (d=4) -> hitung tetangga: D=25, C=37, F=2
   lapisan 0: kunjungi F (d=2) -> hitung tetangga: G=20, H=17
   HASIL: titik terdekat = F dengan jarak kuadrat 2
   Cek brute force: A=52, B=53, C=37, D=25, E=4, F=2, G=20, H=17 -> terdekat F
```
