# -*- coding: utf-8 -*-
"""
=====================================================================
 UAS MATEMATIKA INFORMATIKA II
 11. LOGARITMA  (transformasi log untuk citra digital gelap)
---------------------------------------------------------------------
 Jurnal : Adhinata, F. D., Wardhana, A. C., Rakhmadani, D. P., & Jayadi, A.
          (2020). Peningkatan Kualitas Citra pada Citra Digital Gelap.
          Jurnal E-Komtek (Elektronika-Komputer-Teknik), 4(2), 136-144.
 Link   : https://jurnal.politeknik-kebumen.ac.id/E-KOMTEK/article/view/373
 DOI    : https://doi.org/10.37339/e-komtek.v4i2.373
---------------------------------------------------------------------
 Rumus transformasi log:
     s = c x log(1 + r)            r = intensitas asal (0..255), s = hasil
     c = 255 / log(1 + 255)        agar r = 255 tetap menjadi s = 255
   Hasilnya SAMA untuk basis log apa pun (log10 atau ln), karena
     c x log_b(1+r) = 255 x log_b(1+r) / log_b(256) = 255 x ln(1+r) / ln(256)
   Kemiringan kurva: ds/dr = c / ((1 + r) x ln 10)  (untuk log10)
     -> besar saat r kecil (piksel gelap diregangkan), kecil saat r besar.
 Metode pembanding dalam jurnal: negatif, contrast stretching, bit-plane
 slicing, histogram equalization (HE).
---------------------------------------------------------------------
 BAGIAN A - citra 3x3 (angka SAMA dengan perhitungan_manual.md)
 BAGIAN B - citra gelap simulasi: log vs metode lain + grafik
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
CATATAN_SIMULASI = ("Catatan: citra adalah citra SIMULASI (pemandangan buatan yang digelapkan), "
                    "bukan citra dari jurnal.")
C = 255 / np.log10(256)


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
# Metode peningkatan citra (semua dari nol)
# ------------------------------------------------------------------
def transformasi_log(r):
    return np.clip(np.round(C * np.log10(1 + r.astype(float))), 0, 255).astype(np.uint8)


def negatif(r):
    return (255 - r.astype(int)).astype(np.uint8)


def contrast_stretching(r):
    rmin, rmax = int(r.min()), int(r.max())
    return np.round((r.astype(float) - rmin) / (rmax - rmin) * 255).astype(np.uint8)


def bit_plane(r, bit):
    return (((r.astype(int) >> bit) & 1) * 255).astype(np.uint8)


def histogram_equalization(r):
    hist = np.bincount(r.ravel(), minlength=256)
    cdf = np.cumsum(hist)
    cdf_min = cdf[cdf > 0][0]
    peta = np.round((cdf - cdf_min) / (r.size - cdf_min) * 255)
    return np.clip(peta, 0, 255).astype(np.uint8)[r], np.clip(peta, 0, 255)


def entropi(img):
    p = np.bincount(img.ravel(), minlength=256) / img.size
    p = p[p > 0]
    return float(-(p * np.log2(p)).sum())


def detail_gelap(img, ref_gelap):
    """Rata-rata beda antar piksel tetangga di daerah yang aslinya gelap (detail yang terlihat)."""
    gx = np.abs(np.diff(img.astype(float), axis=1))[:-1, :]
    gy = np.abs(np.diff(img.astype(float), axis=0))[:, :-1]
    g = np.hypot(gx, gy)
    return float(g[ref_gelap[:-1, :-1]].mean())


# ------------------------------------------------------------------
# BAGIAN A
# ------------------------------------------------------------------
def bagian_a():
    garis("BAGIAN A - TRANSFORMASI LOG CITRA 3x3 (cocokkan dengan perhitungan_manual.md)")
    r = np.array([[0, 5, 10], [20, 30, 40], [60, 80, 100]])
    print("Citra asal r:")
    print(r)
    print(f"\nc = 255 / log10(1 + 255) = 255 / {np.log10(256):.6f} = {C:.6f}")
    print("\n   r    1+r   log10(1+r)   s = c x log10(1+r)   dibulatkan")
    s_real = C * np.log10(1 + r.astype(float))
    for v, sv in zip(r.ravel(), s_real.ravel()):
        print(f"   {v:3d}  {v+1:4d}   {np.log10(1+v):.6f}     {sv:10.4f}          {int(np.round(sv)):3d}")
    s = transformasi_log(r)
    print("\nCitra hasil s:")
    print(s)
    print(f"\nRata-rata kecerahan: sebelum = {r.mean():.4f}, sesudah = {s.mean():.4f}")
    print(f"Beda r = 0 dan r = 5   : sebelum 5, sesudah {int(s[0,1]) - int(s[0,0])}")
    print(f"Beda r = 80 dan r = 100: sebelum 20, sesudah {int(s[2,2]) - int(s[2,1])}")
    for rr in (0, 50, 200):
        print(f"Kemiringan ds/dr di r = {rr:3d}: c / ((1 + r) x ln10) = {C:.6f} / ({1+rr} x "
              f"{np.log(10):.6f}) = {C / ((1 + rr) * np.log(10)):.4f}")
    c_ln = 255 / np.log(256)
    print(f"\nCek basis lain (ln): c' = 255 / ln256 = {c_ln:.6f}; s(5) = c' x ln 6 = "
          f"{c_ln * np.log(6):.4f}  (sama dengan {s_real[0,1]:.4f})")
    return r, s


# ------------------------------------------------------------------
# BAGIAN B
# ------------------------------------------------------------------
def buat_pemandangan(n=256, seed=11):
    """Pemandangan buatan terang (0..255): langit, gunung, rumah, pohon, tekstur rumput."""
    rng = np.random.default_rng(seed)
    y, x = np.mgrid[0:n, 0:n] / n
    img = 170 + 70 * (1 - y)                                       # langit
    gunung = 0.55 - 0.18 * np.sin(5 * x) * np.exp(-((x - 0.5) ** 2) / 0.2)
    img = np.where(y > gunung, 120 + 40 * np.sin(18 * x) * (y - gunung), img)
    tanah = y > 0.72
    img = np.where(tanah, 95 + 25 * np.sin(60 * x + 30 * y) + rng.normal(0, 8, (n, n)), img)
    rumah = (x > 0.18) & (x < 0.42) & (y > 0.56) & (y < 0.80)
    img = np.where(rumah, 200, img)
    atap = (y > 0.44) & (y < 0.56) & (np.abs(x - 0.30) < (y - 0.44) * 1.1)
    img = np.where(atap, 70, img)
    pintu = (x > 0.27) & (x < 0.33) & (y > 0.66) & (y < 0.80)
    img = np.where(pintu, 40, img)
    jendela = ((x > 0.21) & (x < 0.25) | (x > 0.36) & (x < 0.40)) & (y > 0.61) & (y < 0.66)
    img = np.where(jendela, 235, img)
    for cx, cy in [(0.68, 0.62), (0.80, 0.60), (0.90, 0.64)]:       # pohon
        daun = (x - cx) ** 2 + ((y - cy) * 1.3) ** 2 < 0.004
        batang = (np.abs(x - cx) < 0.008) & (y > cy) & (y < cy + 0.13)
        img = np.where(daun, 60 + 30 * np.sin(200 * x * y), img)
        img = np.where(batang, 50, img)
    matahari = (x - 0.82) ** 2 + (y - 0.15) ** 2 < 0.004
    img = np.where(matahari, 250, img)
    return np.clip(img, 0, 255)


def bagian_b(r_manual, s_manual):
    garis("BAGIAN B - STUDI KASUS: CITRA DIGITAL GELAP (CITRA SIMULASI)")
    terang = buat_pemandangan()
    rng = np.random.default_rng(5)
    gelap = 255 * (terang / 255) ** 2.4 * 0.28 + rng.normal(0, 0.8, terang.shape)
    gelap = np.clip(np.round(gelap), 0, 255).astype(np.uint8)
    terang_u8 = np.round(terang).astype(np.uint8)
    daerah_gelap = terang < 130                                     # bagian yang aslinya agak gelap

    he, peta_he = histogram_equalization(gelap)
    hasil = {
        "Citra gelap (input)": gelap,
        "Negatif": negatif(gelap),
        "Transformasi log": transformasi_log(gelap),
        "Contrast stretching": contrast_stretching(gelap),
        "Bit-plane slicing (bit 5)": bit_plane(gelap, 5),
        "Histogram equalization": he,
    }
    print(f"Citra gelap: min {gelap.min()}, maks {gelap.max()}, rata-rata {gelap.mean():.2f}, "
          f"{(gelap < 50).mean()*100:.1f}% piksel < 50")
    print(f"{'Metode':28s} {'rata-rata':>9s} {'kontras(sd)':>11s} {'%piksel<50':>10s} "
          f"{'entropi':>8s} {'detail gelap':>12s}")
    metrik = {}
    for nama, img in hasil.items():
        m = (img.mean(), img.std(), (img < 50).mean() * 100, entropi(img), detail_gelap(img, daerah_gelap))
        metrik[nama] = m
        print(f"{nama:28s} {m[0]:9.2f} {m[1]:11.2f} {m[2]:10.1f} {m[3]:8.3f} {m[4]:12.2f}")

    # ---------------- Grafik 1: contoh manual ----------------
    fig, ax = plt.subplots(1, 3, figsize=(12.5, 4.0), gridspec_kw={"width_ratios": [1, 1, 1.4]})
    for a, (img, jd) in enumerate([(r_manual, "Sebelum (r)"), (s_manual, "Sesudah s = c·log10(1+r)")]):
        ax[a].imshow(img, cmap="gray", vmin=0, vmax=255)
        ax[a].grid(False)
        ax[a].set_xticks([])
        ax[a].set_yticks([])
        for i in range(3):
            for j in range(3):
                ax[a].text(j, i, str(int(img[i, j])), ha="center", va="center", fontsize=12,
                           color="white" if img[i, j] < 128 else "#191919", fontweight="bold")
        ax[a].set_title(jd)
    rr = np.arange(256)
    ax[2].plot(rr, rr, color=ABU, lw=1.5, label="tanpa perubahan (s = r)")
    ax[2].plot(rr, C * np.log10(1 + rr), color=WARNA[0], label="s = c·log10(1 + r)")
    ax[2].scatter(r_manual.ravel(), s_manual.ravel(), color=WARNA[1], zorder=3, s=30,
                  label="9 piksel contoh")
    ax[2].set_xlabel("intensitas asal r")
    ax[2].set_ylabel("intensitas hasil s")
    ax[2].set_xlim(0, 255)
    ax[2].set_ylim(0, 260)
    ax[2].legend(loc="lower right")
    ax[2].set_title("r 0–100 (gelap) dipetakan ke 0–212")
    fig.tight_layout()
    simpan(fig, "log_01_contoh_manual.png")
    plt.close(fig)

    # ---------------- Grafik 2: kurva transformasi semua metode ----------------
    fig, ax = plt.subplots(1, 2, figsize=(12.5, 4.4))
    rmin, rmax = int(gelap.min()), int(gelap.max())
    kurva = [("Negatif", 255 - rr, WARNA[4]),
             ("Transformasi log", C * np.log10(1 + rr), WARNA[0]),
             ("Contrast stretching", np.clip((rr - rmin) / (rmax - rmin) * 255, 0, 255), WARNA[2]),
             ("Histogram equalization", peta_he, WARNA[1])]
    ax[0].plot(rr, rr, color=ABU, lw=1.2, label="identitas (s = r)")
    for nm, yv, c in kurva:
        ax[0].plot(rr, yv, color=c, label=nm)
    ax[0].axvspan(0, np.percentile(gelap, 99), color="#e7e7e7", alpha=0.6, lw=0)
    ax[0].set_xlabel("intensitas asal r")
    ax[0].set_ylabel("intensitas hasil s")
    ax[0].set_xlim(0, 255)
    ax[0].set_ylim(0, 258)
    ax[0].legend(loc="upper center", bbox_to_anchor=(0.5, -0.17), ncol=3, fontsize=8)
    ax[0].set_title("Kurva pemetaan (area abu = rentang 99% piksel citra gelap)")
    turunan = C / ((1 + rr) * np.log(10))
    ax[1].plot(rr, turunan, color=WARNA[0])
    ax[1].axhline(1, color="#666666", lw=0.8, ls="--")
    ax[1].text(150, 1.15, "ds/dr = 1 (tidak berubah)", fontsize=8, color="#666666")
    ax[1].set_yscale("log")
    ax[1].set_yticks([0.2, 0.5, 1, 2, 5, 10, 20, 46])
    ax[1].set_yticklabels(["0,2", "0,5", "1", "2", "5", "10", "20", "46"])
    ax[1].minorticks_off()
    ax[1].set_xlabel("intensitas asal r")
    ax[1].set_ylabel("kemiringan ds/dr (skala log)")
    ax[1].set_title("Log meregangkan nada gelap (ds/dr > 1)\ndan memampatkan nada terang (ds/dr < 1)")
    fig.tight_layout()
    simpan(fig, "log_02_kurva_transformasi.png")
    plt.close(fig)

    # ---------------- Grafik 3: hasil citra ----------------
    fig, ax = plt.subplots(2, 4, figsize=(13, 7))
    panel = [("Referensi terang (tidak diketahui)", terang_u8)] + list(hasil.items())
    for a, (nm, img) in enumerate(panel):
        axx = ax.ravel()[a]
        axx.imshow(img, cmap="gray", vmin=0, vmax=255)
        axx.set_title(nm, fontsize=10)
        axx.set_xticks([])
        axx.set_yticks([])
        axx.grid(False)
    ax.ravel()[7].axis("off")
    ax.ravel()[7].text(0.0, 0.5, "Log & HE membuat rumah, pintu,\npohon dan tekstur rumput yang\n"
                       "tadinya hampir hitam terlihat lagi.\n\nNegatif hanya membalik warna,\n"
                       "bit-plane hanya mengambil 1 bit.", fontsize=10, va="center")
    fig.tight_layout()
    simpan(fig, "log_03_hasil_citra.png", CATATAN_SIMULASI)
    plt.close(fig)

    # ---------------- Grafik 4: histogram ----------------
    fig, ax = plt.subplots(1, 4, figsize=(13.5, 3.6), sharey=True)
    for a, (nm, c) in enumerate([("Citra gelap (input)", ABU), ("Transformasi log", WARNA[0]),
                                 ("Contrast stretching", WARNA[2]), ("Histogram equalization", WARNA[1])]):
        h = np.bincount(hasil[nm].ravel(), minlength=256) / hasil[nm].size * 100
        ax[a].bar(np.arange(256), h, width=1.0, color=c)
        ax[a].set_title(nm, fontsize=10)
        ax[a].set_xlim(0, 255)
        ax[a].set_xlabel("intensitas")
        ax[a].grid(axis="x", visible=False)
    ax[0].set_ylabel("% piksel")
    fig.suptitle("Histogram: citra gelap menumpuk di kiri; log & HE menyebarkannya ke seluruh rentang",
                 x=0.01, ha="left", fontweight="bold")
    fig.tight_layout()
    simpan(fig, "log_04_histogram.png", CATATAN_SIMULASI)
    plt.close(fig)

    # ---------------- Grafik 5: metrik ----------------
    nama_m = list(hasil)
    pendek = ["Gelap\n(input)", "Negatif", "Log", "Contrast\nstretching", "Bit-plane", "HE"]
    warna_m = [ABU, WARNA[4], WARNA[0], WARNA[2], WARNA[3], WARNA[1]]
    fig, ax = plt.subplots(1, 3, figsize=(13.5, 4.0))
    for a, (idx, jd, sat) in enumerate([(0, "Rata-rata kecerahan", ""),
                                        (2, "Piksel sangat gelap (< 50)", "%"),
                                        (4, "Detail di daerah gelap", "")]):
        vals = [metrik[n][idx] for n in nama_m]
        ax[a].bar(range(len(vals)), vals, color=warna_m, width=0.65)
        for x, v in enumerate(vals):
            ax[a].text(x, v + max(vals) * 0.02, f"{v:.1f}{sat}", ha="center", fontsize=8)
        ax[a].set_xticks(range(len(vals)), pendek, fontsize=8)
        ax[a].set_title(jd)
        ax[a].grid(axis="x", visible=False)
        ax[a].set_ylim(0, max(vals) * 1.15)
    ax[2].set_ylabel("rata-rata beda piksel bertetangga")
    fig.tight_layout()
    simpan(fig, "log_05_perbandingan_metrik.png", CATATAN_SIMULASI)
    plt.close(fig)

    # ---------------- Grafik 6: log untuk menampilkan spektrum Fourier ----------------
    F = np.fft.fftshift(np.abs(np.fft.fft2(terang - terang.mean())))
    fig, ax = plt.subplots(1, 2, figsize=(10, 4.6))
    ax[0].imshow(F, cmap="gray")
    ax[0].set_title("|F| apa adanya: hampir hitam semua")
    ax[1].imshow(np.log10(1 + F), cmap="gray")
    ax[1].set_title("log10(1 + |F|): pola frekuensi terlihat")
    for a in ax:
        a.set_xticks([])
        a.set_yticks([])
        a.grid(False)
    rasio = F.max() / np.median(F[F > 0])
    print(f"Spektrum Fourier: nilai maks / median = {rasio:,.0f} kali -> setelah log10(1+|F|) "
          f"rentangnya {np.log10(1+F).min():.2f}..{np.log10(1+F).max():.2f}")
    fig.suptitle("Log juga memampatkan rentang nilai yang sangat lebar (contoh: spektrum Fourier)",
                 x=0.01, ha="left", fontweight="bold")
    fig.tight_layout()
    simpan(fig, "log_06_log_untuk_rentang_lebar.png", CATATAN_SIMULASI)
    plt.close(fig)

    print("\nKesimpulan: transformasi log s = c·log(1+r) memperbesar perbedaan antar nilai gelap")
    print("(kemiringan > 1 untuk r kecil), sehingga detail citra gelap kembali terlihat.")
    print("Histogram equalization menyebarkan histogram paling merata (hasil terbaik di jurnal).")


def main():
    r, s = bagian_a()
    bagian_b(r, s)


if __name__ == "__main__":
    main()
    if matplotlib.get_backend().lower() not in ("agg", "pdf", "svg", "ps", "cairo", "template"):
        plt.show()
