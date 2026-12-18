# -*- coding: utf-8 -*-
"""
=====================================================================
 UAS MATEMATIKA INFORMATIKA II
 03. PRINCIPAL COMPONENT ANALYSIS (PCA) - EIGENFACE
---------------------------------------------------------------------
 Jurnal : Pratiwi, D. E., & Harjoko, A. (2013). Implementasi Pengenalan
          Wajah Menggunakan PCA (Principal Component Analysis).
          IJEIS (Indonesian Journal of Electronics and Instrumentation
          Systems), 3(2), 175-184.
 Link   : https://journal.ugm.ac.id/ijeis/article/view/3892
 DOI    : https://doi.org/10.22146/ijeis.3892
---------------------------------------------------------------------
 Langkah PCA:
   1. rata-rata          : xbar = (1/n) SUM x_i
   2. pusatkan data      : Phi_i = x_i - xbar
   3. matriks kovarians  : C = (1/(n-1)) SUM Phi_i Phi_i^T
   4. nilai & vektor eigen: det(C - lambda I) = 0 ,  C e = lambda e
   5. proyeksi           : z_i = E_k^T Phi_i   (E_k = k vektor eigen terbesar)
   Eigenface: wajah = vektor piksel; vektor eigen kovarians = "eigenface".
---------------------------------------------------------------------
 BAGIAN A - contoh kecil 2 dimensi (angka SAMA dengan perhitungan_manual.md)
 BAGIAN B - studi kasus pengenalan wajah (wajah sintetis) + grafik
 Cara menjalankan : python main.py      (butuh numpy, matplotlib)
=====================================================================
"""
import os
import sys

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
CATATAN_SIMULASI = ("Catatan: wajah adalah gambar SINTETIS buatan program (bukan foto orang asli, "
                    "bukan data jurnal).")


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


def tanda_konsisten(v):
    """Vektor eigen boleh dikali -1; agar sama dengan perhitungan manual,
    buat komponen dengan nilai mutlak terbesar bernilai positif."""
    return v * np.sign(v[np.argmax(np.abs(v))])


# ------------------------------------------------------------------
# BAGIAN A
# ------------------------------------------------------------------
def bagian_a():
    garis("BAGIAN A - CONTOH KECIL PCA 2 DIMENSI (cocokkan dengan perhitungan_manual.md)")
    X = np.array([[1, 2], [2, 3], [3, 3], [4, 5], [5, 7]], dtype=float)
    n = len(X)
    print("Data (x1, x2):", X.tolist())
    rata = X.mean(0)
    print(f"Langkah 1 - rata-rata         : ({rata[0]:.4f}, {rata[1]:.4f})")
    Phi = X - rata
    print("Langkah 2 - data dipusatkan   :", Phi.tolist())
    C = Phi.T @ Phi / (n - 1)
    print("Langkah 3 - kovarians (n-1)   :")
    print(f"             [[{C[0,0]:.4f}, {C[0,1]:.4f}],\n              [{C[1,0]:.4f}, {C[1,1]:.4f}]]")
    jejak, det = np.trace(C), np.linalg.det(C)
    print(f"Langkah 4 - persamaan karakteristik: lambda^2 - {jejak:.4f} lambda + {det:.4f} = 0")
    diskr = jejak ** 2 - 4 * det
    l1 = (jejak + np.sqrt(diskr)) / 2
    l2 = (jejak - np.sqrt(diskr)) / 2
    print(f"             diskriminan = {jejak:.4f}^2 - 4*{det:.4f} = {diskr:.4f}, akar = {np.sqrt(diskr):.6f}")
    print(f"             lambda1 = {l1:.6f}   lambda2 = {l2:.6f}")
    nilai, vektor = np.linalg.eigh(C)
    urut = np.argsort(nilai)[::-1]
    nilai, vektor = nilai[urut], vektor[:, urut]
    e1 = tanda_konsisten(vektor[:, 0])
    e2 = np.array([-e1[1], e1[0]])
    print(f"             vektor eigen e1 = ({e1[0]:.6f}, {e1[1]:.6f})")
    print(f"             vektor eigen e2 = ({e2[0]:.6f}, {e2[1]:.6f})")
    print(f"             cek C e1 = {(C @ e1).round(6).tolist()}  ~  lambda1 e1 = {(l1 * e1).round(6).tolist()}")
    persen = nilai / nilai.sum() * 100
    print(f"Langkah 5 - variansi dijelaskan: PC1 = {persen[0]:.2f}%, PC2 = {persen[1]:.2f}%")
    z = Phi @ e1
    print("Langkah 6 - skor PC1 tiap data  z_i = Phi_i . e1:")
    for i in range(n):
        print(f"             data {i+1}: ({Phi[i,0]:+.0f})*{e1[0]:.6f} + ({Phi[i,1]:+.0f})*{e1[1]:.6f} = {z[i]:.6f}")
    rek = rata + np.outer(z, e1)
    print("Langkah 7 - rekonstruksi dengan 1 komponen  x_hat = rata + z*e1:")
    for i in range(n):
        print(f"             data {i+1}: ({rek[i,0]:.4f}, {rek[i,1]:.4f})   asli ({X[i,0]:.0f}, {X[i,1]:.0f})")
    print(f"             variansi skor PC1 = {z.var(ddof=1):.6f}  (= lambda1)")
    return X, rata, np.array([l1, l2]), e1, e2, z


