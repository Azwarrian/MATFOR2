# -*- coding: utf-8 -*-
"""
=====================================================================
 UAS MATEMATIKA INFORMATIKA II
 16. TEORI MARKOV  (rantai Markov perpindahan merek platform streaming)
---------------------------------------------------------------------
 Jurnal : Permatasari, D. R., & Tarigan, A. I. (2024). Penerapan Rantai
          Markov untuk Menganalisis Perilaku Perpindahan Merek Platform
          Streaming Online. Jurnal SainTek, 1(1), 1-12.
 Link   : https://jurnal.ut.ac.id/index.php/saintek/article/view/10038
 DOI    : https://doi.org/10.33830/saintek.v1i1.10038.2024
---------------------------------------------------------------------
 Rumus:
   Matriks transisi P, P[i][j] = peluang pelanggan merek i pada periode
   berikutnya memakai merek j (setiap baris berjumlah 1).
   Pangsa pasar periode berikutnya : pi(t+1) = pi(t) x P   (vektor baris)
   Setelah n periode               : pi(n) = pi(0) x P^n
   Steady state (keseimbangan)     : pi = pi x P  dan  SUM pi = 1
     -> pi adalah vektor eigen kiri P untuk nilai eigen 1
---------------------------------------------------------------------
 BAGIAN A - contoh 3 merek (angka SAMA dengan perhitungan_manual.md)
 BAGIAN B - 8 merek, 36 periode (matriks transisi SIMULASI) + grafik
 Cara menjalankan : python main.py      (butuh numpy, matplotlib)
=====================================================================
"""
import os
import sys

import numpy as np
import matplotlib
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch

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
CATATAN_SIMULASI = ("Catatan: pangsa awal dan matriks transisi adalah SIMULASI (dibuat agar steady state sama "
                    "dengan hasil jurnal), bukan data survei 200 responden.")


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


def steady_state(P):
    """Selesaikan pi (P - I) = 0 dengan syarat SUM pi = 1 (ganti satu persamaan)."""
    n = len(P)
    A = (P - np.eye(n)).T
    A[-1, :] = 1.0
    b = np.zeros(n)
    b[-1] = 1.0
    x = np.linalg.solve(A, b)
    x[np.abs(x) < 1e-12] = 0.0                     # buang -0.0 akibat pembulatan
    return x


def steady_state_eigen(P):
    nilai, vektor = np.linalg.eig(P.T)
    k = int(np.argmin(np.abs(nilai - 1)))
    v = np.real(vektor[:, k])
    v = v / v.sum()
    v[np.abs(v) < 1e-12] = 0.0
    return v, np.real(nilai)


# ------------------------------------------------------------------
# BAGIAN A
# ------------------------------------------------------------------
MEREK_A = ["Netflix", "Disney+", "Lainnya"]
P_A = np.array([[0.8, 0.1, 0.1],
                [0.2, 0.7, 0.1],
                [0.1, 0.2, 0.7]])
PI0_A = np.array([0.4, 0.3, 0.3])


def bagian_a():
    garis("BAGIAN A - RANTAI MARKOV 3 MEREK (cocokkan dengan perhitungan_manual.md)")
    print("Matriks transisi P (baris = merek sekarang, kolom = merek periode berikutnya):")
    for nama, baris in zip(MEREK_A, P_A):
        print(f"   {nama:8s} " + "  ".join(f"{v:.1f}" for v in baris) + f"   (jumlah {baris.sum():.1f})")
    print(f"Pangsa awal pi(0) = {PI0_A}")
    pi = PI0_A.copy()
    riwayat = [pi]
    for t in range(1, 4):
        baru = pi @ P_A
        rinci = []
        for j in range(3):
            rinci.append(" + ".join(f"{pi[i]:.4f}x{P_A[i, j]:.1f}" for i in range(3)) + f" = {baru[j]:.4f}")
        print(f"pi({t}):")
        for nama, r in zip(MEREK_A, rinci):
            print(f"   {nama:8s}: {r}")
        pi = baru
        riwayat.append(pi)
    ss = steady_state(P_A)
    ss_e, nilai = steady_state_eigen(P_A)
    print("\nSteady state dari persamaan pi = pi P dan pi1 + pi2 + pi3 = 1:")
    print("   (i)  pi1 = 0.8 pi1 + 0.2 pi2 + 0.1 pi3  ->  2 pi1 = 2 pi2 + pi3")
    print("   (ii) pi2 = 0.1 pi1 + 0.7 pi2 + 0.2 pi3  ->  3 pi2 = pi1 + 2 pi3")
    print("   hasil: pi1 = 7/16, pi2 = 5/16, pi3 = 4/16")
    print(f"   = {ss[0]:.4f}, {ss[1]:.4f}, {ss[2]:.4f}")
    print(f"Cek metode eigen: nilai eigen P = {np.round(np.sort(nilai)[::-1], 4)}, vektor eigen kiri (lambda=1) "
          f"dinormalisasi = {np.round(ss_e, 4)}")
    print(f"Cek: pi x P = {np.round(ss @ P_A, 4)} (sama dengan pi)")
    pi = PI0_A.copy()
    for t in range(1, 60):
        pi = pi @ P_A
        if np.array_equal(np.round(pi, 4), np.round(ss, 4)):
            print(f"pi(t) dibulatkan 4 desimal sama dengan steady state mulai periode t = {t}")
            break
    return np.array(riwayat), ss


