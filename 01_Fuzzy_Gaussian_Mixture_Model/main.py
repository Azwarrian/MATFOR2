# -*- coding: utf-8 -*-
"""
=====================================================================
 UAS MATEMATIKA INFORMATIKA II
 01. FUZZY GAUSSIAN MIXTURE MODEL (FGMM)
---------------------------------------------------------------------
 Jurnal : Xu, Y., Chen, R., Li, Y., Zhang, P., Yang, J., Zhao, X., Liu, M.,
          & Wu, D. (2019). Multispectral Image Segmentation Based on a Fuzzy
          Clustering Algorithm Combined with Tsallis Entropy and a Gaussian
          Mixture Model. Remote Sensing, 11(23), 2772.
 Link   : https://www.mdpi.com/2072-4292/11/23/2772
 DOI    : https://doi.org/10.3390/rs11232772
---------------------------------------------------------------------
 Rumus inti (sesuai jurnal):
   d_ij  = -ln( w_ij * N(x_i | v_j, Sigma_j) )                (ketidakmiripan)
         = (p/2) ln(2*pi) + 1/2 ln|Sigma_j|
           + 1/2 (x_i - v_j)^T Sigma_j^-1 (x_i - v_j) - ln w_ij
   u_ij  = [1 + (q-1) d_ij]^(-1/(q-1)) / SUM_k [1 + (q-1) d_ik]^(-1/(q-1))
   v_j   = SUM_i u_ij^q x_i / SUM_i u_ij^q
   Sigma_j = SUM_i u_ij^q (x_i - v_j)(x_i - v_j)^T / SUM_i u_ij^q
   w_ij  = prior; tanpa info spasial w_j = rata-rata u_ij,
           dengan HMRF w_ij = exp(-b*U_ij) / SUM_k exp(-b*U_ik)
           (U_ij = banyak tetangga piksel i yang labelnya bukan j)
---------------------------------------------------------------------
 Isi program:
   BAGIAN A - contoh kecil 1 dimensi (angka SAMA dengan perhitungan_manual.md)
   BAGIAN B - studi kasus segmentasi citra multispektral (data simulasi)
              + grafik yang menjelaskan manfaat FGMM
 Cara menjalankan : python main.py
 Library          : numpy, matplotlib
=====================================================================
"""
import os
import sys
from itertools import permutations

import numpy as np
import matplotlib
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

# ------------------------------------------------------------------
# Pengaturan folder output & gaya grafik
# ------------------------------------------------------------------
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
CATATAN_SIMULASI = "Catatan: data citra adalah data SIMULASI untuk ilustrasi, bukan data asli jurnal."


def simpan(fig, nama, catatan=None):
    """Simpan grafik ke folder grafik/. Catatan (bila ada) ditaruh di bawah semua elemen."""
    if catatan:
        bb = fig.get_tightbbox(fig.canvas.get_renderer())       # satuan inci
        y = (bb.y0 - 0.15) / fig.get_figheight()
        fig.text(0.01, y, catatan, fontsize=8, color="#666666", ha="left", va="top")
    path = os.path.join(OUT, nama)
    fig.savefig(path, bbox_inches="tight")
    print(f"   [grafik tersimpan] grafik/{nama}")


def garis(judul):
    print("\n" + "=" * 70)
    print(judul)
    print("=" * 70)


# ------------------------------------------------------------------
# Fungsi FGMM 1 dimensi (dipakai di Bagian A)
# ------------------------------------------------------------------
def fgmm_1d_satu_iterasi(x, v, s2, w, q):
    """Satu iterasi FGMM 1-D. Mengembalikan semua nilai antara agar bisa dicetak."""
    konst = 0.5 * np.log(2 * np.pi)
    kuadrat = (x[:, None] - v[None, :]) ** 2 / (2 * s2[None, :])
    d = konst + 0.5 * np.log(s2)[None, :] + kuadrat - np.log(w)[None, :]
    a = (1 + (q - 1) * d) ** (-1.0 / (q - 1))
    u = a / a.sum(axis=1, keepdims=True)
    uq = u ** q
    v_baru = (uq * x[:, None]).sum(0) / uq.sum(0)
    s2_baru = (uq * (x[:, None] - v_baru[None, :]) ** 2).sum(0) / uq.sum(0)
    w_baru = u.mean(axis=0)
    return dict(kuadrat=kuadrat, d=d, a=a, u=u, uq=uq,
                v=v_baru, s2=s2_baru, w=w_baru)


