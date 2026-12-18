"""Summary tables of experiment 6 (reads risultati/e6_injection.json)."""
import sys, json
from pathlib import Path
import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
res = json.loads((Path(__file__).resolve().parent / "risultati" / "e6_injection.json").read_text(encoding="utf-8"))
grid = [r for r in res["results"] if r["kind"] == "grid"]
noise = [r for r in res["results"] if r["kind"] == "noise"]

print(f"baseline (no injection): P={res['baseline']['period']:.4f} SDE={res['baseline']['sde']:.1f} "
      f"sigma1={res['sigma1_ppm']:.1f} ppm")
se = np.array([r["snr_exp"] for r in grid])
rec = np.array([r["recovered"] for r in grid])
for lo, hi in [(0, 7.1), (7.1, 10), (10, 12.5), (12.5, 15), (15, 20), (20, 1e9)]:
    m = (se >= lo) & (se < hi)
    print(f"SNR_exp {lo:5.1f}-{hi:<6g}: {rec[m].sum():2d}/{m.sum():2d} recovered")
lost = [r for r in grid if not r["recovered"]]
print("lost because the highest peak was elsewhere:",
      sum(1 for r in lost if not r["p_ok"]), "/", len(lost),
      "; of which at the baseline spurious period:",
      sum(1 for r in lost if abs(r["period"] - res["baseline"]["period"]) < 1e-3))
print("max SNR_exp lost:", round(max(r["snr_exp"] for r in lost), 1),
      " min SNR_exp recovered:", round(min(r["snr_exp"] for r in grid if r["recovered"]), 1))
print("depth x period (recovered/2):")
deps = sorted({r["depth_ppm"] for r in grid})
pers = sorted({r["P_inj"] for r in grid})
print("ppm \\ P " + " ".join(f"{p:>5g}" for p in pers))
for d in deps:
    print(f"{d:7d}  " + " ".join(f"{sum(r['recovered'] for r in grid if r['depth_ppm'] == d and r['P_inj'] == p):>5d}"
                                 for p in pers))
print("noise slider on Kepler-10 b:")
for s in sorted({r["noise_ppm"] for r in noise}):
    rr = [r for r in noise if r["noise_ppm"] == s]
    print(f"  +{s:4d} ppm: recovered {sum(r['recovered'] for r in rr)}/{len(rr)}, "
          f"SDE {', '.join(f'{r['sde']:.0f}' for r in rr)}, sigma1 {rr[0]['sigma1_ppm']:.0f} ppm")