# ------------------------------------------------------------------
# BAGIAN B
# ------------------------------------------------------------------
MEREK = ["Netflix", "Disney+ Hotstar", "HBO GO", "Prime Video", "VIU", "WeTV", "Bioskop Online", "Lainnya"]
SS_JURNAL = np.array([0.266, 0.090, 0.000, 0.134, 0.072, 0.061, 0.110, 0.267])
PI0 = np.array([0.30, 0.15, 0.05, 0.12, 0.10, 0.08, 0.06, 0.14])          # simulasi
BETA = np.array([0.14, 0.30, 0.50, 0.20, 0.25, 0.30, 0.18, 0.14])         # peluang pindah tiap periode


def matriks_transisi():
    """P[i,j] = (1 - beta_i) [i = j] + beta_i q_j, dengan q_j ~ s_j beta_j -> steady state = s."""
    q = SS_JURNAL * BETA / (SS_JURNAL * BETA).sum()
    return np.diag(1 - BETA) + np.outer(BETA, q)


def gambar_diagram(ax, P, nama, warna):
    pos = {0: (0.0, 1.0), 1: (-1.0, -0.6), 2: (1.0, -0.6)}
    r = 0.33
    for i, (x, y) in pos.items():
        ax.add_patch(Circle((x, y), r, fc="white", ec=warna[i], lw=2, zorder=3))
        ax.text(x, y, nama[i], ha="center", va="center", fontsize=9, fontweight="bold", zorder=4)
        arah = np.array([x, y]) / (np.hypot(x, y) + 1e-9)
        lx, ly = x + arah[0] * (r + 0.28), y + arah[1] * (r + 0.28)
        ax.add_patch(FancyArrowPatch((x + arah[0] * r * 0.6 - arah[1] * 0.2, y + arah[1] * r * 0.6 + arah[0] * 0.2),
                                     (x + arah[0] * r * 0.6 + arah[1] * 0.2, y + arah[1] * r * 0.6 - arah[0] * 0.2),
                                     connectionstyle="arc3,rad=-1.8", arrowstyle="-|>", mutation_scale=10,
                                     color=warna[i], lw=1.2, zorder=2))
        ax.text(lx + arah[0] * 0.12, ly + arah[1] * 0.12, f"{P[i, i]:.1f}", ha="center", va="center",
                fontsize=9, color="#191919")
    for i in range(3):
        for j in range(3):
            if i == j:
                continue
            (x1, y1), (x2, y2) = pos[i], pos[j]
            d = np.hypot(x2 - x1, y2 - y1)
            ux, uy = (x2 - x1) / d, (y2 - y1) / d
            a = FancyArrowPatch((x1 + ux * r, y1 + uy * r), (x2 - ux * r, y2 - uy * r),
                                connectionstyle="arc3,rad=0.18", arrowstyle="-|>", mutation_scale=12,
                                color=warna[i], lw=1.2, zorder=2)
            ax.add_patch(a)
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            nx, ny = uy, -ux
            ax.text(mx + nx * 0.2, my + ny * 0.2, f"{P[i, j]:.1f}", ha="center", va="center", fontsize=9,
                    color="#191919", bbox=dict(boxstyle="round,pad=0.1", fc="white", ec="none"))
    ax.set_xlim(-1.9, 1.9)
    ax.set_ylim(-1.45, 1.9)
    ax.set_aspect("equal")
    ax.axis("off")


