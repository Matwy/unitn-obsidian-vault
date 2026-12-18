"""Experiment 6b - does a duration constraint (D <= 0.2 P inside BLS) fix the
losses of experiment 6?

Re-runs exactly the cases LOST in exp6 (same injected P, t0, depth) plus the
no-injection baseline and Kepler-10 b, with c.run_bls_qmax instead of c.run_bls.
The noise-slider cases use new random noise (same sigma).
"""
import sys, time, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))  # needed with python -I
import numpy as np
import common as c
from concurrent.futures import ProcessPoolExecutor

SDE_MIN, SNR_MIN = 9.0, 7.1


def job(a):
    t, f, meta = a
    flat, _ = c.detrend(t, f, 1.0, "biweight")
    keep = c.sigma_clip_upper(flat) & np.isfinite(flat)
    t, y = t[keep], flat[keep]
    b, *_ = c.run_bls_qmax(t, y, None)
    v = c.vet(t, y, b["period"], b["t0"], b["duration"])
    b["snr_vet"] = float(v["depth"] / v["depth_err"])
    b.update(meta)
    return b


def main():
    args = c.get_args(__doc__)
    e6 = json.loads((c.RES_DIR / "e6_injection.json").read_text(encoding="utf-8"))
    rng = np.random.default_rng(7)
    d = c.get_lc(10972507, args.data)
    g = c.quality_mask(d)
    t, f = d["time"][g], c.normalise_per_quarter(d["time"][g], d["pdc"][g], d["quarter"][g])
    jobs = [(t, f, {"kind": "baseline"})]
    for r in e6["results"]:
        if r["kind"] == "grid" and not r["recovered"]:
            fi = c.inject_box(t, f, r["P_inj"], r["t0_inj"], r["depth_ppm"] * 1e-6, r["D_inj"])
            jobs.append((t, fi, {k: r[k] for k in ("kind", "depth_ppm", "P_inj", "snr_exp")}))
    k10 = c.get_lc(11904151, args.data)
    g2 = c.quality_mask(k10)
    t2 = k10["time"][g2]
    f2 = c.normalise_per_quarter(t2, k10["pdc"][g2], k10["quarter"][g2])
    for s in (0, 1200, 1600, 2400):
        for k in range(2):
            jobs.append((t2, f2 + rng.normal(0, s * 1e-6, len(f2)), {"kind": "noise", "noise_ppm": s}))
    t0 = time.perf_counter()
    with ProcessPoolExecutor(max_workers=14) as ex:
        out = list(ex.map(job, jobs))
    print(f"{len(jobs)} runs in {time.perf_counter() - t0:.0f}s")
    for r in out:
        if r["kind"] == "grid":
            r["recovered"] = bool(abs(r["period"] / r["P_inj"] - 1) < 0.005 and r["sde"] >= SDE_MIN
                                  and r["snr_vet"] >= SNR_MIN)
            print(f"d={r['depth_ppm']:4d} P={r['P_inj']:5.1f} SNRexp={r['snr_exp']:5.1f} -> P={r['period']:9.4f} "
                  f"D={24 * r['duration']:.1f}h SDE={r['sde']:5.1f} SNR={r['snr_vet']:5.1f} rec={r['recovered']}")
        elif r["kind"] == "noise":
            r["recovered"] = bool(abs(r["period"] / 0.837491225 - 1) < 0.005 and r["sde"] >= SDE_MIN
                                  and r["snr_vet"] >= SNR_MIN)
            print(f"Kepler-10 +{r['noise_ppm']} ppm -> P={r['period']:.4f} SDE={r['sde']:.1f} "
                  f"SNR={r['snr_vet']:.1f} rec={r['recovered']}")
        else:
            print(f"baseline (no injection) -> P={r['period']:.4f} D={24 * r['duration']:.1f}h "
                  f"SDE={r['sde']:.1f} SNR={r['snr_vet']:.1f}")
    grid = [r for r in out if r["kind"] == "grid"]
    print(f"previously lost, now recovered: {sum(r['recovered'] for r in grid)}/{len(grid)}")
    c.save_json("e6b_vincolo_durata.json", out)


if __name__ == "__main__":
    main()
