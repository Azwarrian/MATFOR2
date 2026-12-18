# -*- coding: utf-8 -*-
"""
=====================================================================
 UAS MATEMATIKA INFORMATIKA II
 04. FUZZY C-MEANS (FCM)
---------------------------------------------------------------------
 Jurnal : Dani, U., Oktavianto, H., & Al Faruq, H. A. (2022).
          Implementasi Algoritma Fuzzy C-Means untuk Pengelompokan
          Kabupaten atau Kota di Jawa Timur Berdasarkan Tingkat
          Kesejahteraan. JASIE (Jurnal Aplikasi Sistem Informasi dan
          Elektronika), 4(2), 78-84.
 Link   : https://jurnal.unmuhjember.ac.id/index.php/JASIE/article/view/18822
 DOI    : https://doi.org/10.32528/jasie.v4i2.18822
---------------------------------------------------------------------
 Rumus FCM (pembobot m = 2):
   pusat klaster : V_kj = SUM_i (u_ik^m * x_ij) / SUM_i u_ik^m
   fungsi objektif: P_t = SUM_i SUM_k ( d_ik^2 * u_ik^m ),  d_ik^2 = ||x_i - V_k||^2
   keanggotaan   : u_ik = (d_ik^2)^(-1/(m-1)) / SUM_j (d_ij^2)^(-1/(m-1))
   berhenti jika : |P_t - P_(t-1)| < xi  atau  t > MaxIter
   validitas     : PCI = (1/n) SUM_i SUM_k u_ik^2   (Partition Coefficient Index)
---------------------------------------------------------------------
 BAGIAN A - contoh kecil 6 data (angka SAMA dengan perhitungan_manual.md)
 BAGIAN B - studi kasus 38 kab/kota (data simulasi) + grafik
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
CATATAN_SIMULASI = ("Catatan: nilai indikator 38 wilayah adalah data SIMULASI untuk ilustrasi, "
                    "bukan data BPS/jurnal.")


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


def fcm_iterasi(X, U, m=2.0):
    """Satu iterasi FCM. U: n x c (baris = data). Kembalikan V, d2, P, U_baru."""
    Um = U ** m
    V = (Um.T @ X) / Um.sum(0)[:, None]
    d2 = ((X[:, None, :] - V[None, :, :]) ** 2).sum(2)
    P = (d2 * Um).sum()
    inv = np.maximum(d2, 1e-12) ** (-1.0 / (m - 1))
    U_baru = inv / inv.sum(1, keepdims=True)
    return V, d2, P, U_baru


def fcm(X, c, m=2.0, max_iter=100, xi=1e-5, seed=0, U0=None):
    rng = np.random.default_rng(seed)
    if U0 is None:
        U = rng.random((len(X), c))
        U /= U.sum(1, keepdims=True)
    else:
        U = U0.copy()
    P_lama = 0.0
    riwayat_P, riwayat_V = [], []
    for t in range(1, max_iter + 1):
        V, d2, P, U = fcm_iterasi(X, U, m)
        riwayat_P.append(P)
        riwayat_V.append(V)
        if abs(P - P_lama) < xi:
            break
        P_lama = P
    return dict(U=U, V=V, P=riwayat_P, Vs=riwayat_V, iterasi=t)


def pci(U):
    return (U ** 2).sum() / len(U)


# ------------------------------------------------------------------
# BAGIAN A
# ------------------------------------------------------------------
def bagian_a():
    garis("BAGIAN A - CONTOH KECIL FCM (cocokkan dengan perhitungan_manual.md)")
    X = np.array([[1, 2], [2, 1], [2, 3], [7, 8], [8, 7], [8, 9]], dtype=float)
    U0 = np.array([[0.7, 0.3], [0.6, 0.4], [0.8, 0.2], [0.3, 0.7], [0.2, 0.8], [0.4, 0.6]])
    m = 2.0
    print("Data:", X.tolist())
    print("Matriks keanggotaan awal U0 (kolom = klaster 1, 2):", U0.tolist())

    Um = U0 ** m
    print("\nIterasi 1, langkah 1 - u^2 dan u^2 * x:")
    print(f"{'i':>2} | {'u1^2':>6} {'u1^2*x1':>8} {'u1^2*x2':>8} | {'u2^2':>6} {'u2^2*x1':>8} {'u2^2*x2':>8}")
    for i in range(len(X)):
        print(f"{i+1:>2} | {Um[i,0]:>6.2f} {Um[i,0]*X[i,0]:>8.2f} {Um[i,0]*X[i,1]:>8.2f} | "
              f"{Um[i,1]:>6.2f} {Um[i,1]*X[i,0]:>8.2f} {Um[i,1]*X[i,1]:>8.2f}")
    print(f"SUM| {Um[:,0].sum():>6.2f} {(Um[:,0]*X[:,0]).sum():>8.2f} {(Um[:,0]*X[:,1]).sum():>8.2f} | "
          f"{Um[:,1].sum():>6.2f} {(Um[:,1]*X[:,0]).sum():>8.2f} {(Um[:,1]*X[:,1]).sum():>8.2f}")

    V, d2, P, U1 = fcm_iterasi(X, U0, m)
    print("\nLangkah 2 - pusat klaster V:")
    for k in range(2):
        print(f"   V{k+1} = ({V[k,0]:.6f}, {V[k,1]:.6f})")
    print("\nLangkah 3 - jarak kuadrat d^2 ke tiap pusat, dan d^2 * u^2:")
    print(f"{'i':>2} | {'d1^2':>9} {'d1^2*u1^2':>10} | {'d2^2':>9} {'d2^2*u2^2':>10}")
    for i in range(len(X)):
        print(f"{i+1:>2} | {d2[i,0]:>9.4f} {d2[i,0]*Um[i,0]:>10.4f} | {d2[i,1]:>9.4f} {d2[i,1]*Um[i,1]:>10.4f}")
    print(f"Langkah 4 - fungsi objektif P1 = {P:.4f}")
    print("\nLangkah 5 - keanggotaan baru u_ik = (1/d_ik^2) / SUM_j (1/d_ij^2):")
    print(f"{'i':>2} | {'1/d1^2':>8} {'1/d2^2':>8} {'jumlah':>8} | {'u1':>6} {'u2':>6}")
    for i in range(len(X)):
        a, b = 1 / d2[i, 0], 1 / d2[i, 1]
        print(f"{i+1:>2} | {a:>8.4f} {b:>8.4f} {a+b:>8.4f} | {U1[i,0]:>6.4f} {U1[i,1]:>6.4f}")

    hasil = fcm(X, 2, m=m, U0=U0)
    print(f"\nKonvergen ({hasil['iterasi']} iterasi, xi = 1e-5): "
          f"P = {hasil['P'][-1]:.4f}")
    for k in range(2):
        print(f"   V{k+1} = ({hasil['V'][k,0]:.4f}, {hasil['V'][k,1]:.4f})")
    print("   Keanggotaan akhir u1:", np.round(hasil["U"][:, 0], 4).tolist())
    print("   Klaster (u terbesar):", (hasil["U"].argmax(1) + 1).tolist())
    print(f"   PCI = {pci(hasil['U']):.4f}")
    return X, U0, hasil


# ------------------------------------------------------------------
# BAGIAN B
# ------------------------------------------------------------------
INDIKATOR = ["Penduduk miskin (%)", "IPM", "Pengangguran terbuka (%)",
             "Rata-rata lama sekolah (th)", "Pengeluaran/kapita (juta Rp)"]
LABEL_PENDEK = ["Penduduk\nmiskin (%)", "IPM", "Pengangguran\nterbuka (%)",
                "Rata-rata lama\nsekolah (th)", "Pengeluaran/\nkapita (juta Rp)"]


def buat_data_wilayah(seed=11):
    rng = np.random.default_rng(seed)
    grup = [  # (jumlah, rata-rata, simpangan)
        (9, [6.0, 79.5, 5.6, 10.2, 15.5], [1.3, 1.6, 0.8, 0.6, 1.5]),     # kota/maju
        (16, [10.5, 71.5, 4.6, 7.8, 11.0], [1.6, 1.5, 0.7, 0.5, 1.0]),    # menengah
        (13, [15.5, 65.0, 3.8, 6.4, 9.2], [2.0, 1.8, 0.7, 0.6, 0.8]),     # tertinggal
    ]
    X, asal = [], []
    for g, (n, mu, sd) in enumerate(grup):
        X.append(rng.normal(mu, sd, (n, len(mu))))
        asal += [g] * n
    X = np.vstack(X)
    urut = rng.permutation(len(X))
    return X[urut], np.array(asal)[urut]


def bagian_b(X_manual, U0_manual, hasil_manual):
    garis("BAGIAN B - STUDI KASUS: PENGELOMPOKAN 38 KAB/KOTA (DATA SIMULASI)")

    # ---- Grafik 1: contoh manual ----
    fig, ax = plt.subplots(1, 2, figsize=(11.5, 4.4))
    from matplotlib.patches import Wedge
    U = hasil_manual["U"]
    for i, (x, y) in enumerate(X_manual):
        sudut = 360 * U[i, 0]
        ax[0].add_patch(Wedge((x, y), 0.42, 90, 90 + sudut, color=WARNA[0], zorder=4))
        ax[0].add_patch(Wedge((x, y), 0.42, 90 + sudut, 450, color=WARNA[1], zorder=4))
        kiri = x <= 7
        ax[0].text(x - 0.55 if kiri else x + 0.55, y, f"u1={U[i,0]:.2f}\nu2={U[i,1]:.2f}", fontsize=7.5,
                   va="center", ha="right" if kiri else "left")
    Vs = np.array(hasil_manual["Vs"])
    for k in range(2):
        ax[0].plot(Vs[:, k, 0], Vs[:, k, 1], color=WARNA[k + 6], marker="o", ms=3, lw=1.2)
        ax[0].scatter(*Vs[-1, k], marker="X", s=120, color=WARNA[k + 6], zorder=6,
                      label=f"pusat V{k+1} (jejak iterasi)")
    ax[0].set_xlim(-1.5, 11)
    ax[0].set_ylim(0, 10.5)
    ax[0].set_aspect("equal")
    ax[0].scatter([], [], marker="o", color=WARNA[0], label="porsi u1 (klaster 1)")
    ax[0].scatter([], [], marker="o", color=WARNA[1], label="porsi u2 (klaster 2)")
    ax[0].set_title("Contoh manual: keanggotaan & gerak pusat klaster")
    ax[0].legend(loc="upper left", fontsize=8)
    ax[0].set_xlabel("x1")
    ax[0].set_ylabel("x2")
    ax[1].plot(range(1, len(hasil_manual["P"]) + 1), hasil_manual["P"], marker="o", color=WARNA[0])
    ax[1].set_title("Fungsi objektif P turun tiap iterasi")
    ax[1].set_xticks(range(1, len(hasil_manual["P"]) + 1))
    ax[1].set_xlabel("iterasi t")
    ax[1].set_ylabel("P_t")
    simpan(fig, "fcm_01_contoh_manual.png")

    # ---- Data 38 wilayah ----
    X, asal = buat_data_wilayah()
    nama = [f"W{i+1:02d}" for i in range(len(X))]
    Z = (X - X.mean(0)) / X.std(0)                 # standarisasi z-score
    print(f"Data: {len(X)} kab/kota x {len(INDIKATOR)} indikator kesejahteraan (distandarisasi z-score)")

    daftar_c = list(range(3, 11))                  # jurnal menguji c = 3 sampai 10
    hasil_c = {c: fcm(Z, c, seed=1) for c in daftar_c}
    nilai_pci = {c: pci(h["U"]) for c, h in hasil_c.items()}
    for c in daftar_c:
        print(f"   c = {c:2d}: PCI = {nilai_pci[c]:.4f}  (iterasi {hasil_c[c]['iterasi']})")
    c_terbaik = max(nilai_pci, key=nilai_pci.get)
    print(f"-> c terbaik (PCI terbesar) = {c_terbaik}  (jurnal: c = 3, PCI 0,531075)")

    h = hasil_c[3]
    Uc = h["U"]
    Vc = h["V"] * X.std(0) + X.mean(0)              # pusat klaster dalam satuan asli
    urut = np.argsort(-Vc[:, 1])                    # urut menurut IPM: tinggi -> rendah
    nama_kl = ["Sejahtera tinggi", "Sejahtera sedang", "Sejahtera rendah"]
    Uc = Uc[:, urut]
    Vc = Vc[urut]
    label = Uc.argmax(1)
    print("\nHasil FCM c = 3:")
    for k in range(3):
        anggota = [nama[i] for i in np.where(label == k)[0]]
        print(f"   {nama_kl[k]:<17}: {len(anggota):2d} wilayah | pusat: " +
              ", ".join(f"{INDIKATOR[j].split(' (')[0]}={Vc[k,j]:.1f}" for j in range(len(INDIKATOR))))
    ragu = np.where(Uc.max(1) < 0.6)[0]
    print(f"   Wilayah 'perbatasan' (keanggotaan maks < 0,6): {[nama[i] for i in ragu]}")

    # ---- Grafik 2: PCI vs c ----
    fig, ax = plt.subplots(figsize=(7, 3.8))
    ax.plot(daftar_c, [nilai_pci[c] for c in daftar_c], marker="o", color=WARNA[0])
    ax.scatter([c_terbaik], [nilai_pci[c_terbaik]], s=130, facecolor="none", edgecolor=WARNA[7],
               linewidth=2, zorder=5)
    ax.annotate(f"terbesar di c = {c_terbaik}", (c_terbaik, nilai_pci[c_terbaik]), xytext=(12, -4),
                textcoords="offset points", fontsize=9)
    ax.set_xlabel("jumlah klaster c")
    ax.set_ylabel("PCI")
    ax.set_title("Memilih jumlah klaster dengan Partition Coefficient Index")
    simpan(fig, "fcm_02_pci_vs_c.png", CATATAN_SIMULASI)

    # ---- Grafik 3: konvergensi ----
    fig, ax = plt.subplots(figsize=(7, 3.8))
    ax.plot(range(1, len(h["P"]) + 1), h["P"], marker="o", ms=3, color=WARNA[0])
    ax.set_xlabel("iterasi t")
    ax.set_ylabel("fungsi objektif P_t")
    ax.set_title(f"Konvergensi FCM (c = 3): berhenti di iterasi {h['iterasi']}")
    simpan(fig, "fcm_03_konvergensi.png", CATATAN_SIMULASI)

    # ---- Grafik 4: heatmap keanggotaan ----
    urutan = np.lexsort((-Uc.max(1), label))
    fig, ax = plt.subplots(figsize=(5.2, 9))
    im = ax.imshow(Uc[urutan], cmap="Blues", vmin=0, vmax=1, aspect="auto")
    ax.set_yticks(range(len(urutan)))
    ax.set_yticklabels([nama[i] for i in urutan], fontsize=7)
    ax.set_xticks(range(3))
    ax.set_xticklabels([n.replace(" ", "\n") for n in nama_kl], fontsize=8)
    ax.grid(False)
    for r, i in enumerate(urutan):
        for k in range(3):
            if Uc[i, k] >= 0.15:
                ax.text(k, r, f"{Uc[i,k]:.2f}", ha="center", va="center", fontsize=6.5,
                        color="white" if Uc[i, k] > 0.6 else "#191919")
    fig.colorbar(im, ax=ax, shrink=0.6, label="derajat keanggotaan u")
    ax.set_title("Matriks keanggotaan fuzzy (38 wilayah)")
    simpan(fig, "fcm_04_matriks_keanggotaan.png", CATATAN_SIMULASI)

    # ---- Grafik 5: profil pusat klaster ----
    Zc = (Vc - X.mean(0)) / X.std(0)
    fig, ax = plt.subplots(figsize=(9, 3.2))
    im = ax.imshow(Zc, cmap="RdBu_r", vmin=-2, vmax=2, aspect="auto")
    ax.set_yticks(range(3))
    ax.set_yticklabels(nama_kl)
    ax.set_xticks(range(len(INDIKATOR)))
    ax.set_xticklabels(LABEL_PENDEK, fontsize=8)
    ax.grid(False)
    for k in range(3):
        for j in range(len(INDIKATOR)):
            ax.text(j, k, f"{Vc[k,j]:.1f}", ha="center", va="center", fontsize=9,
                    color="white" if abs(Zc[k, j]) > 1.2 else "#191919")
    fig.colorbar(im, ax=ax, label="z-score pusat (biru = di bawah rata-rata)")
    ax.set_title("Profil pusat klaster (angka = nilai asli indikator)")
    simpan(fig, "fcm_05_profil_klaster.png", CATATAN_SIMULASI)

    # ---- Grafik 6: peta 2D (PCA) ----
    Zc0 = Z - Z.mean(0)
    _, _, Vt = np.linalg.svd(Zc0, full_matrices=False)
    P2 = Zc0 @ Vt[:2].T
    fig, ax = plt.subplots(figsize=(7.5, 5.2))
    for k in range(3):
        idx = label == k
        ax.scatter(P2[idx, 0], P2[idx, 1], s=40 + 160 * Uc[idx, k], color=WARNA[k], alpha=0.85,
                   edgecolor="white", linewidth=1.5, label=nama_kl[k])
    for i in ragu:
        ax.scatter(P2[i, 0], P2[i, 1], s=320, facecolor="none", edgecolor="#191919", linewidth=1.2)
        ax.annotate(f"{nama[i]} (u maks {Uc[i].max():.2f})", (P2[i, 0], P2[i, 1]), xytext=(8, 8),
                    textcoords="offset points", fontsize=8)
    ax.set_xlabel("komponen utama 1")
    ax.set_ylabel("komponen utama 2")
    ax.set_title("Ukuran titik = derajat keanggotaan; lingkaran = wilayah perbatasan")
    ax.legend(loc="best", fontsize=8)
    simpan(fig, "fcm_06_peta_klaster.png", CATATAN_SIMULASI)

    print("\nKesimpulan: FCM tidak memaksa wilayah masuk satu klaster saja. Wilayah 'perbatasan'")
    print("terlihat dari derajat keanggotaannya, sehingga kebijakan bisa lebih hati-hati.")


def main():
    hasil = bagian_a()
    bagian_b(*hasil)


if __name__ == "__main__":
    main()
    if matplotlib.get_backend().lower() not in ("agg", "pdf", "svg", "ps", "cairo", "template"):
        plt.show()