# ------------------------------------------------------------------
# BAGIAN B : wajah sintetis + eigenface
# ------------------------------------------------------------------
UKURAN = 32


def buat_orang(rng):
    return dict(
        fw=rng.uniform(9, 12), fh=rng.uniform(12, 15), kulit=rng.uniform(0.55, 0.85),
        mata_dx=rng.uniform(3.8, 6.0), mata_y=rng.uniform(13, 15.5), mata_r=rng.uniform(1.1, 2.0),
        alis=rng.uniform(1.5, 3.0), hidung=rng.uniform(3, 6), mulut_w=rng.uniform(3.5, 6.5),
        mulut_y=rng.uniform(22, 24.5), rambut=rng.uniform(3, 8), gelap_rambut=rng.uniform(0.05, 0.35),
        latar=rng.uniform(0.15, 0.35))


def gambar_wajah(o, rng, senyum=False):
    yy, xx = np.mgrid[0:UKURAN, 0:UKURAN].astype(float)
    cx = 16 + rng.uniform(-0.8, 0.8)
    cy = 17 + rng.uniform(-0.8, 0.8)
    img = np.full((UKURAN, UKURAN), o["latar"])
    wajah = ((xx - cx) / o["fw"]) ** 2 + ((yy - cy) / o["fh"]) ** 2 < 1
    img[wajah] = o["kulit"]
    rambut = wajah & (yy < cy - o["fh"] + o["rambut"])
    img[rambut] = o["gelap_rambut"]
    for s in (-1, 1):
        mx, my = cx + s * o["mata_dx"], cy - 17 + o["mata_y"]
        img[((xx - mx) ** 2 + (yy - my) ** 2) < o["mata_r"] ** 2] = 0.1
        img[(np.abs(yy - (my - o["alis"])) < 0.6) & (np.abs(xx - mx) < 2.2)] = 0.2
    img[(np.abs(xx - cx) < 0.7) & (yy > cy - 2) & (yy < cy - 2 + o["hidung"])] *= 0.8
    my = cy - 17 + o["mulut_y"]
    lengkung = 0.12 if senyum else 0.0
    kurva = my - lengkung * (o["mulut_w"] ** 2 - (xx - cx) ** 2) * 0.5
    img[(np.abs(yy - kurva) < 0.8) & (np.abs(xx - cx) < o["mulut_w"])] = 0.25
    cahaya = 1 + rng.uniform(-0.25, 0.25) * (xx - 16) / 16     # pencahayaan miring kiri/kanan
    img = img * cahaya * rng.uniform(0.9, 1.1)
    img += rng.normal(0, 0.03, img.shape)
    return np.clip(img, 0, 1)


