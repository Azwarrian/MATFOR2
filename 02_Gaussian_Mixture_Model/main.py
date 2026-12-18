# -*- coding: utf-8 -*-
"""
=====================================================================
 UAS MATEMATIKA INFORMATIKA II
 02. GAUSSIAN MIXTURE MODEL (GMM) + ALGORITMA EM
---------------------------------------------------------------------
 Jurnal : Raditya, M. H., Indwiarti, & Rohmawati, A. A. (2022).
          House Prices Segmentation Using Gaussian Mixture Model-Based
          Clustering. Jurnal RESTI (Rekayasa Sistem dan Teknologi
          Informasi), 6(5), 866-871.
 Link   : https://jurnal.iaii.or.id/index.php/RESTI/article/view/4459
 DOI    : https://doi.org/10.29207/resti.v6i5.4459
---------------------------------------------------------------------
 Rumus inti:
   p(x)   = SUM_k pi_k * N(x | mu_k, Sigma_k)
   E-step : gamma_ik = pi_k N(x_i|mu_k,Sigma_k) / SUM_j pi_j N(x_i|mu_j,Sigma_j)
   M-step : N_k = SUM_i gamma_ik ;  mu_k = SUM_i gamma_ik x_i / N_k
            Sigma_k = SUM_i gamma_ik (x_i-mu_k)(x_i-mu_k)^T / N_k ;  pi_k = N_k / n
   Log-likelihood : ln L = SUM_i ln( SUM_k pi_k N(x_i | mu_k, Sigma_k) )
---------------------------------------------------------------------
 BAGIAN A - contoh kecil 1 dimensi (angka SAMA dengan perhitungan_manual.md)
 BAGIAN B - studi kasus segmentasi harga rumah (data simulasi) + grafik
 Cara menjalankan : python main.py      (butuh numpy, matplotlib)
=====================================================================
"""
import os
import sys

import numpy as np
import matplotlib
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse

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
CATATAN_SIMULASI = "Catatan: data rumah adalah data SIMULASI untuk ilustrasi, bukan data asli jurnal."


def simpan(fig, nama, catatan=None):
    """Simpan grafik ke folder grafik/. Catatan (bila ada) ditaruh di bawah semua elemen."""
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
# BAGIAN A : EM untuk GMM 1 dimensi
# ------------------------------------------------------------------
def normal_pdf(x, mu, s2):
    return np.exp(-(x - mu) ** 2 / (2 * s2)) / np.sqrt(2 * np.pi * s2)


def log_likelihood_1d(x, pi, mu, s2):
    campuran = sum(pi[k] * normal_pdf(x, mu[k], s2[k]) for k in range(len(pi)))
    return np.log(campuran).sum()


def em_satu_iterasi_1d(x, pi, mu, s2):
    N = np.stack([normal_pdf(x, mu[k], s2[k]) for k in range(len(pi))], axis=1)  # n x K
    piN = N * pi[None, :]
    gamma = piN / piN.sum(1, keepdims=True)
    Nk = gamma.sum(0)
    mu_baru = (gamma * x[:, None]).sum(0) / Nk
    s2_baru = (gamma * (x[:, None] - mu_baru[None, :]) ** 2).sum(0) / Nk
    pi_baru = Nk / len(x)
    return dict(N=N, piN=piN, gamma=gamma, Nk=Nk, mu=mu_baru, s2=s2_baru, pi=pi_baru)


