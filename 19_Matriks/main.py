# -*- coding: utf-8 -*-
"""
=====================================================================
 UAS MATEMATIKA INFORMATIKA II
 19. MATRIKS  (Hill Cipher untuk enkripsi & dekripsi citra berwarna)
---------------------------------------------------------------------
 Jurnal : Sholahudin & Asmunin. (2020). Implementasi Algoritma Hill Cipher
          untuk Proses Enkripsi dan Dekripsi Citra Berwarna dengan Modifikasi
          Padding. JINACS (Journal of Informatics and Computer Science),
          1(4), 228-234.
 Link   : https://ejournal.unesa.ac.id/index.php/jinacs/article/view/36670
 DOI    : https://doi.org/10.26740/jinacs.v1n04.p228-234
---------------------------------------------------------------------
 Rumus (semua dalam modulo 256 karena nilai piksel 0..255):
   Enkripsi : C = K x P (mod 256)          P = vektor 2 piksel, K = kunci 2x2
   Dekripsi : P = K^-1 x C (mod 256)
   K^-1     = det(K)^-1 x adj(K) (mod 256)
              det(K) = ad - bc,  adj(K) = [[d, -b], [-c, a]]
   Syarat   : FPB(det(K), 256) = 1 (det ganjil) agar K punya invers mod 256
   det(K)^-1 dicari dengan algoritma Euclid diperluas.
 Padding : jika tinggi citra ganjil, baris terakhir digandakan (dihapus lagi saat dekripsi).
---------------------------------------------------------------------
 BAGIAN A - kunci 2x2 & satu blok piksel (angka SAMA dengan perhitungan_manual.md)
 BAGIAN B - enkripsi citra berwarna simulasi + analisis keamanan + grafik
 Cara menjalankan : python main.py      (butuh numpy, matplotlib)
=====================================================================
"""
import os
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
CATATAN_SIMULASI = "Catatan: citra berwarna adalah citra SIMULASI buatan program, bukan citra dari jurnal."
K = np.array([[3, 2], [5, 7]])
P_BLOK = np.array([[100, 150], [200, 50]])     # kolom = pasangan piksel (baris atas, baris bawah)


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


def euclid_diperluas(a, m, cetak=False):
    """Kembalikan x dengan a*x = 1 (mod m)."""
    baris = []
    r0, r1 = m, a
    while r1 != 0:
        q = r0 // r1
        baris.append((r0, q, r1, r0 - q * r1))
        r0, r1 = r1, r0 - q * r1
    if r0 != 1:
        raise ValueError("tidak punya invers")
    if cetak:
        for (r0_, q, r1_, sisa) in baris:
            print(f"      {r0_} = {q} x {r1_} + {sisa}")
    s0, s1 = 0, 1                     # koefisien untuk a
    r0, r1 = m, a
    while r1 != 0:
        q = r0 // r1
        r0, r1 = r1, r0 - q * r1
        s0, s1 = s1, s0 - q * s1
    return s0 % m, s0


def invers_kunci(Kk, cetak=False):
    a, b = int(Kk[0, 0]), int(Kk[0, 1])
    c, d = int(Kk[1, 0]), int(Kk[1, 1])
    det = a * d - b * c
    if cetak:
        print(f"   det(K) = {a} x {d} - {b} x {c} = {det}")
        print(f"   FPB({det % 256}, 256) = {math.gcd(det % 256, 256)} -> K punya invers modulo 256")
        print(f"   Cari {det % 256}^-1 mod 256 dengan algoritma Euclid:")
    inv_det, koef = euclid_diperluas(det % 256, 256, cetak)
    adj = np.array([[d, -b], [-c, a]])
    Kinv = (inv_det * adj) % 256
    if cetak:
        print(f"      koefisien = {koef} -> {det % 256} x ({koef}) = 1 (mod 256) -> invers = {koef} + 256 = {inv_det}")
        print(f"      cek: {det % 256} x {inv_det} = {det % 256 * inv_det} = {det % 256 * inv_det // 256} x 256 + "
              f"{det % 256 * inv_det % 256}")
        print(f"   adj(K) = [[{d}, {-b}], [{-c}, {a}]]")
        for i in range(2):
            for j in range(2):
                v = inv_det * adj[i, j]
                print(f"   K^-1[{i+1},{j+1}] = {inv_det} x {adj[i, j]:3d} = {v:6d} mod 256 = {v % 256}")
    return Kinv, det, inv_det


