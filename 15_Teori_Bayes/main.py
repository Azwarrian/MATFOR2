# -*- coding: utf-8 -*-
"""
=====================================================================
 UAS MATEMATIKA INFORMATIKA II
 15. TEORI BAYES  (di daftar tugas tertulis "Teori Bayer")
---------------------------------------------------------------------
 Jurnal : Agustin, Y. H., Nuraeni, F., & Putri, A. D. (2024). Implementation
          of Bayes Theorem Algorithm for Web-Based Expert Systems for
          Diagnosis of Human Skin Diseases. Jurnal Teknik Informatika
          (JUTIF), 5(1), 191-199.
 Link   : https://jutif.if.unsoed.ac.id/index.php/jurnal/article/view/1363
 DOI    : https://doi.org/10.52436/1.jutif.2024.5.1.1363
---------------------------------------------------------------------
 Teorema Bayes:
     P(H|E) = P(E|H) x P(H) / P(E),   P(E) = SUM_k P(E|H_k) x P(H_k)
 Prosedur nilai Bayes pada sistem pakar (seperti di jurnal), untuk satu
 penyakit dengan gejala terpilih bernilai P(E|H_i) dari pakar:
     1. jumlahkan nilai gejala                 S = SUM P(E|H_i)
     2. P(H_i) = P(E|H_i) / S
     3. P(E)   = SUM P(H_i) x P(E|H_i)
     4. P(H_i|E) = P(E|H_i) x P(H_i) / P(E)
     5. nilai Bayes = SUM P(E|H_i) x P(H_i|E)
 Studi kasus memakai Teorema Bayes untuk memberi peringkat penyakit
 (asumsi gejala saling bebas / naive Bayes):
     P(penyakit | gejala) ~ P(penyakit) x PROD P(gejala | penyakit)
---------------------------------------------------------------------
 BAGIAN A - contoh hitungan (angka SAMA dengan perhitungan_manual.md)
 BAGIAN B - sistem pakar 14 penyakit x 26 gejala (basis pengetahuan SIMULASI)
 PERINGATAN: program ini hanya latihan matematika, BUKAN alat diagnosis medis.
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
CATATAN_SIMULASI = ("Catatan: basis pengetahuan dan pasien adalah data SIMULASI berkode P01-P14 / G01-G26, "
                    "bukan data jurnal dan bukan alat diagnosis medis.")
EPS = 0.04            # peluang gejala muncul walau bukan gejala penyakit tersebut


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


def nilai_bayes_jurnal(nilai, nama=None, cetak=False):
    """Prosedur 5 langkah nilai Bayes (sistem pakar) untuk satu penyakit."""
    e = np.asarray(nilai, float)
    S = e.sum()
    ph = e / S
    pe = float((ph * e).sum())
    phe = e * ph / pe
    hasil = float((e * phe).sum())
    if cetak:
        nama = nama or [f"H{i+1}" for i in range(len(e))]
        print(f"   1) S = " + " + ".join(f"{v}" for v in e) + f" = {S:.4f}")
        for n_, v, p in zip(nama, e, ph):
            print(f"   2) P({n_}) = {v} / {S:.4f} = {p:.6f}")
        print("   3) P(E) = " + " + ".join(f"{p:.6f} x {v}" for p, v in zip(ph, e)) + f" = {pe:.6f}")
        for n_, v, p, q in zip(nama, e, ph, phe):
            print(f"   4) P({n_}|E) = {v} x {p:.6f} / {pe:.6f} = {q:.6f}")
        print("   5) nilai Bayes = " + " + ".join(f"{v} x {q:.6f}" for v, q in zip(e, phe))
              + f" = {hasil:.6f}  ({hasil*100:.2f}%)")
    return hasil, ph, phe


# ------------------------------------------------------------------
# BAGIAN A
# ------------------------------------------------------------------
def bagian_a():
    garis("BAGIAN A - CONTOH HITUNGAN (cocokkan dengan perhitungan_manual.md)")
    print("(1) Prosedur nilai Bayes seperti jurnal: pasien memilih gejala G04 (0.9) dan G12 (0.7)")
    nb, ph, phe = nilai_bayes_jurnal([0.9, 0.7], ["G04", "G12"], cetak=True)

    print("\n(2) Teorema Bayes klasik: 3 penyakit, pasien punya gejala G1 dan G2")
    prior = np.array([0.5, 0.3, 0.2])
    pg1 = np.array([0.8, 0.3, 0.6])
    pg2 = np.array([0.7, 0.9, 0.2])
    gabung = prior * pg1 * pg2
    PE = gabung.sum()
    post = gabung / PE
    for i in range(3):
        print(f"   P(P{i+1}) x P(G1|P{i+1}) x P(G2|P{i+1}) = {prior[i]} x {pg1[i]} x {pg2[i]} = {gabung[i]:.6f}")
    print(f"   P(E) = " + " + ".join(f"{g:.6f}" for g in gabung) + f" = {PE:.6f}")
    for i in range(3):
        print(f"   P(P{i+1}|G1,G2) = {gabung[i]:.6f} / {PE:.6f} = {post[i]:.6f}")
    print(f"   -> paling mungkin P1 ({post[0]*100:.2f}%)")
    print("\n   Pembaruan bertahap (hanya G1 dulu):")
    g1 = prior * pg1
    print(f"   P(G1) = " + " + ".join(f"{a} x {b}" for a, b in zip(prior, pg1)) + f" = {g1.sum():.6f}")
    post1 = g1 / g1.sum()
    print("   P(P|G1) = " + ", ".join(f"{v:.6f}" for v in post1))
    g12 = post1 * pg2
    post12 = g12 / g12.sum()
    print("   lalu G2: P(P|G1,G2) = " + ", ".join(f"{v:.6f}" for v in post12) + "  (sama dengan di atas)")
    return dict(nb=nb, ph=ph, phe=phe, prior=prior, post1=post1, post=post)


# ------------------------------------------------------------------
# BAGIAN B
# ------------------------------------------------------------------
def basis_pengetahuan(seed=0, nD=14, nG=26):
    rng = np.random.default_rng(seed)
    P = np.zeros((nD, nG))
    for d in range(nD):
        k = rng.integers(3, 7)
        gs = rng.choice(nG, size=k, replace=False)
        P[d, gs] = rng.choice(np.round(np.arange(0.4, 1.0, 0.1), 1), size=k)
    return P


def pasien(rng, P, d):
    prob = np.where(P[d] > 0, P[d], EPS)
    g = (rng.random(P.shape[1]) < prob).astype(int)
    if g.sum() == 0:
        g[np.argmax(P[d])] = 1
    return g


def log_posterior(P, g, prior):
    Q = np.where(P > 0, P, EPS)
    lp = np.log(prior) + np.log(Q) @ g + np.log(1 - Q) @ (1 - g)
    return lp


def posterior(P, g, prior):
    lp = log_posterior(P, g, prior)
    w = np.exp(lp - lp.max())
    return w / w.sum()


def bagian_b(hasil_a):
    garis("BAGIAN B - STUDI KASUS: SISTEM PAKAR 14 PENYAKIT x 26 GEJALA (DATA SIMULASI)")
    P = basis_pengetahuan()
    nD, nG = P.shape
    prior = np.full(nD, 1 / nD)
    kode_p = [f"P{i+1:02d}" for i in range(nD)]
    kode_g = [f"G{j+1:02d}" for j in range(nG)]
    print(f"Basis pengetahuan: {nD} penyakit, {nG} gejala, {int((P > 0).sum())} aturan gejala-penyakit")

    # ---- uji 30 kasus seperti jurnal ----
    rng = np.random.default_rng(30)
    benar_bayes = benar_cocok = 0
    for i in range(30):
        d = int(rng.integers(nD))
        g = pasien(rng, P, d)
        post = posterior(P, g, prior)
        tebak = int(np.argmax(post))
        cocok = [(P[k][g == 1] > 0).sum() for k in range(nD)]
        benar_bayes += int(tebak == d)
        benar_cocok += int(int(np.argmax(cocok)) == d)
    print(f"Uji 30 kasus: Teorema Bayes benar {benar_bayes}/30 = {benar_bayes/30*100:.1f}%  "
          f"| hitung gejala cocok {benar_cocok}/30 = {benar_cocok/30*100:.1f}%  (jurnal: 25/30 = 83,3%)")

    # ---- uji 2000 kasus untuk kurva ----
    rng = np.random.default_rng(31)
    catat = []
    bingung = np.zeros((nD, nD), int)
    for _ in range(2000):
        d = int(rng.integers(nD))
        g = pasien(rng, P, d)
        post = posterior(P, g, prior)
        tb = int(np.argmax(post))
        cocok = np.array([(P[k][g == 1] > 0).sum() for k in range(nD)])
        tc = int(np.argmax(cocok))
        catat.append((g.sum(), tb == d, tc == d, post.max()))
        bingung[d, tb] += 1
    catat = np.array(catat, float)
    akurasi_b = catat[:, 1].mean()
    akurasi_c = catat[:, 2].mean()
    print(f"Uji 2000 kasus: Teorema Bayes {akurasi_b*100:.1f}% | hitung gejala cocok {akurasi_c*100:.1f}%")
    kelompok = [(1, 2), (3, 3), (4, 4), (5, 5), (6, 30)]
    label_k = ["1–2", "3", "4", "5", "≥6"]
    acc_k = []
    for (a, b) in kelompok:
        msk = (catat[:, 0] >= a) & (catat[:, 0] <= b)
        acc_k.append((catat[msk, 1].mean(), catat[msk, 2].mean(), msk.sum()))
        print(f"   {a}-{b} gejala dilaporkan: Bayes {catat[msk,1].mean()*100:5.1f}%  "
              f"cocok {catat[msk,2].mean()*100:5.1f}%  (n = {msk.sum()})")
    yakin = catat[:, 3]
    benar = catat[:, 1].astype(bool)
    print(f"Rata-rata P(penyakit|gejala) tertinggi: saat benar {yakin[benar].mean():.3f}, "
          f"saat salah {yakin[~benar].mean():.3f}")

    # ---- satu pasien contoh: pembaruan bertahap ----
    rng = np.random.default_rng(7)
    d_contoh = 4
    while True:
        g = pasien(rng, P, d_contoh)
        if g.sum() >= 4 and np.argmax(posterior(P, g, prior)) == d_contoh:
            break
    urut_gejala = list(np.where(g == 1)[0])
    jejak = [prior.copy()]
    g_parsial = np.zeros(nG, int)
    for j in urut_gejala:
        g_parsial[j] = 1
        jejak.append(posterior(P, g_parsial, prior))
    jejak = np.array(jejak)
    akhir = jejak[-1]
    teratas = list(np.argsort(-akhir)[:4])
    gej_d = np.where((g == 1) & (P[d_contoh] > 0))[0]
    nb_contoh = nilai_bayes_jurnal(P[d_contoh, gej_d])[0]
    print(f"Pasien contoh (penyakit sebenarnya {kode_p[d_contoh]}), gejala: "
          f"{[kode_g[j] for j in urut_gejala]}")
    print(f"   P(penyakit|gejala) teratas: " +
          ", ".join(f"{kode_p[k]} {akhir[k]*100:.1f}%" for k in teratas))
    print(f"   nilai Bayes cara jurnal untuk {kode_p[d_contoh]} (gejala "
          f"{[kode_g[j] for j in gej_d]} = {[float(v) for v in P[d_contoh, gej_d]]}) = {nb_contoh:.4f}")

    # ---------------- Grafik 1: contoh manual ----------------
    fig, ax = plt.subplots(1, 2, figsize=(13, 4.4))
    x = np.arange(2)
    ax[0].bar(x - 0.27, [0.9, 0.7], width=0.26, color=ABU, label="P(E|Hᵢ) nilai pakar")
    ax[0].bar(x, hasil_a["ph"], width=0.26, color=WARNA[3], label="P(Hᵢ)")
    ax[0].bar(x + 0.27, hasil_a["phe"], width=0.26, color=WARNA[0], label="P(Hᵢ|E)")
    for xx, vals in zip(x, zip([0.9, 0.7], hasil_a["ph"], hasil_a["phe"])):
        for off, v in zip([-0.27, 0, 0.27], vals):
            ax[0].text(xx + off, v + 0.02, f"{v:.4f}", ha="center", fontsize=8)
    ax[0].axhline(hasil_a["nb"], color=WARNA[1], lw=1.5, ls="--")
    ax[0].text(1.45, hasil_a["nb"] + 0.02, f"nilai Bayes = {hasil_a['nb']:.4f}", color="#191919",
               fontsize=9, ha="right")
    ax[0].set_xticks(x, ["G04", "G12"])
    ax[0].set_ylim(0, 1.08)
    ax[0].legend(fontsize=8, loc="upper center", bbox_to_anchor=(0.5, -0.1), ncol=3)
    ax[0].set_title("(1) Prosedur jurnal: 2 gejala")
    ax[0].grid(axis="x", visible=False)
    nama3 = ["P1", "P2", "P3"]
    for k, (vals, lbl, c) in enumerate([(hasil_a["prior"], "prior P(P)", ABU),
                                         (hasil_a["post1"], "setelah G1", WARNA[3]),
                                         (hasil_a["post"], "setelah G1 & G2", WARNA[0])]):
        xs = np.arange(3) + (k - 1) * 0.27
        ax[1].bar(xs, vals, width=0.26, color=c, label=lbl)
        for xx, v in zip(xs, vals):
            ax[1].text(xx, v + 0.015, f"{v:.3f}", ha="center", fontsize=8)
    ax[1].set_xticks(range(3), nama3)
    ax[1].set_ylim(0, 0.85)
    ax[1].legend(fontsize=8, loc="upper right")
    ax[1].set_title("(2) Teorema Bayes: keyakinan diperbarui oleh gejala")
    ax[1].set_ylabel("peluang")
    ax[1].grid(axis="x", visible=False)
    fig.tight_layout()
    simpan(fig, "bayes_01_contoh_manual.png")
    plt.close(fig)

    # ---------------- Grafik 2: basis pengetahuan ----------------
    fig, ax = plt.subplots(figsize=(13, 5))
    Pm = np.where(P > 0, P, np.nan)
    im = ax.imshow(Pm, cmap="Blues", vmin=0, vmax=1, aspect="auto")
    for i in range(nD):
        for j in range(nG):
            if P[i, j] > 0:
                ax.text(j, i, f"{P[i, j]:.1f}", ha="center", va="center", fontsize=7,
                        color="white" if P[i, j] > 0.65 else "#191919")
    ax.set_xticks(range(nG), kode_g, fontsize=7, rotation=90)
    ax.set_yticks(range(nD), kode_p, fontsize=8)
    ax.grid(False)
    fig.colorbar(im, ax=ax, fraction=0.025, pad=0.01, label="P(gejala | penyakit) dari pakar")
    ax.set_title("Basis pengetahuan: nilai peluang gejala untuk tiap penyakit (kosong = bukan gejalanya)")
    fig.tight_layout()
    simpan(fig, "bayes_02_basis_pengetahuan.png", CATATAN_SIMULASI)
    plt.close(fig)

    # ---------------- Grafik 3: pembaruan posterior ----------------
    fig, ax = plt.subplots(figsize=(10, 4.6))
    langkah = ["awal"] + [f"+{kode_g[j]}" for j in urut_gejala]
    for w_i, k in enumerate(teratas):
        ax.plot(range(len(langkah)), jejak[:, k], marker="o", color=WARNA[w_i],
                label=kode_p[k] + (" (sebenarnya)" if k == d_contoh else ""))
    lain = [k for k in range(nD) if k not in teratas]
    ax.plot(range(len(langkah)), jejak[:, lain].sum(axis=1), marker="o", color=ABU, label="10 penyakit lain")
    ax.set_xticks(range(len(langkah)), langkah)
    ax.set_ylabel("P(penyakit | gejala sejauh ini)")
    ax.set_xlabel("gejala yang dilaporkan pasien, satu per satu")
    ax.set_ylim(0, 1.05)
    ax.legend(fontsize=8, loc="center right")
    ax.set_title("Setiap gejala baru memperbarui peluang dengan Teorema Bayes")
    fig.tight_layout()
    simpan(fig, "bayes_03_pembaruan_posterior.png", CATATAN_SIMULASI)
    plt.close(fig)

    # ---------------- Grafik 4: akurasi ----------------
    fig, ax = plt.subplots(1, 2, figsize=(13, 4.4), gridspec_kw={"width_ratios": [1.4, 1]})
    xs = np.arange(len(label_k))
    ax[0].bar(xs - 0.2, [a[1] * 100 for a in acc_k], width=0.38, color=ABU, label="hitung gejala cocok")
    ax[0].bar(xs + 0.2, [a[0] * 100 for a in acc_k], width=0.38, color=WARNA[0], label="Teorema Bayes")
    for xx, a in zip(xs, acc_k):
        ax[0].text(xx + 0.2, a[0] * 100 + 1, f"{a[0]*100:.0f}%", ha="center", fontsize=8)
        ax[0].text(xx - 0.2, a[1] * 100 + 1, f"{a[1]*100:.0f}%", ha="center", fontsize=8)
    ax[0].set_xticks(xs, label_k)
    ax[0].set_xlabel("jumlah gejala yang dilaporkan")
    ax[0].set_ylabel("akurasi diagnosis (%)")
    ax[0].set_ylim(0, 110)
    ax[0].legend(loc="upper left", fontsize=8)
    ax[0].set_title("Makin banyak gejala, makin tepat (2000 pasien simulasi)")
    ax[0].grid(axis="x", visible=False)
    bins = np.linspace(0, 1, 21)
    ax[1].hist(yakin[benar], bins=bins, color=WARNA[0], alpha=0.85, label=f"diagnosis benar (n = {benar.sum()})",
               density=True)
    ax[1].hist(yakin[~benar], bins=bins, color=WARNA[1], alpha=0.75, label=f"diagnosis salah (n = {(~benar).sum()})",
               density=True)
    ax[1].set_xlabel("peluang tertinggi P(penyakit | gejala)")
    ax[1].set_ylabel("kepadatan")
    ax[1].legend(fontsize=8, loc="upper left")
    ax[1].set_title("Peluang Bayes = tingkat keyakinan sistem")
    fig.tight_layout()
    simpan(fig, "bayes_04_akurasi.png", CATATAN_SIMULASI)
    plt.close(fig)

    # ---------------- Grafik 5: matriks kebingungan ----------------
    fig, ax = plt.subplots(figsize=(7.5, 6.3))
    persen = bingung / bingung.sum(axis=1, keepdims=True) * 100
    im = ax.imshow(persen, cmap="Blues", vmin=0, vmax=100)
    for i in range(nD):
        for j in range(nD):
            if persen[i, j] >= 1:
                ax.text(j, i, f"{persen[i, j]:.0f}", ha="center", va="center", fontsize=7,
                        color="white" if persen[i, j] > 55 else "#191919")
    ax.set_xticks(range(nD), kode_p, rotation=90, fontsize=8)
    ax.set_yticks(range(nD), kode_p, fontsize=8)
    ax.set_xlabel("hasil sistem (Teorema Bayes)")
    ax.set_ylabel("penyakit sebenarnya")
    ax.grid(False)
    fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04, label="% kasus per baris")
    ax.set_title(f"Matriks kebingungan, akurasi {akurasi_b*100:.1f}%")
    fig.tight_layout()
    simpan(fig, "bayes_05_matriks_kebingungan.png", CATATAN_SIMULASI)
    plt.close(fig)

    print("\nKesimpulan: Teorema Bayes menggabungkan peluang awal dengan peluang gejala dari pakar,")
    print("sehingga sistem pakar dapat memberi peringkat penyakit yang paling mungkin dari gejala pasien.")


def main():
    hasil = bagian_a()
    bagian_b(hasil)


if __name__ == "__main__":
    main()
    if matplotlib.get_backend().lower() not in ("agg", "pdf", "svg", "ps", "cairo", "template"):
        plt.show()