def bagian_a():
    garis("BAGIAN A - CONTOH KECIL EM-GMM 1 DIMENSI (cocokkan dengan perhitungan_manual.md)")
    x = np.array([2, 3, 4, 6, 7, 9], dtype=float)
    mu = np.array([3.0, 7.0])
    s2 = np.array([2.0, 2.0])
    pi = np.array([0.5, 0.5])
    print(f"Data x = {x.tolist()}")
    print(f"Awal : mu = {mu.tolist()}, sigma^2 = {s2.tolist()}, pi = {pi.tolist()}")
    print(f"1/sqrt(2*pi*2) = {1/np.sqrt(4*np.pi):.6f}")
    LL0 = log_likelihood_1d(x, pi, mu, s2)

    h = em_satu_iterasi_1d(x, pi, mu, s2)
    print("\nE-step (iterasi ke-1):")
    print(f"{'i':>2} {'x':>3} | {'N(x|3,2)':>9} {'N(x|7,2)':>9} | {'pi*N1':>8} {'pi*N2':>8} {'jumlah':>8} | "
          f"{'gamma1':>7} {'gamma2':>7}")
    for i in range(len(x)):
        print(f"{i+1:>2} {x[i]:>3.0f} | {h['N'][i,0]:>9.6f} {h['N'][i,1]:>9.6f} | {h['piN'][i,0]:>8.6f} "
              f"{h['piN'][i,1]:>8.6f} {h['piN'][i].sum():>8.6f} | {h['gamma'][i,0]:>7.4f} {h['gamma'][i,1]:>7.4f}")
    print("\nM-step (iterasi ke-1):")
    sel = (x[:, None] - h["mu"][None, :]) ** 2
    print(f"{'i':>2} {'x':>3} | {'g1*x':>7} {'g2*x':>7} | {'g1*(x-mu1)^2':>13} {'g2*(x-mu2)^2':>13}")
    for i in range(len(x)):
        print(f"{i+1:>2} {x[i]:>3.0f} | {h['gamma'][i,0]*x[i]:>7.4f} {h['gamma'][i,1]*x[i]:>7.4f} | "
              f"{h['gamma'][i,0]*sel[i,0]:>13.4f} {h['gamma'][i,1]*sel[i,1]:>13.4f}")
    print(f"   N_k = SUM gamma          = [{h['Nk'][0]:.4f}, {h['Nk'][1]:.4f}]")
    print(f"   SUM gamma*x              = [{(h['gamma'][:,0]*x).sum():.4f}, {(h['gamma'][:,1]*x).sum():.4f}]")
    print(f"   mu baru                  = [{h['mu'][0]:.4f}, {h['mu'][1]:.4f}]")
    print(f"   SUM gamma*(x-mu_baru)^2  = [{(h['gamma'][:,0]*sel[:,0]).sum():.4f}, "
          f"{(h['gamma'][:,1]*sel[:,1]).sum():.4f}]")
    print(f"   sigma^2 baru             = [{h['s2'][0]:.4f}, {h['s2'][1]:.4f}]")
    print(f"   pi baru                  = [{h['pi'][0]:.4f}, {h['pi'][1]:.4f}]")
    LL1 = log_likelihood_1d(x, h["pi"], h["mu"], h["s2"])
    p_lama = sum(pi[k] * normal_pdf(x, mu[k], s2[k]) for k in range(2))
    p_baru = sum(h["pi"][k] * normal_pdf(x, h["mu"][k], h["s2"][k]) for k in range(2))
    print("\nSuku log-likelihood per data:")
    print(f"{'i':>2} {'x':>3} | {'p(x) lama':>9} {'ln p lama':>9} | {'p(x) baru':>9} {'ln p baru':>9}")
    for i in range(len(x)):
        print(f"{i+1:>2} {x[i]:>3.0f} | {p_lama[i]:>9.6f} {np.log(p_lama[i]):>9.4f} | "
              f"{p_baru[i]:>9.6f} {np.log(p_baru[i]):>9.4f}")
    print(f"\nLog-likelihood sebelum iterasi : ln L = {LL0:.4f}")
    print(f"Log-likelihood sesudah iterasi : ln L = {LL1:.4f}   (naik -> model makin cocok)")

    riwayat = [(pi, mu, s2, LL0), (h["pi"], h["mu"], h["s2"], LL1)]
    p_, m_, s_ = h["pi"], h["mu"], h["s2"]
    for it in range(2, 201):
        h2 = em_satu_iterasi_1d(x, p_, m_, s_)
        LL = log_likelihood_1d(x, h2["pi"], h2["mu"], h2["s2"])
        selisih = LL - riwayat[-1][3]
        p_, m_, s_ = h2["pi"], h2["mu"], h2["s2"]
        riwayat.append((p_, m_, s_, LL))
        if abs(selisih) < 1e-8:
            break
    print(f"\nKonvergen setelah {it} iterasi: mu = [{m_[0]:.4f}, {m_[1]:.4f}], "
          f"sigma^2 = [{s_[0]:.4f}, {s_[1]:.4f}], pi = [{p_[0]:.4f}, {p_[1]:.4f}], ln L = {LL:.4f}")
    return x, riwayat


# ------------------------------------------------------------------
# BAGIAN B : GMM multivariat dari nol
# ------------------------------------------------------------------
def log_gauss_mv(X, mu, S):
    d = X.shape[1]
    L = np.linalg.cholesky(S)
    z = np.linalg.solve(L, (X - mu).T)
    return -0.5 * (z ** 2).sum(0) - np.log(np.diag(L)).sum() - 0.5 * d * np.log(2 * np.pi)