def bagian_a():
    garis("BAGIAN A - CONTOH KECIL FGMM 1 DIMENSI (cocokkan dengan perhitungan_manual.md)")
    x = np.array([1, 2, 3, 5, 6, 8], dtype=float)
    v = np.array([2.0, 7.0])       # pusat awal klaster 1 & 2
    s2 = np.array([2.0, 2.0])      # varians awal
    w = np.array([0.5, 0.5])       # bobot (prior) awal
    q = 1.1                        # parameter Tsallis = fuzzifier (jurnal: m = q)
    print(f"Data x = {x.tolist()}")
    print(f"Awal : v = {v.tolist()}, sigma^2 = {s2.tolist()}, w = {w.tolist()}, q = {q}")
    print(f"Konstanta 1/2*ln(2*pi) = {0.5*np.log(2*np.pi):.6f};  "
          f"1/2*ln(2) = {0.5*np.log(2):.6f};  -ln(0.5) = {-np.log(0.5):.6f}")

    h = fgmm_1d_satu_iterasi(x, v, s2, w, q)
    print("\nLangkah 1-3 (iterasi ke-1): ketidakmiripan d, a = (1+(q-1)d)^(-1/(q-1)), keanggotaan u")
    print(f"{'i':>2} {'x':>4} | {'d_i1':>9} {'d_i2':>9} | {'a_i1':>11} {'a_i2':>11} | {'u_i1':>7} {'u_i2':>7}")
    for i in range(len(x)):
        print(f"{i+1:>2} {x[i]:>4.0f} | {h['d'][i,0]:>9.4f} {h['d'][i,1]:>9.4f} | "
              f"{h['a'][i,0]:>11.6g} {h['a'][i,1]:>11.6g} | {h['u'][i,0]:>7.4f} {h['u'][i,1]:>7.4f}")
    print("\nLangkah 4 (iterasi ke-1): bobot u^q lalu perbarui parameter")
    print(f"{'i':>2} {'x':>4} | {'u_i1^q':>8} {'u_i2^q':>8}")
    for i in range(len(x)):
        print(f"{i+1:>2} {x[i]:>4.0f} | {h['uq'][i,0]:>8.4f} {h['uq'][i,1]:>8.4f}")
    print(f"   SUM u^q        = [{h['uq'][:,0].sum():.4f}, {h['uq'][:,1].sum():.4f}]")
    print(f"   SUM u^q * x    = [{(h['uq'][:,0]*x).sum():.4f}, {(h['uq'][:,1]*x).sum():.4f}]")
    print(f"   v baru         = [{h['v'][0]:.4f}, {h['v'][1]:.4f}]")
    sel = (x[:, None] - h["v"][None, :]) ** 2
    print(f"{'i':>2} {'x':>4} | {'(x-v1)^2':>9} {'u^q*(x-v1)^2':>13} | {'(x-v2)^2':>9} {'u^q*(x-v2)^2':>13}")
    for i in range(len(x)):
        print(f"{i+1:>2} {x[i]:>4.0f} | {sel[i,0]:>9.4f} {h['uq'][i,0]*sel[i,0]:>13.4f} | "
              f"{sel[i,1]:>9.4f} {h['uq'][i,1]*sel[i,1]:>13.4f}")
    print(f"   SUM u^q*(x-v)^2 = [{(h['uq'][:,0]*sel[:,0]).sum():.4f}, {(h['uq'][:,1]*sel[:,1]).sum():.4f}]")
    print(f"   sigma^2 baru   = [{h['s2'][0]:.4f}, {h['s2'][1]:.4f}]")
    print(f"   SUM u          = [{h['u'][:,0].sum():.4f}, {h['u'][:,1].sum():.4f}]  (dibagi n = {len(x)})")
    print(f"   w baru         = [{h['w'][0]:.4f}, {h['w'][1]:.4f}]")

    # iterasi sampai konvergen
    v_it, s2_it, w_it = h["v"], h["s2"], h["w"]
    riwayat = [(v.copy(), s2.copy(), w.copy()), (v_it, s2_it, w_it)]
    for it in range(2, 101):
        h2 = fgmm_1d_satu_iterasi(x, v_it, s2_it, w_it, q)
        geser = np.abs(h2["v"] - v_it).max()
        v_it, s2_it, w_it = h2["v"], h2["s2"], h2["w"]
        riwayat.append((v_it, s2_it, w_it))
        if geser < 1e-6:
            break
    print(f"\nKonvergen setelah {it} iterasi:")
    print(f"   v = [{v_it[0]:.4f}, {v_it[1]:.4f}],  sigma^2 = [{s2_it[0]:.4f}, {s2_it[1]:.4f}],"
          f"  w = [{w_it[0]:.4f}, {w_it[1]:.4f}]")
    h_akhir = fgmm_1d_satu_iterasi(x, v_it, s2_it, w_it, q)
    label = h_akhir["u"].argmax(1) + 1
    print(f"   Label akhir (klaster dengan u terbesar): {label.tolist()}")
    return x, riwayat, q


