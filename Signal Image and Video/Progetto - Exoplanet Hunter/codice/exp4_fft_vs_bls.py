"""Experiment 4 - FFT and Lomb-Scargle vs BLS on the same detrended Kepler-10 curve.

A transit train is a comb of narrow rectangles (duty cycle q = D/P << 1):
its power is spread over ~1/q harmonics at k/P, so a sinusoid-based
periodogram sees only a small fraction of it in each peak.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))  # needed with python -I
import numpy as np
import common as c

args = c.get_args(__doc__)
plt = c.plot_style()
from astropy.timeseries import LombScargle  # noqa: E402

KIC = 11904151
d = c.get_lc(KIC, args.data)
cat = {r["kepler_name"]: r for r in c.koi_for_kic(KIC, args.data)}
t, y, e, *_ = c.preprocess(d, "pdc", 1.0, "biweight")
Pb, Pc = float(cat["Kepler-10 b"]["koi_period"]), float(cat["Kepler-10 c"]["koi_period"])
Db, Dc = float(cat["Kepler-10 b"]["koi_duration"]) / 24, float(cat["Kepler-10 c"]["koi_duration"]) / 24
res = {}


def fraction_in_fundamental(q):
    """Share of a box train's variance that sits in the fundamental sinusoid."""
    return 2 * q * np.sinc(q) ** 2 / (1 - q)


res["duty_b"], res["duty_c"] = Db / Pb, Dc / Pc
res["frac_fund_b"], res["frac_fund_c"] = fraction_in_fundamental(Db / Pb), fraction_in_fundamental(Dc / Pc)


def ls_search(tt, yy):
    ls = LombScargle(tt, yy)
    fr, pw = ls.autopower(minimum_frequency=1 / 100, maximum_frequency=2, samples_per_peak=10)
    return fr, pw, ls


def rank_of(per, pw, P, tol=0.002):
    """Rank (1 = highest) of the best peak within tol (relative) of period P."""
    near = np.abs(per - P) / P < tol
    if not near.any():
        return None
    pmax = pw[near].max()
    # count distinct higher peaks (local maxima)
    lm = np.r_[False, (pw[1:-1] > pw[:-2]) & (pw[1:-1] >= pw[2:]), False]
    return int(np.sum(lm & (pw > pmax)) + 1)


def summary(tt, yy, Ptrue, tag):
    fr, pw, ls = ls_search(tt, yy)
    per = 1 / fr
    i = int(np.argmax(pw))
    out = {"ls_best_period": float(per[i]), "ls_best_power": float(pw[i]),
           "ls_rank_true": rank_of(per, pw, Ptrue),
           "ls_fap_best": float(ls.false_alarm_probability(pw[i]))}
    # harmonics k*f0 of the true period: which harmonic is the LS maximum?
    out["ls_best_over_ftrue"] = float(fr[i] * Ptrue)
    bls, bper, bpw, bsde = c.run_bls(tt, yy, None)
    out["bls_best_period"], out["bls_sde"] = bls["period"], bls["sde"]
    out["bls_rank_true"] = rank_of(bper, bsde, Ptrue)
    print(tag, out)
    return out, (fr, pw), (bper, bsde)


res["b"], ls_b, bls_b = summary(t, y, Pb, "search b")
mb = c.transit_mask(t, Pb, float(cat["Kepler-10 b"]["koi_time0bk"]), Db, 2.0)
res["c"], ls_c, bls_c = summary(t[~mb], y[~mb], Pc, "search c (b masked)")

# FFT on a uniform grid (gaps filled with 0 = mean level)
Ts = c.KEPLER_CADENCE
n = int(np.ceil((t.max() - t.min()) / Ts)) + 1
grid = np.zeros(n)
idx = np.round((t - t.min()) / Ts).astype(int)
grid[idx] = y - 1
X = np.fft.rfft(grid)
ffr = np.fft.rfftfreq(n, Ts)
P2 = np.abs(X) ** 2
res["fft_fill_fraction"] = len(t) / n
sel = (ffr > 1 / 100) & (ffr < 24)
res["fft_best_freq"] = float(ffr[sel][np.argmax(P2[sel])])
res["fft_best_over_fb"] = res["fft_best_freq"] * Pb