def gmm_fit(X, K, seed=0, iterasi=300, tol=1e-6):
    rng = np.random.default_rng(seed)
    n, d = X.shape
    mu = X[rng.choice(n, K, replace=False)]
    S = np.array([np.cov(X.T) for _ in range(K)])
    pi = np.ones(K) / K
    riwayat_LL = []
    for _ in range(iterasi):
        lp = np.stack([np.log(pi[k]) + log_gauss_mv(X, mu[k], S[k]) for k in range(K)], 1)
        m = lp.max(1, keepdims=True)
        LL = (m[:, 0] + np.log(np.exp(lp - m).sum(1))).sum()      # log-sum-exp (stabil)
        riwayat_LL.append(LL)
        gamma = np.exp(lp - m)
        gamma /= gamma.sum(1, keepdims=True)                       # E-step
        Nk = gamma.sum(0)                                          # M-step
        mu = (gamma.T @ X) / Nk[:, None]
        S = np.array([((gamma[:, k, None] * (X - mu[k])).T @ (X - mu[k])) / Nk[k] + 1e-6 * np.eye(d)
                      for k in range(K)])
        pi = Nk / n
        if len(riwayat_LL) > 1 and abs(riwayat_LL[-1] - riwayat_LL[-2]) < tol:
            break
    return dict(mu=mu, S=S, pi=pi, gamma=gamma, LL=riwayat_LL)


def gmm_terbaik(X, K, n_coba=5):
    hasil = [gmm_fit(X, K, seed=s) for s in range(n_coba)]
    return max(hasil, key=lambda h: h["LL"][-1])


def kmeans(X, K, seed=0, iterasi=100):
    rng = np.random.default_rng(seed)
    c = X[rng.choice(len(X), K, replace=False)]
    for _ in range(iterasi):
        lab = ((X[:, None] - c[None]) ** 2).sum(2).argmin(1)
        c_baru = np.array([X[lab == k].mean(0) if np.any(lab == k) else c[k] for k in range(K)])
        if np.allclose(c_baru, c):
            break
        c = c_baru
    inersia = ((X - c[lab]) ** 2).sum()
    return lab, c, inersia


def silhouette(X, lab):
    D = np.sqrt(((X[:, None] - X[None]) ** 2).sum(2))
    s = np.zeros(len(X))
    for i in range(len(X)):
        sama = lab == lab[i]
        a = D[i, sama].sum() / max(sama.sum() - 1, 1)
        b = min(D[i, lab == k].mean() for k in np.unique(lab) if k != lab[i])
        s[i] = (b - a) / max(a, b)
    return s.mean()


def akurasi_label(pred, benar, K):
    from itertools import permutations
    return max((np.array(p)[pred] == benar).mean() for p in permutations(range(K)))


def buat_data_rumah(seed=3):
    """Data simulasi rumah di DKI Jakarta: x1 = log10(harga, juta Rp), x2 = luas bangunan (m2)."""
    rng = np.random.default_rng(seed)
    spek = [  # (n, mean[log10 harga, luas], kovarians)
        (260, [3.05, 75], [[0.020, 1.10], [1.10, 260]]),     # profil rendah ~ Rp1,1 M
        (190, [3.50, 150], [[0.025, 2.40], [2.40, 900]]),    # profil menengah ~ Rp3,2 M
        (100, [4.00, 330], [[0.030, 4.00], [4.00, 3600]]),   # profil tinggi ~ Rp10 M
    ]
    X, y = [], []
    for k, (n, m, S) in enumerate(spek):
        X.append(rng.multivariate_normal(m, S, n))
        y += [k] * n
    return np.vstack(X), np.array(y)


def elips(ax, mu, S, warna, n_std=2.0):
    val, vec = np.linalg.eigh(S)
    sudut = np.degrees(np.arctan2(vec[1, 1], vec[0, 1]))
    for ns, alpha in ((1, 0.9), (n_std, 0.5)):
        e = Ellipse(mu, 2 * ns * np.sqrt(val[1]), 2 * ns * np.sqrt(val[0]), angle=sudut,
                    fill=False, edgecolor=warna, linewidth=2, alpha=alpha)
        ax.add_patch(e)