def buat_dataset(n_orang=8, per_orang=10, seed=5):
    rng = np.random.default_rng(seed)
    orang = [buat_orang(rng) for _ in range(n_orang)]
    gambar, label, senyum = [], [], []
    for p, o in enumerate(orang):
        for j in range(per_orang):
            s = j % 2 == 1
            gambar.append(gambar_wajah(o, rng, senyum=s))
            label.append(p)
            senyum.append(s)
    return np.array(gambar), np.array(label), np.array(senyum)


def latih_eigenface(G):
    """G: M x D (tiap baris 1 wajah). Trik Turk-Pentland: eigen dari A^T A (M x M)."""
    psi = G.mean(0)
    A = (G - psi).T                         # D x M
    L = A.T @ A                             # M x M (kecil)
    nilai, v = np.linalg.eigh(L)
    urut = np.argsort(nilai)[::-1]
    nilai, v = nilai[urut], v[:, urut]
    pakai = nilai > 1e-10
    U = A @ v[:, pakai]                     # eigenface = A v
    U /= np.linalg.norm(U, axis=0)
    return psi, U, nilai[pakai] / (len(G) - 1)


def bagian_b(Xm, rata_m, lam_m, e1_m, e2_m, z_m):
    garis("BAGIAN B - STUDI KASUS: PENGENALAN WAJAH DENGAN EIGENFACE (WAJAH SINTETIS)")

    # ---- Grafik 1: contoh manual ----
    fig, ax = plt.subplots(figsize=(6.5, 5.5))
    ax.scatter(Xm[:, 0], Xm[:, 1], s=60, color=WARNA[0], zorder=5, edgecolor="white", linewidth=2,
               label="data asli")
    rek = rata_m + np.outer(z_m, e1_m)
    for i in range(len(Xm)):
        ax.plot([Xm[i, 0], rek[i, 0]], [Xm[i, 1], rek[i, 1]], color="#c2c2c2", lw=1)
    ax.scatter(rek[:, 0], rek[:, 1], s=40, color=WARNA[1], zorder=6, label="proyeksi ke PC1")
    t = np.linspace(-3.2, 3.2, 2)
    ax.plot(rata_m[0] + t * e1_m[0], rata_m[1] + t * e1_m[1], color=WARNA[7], lw=1, alpha=0.6)
    for e, lam, nama, w, ha in ((e1_m, lam_m[0], "PC1", WARNA[7], "left"),
                                (e2_m, lam_m[1], "PC2", WARNA[6], "right")):
        ujung = rata_m + 2.0 * np.sqrt(lam) * e                # panjang panah = 2 simpangan baku
        ax.annotate("", xy=ujung, xytext=rata_m, annotation_clip=False,
                    arrowprops=dict(arrowstyle="-|>", color=w, lw=2.5))
        geser = 0.15 if ha == "left" else -0.15
        ax.text(ujung[0] + geser, ujung[1], f"{nama}\n(lambda = {lam:.3f})", color="#191919",
                fontsize=9, ha=ha, va="center")
    ax.scatter(*rata_m, marker="x", s=80, color="#191919", label="rata-rata", zorder=7)
    ax.set_xlim(-0.5, 7)
    ax.set_ylim(0.5, 8.5)
    ax.set_aspect("equal")
    ax.set_xlabel("x1")
    ax.set_ylabel("x2")
    ax.set_title("Contoh manual: sumbu PCA & proyeksi")
    ax.legend(loc="upper left", fontsize=8)
    simpan(fig, "pca_01_contoh_manual.png")

    # ---- Dataset ----
    gambar, label, senyum = buat_dataset()
    M_total, D = len(gambar), UKURAN * UKURAN
    G = gambar.reshape(M_total, D)
    latih = np.zeros(M_total, bool)
    for p in np.unique(label):
        idx = np.where(label == p)[0]
        latih[idx[:6]] = True                  # 6 latih, 4 uji per orang
    G_lat, y_lat = G[latih], label[latih]
    G_uji, y_uji = G[~latih], label[~latih]
    print(f"Dataset: {len(np.unique(label))} orang x 10 gambar ({UKURAN}x{UKURAN} piksel = {D} dimensi)")
    print(f"Data latih = {len(G_lat)} gambar, data uji = {len(G_uji)} gambar (senyum & netral)")

    psi, U, lam = latih_eigenface(G_lat)
    persen = lam / lam.sum()
    kum = np.cumsum(persen)
    k90 = int(np.searchsorted(kum, 0.90) + 1)
    print(f"Jumlah eigenface (komponen) tersedia: {U.shape[1]}")
    print(f"Variansi kumulatif: 5 komp = {kum[4]*100:.1f}%, 10 komp = {kum[9]*100:.1f}%, "
          f"90% tercapai pada {k90} komponen")

    def kenali(k):
        Uk = U[:, :k]
        W_lat = (G_lat - psi) @ Uk
        W_uji = (G_uji - psi) @ Uk
        jarak = ((W_uji[:, None] - W_lat[None]) ** 2).sum(2)
        return (y_lat[jarak.argmin(1)] == y_uji).mean()

    ks = list(range(1, U.shape[1] + 1))
    akurasi = [kenali(k) for k in ks]
    jarak_piksel = ((G_uji[:, None] - G_lat[None]) ** 2).sum(2)
    acc_piksel = (y_lat[jarak_piksel.argmin(1)] == y_uji).mean()
    k_terbaik = ks[int(np.argmax(akurasi))]
    print(f"Akurasi nearest-neighbor tanpa PCA (1024 dimensi piksel): {acc_piksel*100:.2f}%")
    for k in (1, 2, 5, 10, 20):
        print(f"Akurasi eigenface dengan {k:2d} komponen: {akurasi[k-1]*100:.2f}%")
    print(f"Akurasi terbaik {max(akurasi)*100:.2f}% pada {k_terbaik} komponen "
          f"(reduksi {D} -> {k_terbaik} dimensi = {k_terbaik/D*100:.1f}% ukuran awal)")
    print("(Jurnal melaporkan tingkat keberhasilan 82,81% pada wajah asli 8 orang.)")

    # ---- Grafik 2: contoh dataset ----
    fig, ax = plt.subplots(4, 8, figsize=(12, 6.4))
    for p in range(8):
        idx = np.where(label == p)[0][:4]
        for r, i in enumerate(idx):
            ax[r, p].imshow(gambar[i], cmap="gray", vmin=0, vmax=1)
            ax[r, p].set_xticks([])
            ax[r, p].set_yticks([])
            ax[r, p].grid(False)
            if r == 0:
                ax[r, p].set_title(f"Orang {p+1}", fontsize=9)
    fig.suptitle("Contoh dataset: 8 orang, ekspresi netral & senyum, cahaya berbeda", x=0.01, ha="left",
                 fontweight="bold")
    simpan(fig, "pca_02_dataset_wajah.png", CATATAN_SIMULASI)

    # ---- Grafik 3: wajah rata-rata & eigenface ----
    fig, ax = plt.subplots(1, 8, figsize=(13, 2.2))
    ax[0].imshow(psi.reshape(UKURAN, UKURAN), cmap="gray")
    ax[0].set_title("rata-rata", fontsize=9)
    for i in range(7):
        ax[i + 1].imshow(U[:, i].reshape(UKURAN, UKURAN), cmap="RdBu_r")
        ax[i + 1].set_title(f"eigenface {i+1}\n({persen[i]*100:.1f}%)", fontsize=9)
    for a_ in ax:
        a_.set_xticks([])
        a_.set_yticks([])
        a_.grid(False)
    simpan(fig, "pca_03_eigenface.png", CATATAN_SIMULASI)

    # ---- Grafik 4: variansi kumulatif ----
    fig, ax = plt.subplots(figsize=(7.5, 4))
    ax.bar(range(1, len(persen) + 1), persen * 100, color="#c2c2c2", label="variansi tiap komponen")
    ax.plot(range(1, len(kum) + 1), kum * 100, color=WARNA[0], marker="o", ms=3, label="kumulatif")
    ax.axhline(90, color=WARNA[7], lw=1)
    ax.annotate(f"90% pada {k90} komponen", (k90, 90), xytext=(8, -18), textcoords="offset points",
                fontsize=9)
    ax.set_xlabel("komponen ke-")
    ax.set_ylabel("variansi dijelaskan (%)")
    ax.set_title(f"Sedikit komponen sudah merangkum sebagian besar informasi {D} piksel")
    ax.legend(loc="center right")
    simpan(fig, "pca_04_variansi_kumulatif.png", CATATAN_SIMULASI)

    # ---- Grafik 5: akurasi vs k ----
    fig, ax = plt.subplots(figsize=(7.5, 4))
    ax.plot(ks, np.array(akurasi) * 100, color=WARNA[0], marker="o", ms=3, label="eigenface (PCA)")
    ax.axhline(acc_piksel * 100, color=WARNA[1], lw=1.5, label=f"tanpa PCA ({D} dimensi)")
    ax.set_xlabel("jumlah eigenface dipakai (dimensi)")
    ax.set_ylabel("akurasi pengenalan (%)")
    ax.set_ylim(0, 105)
    ax.set_title("Akurasi setara memakai jauh lebih sedikit dimensi")
    ax.legend(loc="lower right")
    simpan(fig, "pca_05_akurasi_vs_komponen.png", CATATAN_SIMULASI)

    # ---- Grafik 6: proyeksi 2D (3 orang pertama) ----
    W_all = (G - psi) @ U[:, :2]
    fig, ax = plt.subplots(figsize=(6.5, 5))
    penanda = {False: "o", True: "^"}
    for p in range(3):
        for s in (False, True):
            idx = (label == p) & (senyum == s)
            ax.scatter(W_all[idx, 0], W_all[idx, 1], s=55, color=WARNA[p], marker=penanda[s],
                       edgecolor="white", linewidth=1.5,
                       label=f"Orang {p+1} ({'senyum' if s else 'netral'})")
    ax.set_xlabel("bobot eigenface 1")
    ax.set_ylabel("bobot eigenface 2")
    ax.set_title("Wajah orang yang sama berkumpul di ruang eigen")
    ax.legend(fontsize=8, ncol=2)
    simpan(fig, "pca_06_proyeksi_2d.png", CATATAN_SIMULASI)

    # ---- Grafik 7: rekonstruksi ----
    contoh = G_uji[0]
    fig, ax = plt.subplots(1, 6, figsize=(11, 2.3))
    ax[0].imshow(contoh.reshape(UKURAN, UKURAN), cmap="gray", vmin=0, vmax=1)
    ax[0].set_title("asli", fontsize=9)
    for j, k in enumerate((1, 5, 10, 20, U.shape[1])):
        w = (contoh - psi) @ U[:, :k]
        r = psi + U[:, :k] @ w
        ax[j + 1].imshow(r.reshape(UKURAN, UKURAN), cmap="gray", vmin=0, vmax=1)
        ax[j + 1].set_title(f"{k} komponen", fontsize=9)
    for a_ in ax:
        a_.set_xticks([])
        a_.set_yticks([])
        a_.grid(False)
    simpan(fig, "pca_07_rekonstruksi.png", CATATAN_SIMULASI)

    print("\nKesimpulan: PCA memadatkan 1024 piksel menjadi beberapa bobot eigenface yang menyimpan")
    print("variansi terbesar. Pencocokan wajah menjadi cepat (vektor pendek) tetapi tetap akurat.")


def main():
    hasil = bagian_a()
    bagian_b(*hasil)


if __name__ == "__main__":
    main()
    if matplotlib.get_backend().lower() not in ("agg", "pdf", "svg", "ps", "cairo", "template"):
        plt.show()
