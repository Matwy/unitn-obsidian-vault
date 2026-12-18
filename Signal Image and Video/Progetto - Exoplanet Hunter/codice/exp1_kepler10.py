"""Experiment 1 - Kepler-10 end to end (blind BLS), then mask b and search c."""
import sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))  # needed with python -I
import numpy as np
import common as c

args = c.get_args(__doc__)
plt = c.plot_style()
from astropy.timeseries import BoxLeastSquares  # noqa: E402

KIC = 11904151
WINDOW, METHOD = 1.0, "biweight"


def refine(t, y, dy, best):
    """Fine search around the BLS peak: narrow period range, fine durations."""
    P, D = best["period"], best["duration"]
    T = t.max() - t.min()
    dP = 5 * P * D / T
    periods = np.linspace(P - dP, P + dP, 301)
    durs = np.linspace(0.4 * D, min(1.6 * D, 0.9 * periods.min()), 40)
    r = BoxLeastSquares(t, y, dy).power(periods, durs, objective="likelihood")
    i = int(np.argmax(r.power))
    return {"period": float(r.period[i]), "t0": float(r.transit_time[i]),
            "duration": float(r.duration[i]), "depth": float(r.depth[i]),
            "depth_err": float(r.depth_err[i]), "snr": float(r.depth_snr[i])}


def compare(found, cat):
    P, Pc = found["period"], float(cat["koi_period"])
    dt0 = ((found["t0"] - float(cat["koi_time0bk"]) + 0.5 * Pc) % Pc) - 0.5 * Pc
    row = {
        "P_found": P, "P_cat": Pc, "P_err_pct": 100 * (P - Pc) / Pc,
        "t0_offset_min": dt0 * 24 * 60,
        "depth_found_ppm": 1e6 * found["depth"], "depth_cat_ppm": float(cat["koi_depth"]),
        "dur_found_h": 24 * found["duration"], "dur_cat_h": float(cat["koi_duration"]),
    }
    row["depth_err_pct"] = 100 * (row["depth_found_ppm"] - row["depth_cat_ppm"]) / row["depth_cat_ppm"]
    row["dur_err_pct"] = 100 * (row["dur_found_h"] - row["dur_cat_h"]) / row["dur_cat_h"]
    return row


def plot_search(per, sde, t, y, best, label, cat, fname, color):
    fig, ax = plt.subplots(1, 2, figsize=(11, 3.4), gridspec_kw={"width_ratios": [1.3, 1]})
    ax[0].plot(per, sde, color=color, lw=0.6)
    ax[0].set_xscale("log")
    ax[0].axvline(float(cat["koi_period"]), color=c.INK2, ls=":", lw=1)
    ax[0].text(float(cat["koi_period"]), ax[0].get_ylim()[1] * 0.92, " P catalogo",
               color=c.INK2, fontsize=8)
    ax[0].set_xlabel("periodo di prova P [giorni]")
    ax[0].set_ylabel("SDE")
    ax[0].set_title(f"{label}: periodogramma BLS (ricerca cieca 0.5–100 d)")
    ph = c.fold(t, best["period"], best["t0"]) * 24
    w = 4 * best["duration"] * 24
    m = np.abs(ph) < w
    ax[1].plot(ph[m], 1e6 * (y[m] - 1), ".", ms=1.5, color="#b9b9b9", rasterized=True)
    xb, yb = c.binned(ph[m], 1e6 * (y[m] - 1), 60, (-w, w))
    ax[1].plot(xb, yb, "o", ms=3.5, color=color, label="media per bin")
    D = best["duration"] * 24
    ax[1].plot([-w, -D / 2, -D / 2, D / 2, D / 2, w],
               [0, 0, -1e6 * best["depth"], -1e6 * best["depth"], 0, 0],
               color=c.INK, lw=1.2, label="modello a scatola")
    lo = np.nanpercentile(1e6 * (y[m] - 1), 0.5)
    ax[1].set_ylim(min(lo, -1.6e6 * best["depth"]), -lo * 0.8)
    ax[1].set_xlabel("ore dal centro del transito")
    ax[1].set_ylabel("flusso relativo [ppm]")
    ax[1].set_title(f"curva ripiegata su P = {best['period']:.5f} d")
    ax[1].legend(loc="lower right", fontsize=8)
    fig.tight_layout()
    fig.savefig(c.FIG_DIR / fname)
    plt.close(fig)


