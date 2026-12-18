"""Experiment 3 - detrending as high-pass filtering: compare 5 filters.

Kepler-10 PDCSAP, real transits of b and c removed, then a box transit of
known depth is injected. For every filter and window length we measure
 - depth retention  (measured depth / injected depth)
 - residual noise   (CDPP-like on 6.5 h)
plus the frequency response of the linear filters and the spectrum
before/after detrending.
"""
import sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))  # needed with python -I
import numpy as np
import common as c

args = c.get_args(__doc__)
plt = c.plot_style()
from scipy import signal  # noqa: E402
from astropy.timeseries import LombScargle  # noqa: E402

KIC = 11904151
METHODS = ["mean", "median", "savgol", "biweight", "fft"]
NAMES = {"mean": "media mobile", "median": "mediana mobile", "savgol": "Savitzky–Golay (ord. 2)",
         "biweight": "biweight (wotan)", "fft": "passa-alto FFT ideale"}
WINDOWS = [0.25, 0.5, 0.75, 1.0, 1.5, 2.0, 3.0]
DEPTH = 300e-6
P_INJ = 7.3
DURS_H = [2.0, 8.0]

d = c.get_lc(KIC, args.data)
cat = {r["kepler_name"]: r for r in c.koi_for_kic(KIC, args.data)}
g = c.quality_mask(d)
t, f = d["time"][g], c.normalise_per_quarter(d["time"][g], d["pdc"][g], d["quarter"][g])
real = np.zeros(len(t), bool)
for k in ("Kepler-10 b", "Kepler-10 c"):
    r = cat[k]
    real |= c.transit_mask(t, float(r["koi_period"]), float(r["koi_time0bk"]),
                           float(r["koi_duration"]) / 24, factor=2.0)
t, f = t[~real], f[~real]
t0_inj = t.min() + 1.3
print(f"{len(t)} samples after removing real transits")

res = {"depth_injected_ppm": DEPTH * 1e6, "P_inj": P_INJ, "retention": {}, "cdpp": {}, "time_s": {}}
for Dh in DURS_H:
    D = Dh / 24
    fi = c.inject_box(t, f, P_INJ, t0_inj, DEPTH, D)
    intr = c.transit_mask(t, P_INJ, t0_inj, D, factor=1.0)
    for m in METHODS:
        key = f"{m}_D{Dh:g}h"
        res["retention"][key] = []
        for w in WINDOWS:
            flat, _ = c.detrend(t, fi, w, m)
            meas = np.median(flat[~intr]) - np.mean(flat[intr])   # global baseline, as BLS
            res["retention"][key].append(meas / DEPTH)
        print(key, np.round(res["retention"][key], 3))

res["noise_on_D"] = {}
for m in METHODS:
    res["cdpp"][m] = []
    for Dh in DURS_H:
        res["noise_on_D"][f"{m}_D{Dh:g}h"] = []
    for w in WINDOWS:
        ts = time.perf_counter()
        flat, _ = c.detrend(t, f, w, m)
        if w == 1.0:
            res["time_s"][m] = time.perf_counter() - ts
        res["cdpp"][m].append(c.cdpp(t, flat))
        for Dh in DURS_H:   # noise averaged over the transit duration itself
            res["noise_on_D"][f"{m}_D{Dh:g}h"].append(c.cdpp(t, flat, hours=Dh))
    print(m, "cdpp", np.round(res["cdpp"][m], 1), "time@1d", round(res["time_s"][m], 2))
res["cdpp_before"] = c.cdpp(t, f)
# SNR proxy of ONE transit: retained depth / noise averaged over the transit duration
res["snr_proxy"] = {k: [DEPTH * 1e6 * r / n for r, n in zip(v, res["noise_on_D"][k])]
                    for k, v in res["retention"].items()}
for k, v in res["snr_proxy"].items():
    print("snr_proxy", k, np.round(v, 1))
res["windows"] = WINDOWS

# --------------------------------------------------------------- fig: retention + noise
fig, ax = plt.subplots(1, 3, figsize=(12, 3.6))
for j, Dh in enumerate(DURS_H):
    for i, m in enumerate(METHODS):
        ax[j].plot(WINDOWS, res["retention"][f"{m}_D{Dh:g}h"], "o-", color=c.C[i], ms=4, label=NAMES[m])
    ax[j].axhline(1, color=c.INK2, lw=0.8, ls=":")
    ax[j].axvline(3 * Dh / 24, color=c.INK2, lw=0.8, ls="--")
    ax[j].text(3 * Dh / 24, 0.05, " 3×D", color=c.INK2, fontsize=8)
    ax[j].set_ylim(0, 1.15)
    ax[j].set_xlabel("lunghezza finestra [giorni]")
    ax[j].set_ylabel("profondità misurata / iniettata")
    ax[j].set_title(f"transito iniettato: D = {Dh:g} h, δ = 300 ppm")
for i, m in enumerate(METHODS):
    ax[2].plot(WINDOWS, res["cdpp"][m], "o-", color=c.C[i], ms=4, label=NAMES[m])
ax[2].set_xlabel("lunghezza finestra [giorni]")
ax[2].set_ylabel("rumore su 6.5 h [ppm]")
ax[2].set_title(f"rumore residuo (prima del detrending: {res['cdpp_before']:.0f} ppm)")
ax[0].legend(fontsize=7, loc="lower right")
fig.tight_layout()
fig.savefig(c.FIG_DIR / "e3_detrending_profondita_rumore.png")
plt.close(fig)