# ------------------------------------------------------------------
# BAGIAN B : studi kasus segmentasi citra multispektral (simulasi)
# ------------------------------------------------------------------
NAMA_KELAS = ["Air", "Vegetasi", "Lahan terbangun"]
CMAP_KELAS = ListedColormap([WARNA[0], WARNA[5], WARNA[1]])  # biru, hijau, oranye


def buat_citra(seed=7, H=120, W=120):
    """Citra 3 band (Hijau, Merah, NIR) dengan 3 kelas tutupan lahan + noise."""
    rng = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:H, 0:W]
    gt = np.full((H, W), 2)  # 2 = lahan terbangun
    veg = (((xx - 35) ** 2 / 900 + (yy - 80) ** 2 / 500) < 1) \
        | ((xx > 70) & (yy > 60) & (yy < 110) & (xx < 112)) \
        | (((np.sin(xx / 9.0) * 8 + 30) > yy) & (xx < 60))
    gt[veg] = 1
    air = (np.abs(yy - (0.45 * xx + 40)) < 7) | (((xx - 90) ** 2 + (yy - 25) ** 2) < 18 ** 2)
    gt[air] = 0
    rata = np.array([[30, 22, 12], [38, 30, 72], [62, 66, 55]], dtype=float)
    kov = [np.diag([20, 20, 15]).astype(float),
           np.array([[40, 10, 30], [10, 40, 20], [30, 20, 160]], dtype=float),
           np.array([[90, 70, 40], [70, 90, 40], [40, 40, 70]], dtype=float)]
    lab = gt.ravel()
    X = np.zeros((H * W, 3))
    for k in range(3):
        idx = lab == k
        X[idx] = rng.multivariate_normal(rata[k], kov[k], idx.sum())
    X += rng.normal(0, 12, X.shape)  # noise sensor
    return X, gt, H, W


def akurasi_terbaik(pred, lab, K=3):
    """Akurasi dengan pemetaan label terbaik (label klaster tidak berurutan)."""
    terbaik, peta_terbaik = -1, None
    for p in permutations(range(K)):
        p = np.array(p)
        acc = (p[pred] == lab).mean()
        if acc > terbaik:
            terbaik, peta_terbaik = acc, p
    return terbaik, peta_terbaik[pred]


def inisialisasi(X):
    s = X.sum(1)
    qs = np.quantile(s, [0.15, 0.5, 0.85])
    return np.array([X[np.argmin(np.abs(s - qv))] for qv in qs])


def log_gauss(X, v, S):
    """ln N(x | v_j, S_j) untuk semua piksel & klaster (pakai Cholesky)."""
    n, p = X.shape
    out = np.zeros((n, len(v)))
    for k in range(len(v)):
        L = np.linalg.cholesky(S[k])
        z = np.linalg.solve(L, (X - v[k]).T)
        out[:, k] = -0.5 * (z ** 2).sum(0) - np.log(np.diag(L)).sum() - 0.5 * p * np.log(2 * np.pi)
    return out


def fcm(X, m=2.0, iterasi=60):
    v = inisialisasi(X)
    for _ in range(iterasi):
        d2 = ((X[:, None, :] - v[None]) ** 2).sum(2) + 1e-9
        inv = d2 ** (-1 / (m - 1))
        u = inv / inv.sum(1, keepdims=True)
        um = u ** m
        v = (um.T @ X) / um.sum(0)[:, None]
    return u.argmax(1)