def bagian_b(x_manual, riwayat):
    garis("BAGIAN B - STUDI KASUS: SEGMENTASI HARGA RUMAH (DATA SIMULASI)")

    # ---- Grafik 1: contoh manual ----
    xs = np.linspace(-1, 12, 400)
    fig, ax = plt.subplots(1, 2, figsize=(11.5, 4))
    for idx, (judul, gaya) in enumerate([(0, ":"), (-1, "-")]):
        pi, mu, s2, LL = riwayat[judul]
        total = sum(pi[k] * normal_pdf(xs, mu[k], s2[k]) for k in range(2))
        ax[0].plot(xs, total, color="#191919" if idx else "#c2c2c2", ls=gaya, lw=2,
                   label=("campuran akhir" if idx else "campuran awal") + f" (ln L = {LL:.2f})")
        if idx:
            for k in range(2):
                ax[0].plot(xs, pi[k] * normal_pdf(xs, mu[k], s2[k]), color=WARNA[k], lw=1.6,
                           label=f"komponen {k+1}: mu={mu[k]:.2f}, sigma2={s2[k]:.2f}")
    ax[0].scatter(x_manual, np.zeros_like(x_manual), color="#191919", s=50, zorder=5,
                  edgecolor="white", linewidth=1.5)
    ax[0].set_title("Contoh manual: campuran 2 Gaussian")
    ax[0].set_xlabel("x")
    ax[0].set_ylabel("p(x)")
    ax[0].legend(fontsize=8)
    LLs = [r[3] for r in riwayat]
    ax[1].plot(range(len(LLs)), LLs, marker="o", ms=4, color=WARNA[0])
    ax[1].set_title("Log-likelihood naik setiap iterasi EM")
    ax[1].set_xlabel("iterasi")
    ax[1].set_ylabel("ln L")
    simpan(fig, "gmm_01_contoh_manual.png")

    # ---- Data simulasi ----
    X, y = buat_data_rumah()
    mu_s, sd_s = X.mean(0), X.std(0)
    Z = (X - mu_s) / sd_s                       # standarisasi agar skala setara
    print(f"Jumlah rumah: {len(X)} | fitur: log10(harga juta Rp) dan luas bangunan (m2)")

    # ---- Pemilihan jumlah klaster dengan BIC ----
    Ks = range(1, 7)
    bic = []
    for K in Ks:
        h = gmm_terbaik(Z, K)
        p = K * (1 + 2 + 3) - 1               # parameter: mean(2)+kov(3)+bobot per komponen, dikurangi 1
        bic.append(-2 * h["LL"][-1] + p * np.log(len(Z)))
    K_opt = list(Ks)[int(np.argmin(bic))]
    print("BIC per jumlah klaster:", ", ".join(f"K={k}: {b:.1f}" for k, b in zip(Ks, bic)))
    print(f"-> jumlah klaster terbaik (BIC terkecil) = {K_opt}")

    g = gmm_terbaik(Z, 3)
    lab_gmm = g["gamma"].argmax(1)
    # urutkan klaster berdasarkan harga rata-rata: 0 = rendah, 1 = menengah, 2 = tinggi
    urut = np.argsort(g["mu"][:, 0])
    peta = np.empty(3, int)
    peta[urut] = np.arange(3)
    lab_gmm = peta[lab_gmm]
    gamma = g["gamma"][:, urut]
    mu_asli = g["mu"][urut] * sd_s + mu_s
    S_asli = np.array([g["S"][k] * np.outer(sd_s, sd_s) for k in urut])
    lab_km, c_km, _ = kmeans(Z, 3, seed=1)
    urut_km = np.argsort(c_km[:, 0])                 # warna mengikuti segmen (urut harga)
    peta_km = np.empty(3, int)
    peta_km[urut_km] = np.arange(3)
    lab_km = peta_km[lab_km]
    sil_gmm = silhouette(Z, lab_gmm)
    sil_km = silhouette(Z, lab_km)
    acc_gmm = akurasi_label(lab_gmm, y, 3)
    acc_km = akurasi_label(lab_km, y, 3)
    nama_seg = ["Profil rendah", "Profil menengah", "Profil tinggi"]
    print("\nHasil GMM (3 klaster):")
    for k in range(3):
        print(f"   {nama_seg[k]:<16}: n = {np.sum(lab_gmm==k):3d}, harga rata-rata ~ Rp "
              f"{10**mu_asli[k,0]/1000:.2f} M, luas ~ {mu_asli[k,1]:.0f} m2, bobot pi = {g['pi'][urut][k]:.3f}")
    print(f"   Silhouette GMM   = {sil_gmm:.4f} (jurnal melaporkan 0,60866 pada data aslinya)")
    print(f"   Silhouette K-Means = {sil_km:.4f}")
    print(f"   Kecocokan dengan segmen sebenarnya: GMM {acc_gmm*100:.1f}% | K-Means {acc_km*100:.1f}%")
    ragu = (gamma.max(1) < 0.8).sum()
    print(f"   Rumah dengan keanggotaan 'ragu' (prob. maks < 0,8): {ragu} rumah -> diberi info probabilitas")

    # ---- Grafik 2: hasil segmentasi + elips kovarians ----
    fig, ax = plt.subplots(figsize=(8, 5.2))
    for k in range(3):
        idx = lab_gmm == k
        ax.scatter(X[idx, 1], X[idx, 0], s=14, color=WARNA[k], alpha=0.7, label=nama_seg[k],
                   edgecolor="white", linewidth=0.4)
        elips(ax, mu_asli[k, ::-1], S_asli[k][::-1, ::-1], WARNA[k])
    ax.set_xlabel("Luas bangunan (m2)")
    ax.set_ylabel("log10 harga (juta Rp)")
    yt = [3, 3.5, 4, 4.5]
    ax.set_yticks(yt)
    ax.set_yticklabels([f"{t}\n(Rp {10**t/1000:.1f} M)" for t in yt])
    ax.set_title("Segmentasi harga rumah dengan GMM (elips = 1 dan 2 simpangan baku)")
    ax.legend(loc="lower right")
    simpan(fig, "gmm_02_segmentasi_rumah.png", CATATAN_SIMULASI)

    # ---- Grafik 3: K-Means vs GMM ----
    fig, ax = plt.subplots(1, 2, figsize=(12, 4.6), sharey=True)
    for a_, lab, judul in ((ax[0], lab_km, f"K-Means (cocok {acc_km*100:.1f}%)"),
                           (ax[1], lab_gmm, f"GMM (cocok {acc_gmm*100:.1f}%)")):
        for k in range(3):
            idx = lab == k
            a_.scatter(X[idx, 1], X[idx, 0], s=12, color=WARNA[k], alpha=0.7, edgecolor="white",
                       linewidth=0.3)
        a_.set_title(judul)
        a_.set_xlabel("Luas bangunan (m2)")
    ax[0].set_ylabel("log10 harga (juta Rp)")
    simpan(fig, "gmm_03_kmeans_vs_gmm.png", CATATAN_SIMULASI)

    # ---- Grafik 4: BIC ----
    fig, ax = plt.subplots(figsize=(7, 3.8))
    ax.plot(list(Ks), bic, marker="o", color=WARNA[0])
    ax.scatter([K_opt], [min(bic)], s=120, facecolor="none", edgecolor=WARNA[7], linewidth=2, zorder=5)
    ax.annotate(f"terkecil di K = {K_opt}", (K_opt, min(bic)), xytext=(10, 18),
                textcoords="offset points", fontsize=9)
    ax.set_xlabel("Jumlah klaster K")
    ax.set_ylabel("BIC = -2 ln L + p ln n")
    ax.set_title("Memilih jumlah segmen dengan BIC (berbasis log-likelihood)")
    simpan(fig, "gmm_04_bic.png", CATATAN_SIMULASI)

    # ---- Grafik 5: log-likelihood EM studi kasus ----
    fig, ax = plt.subplots(figsize=(7, 3.8))
    ax.plot(range(1, len(g["LL"]) + 1), g["LL"], color=WARNA[0])
    ax.set_xlabel("iterasi EM")
    ax.set_ylabel("ln L")
    ax.set_title("EM memaksimalkan log-likelihood (selalu naik)")
    simpan(fig, "gmm_05_loglikelihood.png", CATATAN_SIMULASI)

    # ---- Grafik 6: probabilitas keanggotaan ----
    fig, ax = plt.subplots(figsize=(8, 4))
    pmax = gamma.max(1)
    ax.hist(pmax, bins=25, color=WARNA[0], edgecolor="white")
    ax.axvline(0.8, color=WARNA[7], lw=1.5)
    ax.text(0.79, ax.get_ylim()[1] * 0.9, f"{ragu} rumah 'ragu' (< 0,8)", ha="right", fontsize=9)
    ax.set_xlabel("probabilitas segmen terbesar (gamma maks)")
    ax.set_ylabel("jumlah rumah")
    ax.set_title("GMM memberi probabilitas, bukan sekadar label")
    simpan(fig, "gmm_06_probabilitas_keanggotaan.png", CATATAN_SIMULASI)

    print("\nKesimpulan: GMM cocok untuk segmentasi harga rumah karena tiap segmen boleh punya")
    print("sebaran berbentuk elips (kovarians berbeda) dan setiap rumah mendapat probabilitas")
    print("masuk tiap segmen. EM menjamin log-likelihood naik di setiap iterasi.")


def main():
    x, riwayat = bagian_a()
    bagian_b(x, riwayat)


if __name__ == "__main__":
    main()
    if matplotlib.get_backend().lower() not in ("agg", "pdf", "svg", "ps", "cairo", "template"):
        plt.show()
