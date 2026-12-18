# -*- coding: utf-8 -*-
"""
=====================================================================
 UAS MATEMATIKA INFORMATIKA II
 08. NDVI (Normalized Difference Vegetation Index)
---------------------------------------------------------------------
 Jurnal : Denih, A., Anggraeni, I., & Runanto. (2024). Analisis Perubahan
          Luas Lahan Hijau di Kota Bogor dengan Citra Landsat 8 Menggunakan
          Normalized Difference Vegetation Index. Jurnal Teknologi
          Informasi dan Ilmu Komputer (JTIIK), 11(6).
 DOI    : https://doi.org/10.25126/jtiik.1168771
 DOAJ   : https://doaj.org/article/8bdb2f203e464ebebc63c8b3f363dadb
---------------------------------------------------------------------
 Rumus:
   NDVI = (NIR - Red) / (NIR + Red)        Landsat 8: NIR = Band 5, Red = Band 4
   Rentang -1..1 ; makin besar = vegetasi makin rapat
   Klasifikasi ambang (dipakai di program ini):
        NDVI < 0            -> Air / awan
        0   <= NDVI < 0.2   -> Non-vegetasi (bangunan, tanah)
        0.2 <= NDVI < 0.4   -> Vegetasi jarang
        NDVI >= 0.4         -> Vegetasi rapat
   Luas = jumlah piksel x 30 m x 30 m (= 900 m2 per piksel Landsat)
   Perubahan (%) = (Luas_akhir - Luas_awal) / Luas_awal x 100
   (NDFI - Normalized Difference Fraction Index - lihat penjelasan di README)
---------------------------------------------------------------------
 BAGIAN A - contoh citra 3x3 piksel (angka SAMA dengan perhitungan_manual.md)
 BAGIAN B - perubahan lahan hijau 2015 vs 2020 (citra simulasi) + grafik
 Cara menjalankan : python main.py      (butuh numpy, matplotlib)
=====================================================================
"""
import os
import sys

import numpy as np
import matplotlib
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap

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
CATATAN_SIMULASI = ("Catatan: citra adalah citra SIMULASI mirip Landsat 8 (Band 4 & 5), bukan citra asli "
                    "Kota Bogor dari jurnal.")
KELAS = ["Air/awan", "Non-vegetasi", "Vegetasi jarang", "Vegetasi rapat"]
# warna kelas: biru (air), abu (non-vegetasi), hijau muda, hijau tua - urutan bermakna (ordinal)
CMAP_KELAS = ListedColormap(["#257de0", "#c2c2c2", "#84d18f", "#008a17"])
LUAS_PIKSEL = 30 * 30  # m2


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


def ndvi(nir, red):
    nir = np.asarray(nir, float)
    red = np.asarray(red, float)
    with np.errstate(divide="ignore", invalid="ignore"):
        v = (nir - red) / (nir + red)
    return np.where((nir + red) == 0, 0.0, v)


def klasifikasi(v):
    v = np.round(v, 6)            # hindari galat pembulatan komputer (0,39999999 dianggap 0,4)
    k = np.zeros(v.shape, int)
    k[v >= 0] = 1
    k[v >= 0.2] = 2
    k[v >= 0.4] = 3
    return k


# ------------------------------------------------------------------
# BAGIAN A
# ------------------------------------------------------------------
def bagian_a():
    garis("BAGIAN A - CONTOH 3x3 PIKSEL (cocokkan dengan perhitungan_manual.md)")
    nir = np.array([[0.45, 0.40, 0.30], [0.35, 0.50, 0.20], [0.25, 0.15, 0.05]])
    red = np.array([[0.05, 0.10, 0.10], [0.15, 0.10, 0.20], [0.15, 0.10, 0.10]])
    v = ndvi(nir, red)
    k = klasifikasi(v)
    print("Reflektan NIR (Band 5):", nir.tolist())
    print("Reflektan Red (Band 4):", red.tolist())
    print("\nPerhitungan NDVI tiap piksel:")
    for i in range(3):
        for j in range(3):
            print(f"   ({i+1},{j+1}): ({nir[i,j]:.2f} - {red[i,j]:.2f}) / ({nir[i,j]:.2f} + {red[i,j]:.2f}) = "
                  f"{nir[i,j]-red[i,j]:.2f} / {nir[i,j]+red[i,j]:.2f} = {v[i,j]:.4f}  -> {KELAS[k[i,j]]}")
    jumlah = np.bincount(k.ravel(), minlength=4)
    print("\nJumlah piksel per kelas:", {KELAS[c]: int(jumlah[c]) for c in range(4)})
    veg = int(jumlah[2] + jumlah[3])
    print(f"Piksel vegetasi (NDVI >= 0,2) = {veg} -> luas = {veg} x {LUAS_PIKSEL} m2 = {veg*LUAS_PIKSEL} m2")

    nir2, red2 = nir.copy(), red.copy()
    nir2[1, 2], red2[1, 2] = 0.40, 0.10        # piksel (2,3) ditanami pohon pada 2020
    v2 = ndvi(nir2, red2)
    k2 = klasifikasi(v2)
    veg2 = int(np.sum(k2 >= 2))
    print(f"\nTahun berikutnya piksel (2,3): NIR 0,40, Red 0,10 -> NDVI = {v2[1,2]:.4f} -> {KELAS[k2[1,2]]}")
    print(f"Piksel vegetasi baru = {veg2} -> luas = {veg2*LUAS_PIKSEL} m2")
    print(f"Perubahan luas = {veg2*LUAS_PIKSEL} - {veg*LUAS_PIKSEL} = {(veg2-veg)*LUAS_PIKSEL} m2"
          f" = {(veg2-veg)/veg*100:.2f}% dari luas awal")

    print("\nSifat rasio: bila piksel (1,1) tertutup bayangan (kedua band x 0,5):")
    print(f"   NDVI = ({nir[0,0]*0.5:.3f} - {red[0,0]*0.5:.3f}) / ({nir[0,0]*0.5:.3f} + {red[0,0]*0.5:.3f})"
          f" = {ndvi(nir[0,0]*0.5, red[0,0]*0.5):.4f}  (tetap sama)")
    return nir, red, v, k