def gmm_em(X, iterasi=60):
    v = inisialisasi(X)
    S = np.array([np.cov(X.T)] * 3) / 3
    w = np.ones(3) / 3
    for _ in range(iterasi):
        lp = log_gauss(X, v, S) + np.log(w)
        lp -= lp.max(1, keepdims=True)
        r = np.exp(lp)
        r /= r.sum(1, keepdims=True)
        nk = r.sum(0)
        v = (r.T @ X) / nk[:, None]
        S = np.array([((r[:, k, None] * (X - v[k])).T @ (X - v[k])) / nk[k] + np.eye(3) * 1e-3
                      for k in range(3)])
        w = nk / nk.sum()
    return r.argmax(1)


def hitung_tetangga(label, H, W, K=3):
    """Banyak tetangga (8-arah) yang berlabel k, untuk setiap piksel."""
    L = label.reshape(H, W)
    cnt = np.zeros((H, W, K))
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            if dy == 0 and dx == 0:
                continue
            geser = np.roll(np.roll(L, dy, 0), dx, 1)
            for k in range(K):
                cnt[:, :, k] += (geser == k)
    return cnt.reshape(-1, K)


def fgmm_citra(X, H, W, q=1.1, b=None, iterasi=60):
    """FGMM sesuai jurnal. b=None -> prior global, b=angka -> prior spasial HMRF."""
    n = X.shape[0]
    v = inisialisasi(X)
    S = np.array([np.cov(X.T)] * 3) / 3
    w = np.ones((n, 3)) / 3
    riwayat_v = [v.copy()]
    for _ in range(iterasi):
        d = -log_gauss(X, v, S) - np.log(w)                 # d_ij = -ln(w_ij N_ij)
        a = (1 + (q - 1) * d) ** (-1 / (q - 1))
        u = a / a.sum(1, keepdims=True)                      # keanggotaan fuzzy
        uq = u ** q
        v = (uq.T @ X) / uq.sum(0)[:, None]
        S = np.array([((uq[:, k, None] * (X - v[k])).T @ (X - v[k])) / uq[:, k].sum()
                      + np.eye(3) * 1e-3 for k in range(3)])
        if b is None:
            w = np.tile(u.mean(0), (n, 1))
        else:
            label = u.argmax(1)
            U = 8 - hitung_tetangga(label, H, W)            # tetangga yang labelnya berbeda
            e = np.exp(-b * U)
            w = e / e.sum(1, keepdims=True)
        riwayat_v.append(v.copy())
    return u.argmax(1), u, np.array(riwayat_v)