# ---------------------------------------------------------------- data
t0 = time.perf_counter()
d = c.download_lc(f"KIC {KIC}", args.data)
cat = {r["kepler_name"]: r for r in c.koi_for_kic(KIC, args.data)}
timing = {"search_s": d["t_search"], "download_load_s": d["t_download"]}

# ---------------------------------------------------------------- fig: SAP vs PDCSAP
g = c.quality_mask(d, "sap") & np.isfinite(d["pdc"])
tt, q = d["time"][g], d["quarter"][g]
sap_raw = d["sap"][g]
sap_n = c.normalise_per_quarter(tt, sap_raw, q)
pdc_n = c.normalise_per_quarter(tt, d["pdc"][g], q)
fig, ax = plt.subplots(3, 1, figsize=(11, 7), sharex=True)
for qq in np.unique(q):
    m = q == qq
    ax[0].plot(tt[m], sap_raw[m] / 1e3, ".", ms=0.6, color=c.C[int(qq) % 2], rasterized=True)
ax[0].set_ylabel("SAP grezzo [ke⁻/s]")
ax[0].set_title("Kepler-10 (KIC 11904151): flusso grezzo SAP, per quarter (colori alternati) — salti tra quarter")
ax[1].plot(tt, 1e6 * (sap_n - 1), ".", ms=0.6, color=c.C[0], rasterized=True)
ax[1].set_ylabel("SAP / mediana quarter [ppm]")
ax[1].set_title("SAP normalizzato per quarter: restano derive strumentali")
ax[2].plot(tt, 1e6 * (pdc_n - 1), ".", ms=0.6, color=c.C[2], rasterized=True)
ax[2].set_ylabel("PDCSAP norm. [ppm]")
ax[2].set_title("PDCSAP (già corretto dalla pipeline NASA)")
ax[2].set_xlabel("tempo [BKJD = BJD − 2454833]")
for a in ax[1:]:
    a.set_ylim(np.percentile(1e6 * (sap_n - 1), [0.1, 99.9]) * 1.3)
fig.tight_layout()
fig.savefig(c.FIG_DIR / "e1_kepler10_sap_vs_pdcsap.png")
plt.close(fig)

# ---------------------------------------------------------------- preprocessing
tp = time.perf_counter()
t, y, e, fn, trend, info = c.preprocess(d, "pdc", WINDOW, METHOD)
timing["preprocess_s"] = time.perf_counter() - tp
noise = {"cdpp_norm_ppm": c.cdpp(t, fn), "cdpp_flat_ppm": c.cdpp(t, y),
         "std_flat_ppm": 1e6 * np.std(y)}
print("preprocess", info, noise, f"{timing['preprocess_s']:.1f}s")

fig, ax = plt.subplots(2, 1, figsize=(11, 5), sharex=True)
m = (t > 540) & (t < 560)
ax[0].plot(t[m], 1e6 * (fn[m] - 1), ".", ms=2, color="#9a9a9a", label="PDCSAP normalizzato")
ax[0].plot(t[m], 1e6 * (trend[m] - 1), color=c.C[1], lw=2, label=f"trend (biweight, finestra {WINDOW} d)")
ax[0].legend(loc="upper right", fontsize=8)
ax[0].set_ylabel("[ppm]")
ax[0].set_title("Zoom di 20 giorni: stima del trend (passa-basso)")
ax[1].plot(t[m], 1e6 * (y[m] - 1), ".", ms=2, color=c.C[0])
tb = float(cat["Kepler-10 b"]["koi_time0bk"]); Pb = float(cat["Kepler-10 b"]["koi_period"])
for k in range(int((540 - tb) / Pb), int((560 - tb) / Pb) + 1):
    ax[1].axvline(tb + k * Pb, color=c.C[7], lw=0.8, alpha=0.5)
