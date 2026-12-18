# -*- coding: utf-8 -*-
"""
=====================================================================
 UAS MATEMATIKA INFORMATIKA II
 06. DISCRETE FOURIER TRANSFORM (DFT) - WATERMARKING CITRA
---------------------------------------------------------------------
 Jurnal : Solikhin, M., Pratama, Y., Pasaribu, P., Rumahorbo, J., &
          Simanullang, B. (2022). Analisis Watermarking Menggunakan
          Metode Discrete Cosine Transform (DCT) dan Discrete Fourier
          Transform (DFT). Jurnal Sistem Cerdas, 5(3), 155-170.
 Link   : https://apic.id/jurnal/index.php/jsc/article/view/192
 DOI    : https://doi.org/10.37396/jsc.v5i3.192
---------------------------------------------------------------------
 Rumus:
   DFT 1-D : X[k] = SUM_{n=0}^{N-1} x[n] e^(-j 2 pi k n / N)
   IDFT    : x[n] = (1/N) SUM_k X[k] e^(+j 2 pi k n / N)
   DFT 2-D : F(u,v) = SUM_x SUM_y f(x,y) e^(-j 2 pi (u x / M + v y / N))
             dalam bentuk matriks: F = W_M  f  W_N^T,  W_N[k,n] = e^(-j2pi kn/N)
   Watermark (pada magnitudo frekuensi tengah, tanpa mengubah fase):
             |F'(u,v)| = rata-rata |F| 8 tetangga + delta * s,  s = +1 (bit 1) / -1 (bit 0)
             ekstraksi: bit = 1 jika |F(u,v)| > rata-rata |F| tetangganya
   Korelasi (ukuran kemiripan watermark asli vs hasil ekstraksi, seperti jurnal):
             r = SUM (a-abar)(b-bbar) / sqrt(SUM(a-abar)^2 * SUM(b-bbar)^2)
---------------------------------------------------------------------
 BAGIAN A - DFT 4 titik, IDFT, DFT 2-D 2x2 & sisip watermark (sama dgn manual)
 BAGIAN B - watermarking citra 128x128 dengan DFT + uji serangan + grafik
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
CATATAN_SIMULASI = "Catatan: citra host & logo watermark dibuat program (SINTETIS), bukan citra jurnal."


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


def fmt(z):
    re = 0.0 if abs(z.real) < 5e-10 else z.real
    im = 0.0 if abs(z.imag) < 5e-10 else z.imag
    if im == 0:
        return f"{re:.4f}"
    if re == 0:
        return f"{im:.4f}j"
    return f"{re:.4f}{'+' if im >= 0 else '-'}{abs(im):.4f}j"


def matriks_dft(N):
    n = np.arange(N)
    return np.exp(-2j * np.pi * np.outer(n, n) / N)


def dft1(x):
    return matriks_dft(len(x)) @ np.asarray(x, dtype=complex)


def idft1(X):
    N = len(X)
    return (np.conj(matriks_dft(N)) @ X) / N


def dft2(f):
    M, N = f.shape
    return matriks_dft(M) @ f @ matriks_dft(N).T


def idft2(F):
    M, N = F.shape
    return (np.conj(matriks_dft(M)) @ F @ np.conj(matriks_dft(N)).T) / (M * N)


# ------------------------------------------------------------------
# BAGIAN A
# ------------------------------------------------------------------
def bagian_a():
    garis("BAGIAN A - DFT DARI DEFINISI (cocokkan dengan perhitungan_manual.md)")
    x = np.array([1, 2, 3, 4], dtype=float)
    N = len(x)
    print(f"(1) DFT 1-D, x = {x.astype(int).tolist()}, N = {N},  W4 = e^(-j pi/2) = -j")
    W = matriks_dft(N)
    print("    Matriks DFT W4 (baris k, kolom n):")
    for k in range(N):
        print("     [" + ", ".join(f"{fmt(w):>8}" for w in W[k]) + "]")
    X = dft1(x)
    for k in range(N):
        suku = " + ".join(f"{int(x[n])}*({fmt(W[k, n])})" for n in range(N))
        print(f"    X[{k}] = {suku} = {fmt(X[k])}   |X[{k}]| = {abs(X[k]):.4f}")
    xr = idft1(X)
    print(f"(2) IDFT kembali ke sinyal: {[fmt(v) for v in xr]}")

    print("\n(3) DFT 2-D blok citra 2x2,  f = [[1, 2], [3, 4]]")
    f = np.array([[1, 2], [3, 4]], dtype=float)
    F = dft2(f)
    for u in range(2):
        for v in range(2):
            print(f"    F({u},{v}) = {fmt(F[u, v])}")
    alpha = 4.0
    print(f"\n(4) Sisipkan 1 bit watermark (bit = 1) di koefisien F(1,1): F'(1,1) = F(1,1) + alpha,"
          f" alpha = {alpha:.0f}")
    Fw = F.copy()
    Fw[1, 1] += alpha
    fw = idft2(Fw).real
    print("    F' =", [[fmt(Fw[u, v]) for v in range(2)] for u in range(2)])
    print("    citra ber-watermark f' = IDFT2(F') =", np.round(fw, 4).tolist())
    print(f"    perubahan piksel = f' - f = {np.round(fw - f, 4).tolist()}  (masing-masing alpha/4 = {alpha/4:.0f})")
    Fe = dft2(fw)
    print(f"(5) Ekstraksi: F'(1,1) - F(1,1) = {fmt(Fe[1, 1])} - {fmt(F[1, 1])} = "
          f"{(Fe[1,1]-F[1,1]).real:.4f} > 0  -> bit = 1")
    return x, X, f, F, fw, Fw


# ------------------------------------------------------------------
# BAGIAN B
# ------------------------------------------------------------------
def buat_citra_host(n=128, seed=4):
    rng = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:n, 0:n] / n
    img = 90 + 60 * xx + 30 * np.sin(6 * yy) * np.cos(4 * xx)
    img += 50 * (((xx - 0.3) ** 2 + (yy - 0.35) ** 2) < 0.03)
    img -= 40 * ((np.abs(xx - 0.7) < 0.12) & (np.abs(yy - 0.65) < 0.2))
    img += 25 * np.sin(40 * xx * yy)
    img += rng.normal(0, 4, img.shape)
    return np.clip(img, 0, 255)


def buat_logo(n=16):
    """Logo biner 16x16 berbentuk huruf 'UAS' sederhana."""
    L = np.zeros((n, n), int)
    L[3:13, 1] = L[3:13, 4] = 1
    L[12, 1:5] = 1                               # U
    L[3:13, 6] = L[3:13, 9] = 1
    L[3, 6:10] = L[7, 6:10] = 1                  # A
    L[3, 11:15] = L[7, 11:15] = L[12, 11:15] = 1
    L[3:8, 11] = L[7:13, 14] = 1                 # S
    return L


def posisi_sisip(n, jumlah, kunci=2024):
    """Posisi frekuensi tengah (setengah bidang, indeks genap) yang dipilih dengan kunci rahasia."""
    rng = np.random.default_rng(kunci)
    u, v = np.mgrid[0:n, 0:n]
    us = np.where(u > n // 2, u - n, u)
    vs = np.where(v > n // 2, v - n, v)
    r = np.sqrt(us ** 2 + vs ** 2)
    calon = np.argwhere((r >= 6) & (r <= 28) & ((vs > 0) | ((vs == 0) & (us > 0)))
                        & (us % 2 == 0) & (vs % 2 == 0))
    return calon[rng.permutation(len(calon))[:jumlah]]


def rata_tetangga(M, u, v):
    n = M.shape[0]
    return np.mean([M[(u + du) % n, (v + dv) % n] for du in (-1, 0, 1) for dv in (-1, 0, 1)
                    if (du, dv) != (0, 0)])


def sisip_dft(img, bits, delta=2500.0):
    n = img.shape[0]
    F = dft2(img)
    pos = posisi_sisip(n, len(bits))
    mag, fase = np.abs(F), np.angle(F)
    for (u, v), b in zip(pos, bits):
        s = 1 if b else -1
        target = max(rata_tetangga(mag, u, v) + s * delta, 0.0)
        for (uu, vv) in ((u, v), ((-u) % n, (-v) % n)):      # jaga simetri konjugat
            mag[uu, vv] = target
    Fw = mag * np.exp(1j * fase)                               # fase tidak diubah
    return idft2(Fw).real


def ekstrak_dft(img_uji, n_bit):
    """Ekstraksi buta (tidak butuh citra asli): bandingkan |F| dengan rata-rata tetangganya."""
    n = img_uji.shape[0]
    B = np.abs(dft2(img_uji))
    pos = posisi_sisip(n, n_bit)
    return np.array([B[u, v] > rata_tetangga(B, u, v) for (u, v) in pos]).astype(int)


def sisip_lsb(img, bits, kunci=2024):
    rng = np.random.default_rng(kunci)
    out = np.round(img).astype(int).ravel()
    idx = rng.permutation(out.size)[:len(bits)]
    out[idx] = (out[idx] & ~1) | bits
    return out.reshape(img.shape).astype(float)


def ekstrak_lsb(img_uji, n_bit, kunci=2024):
    rng = np.random.default_rng(kunci)
    v = np.clip(np.round(img_uji), 0, 255).astype(int).ravel()
    idx = rng.permutation(v.size)[:n_bit]
    return v[idx] & 1


def korelasi(a, b):
    a = a.astype(float).ravel()
    b = b.astype(float).ravel()
    if a.std() == 0 or b.std() == 0:
        return 0.0
    return float(np.corrcoef(a, b)[0, 1])


def psnr(a, b):
    mse = np.mean((a - b) ** 2)
    return 10 * np.log10(255 ** 2 / mse)


def serangan(img, jenis, rng):
    if jenis == "Tanpa serangan":
        return img.copy()
    if jenis == "Noise Gaussian (sd 5)":
        return np.clip(img + rng.normal(0, 5, img.shape), 0, 255)
    if jenis == "Kecerahan +30":
        return np.clip(img + 30, 0, 255)
    if jenis == "Geser (5, 7) piksel":
        return np.roll(np.roll(img, 5, 0), 7, 1)
    if jenis == "Blur rata-rata 3x3":
        p = np.pad(img, 1, mode="wrap")
        return sum(p[i:i + img.shape[0], j:j + img.shape[1]] for i in range(3) for j in range(3)) / 9
    raise ValueError(jenis)


def bagian_b(x_m, X_m, f_m, F_m, fw_m, Fw_m):
    garis("BAGIAN B - STUDI KASUS: WATERMARKING CITRA DENGAN DFT (CITRA SINTETIS)")

    # ---- Grafik 1: contoh manual ----
    fig, ax = plt.subplots(1, 4, figsize=(14, 3.4))
    ax[0].stem(range(4), x_m, linefmt="#257de0", markerfmt="o", basefmt="#c2c2c2")
    ax[0].set_title("x[n] = [1, 2, 3, 4]")
    ax[0].set_xlabel("n")
    ax[1].bar(range(4), np.abs(X_m), color=WARNA[0], width=0.5)
    for k, v in enumerate(np.abs(X_m)):
        ax[1].text(k, v + 0.2, f"{v:.4f}", ha="center", fontsize=8)
    ax[1].set_title("|X[k]| hasil DFT")
    ax[1].set_xlabel("k")
    for a_, M, judul in ((ax[2], f_m, "blok asli f"), (ax[3], fw_m, "f' (ber-watermark)")):
        a_.imshow(M, cmap="gray", vmin=0, vmax=6)
        for (i, j), val in np.ndenumerate(M):
            a_.text(j, i, f"{val:.0f}", ha="center", va="center", fontsize=14,
                    color="white" if val < 3 else "#191919")
        a_.set_title(judul)
        a_.set_xticks([])
        a_.set_yticks([])
        a_.grid(False)
    simpan(fig, "dft_01_contoh_manual.png")

    # ---- Watermarking ----
    host = buat_citra_host()
    logo = buat_logo()
    bits = logo.ravel()
    n = host.shape[0]
    F = dft2(host)
    selisih_fft = np.abs(F - np.fft.fft2(host)).max()
    print(f"Citra host {n}x{n}, watermark logo biner 16x16 = {bits.size} bit")
    print(f"Cek DFT dari definisi vs FFT numpy: selisih maks = {selisih_fft:.2e} (hasilnya sama)")
    wm_dft = sisip_dft(host, bits)
    wm_lsb = sisip_lsb(host, bits)
    print(f"PSNR citra ber-watermark DFT = {psnr(host, wm_dft):.2f} dB (>= 30 dB = tidak terlihat mata)")
    print(f"PSNR citra ber-watermark LSB = {psnr(host, wm_lsb):.2f} dB")

    rng = np.random.default_rng(9)
    daftar = ["Tanpa serangan", "Noise Gaussian (sd 5)", "Kecerahan +30", "Geser (5, 7) piksel",
              "Blur rata-rata 3x3"]
    hasil = {}
    print("\nKorelasi watermark asli vs hasil ekstraksi (1 = sama persis):")
    print(f"   {'Serangan':<24} {'DFT':>8} {'LSB':>8}")
    for s in daftar:
        a_dft = serangan(wm_dft, s, rng)
        a_lsb = serangan(wm_lsb, s, rng)
        e_dft = ekstrak_dft(a_dft, bits.size)
        e_lsb = ekstrak_lsb(a_lsb, bits.size)
        hasil[s] = (korelasi(bits, e_dft), korelasi(bits, e_lsb), e_dft, e_lsb)
        print(f"   {s:<24} {hasil[s][0]:>8.4f} {hasil[s][1]:>8.4f}")

    # ---- Grafik 2: spektrum ----
    pos = posisi_sisip(n, bits.size)
    spek = np.log1p(np.abs(F))
    geser = lambda A: np.roll(np.roll(A, n // 2, 0), n // 2, 1)   # pusatkan frekuensi nol
    fig, ax = plt.subplots(1, 2, figsize=(10, 4.6))
    ax[0].imshow(host, cmap="gray", vmin=0, vmax=255)
    ax[0].set_title("Citra host")
    ax[1].imshow(geser(spek), cmap="Blues")
    py = (pos[:, 0] + n // 2) % n
    px = (pos[:, 1] + n // 2) % n
    ax[1].scatter(px, py, s=6, color=WARNA[1], label="posisi sisip (frekuensi tengah)")
    ax[1].scatter((n - px) % n, (n - py) % n, s=6, color=WARNA[1])
    ax[1].set_title("log |F(u,v)| (frekuensi 0 di tengah)")
    ax[1].legend(loc="lower left", fontsize=8)
    for a_ in ax:
        a_.set_xticks([])
        a_.set_yticks([])
        a_.grid(False)
    simpan(fig, "dft_02_spektrum_dft.png", CATATAN_SIMULASI)

    # ---- Grafik 3: hasil sisip ----
    fig, ax = plt.subplots(1, 3, figsize=(12, 4.2))
    ax[0].imshow(host, cmap="gray", vmin=0, vmax=255)
    ax[0].set_title("Asli")
    ax[1].imshow(wm_dft, cmap="gray", vmin=0, vmax=255)
    ax[1].set_title(f"Ber-watermark DFT (PSNR {psnr(host, wm_dft):.1f} dB)")
    im = ax[2].imshow((wm_dft - host), cmap="RdBu_r", vmin=-10, vmax=10)
    ax[2].set_title("Selisih piksel (halus)")
    fig.colorbar(im, ax=ax[2], shrink=0.8, label="perubahan nilai piksel")
    for a_ in ax:
        a_.set_xticks([])
        a_.set_yticks([])
        a_.grid(False)
    simpan(fig, "dft_03_citra_berwatermark.png", CATATAN_SIMULASI)

    # ---- Grafik 4: ekstraksi ----
    fig, ax = plt.subplots(2, len(daftar) + 1, figsize=(14, 5))
    ax[0, 0].imshow(logo, cmap="gray_r")
    ax[0, 0].set_title("Logo asli", fontsize=9)
    ax[1, 0].axis("off")
    for j, s in enumerate(daftar):
        rd, rl, ed, el = hasil[s]
        ax[0, j + 1].imshow(ed.reshape(16, 16), cmap="gray_r")
        ax[0, j + 1].set_title(f"{s}\nDFT r = {rd:.2f}", fontsize=8)
        ax[1, j + 1].imshow(el.reshape(16, 16), cmap="gray_r")
        ax[1, j + 1].set_title(f"LSB r = {rl:.2f}", fontsize=8)
    for a_ in ax.ravel():
        a_.set_xticks([])
        a_.set_yticks([])
        a_.grid(False)
    fig.suptitle("Hasil ekstraksi watermark: baris atas metode DFT, baris bawah metode spasial LSB",
                 x=0.01, ha="left", fontweight="bold")
    simpan(fig, "dft_04_ekstraksi_serangan.png", CATATAN_SIMULASI)

    # ---- Grafik 5: korelasi ----
    fig, ax = plt.subplots(figsize=(9, 4))
    y = np.arange(len(daftar))
    ax.barh(y - 0.18, [hasil[s][0] for s in daftar], height=0.34, color=WARNA[0], label="DFT")
    ax.barh(y + 0.18, [hasil[s][1] for s in daftar], height=0.34, color=WARNA[1], label="LSB (spasial)")
    ax.set_yticks(y)
    ax.set_yticklabels(daftar)
    ax.invert_yaxis()
    ax.set_xlim(-0.2, 1.1)
    ax.axvline(0, color="#c2c2c2", lw=1)
    ax.set_xlabel("korelasi watermark asli vs hasil ekstraksi")
    ax.set_title("Watermark DFT tetap terbaca setelah serangan; LSB mudah rusak")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.16), ncol=2)
    ax.grid(axis="y", visible=False)
    simpan(fig, "dft_05_korelasi_ketahanan.png", CATATAN_SIMULASI)

    print("\nKesimpulan: menyisipkan watermark di koefisien DFT (frekuensi tengah) membuatnya tak")
    print("terlihat sekaligus tahan noise, perubahan kecerahan, dan pergeseran (magnitudo DFT tidak")
    print("berubah bila citra digeser), sesuatu yang tidak dimiliki penyisipan langsung di piksel.")


def main():
    hasil = bagian_a()
    bagian_b(*hasil)


if __name__ == "__main__":
    main()
    if matplotlib.get_backend().lower() not in ("agg", "pdf", "svg", "ps", "cairo", "template"):
        plt.show()