def kali_mod(Mm, vek):
    return (Mm.astype(np.int64) @ vek.astype(np.int64)) % 256


def enkripsi_citra(img, Kk):
    """img: H x W x 3 uint8. Pasangan piksel vertikal (baris 2i, 2i+1) dikalikan kunci."""
    H = img.shape[0]
    x = img.astype(np.int64)
    if H % 2 == 1:
        x = np.concatenate([x, x[-1:]], axis=0)           # padding: gandakan baris terakhir
    atas, bawah = x[0::2], x[1::2]
    c_atas = (Kk[0, 0] * atas + Kk[0, 1] * bawah) % 256
    c_bawah = (Kk[1, 0] * atas + Kk[1, 1] * bawah) % 256
    y = np.empty_like(x)
    y[0::2], y[1::2] = c_atas, c_bawah
    return y.astype(np.uint8), H


def dekripsi_citra(cimg, Kinv, H_asli):
    hasil, _ = enkripsi_citra(cimg, Kinv)
    return hasil[:H_asli]


def korelasi_tetangga(ch, rng, n=3000, arah="vertikal"):
    H, W = ch.shape
    i = rng.integers(0, H - 1, n)
    j = rng.integers(0, W - 1, n)
    a = ch[i, j].astype(float)
    b = ch[i + 1, j].astype(float) if arah == "vertikal" else ch[i, j + 1].astype(float)
    return a, b, float(np.corrcoef(a, b)[0, 1])


def entropi(ch):
    p = np.bincount(ch.ravel(), minlength=256) / ch.size
    p = p[p > 0]
    return float(-(p * np.log2(p)).sum())


# ------------------------------------------------------------------
# BAGIAN A
# ------------------------------------------------------------------
def bagian_a():
    garis("BAGIAN A - KUNCI 2x2 & SATU BLOK PIKSEL (cocokkan dengan perhitungan_manual.md)")
    print(f"Kunci K = {K.tolist()}")
    Kinv, det, inv_det = invers_kunci(K, cetak=True)
    print(f"   K^-1 = {Kinv.tolist()}")
    I = (K @ Kinv) % 256
    print(f"   cek K x K^-1 mod 256 = {I.tolist()} (matriks identitas)")
    print(f"\nBlok piksel P (kolom = pasangan piksel atas-bawah) = {P_BLOK.tolist()}")
    C = kali_mod(K, P_BLOK)
    for j in range(2):
        p0, p1 = P_BLOK[:, j]
        for i in range(2):
            v = K[i, 0] * p0 + K[i, 1] * p1
            print(f"   C[{i+1},{j+1}] = {K[i,0]} x {p0} + {K[i,1]} x {p1} = {v} mod 256 = {v % 256}")
    print(f"   Cipher C = {C.tolist()}")
    D = kali_mod(Kinv, C)
    for j in range(2):
        c0, c1 = C[:, j]
        for i in range(2):
            v = Kinv[i, 0] * c0 + Kinv[i, 1] * c1
            print(f"   P[{i+1},{j+1}] = {Kinv[i,0]} x {c0} + {Kinv[i,1]} x {c1} = {v} mod 256 = {v % 256}")
    print(f"   Hasil dekripsi = {D.tolist()} (sama dengan P: {np.array_equal(D, P_BLOK)})")
    return Kinv, C


# ------------------------------------------------------------------
# BAGIAN B
# ------------------------------------------------------------------
def buat_citra(H=201, W=240, seed=19):
    rng = np.random.default_rng(seed)
    y, x = np.mgrid[0:H, 0:W]
    img = np.zeros((H, W, 3))
    img[..., 0] = 60 + 150 * x / W
    img[..., 1] = 90 + 120 * y / H
    img[..., 2] = 200 - 80 * x / W
    pusat = (x - 80) ** 2 + (y - 90) ** 2 < 45 ** 2
    img[pusat] = [240, 200, 40]
    kotak = (x > 140) & (x < 215) & (y > 40) & (y < 150)
    img[kotak] = [200, 40, 60]
    garis_ = (np.abs((y - 160) - 0.3 * (x - 20)) < 4) & (x > 20) & (x < 220)
    img[garis_] = [30, 30, 30]
    img += rng.normal(0, 3, img.shape)
    return np.clip(np.round(img), 0, 255).astype(np.uint8)