ax[1].set_ylabel("[ppm]")
ax[1].set_xlabel("tempo [BKJD]")
ax[1].set_title("Curva piatta = PDCSAP / trend (linee rosse: transiti di Kepler-10 b da catalogo; il calo grande a t≈546 è Kepler-10 c)")
fig.tight_layout()
fig.savefig(c.FIG_DIR / "e1_kepler10_detrending.png")
plt.close(fig)

# ---------------------------------------------------------------- BLS blind (b)
periods = c.period_grid(t.max() - t.min(), 0.5, 100.0)
best_b, per, pw, sde = c.run_bls(t, y, e, periods)
timing["bls_s"] = best_b["runtime_s"]
print("BLS #1", best_b)
ref_b = refine(t, y, e, best_b)
cmp_b = compare(ref_b, cat["Kepler-10 b"])
print("b:", cmp_b)
plot_search(per, sde, t, y, ref_b, "Kepler-10, ricerca 1", cat["Kepler-10 b"],
            "e1_kepler10_b_bls.png", c.C[0])

# ---------------------------------------------------------------- mask b, search again (c)
mb = c.transit_mask(t, ref_b["period"], ref_b["t0"], ref_b["duration"], factor=2.0)
t2, y2, e2 = t[~mb], y[~mb], e[~mb]
best_c, per2, pw2, sde2 = c.run_bls(t2, y2, e2, periods)
print("BLS #2", best_c)
ref_c = refine(t2, y2, e2, best_c)
cmp_c = compare(ref_c, cat["Kepler-10 c"])
print("c:", cmp_c)
plot_search(per2, sde2, t2, y2, ref_c, "Kepler-10, ricerca 2 (b mascherato)",
            cat["Kepler-10 c"], "e1_kepler10_c_bls.png", c.C[1])

# ---------------------------------------------------------------- iterative detrending
# mask b and c, re-estimate the trend without them, interpolate across the gaps
mall = mb | c.transit_mask(t, ref_c["period"], ref_c["t0"], ref_c["duration"], factor=2.0)
_, tr2 = c.detrend(t[~mall], fn[~mall], WINDOW, METHOD)
y_it = fn / np.interp(t, t[~mall], tr2)
ref_b_it = refine(t, y_it, e, ref_b)
mb_it = c.transit_mask(t, ref_b_it["period"], ref_b_it["t0"], ref_b_it["duration"], 2.0)
ref_c_it = refine(t[~mb_it], y_it[~mb_it], e[~mb_it], ref_c)
cmp_b_it, cmp_c_it = compare(ref_b_it, cat["Kepler-10 b"]), compare(ref_c_it, cat["Kepler-10 c"])
print("iterative b:", cmp_b_it)
print("iterative c:", cmp_c_it)

# ---------------------------------------------------------------- same pipeline on raw SAP
ts, ys, es, *_ = c.preprocess(d, "sap", WINDOW, METHOD)
best_sap, *_ = c.run_bls(ts, ys, None, periods)
print("BLS on SAP", best_sap, "cdpp", c.cdpp(ts, ys))

c.save_json("e1_kepler10.json", {
    "preprocess": info, "noise": noise, "timing": timing,
    "bls_b_grid": best_b, "b_refined": ref_b, "b_vs_catalog": cmp_b,
    "bls_c_grid": best_c, "c_refined": ref_c, "c_vs_catalog": cmp_c,
    "b_vs_catalog_iterative": cmp_b_it, "c_vs_catalog_iterative": cmp_c_it,
    "bls_on_sap": best_sap, "cdpp_sap_flat_ppm": c.cdpp(ts, ys),
    "n_periods": len(periods), "n_masked_b": int(mb.sum()),
    "total_s": time.perf_counter() - t0,
})