# ------------------------------------------------------------------
# BAGIAN B
# ------------------------------------------------------------------
def medan_halus(rng, n, skala):
    """Bidang acak halus (untuk pola tutupan lahan)."""
    z = rng.normal(size=(n, n))
    F = np.fft.fft2(z)
    f = np.fft.fftfreq(n)
    r = np.sqrt(f[:, None] ** 2 + f[None, :] ** 2)
    F *= np.exp(-(r * skala) ** 2)
    m = np.fft.ifft2(F).real
    return (m - m.mean()) / m.std()


def buat_scene(rng, n=200, tahun=2015, dasar=None):
    yy, xx = np.mgrid[0:n, 0:n]
    if dasar is None:
        dasar = medan_halus(rng, n, 25)
    pusat_kota = np.exp(-(((xx - 95) / 55) ** 2 + ((yy - 85) / 45) ** 2))
    skor_veg = dasar - 2.2 * pusat_kota
    if tahun == 2020:
        selatan = (yy > 130)
        skor_veg = skor_veg + 0.9 * selatan * (1 + 0.3 * np.sin(xx / 15))   # program RTH di selatan
        skor_veg = skor_veg - 0.25 * pusat_kota
    kelas = np.full((n, n), 1)                       # non-vegetasi
    kelas[skor_veg > -0.35] = 2                      # vegetasi jarang
    kelas[skor_veg > 0.25] = 3                       # vegetasi rapat
    sungai = np.abs(yy - (40 + 0.55 * xx + 10 * np.sin(xx / 20))) < 3.5
    kelas[sungai] = 0
    return kelas, dasar


def reflektan(rng, kelas):
    """Reflektan Red, NIR, Green per kelas + noise + variasi iluminasi (bayangan bukit)."""
    n = kelas.shape[0]
    tabel = {0: (0.05, 0.02, 0.06), 1: (0.16, 0.21, 0.13), 2: (0.09, 0.27, 0.10), 3: (0.04, 0.38, 0.08)}
    red = np.zeros(kelas.shape)
    nir = np.zeros(kelas.shape)
    hijau = np.zeros(kelas.shape)
    for c, (r, ni, g) in tabel.items():
        m = kelas == c
        red[m] = r + rng.normal(0, 0.015, m.sum())
        nir[m] = ni + rng.normal(0, 0.03, m.sum())
        hijau[m] = g + rng.normal(0, 0.01, m.sum())
    iluminasi = 0.9 + 0.3 * medan_halus(rng, n, 12)          # terang-gelap akibat topografi
    iluminasi = np.clip(iluminasi, 0.45, 1.4)
    return (np.clip(red * iluminasi, 0.001, 1), np.clip(nir * iluminasi, 0.001, 1),
            np.clip(hijau * iluminasi, 0.001, 1), kelas)


