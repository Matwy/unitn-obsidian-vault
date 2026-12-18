"""Experiment 7 - timings for a live demo.

 - MAST search + download through lightkurve when files are already cached
 - offline loading of local FITS (no network)
 - preprocessing time
 - BLS time vs period grid (oversampling, max period) and whether
   Kepler-10 b and c are still found with the cheaper grids.
First-download times come from exp5 (stars downloaded for the first time).
"""
import sys, time, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))  # needed with python -I
import numpy as np
import common as c

args = c.get_args(__doc__)
res = {}

# ---------------- cached download via lightkurve (still needs MAST search)
res["lightkurve_cached"] = []
for kic in (11904151, 11446443, 10972507):
    d = c.download_lc(f"KIC {kic}", args.data)
    res["lightkurve_cached"].append({"kic": kic, "search_s": d["t_search"], "load_s": d["t_download"]})

# ---------------- offline load
res["offline_load_s"] = []
for kic in (11904151, 11446443, 10972507):
    d = c.load_local(kic, args.data)
    res["offline_load_s"].append(d["t_download"])

# ---------------- preprocessing
d = c.get_lc(11904151, args.data)
res["preprocess_s"] = {}
for m in ("biweight", "median", "savgol"):
    t0 = time.perf_counter()
    t, y, e, *_ = c.preprocess(d, "pdc", 1.0, m)
    res["preprocess_s"][m] = time.perf_counter() - t0
t, y, e, *_ = c.preprocess(d, "pdc", 1.0, "biweight")
Pb, t0b = 0.837491225, 131.574858
mb = c.transit_mask(t, Pb, t0b, 1.796 / 24, 2.0)

# ---------------- BLS vs grid
res["bls_grid"] = []
T = t.max() - t.min()
for os_ in (3, 1, 0.5):
    for pmax in (100, 50):
        per = c.period_grid(T, 0.5, pmax, oversample=os_)
        b1, *_ = c.run_bls(t, y, None, per)
        b2, *_ = c.run_bls(t[~mb], y[~mb], None, per)
        row = {"oversample": os_, "pmax": pmax, "n_periods": len(per),
               "time_b_s": b1["runtime_s"], "P_found_1": b1["period"], "sde_1": b1["sde"],
               "time_c_s": b2["runtime_s"], "P_found_2": b2["period"], "sde_2": b2["sde"]}
        res["bls_grid"].append(row)
        print(row)

# reduced duration grid
per = c.period_grid(T, 0.5, 100, oversample=1)
b1, *_ = c.run_bls(t, y, None, per, durations=np.array([1.5, 3, 6]) / 24)
res["bls_3durations_os1"] = {"time_s": b1["runtime_s"], "P": b1["period"], "sde": b1["sde"]}
print(res["bls_3durations_os1"])

# first-download times measured in exp5
p5 = c.RES_DIR / "e5_challenge.json"
if p5.exists():
    st = json.loads(p5.read_text(encoding="utf-8"))["stars"]
    first = [(s["t_first_search_s"], s["t_first_download_s"]) for s in st if "t_first_search_s" in s]
    if first:
        a = np.array(first)
        res["first_download"] = {"n_stars": len(a), "search_mean_s": a[:, 0].mean(),
                                 "download_mean_s": a[:, 1].mean(), "total_min_s": a.sum(1).min(),
                                 "total_max_s": a.sum(1).max()}
    res["exp5_bls_s"] = [s["t_bls_s"] for s in st]
    res["exp5_preprocess_s"] = [s["t_preprocess_s"] for s in st]

c.save_json("e7_timings.json", res)
print(json.dumps(res, indent=1, default=float))
