# -*- coding: utf-8 -*-
"""
=====================================================================
 UAS MATEMATIKA INFORMATIKA II
 10. MMR (Maximum Marginal Relevance)
---------------------------------------------------------------------
 Jurnal : Mustaqhfiri, M., Abidin, Z., & Kusumawati, R. (2011). Peringkasan
          Teks Otomatis Berita Berbahasa Indonesia Menggunakan Metode
          Maximum Marginal Relevance. MATICS: Jurnal Ilmu Komputer dan
          Teknologi Informasi, 4(4).
 Link   : https://ejournal.uin-malang.ac.id/index.php/saintek/article/view/1578
 DOI    : 10.18860/mat.v0i0.1578
---------------------------------------------------------------------
 Alur (sesuai jurnal):
   1. Preprocessing : pemecahan kalimat, case folding, tokenizing,
                      filtering (buang stopword), stemming
   2. Pembobotan    : w(t,s) = tf(t,s) x idf(t),  idf(t) = log10(N / df(t))
                      N = jumlah kalimat, df(t) = jumlah kalimat yang memuat t
   3. Kemiripan     : cos(a,b) = (a . b) / (|a| x |b|)
   4. MMR           : pilih kalimat satu per satu dengan skor
        MMR(Si) = lambda x cos(Si, Q) - (1 - lambda) x max_{Sj di ringkasan} cos(Si, Sj)
        Q = judul berita (query), lambda = 0.7 (program ini)
      Suku pertama = relevansi, suku kedua = hukuman kalau mirip kalimat
      yang SUDAH dipilih -> ringkasan tidak berisi kalimat berulang.
---------------------------------------------------------------------
 BAGIAN A - contoh 4 kalimat (angka SAMA dengan perhitungan_manual.md)
 BAGIAN B - 30 berita simulasi: MMR vs relevansi saja vs lead + grafik
 Cara menjalankan : python main.py      (butuh numpy, matplotlib)
=====================================================================
"""
import os
import re
import sys
import math

import numpy as np
import matplotlib
import matplotlib.pyplot as plt

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