def bagian_b(nir_m, red_m, v_m, k_m):
    garis("BAGIAN B - STUDI KASUS: PERUBAHAN LAHAN HIJAU 2015 vs 2020 (CITRA SIMULASI)")

    # ---- Grafik 1: contoh manual ----
    fig, ax = plt.subplots(1, 4, figsize=(14, 3.6))
    for a_, M, judul, cmap, vmin, vmax in ((ax[0], nir_m, "NIR (Band 5)", "Greys_r", 0, 0.6),
                                           (ax[1], red_m, "Red (Band 4)", "Greys_r", 0, 0.6),
                                           (ax[2], v_m, "NDVI", "BrBG", -1, 1)):
        a_.imshow(M, cmap=cmap, vmin=vmin, vmax=vmax)
        for (i, j), val in np.ndenumerate(M):
            gelap = (val < 0.3) if cmap == "Greys_r" else (abs(val) > 0.6)
            a_.text(j, i, f"{val:.2f}" if cmap == "Greys_r" else f"{val:.4f}", ha="center", va="center",
                    fontsize=10, color="white" if gelap else "#191919")
        a_.set_title(judul)
    ax[3].imshow(k_m, cmap=CMAP_KELAS, vmin=0, vmax=3)
    for (i, j), val in np.ndenumerate(k_m):
        ax[3].text(j, i, KELAS[val].replace(" ", "\n"), ha="center", va="center", fontsize=7.5,
                   color="white" if val in (0, 3) else "#191919")
    ax[3].set_title("Kelas")
    for a_ in ax:
        a_.set_xticks([])
        a_.set_yticks([])
        a_.grid(False)
    simpan(fig, "ndvi_01_contoh_manual.png")

    rng = np.random.default_rng(12)
    kelas15, dasar = buat_scene(rng, tahun=2015)
    kelas20, _ = buat_scene(rng, tahun=2020, dasar=dasar)
    red15, nir15, g15, _ = reflektan(rng, kelas15)
    red20, nir20, g20, _ = reflektan(rng, kelas20)
    nd15, nd20 = ndvi(nir15, red15), ndvi(nir20, red20)
    k15, k20 = klasifikasi(nd15), klasifikasi(nd20)
    n = k15.shape[0]
    print(f"Citra {n}x{n} piksel Landsat (30 m) = {n*n*LUAS_PIKSEL/1e6:.2f} km2")
    luas = {}
    for th, k in ((2015, k15), (2020, k20)):
        cnt = np.bincount(k.ravel(), minlength=4)
        luas[th] = cnt * LUAS_PIKSEL / 1e6
        print(f"Tahun {th}: " + ", ".join(f"{KELAS[c]} {luas[th][c]:.2f} km2" for c in range(4)))
    veg15 = luas[2015][2] + luas[2015][3]
    veg20 = luas[2020][2] + luas[2020][3]
    print(f"Luas vegetasi 2015 = {veg15:.2f} km2, 2020 = {veg20:.2f} km2")
    print(f"Perubahan = {veg20-veg15:+.2f} km2 = {(veg20-veg15)/veg15*100:+.2f}%  "
          "(jurnal: Kota Bogor +4,46 km2, laju perubahan 14,4%)")
    akurasi = ((k20 >= 2) == (kelas20 >= 2)).mean()
    print(f"Ketepatan NDVI memisahkan vegetasi vs bukan vegetasi (2020) = {akurasi*100:.2f}%")

    # ---- Grafik 2: komposit false color ----
    def komposit(nir, red, g):
        rgb = np.dstack([nir, red, g])
        return np.clip(rgb / np.percentile(rgb, 99.5), 0, 1)
    fig, ax = plt.subplots(1, 2, figsize=(10, 4.8))
    for a_, (nir, red, g, th) in zip(ax, ((nir15, red15, g15, 2015), (nir20, red20, g20, 2020))):
        a_.imshow(komposit(nir, red, g))
        a_.set_title(f"Komposit false color {th} (merah = vegetasi)")
        a_.set_xticks([])
        a_.set_yticks([])
        a_.grid(False)
    simpan(fig, "ndvi_02_komposit_false_color.png", CATATAN_SIMULASI)

    # ---- Grafik 3: peta NDVI & perubahan ----
    fig, ax = plt.subplots(1, 3, figsize=(15, 4.6))
    for a_, nd, th in ((ax[0], nd15, 2015), (ax[1], nd20, 2020)):
        im = a_.imshow(nd, cmap="BrBG", vmin=-1, vmax=1)
        a_.set_title(f"NDVI {th}")
    fig.colorbar(im, ax=ax[:2], shrink=0.8, label="NDVI (coklat = tidak hijau, hijau = vegetasi)")
    im2 = ax[2].imshow(nd20 - nd15, cmap="RdBu", vmin=-0.6, vmax=0.6)
    ax[2].set_title("Perubahan NDVI (2020 - 2015)")
    fig.colorbar(im2, ax=ax[2], shrink=0.8, label="biru = makin hijau, merah = berkurang")
    for a_ in ax:
        a_.set_xticks([])
        a_.set_yticks([])
        a_.grid(False)
    simpan(fig, "ndvi_03_peta_ndvi_dan_perubahan.png", CATATAN_SIMULASI)

    # ---- Grafik 4: luas per kelas ----
    fig, ax = plt.subplots(1, 2, figsize=(13, 4.4), gridspec_kw=dict(width_ratios=[1, 1.4]))
    im = ax[0].imshow(k20, cmap=CMAP_KELAS, vmin=0, vmax=3)
    ax[0].set_title("Peta kelas NDVI 2020")
    ax[0].set_xticks([])
    ax[0].set_yticks([])
    ax[0].grid(False)
    from matplotlib.patches import Patch
    ax[0].legend(handles=[Patch(color=CMAP_KELAS(c), label=KELAS[c]) for c in range(4)],
                 loc="upper center", bbox_to_anchor=(0.5, -0.02), ncol=2, fontsize=8)
    x = np.arange(4)
    ax[1].bar(x - 0.2, luas[2015], width=0.38, color="#9dc8f7", label="2015")
    ax[1].bar(x + 0.2, luas[2020], width=0.38, color="#1b64be", label="2020")
    for i in range(4):
        ax[1].text(i - 0.2, luas[2015][i] + 0.1, f"{luas[2015][i]:.2f}", ha="center", fontsize=8)
        ax[1].text(i + 0.2, luas[2020][i] + 0.1, f"{luas[2020][i]:.2f}", ha="center", fontsize=8)
    ax[1].set_xticks(x)
    ax[1].set_xticklabels(KELAS)
    ax[1].set_ylabel("luas (km2)")
    ax[1].set_title(f"Luas per kelas: vegetasi {veg15:.2f} -> {veg20:.2f} km2 ({(veg20-veg15)/veg15*100:+.1f}%)")
    ax[1].legend()
    ax[1].grid(axis="x", visible=False)
    simpan(fig, "ndvi_04_luas_per_kelas.png", CATATAN_SIMULASI)

    # ---- Grafik 5: kenapa NDVI (iluminasi) ----
    veg_mask = kelas15 >= 2
    non_mask = kelas15 == 1
    fig, ax = plt.subplots(1, 3, figsize=(14, 3.8))
    data = ((red15, "Red saja"), (nir15, "NIR saja"), (nd15, "NDVI"))
    for a_, (arr, judul) in zip(ax, data):
        a = arr[veg_mask]
        b = arr[non_mask]
        sep = abs(a.mean() - b.mean()) / np.sqrt(0.5 * (a.var() + b.var()))
        bins = np.linspace(min(a.min(), b.min()), max(a.max(), b.max()), 60)
        a_.hist(b, bins=bins, color=WARNA[1], alpha=0.7, label="non-vegetasi")
        a_.hist(a, bins=bins, color=WARNA[5], alpha=0.7, label="vegetasi")
        a_.set_title(f"{judul}: daya pisah d = {sep:.2f}")
        a_.set_xlabel("nilai")
        a_.legend(fontsize=8)
    ax[0].set_ylabel("jumlah piksel")
    fig.suptitle("Dengan variasi terang-gelap (bayangan), NDVI paling jelas memisahkan vegetasi",
                 x=0.01, ha="left", fontweight="bold")
    fig.tight_layout()
    simpan(fig, "ndvi_05_kenapa_ndvi.png", CATATAN_SIMULASI)

    # ---- Grafik 6: histogram NDVI 2015 vs 2020 ----
    fig, ax = plt.subplots(figsize=(8.5, 4))
    bins = np.linspace(-1, 1, 80)
    ax.hist(nd15.ravel(), bins=bins, histtype="step", lw=2, color="#9dc8f7", label="2015")
    ax.hist(nd20.ravel(), bins=bins, histtype="step", lw=2, color="#1b64be", label="2020")
    for t in (0, 0.2, 0.4):
        ax.axvline(t, color="#666666", lw=1)
    ax.text(0.41, ax.get_ylim()[1] * 0.92, "ambang 0 / 0,2 / 0,4", fontsize=8, color="#666666")
    ax.set_xlabel("NDVI")
    ax.set_ylabel("jumlah piksel")
    ax.set_title("Sebaran NDVI bergeser ke kanan pada 2020 (lebih hijau)")
    ax.legend(loc="upper left")
    simpan(fig, "ndvi_06_histogram_ndvi.png", CATATAN_SIMULASI)

    print("\nKesimpulan: NDVI memanfaatkan sifat daun (memantulkan NIR, menyerap Red). Karena berupa")
    print("rasio, NDVI tidak terpengaruh terang-gelap citra, sehingga luas lahan hijau antar tahun")
    print("bisa dihitung dan dibandingkan secara otomatis.")


def main():
    hasil = bagian_a()
    bagian_b(*hasil)


if __name__ == "__main__":
    main()
    if matplotlib.get_backend().lower() not in ("agg", "pdf", "svg", "ps", "cairo", "template"):
        plt.show()
