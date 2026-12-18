"""Experiment 2 - own numpy BLS vs astropy BoxLeastSquares on Kepler-10."""
import sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))  # needed with python -I
import numpy as np
import common as c
from bls_numpy import bls_numpy

args = c.get_args(__doc__)
plt = c.plot_style()

d = c.download_lc("KIC 11904151", args.data)
t, y, e, *_ = c.preprocess(d, "pdc", 1.0, "biweight")
periods = c.period_grid(t.max() - t.min(), 0.5, 100.0)
res = {"n_points": len(t), "n_periods": len(periods)}

# astropy
best_a, per_a, pw_a, sde_a = c.run_bls(t, y, e, periods)
res["astropy"] = best_a
print("astropy", best_a)

# own implementation (same grid, same durations, same objective)
t0 = time.perf_counter()
pw_o, t0_o, dur_o, dep_o = bls_numpy(t, y, e, periods, c.DURATIONS)
rt = time.perf_counter() - t0
i = int(np.argmax(pw_o))
sde_o = c.sde_of(pw_o)
res["own"] = {"period": float(periods[i]), "t0": float(t0_o[i]), "duration": float(dur_o[i]),
              "depth": float(dep_o[i]), "sde": float(sde_o[i]), "power_max": float(pw_o[i]),
              "runtime_s": rt}
print("own", res["own"])
res["speed_ratio_own_over_astropy"] = rt / best_a["runtime_s"]
res["corr_power"] = float(np.corrcoef(pw_a, pw_o)[0, 1])
res["median_rel_diff_power"] = float(np.median(np.abs(pw_o - pw_a) / np.maximum(pw_a, 1e-12)))
# top-5 peaks of each spectrum (distinct periods)


def top_peaks(per, p, k=5):
    out, order = [], np.argsort(p)[::-1]
    for j in order:
        if all(abs(per[j] - q) / q > 0.01 for q in out):
            out.append(float(per[j]))
        if len(out) == k:
            break
    return out


res["top5_astropy"] = top_peaks(periods, pw_a)
res["top5_own"] = top_peaks(periods, pw_o)
c.save_json("e2_own_bls.json", res)
print(res)

fig, ax = plt.subplots(1, 2, figsize=(11, 3.4))
ax[0].plot(periods, pw_a, color=c.C[0], lw=0.6, label="astropy BoxLeastSquares")
ax[0].plot(periods, pw_o, color=c.C[1], lw=0.6, alpha=0.8, label="BLS numpy (nostra)")
ax[0].set_xscale("log")
ax[0].set_xlabel("periodo [giorni]")
ax[0].set_ylabel("potenza BLS (½ Δχ²)")
ax[0].set_title("Stesso spettro BLS, due implementazioni")
ax[0].legend(fontsize=8)
m = (periods > 0.8370) & (periods < 0.8380)
ax[1].plot(periods[m], pw_a[m], color=c.C[0], lw=1.5, label="astropy")
ax[1].plot(periods[m], pw_o[m], color=c.C[1], lw=1.5, ls="--", label="numpy")
ax[1].set_xlabel("periodo [giorni]")
ax[1].set_title(f"zoom sul picco di Kepler-10 b — tempo: astropy {best_a['runtime_s']:.0f} s, numpy {rt:.0f} s")
ax[1].legend(fontsize=8)
fig.tight_layout()
fig.savefig(c.FIG_DIR / "e2_bls_numpy_vs_astropy.png")