# --------------------------------------------------------------- fig: shoulders example
D = 8 / 24
fi = c.inject_box(t, f, P_INJ, t0_inj, DEPTH, D)
tc = t0_inj + P_INJ * 20
m = np.abs(t - tc) < 1.5
fig, ax = plt.subplots(1, 2, figsize=(11, 3.4))
ax[0].plot(t[m] - tc, 1e6 * (fi[m] - 1), ".", ms=3, color="#a9a9a9", label="dati (transito 8 h iniettato)")
for i, mm in enumerate(["mean", "median", "biweight"]):
    _, tr = c.detrend(t, fi, 0.75, mm)
    ax[0].plot(t[m] - tc, 1e6 * (tr[m] - 1), color=c.C[METHODS.index(mm)], lw=2, label=f"trend: {NAMES[mm]}")
ax[0].set_title("Trend stimato con finestra 0.75 d (≈ 2.25 D)")
ax[0].set_xlabel("giorni dal centro del transito")
ax[0].set_ylabel("[ppm]")
ax[0].legend(fontsize=7)
ph = c.fold(t, P_INJ, t0_inj) * 24
mm2 = np.abs(ph) < 30
for i, mm in enumerate(["mean", "median", "biweight"]):
    flat, _ = c.detrend(t, fi, 0.75, mm)
    xb, yb = c.binned(ph[mm2], 1e6 * (flat[mm2] - 1), 80, (-30, 30))
    ax[1].plot(xb, yb, "o-", ms=3, color=c.C[METHODS.index(mm)], label=NAMES[mm])
ax[1].plot([-30, -4, -4, 4, 4, 30], [0, 0, -300, -300, 0, 0], color=c.INK, lw=1, label="iniettato")
ax[1].set_title("Curva ripiegata dopo il detrending: la media crea 'spalle'")
ax[1].set_xlabel("ore dal centro del transito")
ax[1].set_ylabel("[ppm]")
ax[1].legend(fontsize=7)
fig.tight_layout()
fig.savefig(c.FIG_DIR / "e3_detrending_spalle.png")
plt.close(fig)

# --------------------------------------------------------------- fig: frequency response
Ts = c.KEPLER_CADENCE
L = int(round(1.0 / Ts)) | 1                     # 1-day window, odd
fr = np.linspace(0, 12, 2000)                    # cycles/day
w = 2 * np.pi * fr * Ts                          # rad/sample
_, H_ma = signal.freqz(np.ones(L) / L, worN=w)
_, H_sg = signal.freqz(signal.savgol_coeffs(L, 2), worN=w)
H_fft = (fr <= 1 / (L * Ts)).astype(float)
fig, ax = plt.subplots(figsize=(8, 3.6))
ax.plot(fr, np.abs(1 - H_ma * np.exp(1j * w * (L - 1) / 2)), color=c.C[0], label="1 − media mobile")
ax.plot(fr, np.abs(1 - H_sg * np.exp(1j * w * (L - 1) / 2)), color=c.C[2], label="1 − Savitzky–Golay")
ax.plot(fr, 1 - H_fft, color=c.C[4], label="FFT ideale")
for Dh, ls in zip(DURS_H, ["--", ":"]):
    Dd = Dh / 24
    ax.plot(fr, np.abs(np.sinc(fr * Dd)), color=c.INK2, ls=ls, lw=1,
            label=f"|spettro| transito D = {Dh:g} h (normalizzato)")
ax.set_xlabel("frequenza [cicli/giorno]")
ax.set_ylabel("|H(f)|")
ax.set_title("Risposta in frequenza del detrending (finestra 1 d = 49 campioni)")
ax.set_xlim(0, 12)
ax.legend(fontsize=7, loc="center right")
fig.tight_layout()
fig.savefig(c.FIG_DIR / "e3_risposta_in_frequenza.png")
plt.close(fig)

# --------------------------------------------------------------- fig: spectrum before / after
gs = c.quality_mask(d, "sap")
ts_, sap = d["time"][gs], c.normalise_per_quarter(d["time"][gs], d["sap"][gs], d["quarter"][gs])
flat, _ = c.detrend(t, f, 1.0, "biweight")
freq = np.logspace(np.log10(1 / 1000), np.log10(24), 6000)
fig, ax = plt.subplots(figsize=(8, 3.6))
for i, (tt, yy, lab) in enumerate([(ts_, sap, "SAP normalizzato per quarter"),
                                   (t, f, "PDCSAP normalizzato"),
                                   (t, flat, "PDCSAP dopo detrending (biweight 1 d)")]):
    p = LombScargle(tt, yy - np.mean(yy), normalization="psd").power(freq)
    ax.loglog(freq, p / len(tt), color=c.C[[1, 0, 2][i]], lw=0.8, label=lab)
ax.axvline(1.0, color=c.INK2, ls="--", lw=0.8)
ax.text(1.05, ax.get_ylim()[0] * 10, "1/finestra", color=c.INK2, fontsize=8)
ax.set_xlabel("frequenza [cicli/giorno]")
ax.set_ylabel("densità spettrale (Lomb–Scargle) [u.a.]")
ax.set_title("Spettro prima e dopo: il detrending toglie le basse frequenze")
ax.legend(fontsize=7)
fig.tight_layout()
fig.savefig(c.FIG_DIR / "e3_spettro_prima_dopo.png")
plt.close(fig)

c.save_json("e3_detrending.json", res)