def bagian_b(x_manual, riwayat_manual, q_manual):
    garis("BAGIAN B - STUDI KASUS: SEGMENTASI CITRA MULTISPEKTRAL (DATA SIMULASI)")

    # ---------- Grafik 1: contoh manual 1-D ----------
    v0, s20, w0 = riwayat_manual[0]
    vT, s2T, wT = riwayat_manual[-1]
    xs = np.linspace(-2, 11, 400)

    def kurva(v, s2, w):
        return [w[j] * np.exp(-(xs - v[j]) ** 2 / (2 * s2[j])) / np.sqrt(2 * np.pi * s2[j]) for j in range(2)]

    fig, ax = plt.subplots(1, 2, figsize=(11, 4))
    for j, c in enumerate(kurva(v0, s20, w0)):
        ax[0].plot(xs, c, color=WARNA[j], ls=":", lw=1.5, label=f"awal klaster {j+1}")
    for j, c in enumerate(kurva(vT, s2T, wT)):
        ax[0].plot(xs, c, color=WARNA[j], label=f"akhir klaster {j+1} (v={vT[j]:.2f})")
    ax[0].scatter(x_manual, np.zeros_like(x_manual), s=60, color="#191919", zorder=5,
                  edgecolor="white", linewidth=2, label="data x")
    ax[0].set_title("Contoh manual: komponen Gaussian berbobot")
    ax[0].set_xlabel("x")
    ax[0].set_ylabel("w_j N(x | v_j, sigma_j^2)")
    ax[0].legend(fontsize=8)
    konst = 0.5 * np.log(2 * np.pi)
    d = konst + 0.5 * np.log(s2T)[None, :] + (xs[:, None] - vT) ** 2 / (2 * s2T) - np.log(wT)
    a = (1 + (q_manual - 1) * d) ** (-1 / (q_manual - 1))
    u = a / a.sum(1, keepdims=True)
    ax[1].plot(xs, u[:, 0], color=WARNA[0], label="u_1(x)")
    ax[1].plot(xs, u[:, 1], color=WARNA[1], label="u_2(x)")
    dx = konst + 0.5 * np.log(s2T)[None, :] + (x_manual[:, None] - vT) ** 2 / (2 * s2T) - np.log(wT)
    ax_ = (1 + (q_manual - 1) * dx) ** (-1 / (q_manual - 1))
    ux = ax_ / ax_.sum(1, keepdims=True)
    ax[1].scatter(x_manual, ux[:, 0], s=45, color="#191919", zorder=5, edgecolor="white",
                  linewidth=1.5, label="data x (nilai u_1)")
    ax[1].set_title(f"Derajat keanggotaan fuzzy (q = {q_manual})")
    ax[1].set_xlabel("x")
    ax[1].set_ylabel("u_j(x)")
    ax[1].legend(fontsize=8)
    simpan(fig, "fgmm_01_contoh_manual.png")

    # ---------- Grafik 2: pengaruh q terhadap kefuzzy-an ----------
    fig, ax = plt.subplots(figsize=(7, 4))
    vv, ss, ww = np.array([2.0, 7.0]), np.array([2.0, 2.0]), np.array([0.5, 0.5])
    d = konst + 0.5 * np.log(ss)[None, :] + (xs[:, None] - vv) ** 2 / (2 * ss) - np.log(ww)
    for i, qq in enumerate([1.01, 1.1, 1.5, 2.0]):
        a = (1 + (qq - 1) * d) ** (-1 / (qq - 1))
        uu = a / a.sum(1, keepdims=True)
        ax.plot(xs, uu[:, 0], color=WARNA[i], label=f"q = {qq}")
    ax.set_title("Pengaruh q: makin besar q, keanggotaan makin 'lunak' (fuzzy)")
    ax.set_xlabel("x  (pusat klaster 1 = 2, klaster 2 = 7)")
    ax.set_ylabel("u_1(x)")
    ax.legend(title="parameter Tsallis", fontsize=8)
    ax.text(-1.8, 0.08, "q mendekati 1  =  mirip GMM biasa (EM)", fontsize=8, color="#666666")
    simpan(fig, "fgmm_02_pengaruh_q.png")

    # ---------- Studi kasus citra ----------
    X, gt, H, W = buat_citra()
    lab = gt.ravel()
    print(f"Citra simulasi {H}x{W} piksel, 3 band (Hijau, Merah, NIR), 3 kelas: {NAMA_KELAS}")
    hasil = {}
    pred = fcm(X)
    hasil["FCM"] = akurasi_terbaik(pred, lab)
    pred = gmm_em(X)
    hasil["GMM (EM)"] = akurasi_terbaik(pred, lab)
    pred, _, _ = fgmm_citra(X, H, W, q=1.1, b=None)
    hasil["FGMM tanpa prior spasial"] = akurasi_terbaik(pred, lab)
    pred, U, riwayat_v = fgmm_citra(X, H, W, q=1.1, b=0.6)
    hasil["FGMM + HMRF (metode jurnal)"] = akurasi_terbaik(pred, lab)
    print("\nAkurasi segmentasi (dibanding ground truth):")
    for k, (acc, _) in hasil.items():
        print(f"   {k:<30s}: {acc*100:6.2f} %")

    # ---------- Grafik 3: citra & peta segmentasi ----------
    komposit = X.reshape(H, W, 3)[:, :, [2, 1, 0]]       # false color: NIR, Merah, Hijau
    komposit = np.clip((komposit - komposit.min()) / (np.percentile(komposit, 99.5) - komposit.min()), 0, 1)
    fig, ax = plt.subplots(1, 5, figsize=(17, 3.9))
    ax[0].imshow(komposit)
    ax[0].set_title("Citra (false color NIR-R-G)")
    ax[1].imshow(gt, cmap=CMAP_KELAS, vmin=0, vmax=2)
    ax[1].set_title("Ground truth")
    for i, nama in enumerate(["FCM", "GMM (EM)", "FGMM + HMRF (metode jurnal)"]):
        acc, peta = hasil[nama]
        ax[i + 2].imshow(peta.reshape(H, W), cmap=CMAP_KELAS, vmin=0, vmax=2)
        ax[i + 2].set_title(f"{nama.split(' (')[0] if 'jurnal' not in nama else 'FGMM+HMRF'}\nakurasi {acc*100:.1f}%")
    for a_ in ax:
        a_.set_xticks([])
        a_.set_yticks([])
        a_.grid(False)
    from matplotlib.patches import Patch
    fig.legend(handles=[Patch(color=CMAP_KELAS(i), label=NAMA_KELAS[i]) for i in range(3)],
               loc="lower center", ncol=3, bbox_to_anchor=(0.5, -0.06))
    simpan(fig, "fgmm_03_hasil_segmentasi.png", CATATAN_SIMULASI)

    # ---------- Grafik 4: bar akurasi ----------
    fig, ax = plt.subplots(figsize=(8, 3.6))
    nama = list(hasil.keys())
    nilai = [hasil[k][0] * 100 for k in nama]
    warna = ["#c2c2c2", "#c2c2c2", "#c2c2c2", WARNA[0]]
    bar = ax.barh(nama, nilai, color=warna, height=0.6)
    for b_, val in zip(bar, nilai):
        ax.text(val + 0.3, b_.get_y() + b_.get_height() / 2, f"{val:.1f}%", va="center", fontsize=9)
    ax.set_xlim(40, 103)
    ax.invert_yaxis()
    ax.set_xlabel("Akurasi piksel (%)")
    ax.set_title("FGMM + prior spasial (HMRF) paling tahan noise")
    ax.grid(axis="y", visible=False)
    simpan(fig, "fgmm_04_perbandingan_akurasi.png", CATATAN_SIMULASI)

    # ---------- Grafik 5: peta keanggotaan fuzzy ----------
    acc, peta = hasil["FGMM + HMRF (metode jurnal)"]
    # urutkan kolom U agar sesuai kelas ground truth
    pemetaan = {}
    pred_mentah = U.argmax(1)
    for k in range(3):
        pemetaan[k] = np.bincount(lab[pred_mentah == k], minlength=3).argmax()
    fig, ax = plt.subplots(1, 3, figsize=(12, 3.8))
    for k in range(3):
        kelas = pemetaan[k]
        im = ax[kelas].imshow(U[:, k].reshape(H, W), cmap="Blues", vmin=0, vmax=1)
        ax[kelas].set_title(f"Keanggotaan u: {NAMA_KELAS[kelas]}")
        ax[kelas].set_xticks([])
        ax[kelas].set_yticks([])
        ax[kelas].grid(False)
    fig.colorbar(im, ax=ax, shrink=0.8, label="derajat keanggotaan 0..1")
    simpan(fig, "fgmm_05_peta_keanggotaan.png", CATATAN_SIMULASI)

    # ---------- Grafik 6: konvergensi pusat klaster ----------
    fig, ax = plt.subplots(figsize=(7.5, 3.8))
    perubahan = np.abs(np.diff(riwayat_v, axis=0)).max(axis=(1, 2))
    ax.semilogy(np.arange(1, len(perubahan) + 1), perubahan, color=WARNA[0], marker="o", ms=3)
    ax.set_xlabel("Iterasi")
    ax.set_ylabel("perubahan maks. pusat klaster (log)")
    ax.set_title("Konvergensi FGMM + HMRF: pusat klaster cepat stabil")
    simpan(fig, "fgmm_06_konvergensi.png", CATATAN_SIMULASI)

    print("\nKesimpulan: FGMM memodelkan tiap kelas sebagai Gaussian (punya kovarians sendiri),")
    print("keanggotaan bersifat fuzzy (dikendalikan q), dan prior HMRF membuat label piksel")
    print("konsisten dengan tetangganya -> segmentasi citra yang ber-noise jauh lebih rapi.")


def main():
    x, riwayat, q = bagian_a()
    bagian_b(x, riwayat, q)


if __name__ == "__main__":
    main()
    if matplotlib.get_backend().lower() not in ("agg", "pdf", "svg", "ps", "cairo", "template"):
        plt.show()