def bagian_b(riwayat_a, ss_a):
    garis("BAGIAN B - STUDI KASUS: 8 PLATFORM STREAMING, 36 PERIODE (DATA SIMULASI)")
    P = matriks_transisi()
    print("Matriks transisi (simulasi), baris = merek sekarang:")
    print("   " + " ".join(f"{m[:7]:>8s}" for m in MEREK))
    for nama, baris in zip(MEREK, P):
        print(f"   " + " ".join(f"{v:8.4f}" for v in baris) + f"   <- {nama} (jumlah {baris.sum():.4f})")
    jejak = [PI0]
    pi = PI0.copy()
    periode_ss = None
    for t in range(1, 37):
        pi = pi @ P
        jejak.append(pi)
        if periode_ss is None and np.array_equal(np.round(pi, 3), np.round(SS_JURNAL, 3)):
            periode_ss = t
    jejak = np.array(jejak)
    ss = steady_state(P)
    ss_e, nilai = steady_state_eigen(P)
    print(f"\nSteady state (sistem persamaan): " + ", ".join(f"{m} {v*100:.1f}%" for m, v in zip(MEREK, ss)))
    print(f"Steady state (vektor eigen)     : " + ", ".join(f"{v*100:.1f}%" for v in ss_e))
    print(f"Pangsa periode 36               : " + ", ".join(f"{v*100:.1f}%" for v in jejak[-1]))
    print(f"Steady state tercapai (pangsa dibulatkan 3 desimal = steady state) pada periode {periode_ss} "
          f"(jurnal: periode 34)")
    lam = np.sort(np.abs(nilai))[::-1]
    print(f"Nilai eigen terbesar kedua |lambda2| = {lam[1]:.4f} -> selisih mengecil kira-kira {lam[1]:.4f}^t")

    # ---------------- Grafik 1: contoh manual ----------------
    fig, ax = plt.subplots(1, 2, figsize=(13, 5.2), gridspec_kw={"width_ratios": [1.1, 1.2]})
    gambar_diagram(ax[0], P_A, MEREK_A, WARNA)
    ax[0].set_title("Diagram transisi 3 merek")
    label = ["pi(0)", "pi(1)", "pi(2)", "pi(3)", "steady state"]
    data = np.vstack([riwayat_a, ss_a])
    xs = np.arange(len(label))
    for j in range(3):
        ax[1].bar(xs + (j - 1) * 0.26, data[:, j], width=0.25, color=WARNA[j], label=MEREK_A[j])
        for xx, v in zip(xs + (j - 1) * 0.26, data[:, j]):
            ax[1].text(xx, v + 0.008, f"{v:.3f}", ha="center", fontsize=7.5)
    ax[1].set_xticks(xs, ["π(0)", "π(1)", "π(2)", "π(3)", "steady\nstate"])
    ax[1].set_ylabel("pangsa pasar")
    ax[1].set_ylim(0, 0.55)
    ax[1].legend(ncol=3, loc="upper left", fontsize=8)
    ax[1].set_title("π(t+1) = π(t)·P menuju (7/16, 5/16, 4/16)")
    ax[1].grid(axis="x", visible=False)
    fig.tight_layout()
    simpan(fig, "markov_01_contoh_manual.png")
    plt.close(fig)

    # ---------------- Grafik 2: matriks transisi ----------------
    fig, ax = plt.subplots(figsize=(8.5, 6.6))
    im = ax.imshow(P, cmap="Blues", vmin=0, vmax=1)
    for i in range(8):
        for j in range(8):
            ax.text(j, i, f"{P[i, j]:.3f}", ha="center", va="center", fontsize=8,
                    color="white" if P[i, j] > 0.55 else "#191919")
    ax.set_xticks(range(8), MEREK, rotation=35, ha="right", fontsize=8)
    ax.set_yticks(range(8), MEREK, fontsize=8)
    ax.set_xlabel("merek periode berikutnya")
    ax.set_ylabel("merek sekarang")
    ax.grid(False)
    fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04, label="peluang transisi")
    ax.set_title("Matriks transisi: diagonal = peluang tetap setia")
    fig.tight_layout()
    simpan(fig, "markov_02_matriks_transisi.png", CATATAN_SIMULASI)
    plt.close(fig)

    # ---------------- Grafik 3: pangsa pasar 36 periode ----------------
    fig, ax = plt.subplots(figsize=(11.5, 5.2))
    t = np.arange(37)
    y_label = jejak[-1] * 100
    urut = np.argsort(y_label)
    posisi = y_label.copy()
    for a, b in zip(urut[:-1], urut[1:]):                 # geser label agar tidak bertumpuk
        if posisi[b] - posisi[a] < 1.3:
            posisi[b] = posisi[a] + 1.3
    for j, nama in enumerate(MEREK):
        ax.plot(t, jejak[:, j] * 100, color=WARNA[j], lw=1.8)
        ax.scatter([36.7], [posisi[j]], marker="s", s=28, color=WARNA[j], clip_on=False, zorder=4)
        ax.text(37.2, posisi[j], f"{nama} {jejak[-1, j]*100:.1f}%", fontsize=8, va="center",
                color="#191919")
    ax.axvline(periode_ss, color="#666666", lw=0.8, ls="--")
    ax.text(periode_ss - 0.4, 31, f"steady state\nperiode {periode_ss}", fontsize=8, color="#666666", ha="right")
    ax.set_xlim(0, 45)
    ax.set_xticks(range(0, 37, 4))
    ax.set_xlabel("periode")
    ax.set_ylabel("pangsa pasar (%)")
    ax.set_title("Prediksi pangsa pasar π(t) = π(0)·Pᵗ selama 36 periode")
    fig.tight_layout()
    simpan(fig, "markov_03_pangsa_pasar_36_periode.png", CATATAN_SIMULASI)
    plt.close(fig)

    # ---------------- Grafik 4: awal vs steady state ----------------
    fig, ax = plt.subplots(figsize=(11, 4.4))
    xs = np.arange(8)
    ax.bar(xs - 0.2, PI0 * 100, width=0.38, color=ABU, label="pangsa awal (simulasi)")
    ax.bar(xs + 0.2, ss * 100, width=0.38, color=WARNA[0], label="steady state program")
    ax.scatter(xs + 0.2, SS_JURNAL * 100, marker="_", s=400, color=WARNA[1], lw=2.5, zorder=4,
               label="steady state jurnal")
    for xx, v in zip(xs, ss):
        ax.text(xx + 0.2, v * 100 + 0.8, f"{v*100:.1f}", ha="center", fontsize=8)
    ax.set_xticks(xs, MEREK, fontsize=9)
    ax.set_ylabel("pangsa pasar (%)")
    ax.legend(fontsize=8, loc="upper center")
    ax.set_title("Jangka panjang: Netflix & 'Lainnya' memimpin, HBO GO ditinggalkan (0%)")
    ax.grid(axis="x", visible=False)
    fig.tight_layout()
    simpan(fig, "markov_04_awal_vs_steady_state.png", CATATAN_SIMULASI)
    plt.close(fig)

    # ---------------- Grafik 5: konvergensi ----------------
    fig, ax = plt.subplots(1, 2, figsize=(13, 4.4))
    selisih = np.abs(jejak - ss).max(axis=1)
    ax[0].plot(t, selisih, marker="o", ms=3, color=WARNA[0], label="max |π(t) − π*|")
    ax[0].plot(t, selisih[0] * lam[1] ** t, color=WARNA[1], ls="--", lw=1.5, label=f"{lam[1]:.2f}ᵗ (nilai eigen ke-2)")
    ax[0].axhline(0.0005, color="#999999", lw=0.8)
    ax[0].text(1, 0.0006, "0,0005 (pembulatan 3 desimal)", fontsize=8, color="#666666")
    ax[0].set_yscale("log")
    ax[0].set_xlabel("periode")
    ax[0].set_ylabel("selisih ke steady state (log)")
    ax[0].legend(fontsize=8)
    ax[0].set_title("Selisih mengecil secara geometris")
    rng = np.random.default_rng(3)
    for k in range(6):
        awal = rng.dirichlet(np.ones(8))
        pi = awal.copy()
        jalur = [pi[0]]
        for _ in range(36):
            pi = pi @ P
            jalur.append(pi[0])
        ax[1].plot(t, np.array(jalur) * 100, color=ABU, lw=1.5, label="6 pangsa awal acak" if k == 0 else None)
    ax[1].plot(t, jejak[:, 0] * 100, color=WARNA[0], lw=2, label="pangsa awal simulasi (30%)")
    ax[1].axhline(ss[0] * 100, color="#191919", lw=0.8, ls="--")
    ax[1].text(36, ss[0] * 100 + 1, f"{ss[0]*100:.1f}%", ha="right", fontsize=8)
    ax[1].set_xlabel("periode")
    ax[1].set_ylabel("pangsa Netflix (%)")
    ax[1].legend(fontsize=8)
    ax[1].set_title("Dari pangsa awal mana pun, hasil akhirnya sama")
    fig.tight_layout()
    simpan(fig, "markov_05_konvergensi.png", CATATAN_SIMULASI)
    plt.close(fig)

    print("\nKesimpulan: rantai Markov memprediksi pangsa pasar periode demi periode dan keseimbangan")
    print("jangka panjangnya (steady state), sehingga perusahaan tahu merek mana yang akan bertahan.")


def main():
    riwayat, ss = bagian_a()
    bagian_b(riwayat, ss)


if __name__ == "__main__":
    main()
    if matplotlib.get_backend().lower() not in ("agg", "pdf", "svg", "ps", "cairo", "template"):
        plt.show()