FOLDER = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(FOLDER, "grafik")
os.makedirs(OUT, exist_ok=True)
WARNA = ["#257de0", "#f47230", "#00b894", "#f2a600",
         "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
ABU = "#c2c2c2"
plt.rcParams.update({
    "figure.dpi": 100, "savefig.dpi": 150, "font.size": 10,
    "axes.titlesize": 11, "axes.titleweight": "bold", "axes.titlelocation": "left",
    "axes.edgecolor": "#c2c2c2", "axes.linewidth": 0.8, "axes.labelcolor": "#191919",
    "axes.grid": True, "grid.color": "#e7e7e7", "grid.linewidth": 0.8,
    "axes.spines.top": False, "axes.spines.right": False,
    "xtick.color": "#666666", "ytick.color": "#666666",
    "legend.frameon": False, "lines.linewidth": 2,
    "axes.prop_cycle": plt.cycler(color=WARNA), "axes.axisbelow": True,
})
CATATAN_SIMULASI = ("Catatan: 30 berita adalah data SIMULASI (kalimat sudah dalam bentuk kata dasar), "
                    "bukan 30 artikel asli dari jurnal.")
LAMBDA = 0.7


def simpan(fig, nama, catatan=None):
    if catatan:
        bb = fig.get_tightbbox(fig.canvas.get_renderer())
        y = (bb.y0 - 0.15) / fig.get_figheight()
        fig.text(0.01, y, catatan, fontsize=8, color="#666666", ha="left", va="top")
    fig.savefig(os.path.join(OUT, nama), bbox_inches="tight")
    print(f"   [grafik tersimpan] grafik/{nama}")


def garis(judul):
    print("\n" + "=" * 70)
    print(judul)
    print("=" * 70)


# ------------------------------------------------------------------
# 1. PREPROCESSING (versi kecil: stopword & kamus kata dasar terbatas)
# ------------------------------------------------------------------
STOPWORD = {"di", "ke", "dari", "yang", "dan", "untuk", "mulai", "sejak", "pada", "itu",
            "ini", "dengan", "akan", "telah", "sudah", "oleh", "dalam"}
KATA_DASAR = {"banjir", "rendam", "jakarta", "rumah", "warga", "ungsi", "bantu", "kirim",
              "korban"}
AWALAN = ["meng", "meny", "mem", "men", "me", "di", "ber", "ter", "pe"]
AKHIRAN = ["kan", "an", "i"]


def stem(kata):
    """Stemming berbasis kamus (gaya Nazief-Adriani yang disederhanakan):
    imbuhan hanya dibuang bila hasilnya ada di kamus kata dasar."""
    if kata in KATA_DASAR:
        return kata
    for akh in [""] + AKHIRAN:
        dasar = kata[: len(kata) - len(akh)] if akh and kata.endswith(akh) else kata
        if akh and not kata.endswith(akh):
            continue
        if dasar in KATA_DASAR:
            return dasar
        for aw in AWALAN:
            if dasar.startswith(aw) and dasar[len(aw):] in KATA_DASAR:
                return dasar[len(aw):]
    return kata


def preprocessing(teks):
    kalimat = [k.strip() for k in re.split(r"[.!?]", teks) if k.strip()]   # pemecahan kalimat
    hasil = []
    for k in kalimat:
        k2 = k.lower()                                                     # case folding
        token = re.findall(r"[a-z]+", k2)                                  # tokenizing
        token = [t for t in token if t not in STOPWORD]                    # filtering
        token = [stem(t) for t in token]                                   # stemming
        hasil.append((k, token))
    return hasil


# ------------------------------------------------------------------
# 2-4. TF-IDF, COSINE, MMR
# ------------------------------------------------------------------
def tfidf(daftar_token, query_token, vocab=None):
    if vocab is None:
        vocab = []
        for tok in daftar_token:
            for t in tok:
                if t not in vocab:
                    vocab.append(t)
    N = len(daftar_token)
    df = np.array([sum(1 for tok in daftar_token if t in tok) for t in vocab], float)
    idf = np.log10(N / df)
    tf = np.array([[tok.count(t) for t in vocab] for tok in daftar_token], float)
    W = tf * idf
    q = np.array([query_token.count(t) for t in vocab], float) * idf
    return vocab, df, idf, W, q


def cosine(a, b):
    na, nb = np.linalg.norm(a), np.linalg.norm(b)
    if na == 0 or nb == 0:
        return 0.0
    return float(a @ b / (na * nb))


def matriks_kemiripan(W, q):
    n = len(W)
    sim_q = np.array([cosine(W[i], q) for i in range(n)])
    sim_s = np.array([[cosine(W[i], W[j]) for j in range(n)] for i in range(n)])
    return sim_q, sim_s


def mmr(sim_q, sim_s, k, lam=LAMBDA):
    """Kembalikan urutan kalimat terpilih dan skor tiap iterasi."""
    pilih, sisa, riwayat = [], list(range(len(sim_q))), []
    while sisa and len(pilih) < k:
        skor = {}
        for i in sisa:
            red = max(sim_s[i, j] for j in pilih) if pilih else 0.0
            skor[i] = lam * sim_q[i] - (1 - lam) * red
        terbaik = max(sisa, key=lambda i: (skor[i], -i))   # seri -> indeks terkecil
        riwayat.append((skor, terbaik))
        pilih.append(terbaik)
        sisa.remove(terbaik)
    return pilih, riwayat


# ------------------------------------------------------------------
# BAGIAN A
# ------------------------------------------------------------------
def bagian_a():
    garis("BAGIAN A - CONTOH 4 KALIMAT (cocokkan dengan perhitungan_manual.md)")
    judul = "Banjir Jakarta"
    berita = ("Banjir merendam Jakarta. Banjir di Jakarta merendam rumah. "
              "Warga Jakarta mulai mengungsi. Bantuan dikirim untuk korban banjir.")
    kal = preprocessing(berita)
    q_tok = preprocessing(judul)[0][1]
    print(f"Judul (query) : {judul!r} -> {q_tok}")
    for i, (asli, tok) in enumerate(kal, 1):
        print(f"   S{i}: {asli!r:42s} -> {tok}")

    daftar = [tok for _, tok in kal]
    vocab, df, idf, W, q = tfidf(daftar, q_tok)
    N = len(daftar)
    print(f"\nN = {N} kalimat. idf = log10(N/df):")
    for t, d, v in zip(vocab, df, idf):
        print(f"   {t:8s} df = {int(d)}  idf = log10({N}/{int(d)}) = {v:.6f}")

    print("\nBobot TF-IDF (baris = kalimat):")
    print("        " + " ".join(f"{t:>8s}" for t in vocab) + "   |vektor|")
    for nama, vek in [("Q", q)] + [(f"S{i+1}", W[i]) for i in range(N)]:
        print(f"   {nama:3s}  " + " ".join(f"{v:8.6f}" for v in vek)
              + f"   {np.linalg.norm(vek):.6f}")

    sim_q, sim_s = matriks_kemiripan(W, q)
    print("\nCosine kalimat vs judul:")
    for i in range(N):
        dot = W[i] @ q
        print(f"   cos(S{i+1}, Q) = {dot:.6f} / ({np.linalg.norm(W[i]):.6f} x "
              f"{np.linalg.norm(q):.6f}) = {sim_q[i]:.6f}")
    print("\nCosine antar kalimat:")
    for i in range(N):
        for j in range(i + 1, N):
            dot = W[i] @ W[j]
            print(f"   cos(S{i+1}, S{j+1}) = {dot:.6f} / ({np.linalg.norm(W[i]):.6f} x "
                  f"{np.linalg.norm(W[j]):.6f}) = {sim_s[i, j]:.6f}")

    k = 3
    pilih, riwayat = mmr(sim_q, sim_s, k, LAMBDA)
    print(f"\nMMR dengan lambda = {LAMBDA}:")
    for it, (skor, b) in enumerate(riwayat, 1):
        print(f"   Iterasi {it}:")
        for i, s in skor.items():
            dipilih = [j for j in pilih[: it - 1]]
            if dipilih:
                mx = max(sim_s[i, j] for j in dipilih)
                print(f"      S{i+1}: {LAMBDA} x {sim_q[i]:.6f} - {1-LAMBDA:.1f} x {mx:.6f} = {s:.6f}")
            else:
                print(f"      S{i+1}: {LAMBDA} x {sim_q[i]:.6f} - {1-LAMBDA:.1f} x 0 = {s:.6f}")
        print(f"      -> pilih S{b+1}")
    rel = list(np.argsort(-sim_q, kind="stable")[:k])
    print(f"\nRingkasan 2 kalimat MMR        : {[f'S{i+1}' for i in pilih[:2]]}")
    print(f"Ringkasan 2 kalimat relevansi  : {[f'S{i+1}' for i in rel[:2]]}  "
          f"(S2 hampir sama dengan S1, cos = {sim_s[0, 1]:.4f})")
    print(f"Ringkasan 3 kalimat MMR        : {[f'S{i+1}' for i in pilih]}")
    return dict(vocab=vocab, W=W, q=q, sim_q=sim_q, sim_s=sim_s, riwayat=riwayat, pilih=pilih)


# ------------------------------------------------------------------
# BAGIAN B - berita simulasi
# ------------------------------------------------------------------
TOPIK = [
    (["banjir", "jakarta"], {
        "dampak": ["rendam", "rumah", "tinggi", "air", "meter", "kawasan", "jalan", "putus"],
        "penyebab": ["hujan", "deras", "sungai", "ciliwung", "luap", "tanggul", "jebol", "malam"],
        "pengungsian": ["ungsi", "posko", "masjid", "tenda", "balita", "lansia", "evakuasi", "perahu"],
        "bantuan": ["bantu", "logistik", "makan", "selimut", "relawan", "dapur", "umum", "salur"]}),
    (["gempa", "cianjur"], {
        "kerusakan": ["bangunan", "rusak", "runtuh", "sekolah", "retak", "dinding", "atap", "roboh"],
        "kekuatan": ["magnitudo", "guncang", "pusat", "kedalaman", "kilometer", "bmkg", "catat", "skala"],
        "korban": ["korban", "luka", "rawat", "sakit", "medis", "tim", "data", "evakuasi"],
        "susulan": ["susulan", "waspada", "imbau", "tenang", "isu", "hoaks", "tsunami", "potensi"]}),
    (["kebakaran", "hutan"], {
        "luas": ["hektare", "lahan", "gambut", "hangus", "titik", "api", "satelit", "pantau"],
        "asap": ["asap", "kabut", "udara", "kualitas", "ispa", "masker", "sekolah", "libur"],
        "pemadaman": ["padam", "helikopter", "bom", "air", "personel", "manggala", "agni", "darat"],
        "hukum": ["polisi", "tersangka", "bakar", "sengaja", "perusahaan", "sanksi", "izin", "selidik"]}),
    (["festival", "kuliner"], {
        "acara": ["gelar", "alun", "pekan", "tiga", "hari", "buka", "wali", "kota"],
        "menu": ["menu", "rendang", "sate", "soto", "gudeg", "jajan", "pasar", "tradisional"],
        "pengunjung": ["pengunjung", "ribu", "antre", "ramai", "keluarga", "wisata", "luar", "daerah"],
        "umkm": ["umkm", "pelaku", "usaha", "omzet", "naik", "stan", "modal", "binaan"]}),
    (["aplikasi", "perpustakaan"], {
        "fitur": ["fitur", "pinjam", "buku", "digital", "baca", "unduh", "katalog", "cari"],
        "peluncuran": ["luncur", "resmi", "kepala", "dinas", "kamis", "gratis", "android", "ios"],
        "pengguna": ["pengguna", "daftar", "pelajar", "mahasiswa", "akun", "ribu", "minggu", "pertama"],
        "kendala": ["kendala", "server", "lambat", "gangguan", "perbaikan", "keluh", "login", "eror"]}),
    (["timnas", "menang"], {
        "skor": ["skor", "gol", "babak", "pertama", "kedua", "cetak", "penalti", "unggul"],
        "pelatih": ["pelatih", "strategi", "puji", "pemain", "taktik", "evaluasi", "latihan", "fisik"],
        "suporter": ["suporter", "stadion", "penuh", "tiket", "habis", "sorak", "nyanyi", "dukung"],
        "klasemen": ["klasemen", "poin", "grup", "posisi", "lolos", "peluang", "laga", "berikut"]}),
]
UMUM = ["kata", "sebut", "terang", "hari", "pihak", "kabar", "lokasi", "sekitar", "jumat", "sabtu",
        "pagi", "siang", "orang", "media", "wartawan", "tahun", "lalu", "saat", "minggu", "bulan",
        "kemarin", "rencana", "kantor", "jalan", "motor", "harga", "sekolah", "anak", "camat", "lurah",
        "rt", "rw", "foto", "video", "viral", "sosial", "cuaca", "pasar", "toko", "acara", "rapat",
        "dinas", "kota", "desa", "polsek", "kapolsek"]


def buat_berita(rng, judul, aspek):
    """Satu berita: aspek[0] = inti (hampir selalu memuat kata judul), 3 aspek penting lain
    (kadang memuat kata judul) dan 4-6 kalimat pengisi (latar belakang, kutipan, dll)."""
    kalimat, label = [], []
    nama_aspek = list(aspek)
    for a, nama in enumerate(nama_aspek):
        n_kal = rng.integers(3, 5) if a == 0 else rng.integers(2, 4)
        p_judul = 0.9 if a == 0 else 0.5
        for _ in range(n_kal):
            tok = list(rng.choice(aspek[nama], size=rng.integers(3, 6), replace=False))
            tok += [w for w in judul if rng.random() < p_judul]
            tok += list(rng.choice(UMUM, size=rng.integers(0, 2), replace=False))
            rng.shuffle(tok)
            kalimat.append(tok)
            label.append(a)
    for _ in range(rng.integers(4, 7)):                       # kalimat pengisi (tidak penting)
        tok = list(rng.choice(UMUM, size=rng.integers(3, 6), replace=False))
        tok += [w for w in judul if rng.random() < 0.1]
        rng.shuffle(tok)
        kalimat.append(tok)
        label.append(-1)
    # urutan: kalimat pertama = kalimat inti (gaya piramida terbalik), sisanya acak
    idx = list(range(len(kalimat)))
    pertama = idx[0]
    sisa = idx[1:]
    rng.shuffle(sisa)
    urut = [pertama] + sisa
    return [kalimat[i] for i in urut], np.array([label[i] for i in urut]), nama_aspek


def evaluasi(pilih, label, sim_s, sim_q, n_aspek=4):
    """Kalimat benar = kalimat yang membawa aspek penting yang BELUM ada di ringkasan."""
    tercakup, benar = set(), 0
    for i in pilih:
        if label[i] >= 0 and label[i] not in tercakup:
            tercakup.add(label[i])
            benar += 1
    P = benar / len(pilih)
    R = len(tercakup) / n_aspek
    F = 0 if P + R == 0 else 2 * P * R / (P + R)
    red = np.mean([sim_s[i, j] for a, i in enumerate(pilih) for j in pilih[a + 1:]]) if len(pilih) > 1 else 0
    rel = float(np.mean(sim_q[pilih]))
    return P, R, F, red, rel


def ringkas(metode, sim_q, sim_s, k, lam=LAMBDA):
    if metode == "lead":
        return list(range(k))
    if metode == "relevansi":
        return list(np.argsort(-sim_q, kind="stable")[:k])
    return mmr(sim_q, sim_s, k, lam)[0]


def bagian_b(hasil_a):
    garis("BAGIAN B - STUDI KASUS: PERINGKASAN 30 BERITA (DATA SIMULASI)")
    rng = np.random.default_rng(10)
    korpus = []
    for nomor in range(30):
        judul, aspek = TOPIK[nomor % len(TOPIK)]
        kal, lab, nama_aspek = buat_berita(rng, judul, aspek)
        vocab, df, idf, W, q = tfidf(kal, judul)
        sim_q, sim_s = matriks_kemiripan(W, q)
        k = math.ceil(0.3 * len(kal))                         # kompresi 30 %
        korpus.append(dict(judul=judul, kal=kal, lab=lab, aspek=nama_aspek,
                           sim_q=sim_q, sim_s=sim_s, k=k))
    n_kal = [len(b["kal"]) for b in korpus]
    print(f"30 berita, {min(n_kal)}-{max(n_kal)} kalimat per berita, ringkasan = 30% "
          f"(dibulatkan ke atas), 4 aspek penting per berita")

    METODE = [("lead", "Lead (kalimat awal)"), ("relevansi", "Relevansi saja (λ = 1)"),
              ("mmr", f"MMR (λ = {LAMBDA})")]
    rekap = {}
    for kode, nama in METODE:
        nilai = np.array([evaluasi(ringkas(kode, b["sim_q"], b["sim_s"], b["k"]), b["lab"],
                                   b["sim_s"], b["sim_q"]) for b in korpus])
        rekap[kode] = nilai.mean(axis=0)
        P, R, F, red, rel = rekap[kode]
        print(f"   {nama:24s}: precision {P*100:5.1f}%  recall {R*100:5.1f}%  F {F*100:5.1f}%  "
              f"redundansi {red:.3f}  relevansi {rel:.3f}")

    lam_list = np.round(np.arange(0, 1.01, 0.1), 1)
    sapuan = []
    for lam in lam_list:
        nilai = np.array([evaluasi(ringkas("mmr", b["sim_q"], b["sim_s"], b["k"], lam), b["lab"],
                                   b["sim_s"], b["sim_q"]) for b in korpus])
        sapuan.append(nilai.mean(axis=0))
    sapuan = np.array(sapuan)
    print("Pengaruh lambda (rata-rata 30 berita):")
    for lam, (P, R, F, red, rel) in zip(lam_list, sapuan):
        print(f"   lambda {lam:.1f}: P {P*100:5.1f}%  R {R*100:5.1f}%  F {F*100:5.1f}%  "
              f"redundansi {red:.3f}")

    # ---------------- Grafik 1: contoh manual ----------------
    sim_q, sim_s, riwayat = hasil_a["sim_q"], hasil_a["sim_s"], hasil_a["riwayat"]
    nama = ["Q (judul)", "S1", "S2", "S3", "S4"]
    M = np.ones((5, 5))
    M[0, 1:] = M[1:, 0] = sim_q
    M[1:, 1:] = sim_s
    fig, ax = plt.subplots(1, 3, figsize=(13.5, 4.2), gridspec_kw={"width_ratios": [1.15, 1, 1]})
    im = ax[0].imshow(M, cmap="Blues", vmin=0, vmax=1)
    ax[0].set_xticks(range(5), nama)
    ax[0].set_yticks(range(5), nama)
    ax[0].grid(False)
    for i in range(5):
        for j in range(5):
            ax[0].text(j, i, f"{M[i, j]:.3f}", ha="center", va="center", fontsize=8,
                       color="white" if M[i, j] > 0.6 else "#191919")
    ax[0].set_title("Cosine similarity (TF-IDF)")
    fig.colorbar(im, ax=ax[0], fraction=0.046, pad=0.04)
    for it in range(2):
        skor, b = riwayat[it]
        ids = sorted(skor)
        vals = [skor[i] for i in ids]
        warna = [WARNA[0] if i == b else ABU for i in ids]
        ax[it + 1].bar([f"S{i+1}" for i in ids], vals, color=warna, width=0.6)
        for x, v in enumerate(vals):
            ax[it + 1].text(x, v + (0.006 if v >= 0 else -0.006), f"{v:.4f}", ha="center",
                            va="bottom" if v >= 0 else "top", fontsize=8)
        ax[it + 1].axhline(0, color="#666666", lw=0.8)
        ax[it + 1].set_ylabel("skor MMR")
        ax[it + 1].set_title(f"Iterasi {it+1}: pilih S{b+1}" +
                             (" (paling relevan)" if it == 0 else " (S2 kena hukuman mirip S1)"))
        ax[it + 1].set_ylim(min(0, min(vals)) - 0.03, max(vals) * 1.18)
    fig.suptitle(f"Contoh manual MMR (λ = {LAMBDA}): kalimat ke-2 bukan S2 yang berulang, tetapi S3",
                 x=0.01, ha="left", fontweight="bold")
    fig.tight_layout()
    simpan(fig, "mmr_01_contoh_manual.png")
    plt.close(fig)

    # ---------------- Grafik 2: satu berita, kalimat mana yang dipilih ----------------
    def cakupan(b, kode):
        pil = ringkas(kode, b["sim_q"], b["sim_s"], b["k"])
        return len({b["lab"][i] for i in pil if b["lab"][i] >= 0})
    selisih = [cakupan(b, "mmr") - cakupan(b, "relevansi") for b in korpus]
    nomor_contoh = int(np.argmax(selisih))
    b0 = korpus[nomor_contoh]
    print(f"Contoh grafik 2: berita ke-{nomor_contoh + 1} ('{' '.join(b0['judul'])}'), "
          f"aspek tercakup relevansi saja = {cakupan(b0, 'relevansi')}, MMR = {cakupan(b0, 'mmr')}")
    lab = b0["lab"]
    kategori = list(range(4)) + [-1]
    label_kat = [f"{b0['aspek'][a]}" + (" (inti)" if a == 0 else "") for a in range(4)] + ["pengisi"]
    x_pos = {a: i for i, a in enumerate(kategori)}
    jitter = np.zeros(len(lab))                                  # sebar titik merata per aspek
    for a in kategori:
        idx_a = np.where(lab == a)[0]
        if len(idx_a) > 1:
            jitter[idx_a] = np.linspace(-0.28, 0.28, len(idx_a))
    pilihan = {"Relevansi saja (λ = 1)": ringkas("relevansi", b0["sim_q"], b0["sim_s"], b0["k"]),
               f"MMR (λ = {LAMBDA})": ringkas("mmr", b0["sim_q"], b0["sim_s"], b0["k"])}
    for judul_p, pil in pilihan.items():
        P, R, F, _, _ = evaluasi(pil, lab, b0["sim_s"], b0["sim_q"])
        urut_aspek = ["pengisi" if lab[i] < 0 else b0["aspek"][lab[i]] for i in pil]
        print(f"   {judul_p:22s}: aspek kalimat terpilih = {urut_aspek}")
        print(f"   {'':22s}  P = {P:.4f}, R = {R:.4f}, F = {F:.4f}")
    fig, ax = plt.subplots(1, 2, figsize=(12.5, 4.6), sharey=True)
    for a_i, (judul_p, pil) in enumerate(pilihan.items()):
        axx = ax[a_i]
        for i in range(len(lab)):
            a = lab[i]
            c = ABU if a < 0 else WARNA[a]
            axx.scatter(x_pos[a] + jitter[i], b0["sim_q"][i], s=60, color=c, zorder=3,
                        edgecolor="white", linewidth=1.5)
        for urutan, i in enumerate(pil, 1):
            axx.scatter(x_pos[lab[i]] + jitter[i], b0["sim_q"][i], s=260, facecolor="none",
                        edgecolor="#191919", linewidth=1.6, zorder=4)
            axx.annotate(str(urutan), (x_pos[lab[i]] + jitter[i], b0["sim_q"][i]),
                         xytext=(10, 6), textcoords="offset points", fontsize=9, fontweight="bold")
        P, R, F, red, rel = evaluasi(pil, lab, b0["sim_s"], b0["sim_q"])
        tercakup = len({lab[i] for i in pil if lab[i] >= 0})
        axx.set_title(f"{judul_p}: {tercakup} dari 4 aspek tercakup")
        axx.set_xticks(range(5), label_kat)
        axx.set_xlabel("aspek berita")
        axx.grid(axis="x", visible=False)
    ax[0].set_ylabel("cos(kalimat, judul)")
    fig.suptitle(f"Berita '{' '.join(b0['judul'])}' ({len(lab)} kalimat, ringkasan {b0['k']} kalimat)"
                 " — lingkaran hitam = kalimat terpilih, angka = urutan",
                 x=0.01, ha="left", fontweight="bold")
    fig.tight_layout()
    simpan(fig, "mmr_02_pilihan_kalimat_satu_berita.png", CATATAN_SIMULASI)
    plt.close(fig)

    # ---------------- Grafik 3: matriks kemiripan berurutan aspek ----------------
    urut = np.argsort(np.where(lab < 0, 99, lab), kind="stable")
    S = b0["sim_s"][np.ix_(urut, urut)].copy()
    np.fill_diagonal(S, np.nan)
    fig, ax = plt.subplots(figsize=(6.6, 5.6))
    im = ax.imshow(S, cmap="Blues", vmin=0, vmax=0.8)
    ax.grid(False)
    batas = np.cumsum([np.sum(lab == a) for a in kategori])[:-1] - 0.5
    for bt in batas:
        ax.axhline(bt, color="#191919", lw=0.8)
        ax.axvline(bt, color="#191919", lw=0.8)
    tengah = []
    awal = 0
    for a in kategori:
        n_a = int(np.sum(lab == a))
        tengah.append(awal + (n_a - 1) / 2)
        awal += n_a
    ax.set_xticks(tengah, label_kat, rotation=30, ha="right")
    ax.set_yticks(tengah, label_kat)
    fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04, label="cosine similarity")
    ax.set_title("Kalimat dalam aspek yang sama saling mirip (blok gelap)\n"
                 "→ tanpa MMR, ringkasan mudah berisi kalimat berulang")
    fig.tight_layout()
    simpan(fig, "mmr_03_matriks_kemiripan_kalimat.png", CATATAN_SIMULASI)
    plt.close(fig)

    # ---------------- Grafik 4: perbandingan metode ----------------
    fig, ax = plt.subplots(1, 2, figsize=(12.5, 4.4), gridspec_kw={"width_ratios": [2.2, 1]})
    lebar = 0.26
    metrik = ["Precision", "Recall", "F-measure"]
    for m_i, (kode, nama_m) in enumerate(METODE):
        vals = rekap[kode][:3] * 100
        xs = np.arange(3) + (m_i - 1) * lebar
        ax[0].bar(xs, vals, width=lebar - 0.03, color=[ABU, WARNA[1], WARNA[0]][m_i], label=nama_m)
        for x, v in zip(xs, vals):
            ax[0].text(x, v + 1, f"{v:.1f}", ha="center", fontsize=8)
    ax[0].set_xticks(range(3), metrik)
    ax[0].set_ylabel("%  (rata-rata 30 berita)")
    ax[0].set_ylim(0, 110)
    ax[0].legend(loc="upper center", bbox_to_anchor=(0.5, -0.1), ncol=3)
    ax[0].set_title("Kualitas ringkasan terhadap 4 aspek penting")
    ax[0].grid(axis="x", visible=False)
    reds = [rekap[k][3] for k, _ in METODE]
    ax[1].bar(range(3), reds, color=[ABU, WARNA[1], WARNA[0]], width=0.6)
    for x, v in enumerate(reds):
        ax[1].text(x, v + 0.005, f"{v:.3f}", ha="center", fontsize=8)
    ax[1].set_xticks(range(3), ["Lead", "Relevansi\nsaja", "MMR"])
    ax[1].set_ylabel("rata-rata cosine antar kalimat ringkasan")
    ax[1].set_title("Redundansi (makin kecil makin baik)")
    ax[1].grid(axis="x", visible=False)
    fig.tight_layout()
    simpan(fig, "mmr_04_perbandingan_metode.png", CATATAN_SIMULASI)
    plt.close(fig)

    # ---------------- Grafik 5: pengaruh lambda ----------------
    fig, ax = plt.subplots(1, 2, figsize=(12.5, 4.2))
    for j, (nm, c) in enumerate(zip(["Precision", "Recall", "F-measure"], [WARNA[1], WARNA[2], WARNA[0]])):
        ax[0].plot(lam_list, sapuan[:, j] * 100, marker="o", color=c, label=nm)
    ax[0].axvline(LAMBDA, color="#666666", lw=0.8, ls="--")
    ax[0].text(LAMBDA + 0.02, 30, f"λ = {LAMBDA}\n(dipakai)", fontsize=8, color="#666666")
    ax[0].set_xlabel("λ  (0 = hanya keberagaman, 1 = hanya relevansi)")
    ax[0].set_ylabel("%")
    ax[0].set_ylim(0, 105)
    ax[0].legend(loc="lower left", ncol=1)
    ax[0].set_title("Terlalu relevan (λ→1) = berulang, terlalu beragam (λ→0) = melenceng")
    ax[1].plot(lam_list, sapuan[:, 3], marker="o", color=WARNA[0], label="redundansi")
    ax[1].plot(lam_list, sapuan[:, 4], marker="o", color=WARNA[1], label="relevansi ke judul")
    ax[1].set_xlabel("λ")
    ax[1].set_ylabel("rata-rata cosine")
    ax[1].legend(loc="upper left")
    ax[1].set_title("λ menukar relevansi dengan keberagaman")
    fig.tight_layout()
    simpan(fig, "mmr_05_pengaruh_lambda.png", CATATAN_SIMULASI)
    plt.close(fig)

    print("\nKesimpulan: MMR memilih kalimat yang relevan dengan judul TETAPI tidak mirip kalimat")
    print("yang sudah dipilih, sehingga ringkasan berita mencakup lebih banyak informasi penting")
    print("dan tidak berisi kalimat yang berulang.")


def main():
    hasil_a = bagian_a()
    bagian_b(hasil_a)


if __name__ == "__main__":
    main()
    if matplotlib.get_backend().lower() not in ("agg", "pdf", "svg", "ps", "cairo", "template"):
        plt.show()