def bagian_b(Kinv, C_manual):
    garis("BAGIAN B - STUDI KASUS: ENKRIPSI CITRA BERWARNA (CITRA SIMULASI)")
    img = buat_citra()
    H = img.shape[0]
    enc, H_asli = enkripsi_citra(img, K)
    dec = dekripsi_citra(enc, Kinv, H_asli)
    K_salah = np.array([[3, 2], [5, 9]])
    Kinv_salah, _, _ = invers_kunci(K_salah)
    dec_salah = dekripsi_citra(enc, Kinv_salah, H_asli)
    print(f"Citra {img.shape[0]} x {img.shape[1]} x 3 (tinggi ganjil -> padding 1 baris menjadi {enc.shape[0]})")
    print(f"Dekripsi dengan kunci benar sama persis dengan asli: {np.array_equal(dec, img)} "
          f"(MSE = {np.mean((dec.astype(float) - img) ** 2):.1f})")
    print(f"Dekripsi dengan kunci salah {K_salah.tolist()}: MSE = {np.mean((dec_salah.astype(float) - img) ** 2):.1f}")
    rng = np.random.default_rng(0)
    hasil_kor = {}
    for nama, im in [("asli", img), ("terenkripsi", enc[:H])]:
        kor = []
        for c in range(3):
            a, b, r = korelasi_tetangga(im[..., c], np.random.default_rng(c))
            kor.append(r)
        hasil_kor[nama] = kor
        ent = [entropi(im[..., c]) for c in range(3)]
        print(f"   {nama:12s}: entropi R/G/B = {ent[0]:.3f}/{ent[1]:.3f}/{ent[2]:.3f} bit "
              f"(maks 8) | korelasi piksel vertikal R/G/B = {kor[0]:.3f}/{kor[1]:.3f}/{kor[2]:.3f}")
    # sensitivitas: ubah 1 piksel
    img2 = img.copy()
    img2[50, 60, 0] = (int(img2[50, 60, 0]) + 1) % 256
    enc2, _ = enkripsi_citra(img2, K)
    beda = (enc2 != enc).any(axis=2).sum()
    print(f"   Ubah 1 piksel asli -> hanya {beda} piksel cipher yang berubah (Hill cipher blok 2 piksel)")

    # ---------------- Grafik 1: contoh manual ----------------
    fig, ax = plt.subplots(1, 3, figsize=(12, 3.8))
    for a, (M, jd, cm) in enumerate([(P_BLOK, "Blok asli P", "gray"), (C_manual, "Cipher C = K·P mod 256", "gray"),
                                     (kali_mod(Kinv, C_manual), "Dekripsi K⁻¹·C mod 256", "gray")]):
        ax[a].imshow(M, cmap=cm, vmin=0, vmax=255)
        for i in range(2):
            for j in range(2):
                ax[a].text(j, i, str(int(M[i, j])), ha="center", va="center", fontsize=14, fontweight="bold",
                           color="white" if M[i, j] < 128 else "#191919")
        ax[a].set_xticks([])
        ax[a].set_yticks([])
        ax[a].grid(False)
        ax[a].set_title(jd)
    fig.suptitle(f"K = {K.tolist()}, det = 11, 11⁻¹ ≡ 163 (mod 256), K⁻¹ = {Kinv.tolist()}",
                 x=0.01, ha="left", fontweight="bold")
    fig.tight_layout()
    simpan(fig, "mat_01_contoh_manual.png")
    plt.close(fig)

    # ---------------- Grafik 2: citra ----------------
    fig, ax = plt.subplots(1, 4, figsize=(14, 3.9))
    for a, (im, jd) in enumerate([(img, "Citra asli"), (enc[:H], "Terenkripsi (Hill cipher)"),
                                  (dec, "Didekripsi kunci benar"), (dec_salah, "Didekripsi kunci SALAH")]):
        ax[a].imshow(im)
        ax[a].set_title(jd, fontsize=10)
        ax[a].set_xticks([])
        ax[a].set_yticks([])
        ax[a].grid(False)
    fig.tight_layout()
    simpan(fig, "mat_02_enkripsi_dekripsi_citra.png", CATATAN_SIMULASI)
    plt.close(fig)

    # ---------------- Grafik 3: histogram ----------------
    fig, ax = plt.subplots(2, 3, figsize=(13, 5.6), sharex=True)
    nama_ch = ["Merah (R)", "Hijau (G)", "Biru (B)"]
    warna_ch = [WARNA[7], WARNA[5], WARNA[0]]
    for c in range(3):
        for r, (im, lbl) in enumerate([(img, "asli"), (enc[:H], "terenkripsi")]):
            h = np.bincount(im[..., c].ravel(), minlength=256)
            ax[r, c].bar(np.arange(256), h, width=1.0, color=warna_ch[c] if r == 0 else ABU)
            ax[r, c].set_title(f"{nama_ch[c]} {lbl} (entropi {entropi(im[..., c]):.2f} bit)", fontsize=9)
            ax[r, c].grid(axis="x", visible=False)
    for c in range(3):
        ax[1, c].set_xlabel("intensitas")
    ax[0, 0].set_ylabel("jumlah piksel")
    ax[1, 0].set_ylabel("jumlah piksel")
    fig.suptitle("Histogram asli bergelombang (mudah dikenali), histogram terenkripsi jauh lebih rata",
                 x=0.01, ha="left", fontweight="bold")
    fig.tight_layout()
    simpan(fig, "mat_03_histogram.png", CATATAN_SIMULASI)
    plt.close(fig)

    # ---------------- Grafik 4: korelasi piksel bertetangga ----------------
    fig, ax = plt.subplots(1, 2, figsize=(11, 4.8))
    for a, (im, jd, w) in enumerate([(img, "asli", WARNA[0]), (enc[:H], "terenkripsi", WARNA[1])]):
        x1, x2, r = korelasi_tetangga(im[..., 0], np.random.default_rng(5))
        ax[a].scatter(x1, x2, s=4, color=w, alpha=0.5)
        ax[a].set_xlim(0, 255)
        ax[a].set_ylim(0, 255)
        ax[a].set_aspect("equal")
        ax[a].set_xlabel("piksel (i, j)  kanal R")
        ax[a].set_ylabel("piksel (i+1, j)")
        ax[a].set_title(f"Citra {jd}: korelasi r = {r:.3f}")
    fig.tight_layout()
    simpan(fig, "mat_04_korelasi_piksel_tetangga.png", CATATAN_SIMULASI)
    plt.close(fig)

    # ---------------- Grafik 5: perkalian matriks pada satu kolom piksel ----------------
    fig, ax = plt.subplots(figsize=(11, 4.2))
    j = 30
    asli = img[:40, j, 0].astype(int)
    sandi = enc[:40, j, 0].astype(int)
    ax.plot(range(40), asli, marker="o", ms=3, color=WARNA[0], label="nilai R asli (kolom 30)")
    ax.plot(range(40), sandi, marker="o", ms=3, color=WARNA[1], label="setelah C = K·P mod 256")
    ax.set_xlabel("baris piksel")
    ax.set_ylabel("intensitas")
    ax.set_ylim(-5, 275)
    ax.legend(loc="upper right", fontsize=8, ncol=2)
    ax.set_title("Perkalian matriks + modulo mengubah nilai yang halus menjadi acak (pasangan baris 0-1, 2-3, …)")
    fig.tight_layout()
    simpan(fig, "mat_05_nilai_piksel_sebelum_sesudah.png", CATATAN_SIMULASI)
    plt.close(fig)

    print("\nKesimpulan: perkalian matriks kunci modulo 256 mengacak nilai piksel; dengan invers")
    print("matriks kunci, citra kembali sama persis. Tanpa kunci yang benar citra tidak dapat dibaca.")


def main():
    Kinv, C = bagian_a()
    bagian_b(Kinv, C)


if __name__ == "__main__":
    main()
    if matplotlib.get_backend().lower() not in ("agg", "pdf", "svg", "ps", "cairo", "template"):
        plt.show()