# --------------------------------------------------------------- figure
fig, ax = plt.subplots(3, 1, figsize=(11, 7.5))
H = np.arange(1, 25) / Pb
ax[0].plot(ffr[sel], P2[sel] / P2[sel].max(), color=c.C[4], lw=0.5)
ax[0].set_xlim(0, 24)
ax[0].set_ylabel("|X(f)|² (norm.)")
ax[0].set_title("FFT della curva piatta (buchi riempiti con 0): righe alle armoniche k/P_b (tratteggi grigi)")
for h in H:
    ax[0].axvline(h, color=c.INK2, lw=0.6, ls=":", zorder=0)
ax[0].set_xlabel("frequenza [cicli/giorno]")
fr_b, pw_b = ls_b
ax[1].plot(1 / fr_b, pw_b, color=c.C[0], lw=0.6)
ax[1].set_xscale("log")
ax[1].axvline(Pb, color=c.C[7], lw=0.8, ls="--", alpha=0.6, zorder=0)
ax[1].axvline(Pc, color=c.C[7], lw=0.8, ls=":", alpha=0.6, zorder=0)
ax[1].set_ylabel("potenza LS")
ax[1].set_title(f"Lomb–Scargle (0.5–100 d): massimo a {res['b']['ls_best_period']:.3f} d "
                f"(tratteggio rosso: P_b, puntinato: P_c)")
bper, bsde = bls_b
ax[2].plot(bper, bsde, color=c.C[2], lw=0.6)
ax[2].set_xscale("log")
ax[2].axvline(Pb, color=c.C[7], lw=0.8, ls="--", alpha=0.6, zorder=0)
ax[2].set_ylabel("SDE BLS")
ax[2].set_xlabel("periodo [giorni]")
ax[2].set_title(f"BLS sugli stessi dati: massimo a {res['b']['bls_best_period']:.4f} d")
fig.tight_layout()
fig.savefig(c.FIG_DIR / "e4_fft_ls_vs_bls_b.png")
plt.close(fig)

fig, ax = plt.subplots(1, 2, figsize=(11, 3.3))
fr_c, pw_c = ls_c
ax[0].plot(1 / fr_c, pw_c, color=c.C[0], lw=0.6)
ax[0].axvline(Pc, color=c.C[7], lw=0.8, ls="--", alpha=0.6, zorder=0)
ax[0].set_xscale("log")
ax[0].set_xlabel("periodo [giorni]")
ax[0].set_ylabel("potenza LS")
ax[0].set_title(f"Lomb–Scargle, b mascherato: max a {res['c']['ls_best_period']:.2f} d (rosso: P_c)")
bper, bsde = bls_c
ax[1].plot(bper, bsde, color=c.C[2], lw=0.6)
ax[1].axvline(Pc, color=c.C[7], lw=0.8, ls="--", alpha=0.6, zorder=0)
ax[1].set_xscale("log")
ax[1].set_xlabel("periodo [giorni]")
ax[1].set_ylabel("SDE BLS")
ax[1].set_title(f"BLS, b mascherato: max a {res['c']['bls_best_period']:.2f} d")
fig.tight_layout()
fig.savefig(c.FIG_DIR / "e4_ls_vs_bls_c.png")
plt.close(fig)

# theory: share of power in the fundamental vs duty cycle
q = np.logspace(-3, np.log10(0.5), 200)
fig, ax = plt.subplots(figsize=(6, 3.2))
ax.semilogx(q, 100 * fraction_in_fundamental(q), color=c.C[0])
for qq, lab in [(res["duty_b"], "Kepler-10 b"), (res["duty_c"], "Kepler-10 c")]:
    ax.plot(qq, 100 * fraction_in_fundamental(qq), "o", color=c.C[1], ms=6)
    ax.annotate(f"{lab}: {100 * fraction_in_fundamental(qq):.1f}%", (qq, 100 * fraction_in_fundamental(qq)),
                textcoords="offset points", xytext=(6, 4), fontsize=8)
ax.set_xlabel("duty cycle q = D/P")
ax.set_ylabel("% potenza nella fondamentale")
ax.set_title("Quanta energia del treno di transiti vede una sinusoide")
fig.tight_layout()
fig.savefig(c.FIG_DIR / "e4_teoria_armoniche.png")
plt.close(fig)

c.save_json("e4_fft_vs_bls.json", res)
