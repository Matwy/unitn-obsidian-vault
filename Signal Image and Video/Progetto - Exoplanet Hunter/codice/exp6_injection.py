"""Experiment 6 - injection-recovery.

(a) Quiet star with no KOI/TCE (KIC 10972507): inject box transits on a grid
    of depths x periods (2 epochs each) into the normalised PDCSAP flux,
    then run the FULL blind pipeline (detrend + BLS 0.5-100 d).
(b) "Noise slider": real Kepler-10 + extra white noise of growing sigma.
Recovered = detection thresholds passed (SDE >= 9, SNR >= 7.1) AND
            period within 0.5 % of the injected one.
Runs in parallel (one BLS per process).
"""
import sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))  # needed with python -I
import numpy as np
import common as c
from concurrent.futures import ProcessPoolExecutor

QUIET_KIC = 10972507
DEPTHS_PPM = [10, 15, 20, 30, 50, 100, 300]
PERIODS = [3.0, 7.0, 15.0, 30.0, 60.0]
NOISE_PPM = [0, 400, 800, 1200, 1600, 2400, 3200]
SDE_MIN, SNR_MIN = 9.0, 7.1


def duration_for(P):
    """Central transit duration of a planet around a Sun-like star [days]."""
    return 13.0 / 24 * (P / 365.25) ** (1 / 3)


def pipeline(t, f):
    """Detrend + upper clip + blind BLS + SNR. Returns BLS dict."""
    flat, _ = c.detrend(t, f, 1.0, "biweight")
    keep = c.sigma_clip_upper(flat) & np.isfinite(flat)
    t, y = t[keep], flat[keep]
    bls, *_ = c.run_bls(t, y, None)
    v = c.vet(t, y, bls["period"], bls["t0"], bls["duration"])
    bls["snr_vet"] = float(v["depth"] / v["depth_err"])
    bls["sigma1_ppm"] = float(1e6 * 1.4826 * np.median(np.abs(y - np.median(y))))
    return bls


def job(a):
    t, f, meta = a
    t0 = time.perf_counter()
    out = pipeline(t, f)
    out.update(meta)
    out["wall_s"] = time.perf_counter() - t0
    return out


def main():
    args = c.get_args(__doc__)
    plt = c.plot_style()
    rng = np.random.default_rng(42)

    d = c.get_lc(QUIET_KIC, args.data)
    g = c.quality_mask(d)
    t, f = d["time"][g], c.normalise_per_quarter(d["time"][g], d["pdc"][g], d["quarter"][g])
    base = pipeline(t, f)
    print("no injection:", {k: base[k] for k in ("period", "sde", "snr_vet", "sigma1_ppm")})
    sigma1 = base["sigma1_ppm"]

    jobs = []
    for dep in DEPTHS_PPM:
        for P in PERIODS:
            for k in range(2):
                t0 = t.min() + rng.uniform(0, P)
                D = duration_for(P)
                fi = c.inject_box(t, f, P, t0, dep * 1e-6, D)
                n_in = int(c.transit_mask(t, P, t0, D, 1.0).sum())
                jobs.append((t, fi, {"kind": "grid", "depth_ppm": dep, "P_inj": P, "t0_inj": t0,
                                     "D_inj": D, "n_in": n_in,
                                     "snr_exp": dep / sigma1 * np.sqrt(n_in)}))

    # noise slider on real Kepler-10
    k10 = c.get_lc(11904151, args.data)
    g2 = c.quality_mask(k10)
    t2 = k10["time"][g2]
    f2 = c.normalise_per_quarter(t2, k10["pdc"][g2], k10["quarter"][g2])
    for s in NOISE_PPM:
        for k in range(2):
            fn = f2 + rng.normal(0, s * 1e-6, len(f2))
            jobs.append((t2, fn, {"kind": "noise", "noise_ppm": s, "seed": k}))

    t_start = time.perf_counter()
    with ProcessPoolExecutor(max_workers=14) as ex:
        results = list(ex.map(job, jobs))
    wall = time.perf_counter() - t_start
    print(f"{len(jobs)} pipelines in {wall:.0f}s")

    for r in results:
        if r["kind"] == "grid":
            r["p_ok"] = bool(abs(r["period"] / r["P_inj"] - 1) < 0.005)
            r["alias"] = bool(any(abs(r["period"] / (r["P_inj"] * q) - 1) < 0.005 for q in (0.5, 2, 1 / 3, 3)))
            r["thr_ok"] = bool(r["sde"] >= SDE_MIN and r["snr_vet"] >= SNR_MIN)
        else:
            Pb = 0.837491225
            r["p_ok"] = bool(abs(r["period"] / Pb - 1) < 0.005)
            r["thr_ok"] = bool(r["sde"] >= SDE_MIN and r["snr_vet"] >= SNR_MIN)
        r["recovered"] = r["p_ok"] and r["thr_ok"]

    grid = [r for r in results if r["kind"] == "grid"]
    noise = [r for r in results if r["kind"] == "noise"]
    for r in sorted(grid, key=lambda r: (r["depth_ppm"], r["P_inj"])):
        print(f"d={r['depth_ppm']:4d} P={r['P_inj']:5.1f} SNRexp={r['snr_exp']:6.1f} -> P={r['period']:8.4f} "
              f"SDE={r['sde']:6.1f} SNR={r['snr_vet']:6.1f} rec={r['recovered']} alias={r['alias']}")
    for r in noise:
        print(f"noise={r['noise_ppm']:4d} -> P={r['period']:8.4f} SDE={r['sde']:6.1f} "
              f"SNR={r['snr_vet']:6.1f} sigma1={r['sigma1_ppm']:.0f} rec={r['recovered']}")
    c.save_json("e6_injection.json", {"baseline": base, "sigma1_ppm": sigma1, "wall_s": wall,
                                      "n_workers": 14, "results": results})

    # ---------------------------------------------------- figures
    fig, ax = plt.subplots(1, 2, figsize=(11, 3.6))
    M = np.zeros((len(DEPTHS_PPM), len(PERIODS)))
    for r in grid:
        M[DEPTHS_PPM.index(r["depth_ppm"]), PERIODS.index(r["P_inj"])] += r["recovered"] / 2
    im = ax[0].imshow(M, origin="lower", cmap="Blues", vmin=0, vmax=1, aspect="auto")
    ax[0].set_xticks(range(len(PERIODS)), [f"{p:g}" for p in PERIODS])
    ax[0].set_yticks(range(len(DEPTHS_PPM)), [str(x) for x in DEPTHS_PPM])
    for i in range(len(DEPTHS_PPM)):
        for j in range(len(PERIODS)):
            ax[0].text(j, i, f"{int(round(2 * M[i, j]))}/2", ha="center", va="center", fontsize=8,
                       color="#ffffff" if M[i, j] > 0.6 else c.INK)
    ax[0].set_xlabel("periodo iniettato [giorni]")
    ax[0].set_ylabel("profondità iniettata [ppm]")
    ax[0].set_title(f"Recuperati (KIC {QUIET_KIC}, σ campione = {sigma1:.0f} ppm)")
    ax[0].grid(False)
    se = np.array([r["snr_exp"] for r in grid])
    rec = np.array([r["recovered"] for r in grid], float)
    ax[1].semilogx(se, rec + rng.uniform(-0.04, 0.04, len(rec)), "o", ms=5, color=c.C[0], alpha=0.7,
                   label="singola iniezione (1 = recuperata)")
    bins = np.array([1, 4, 7, 10, 15, 25, 50, 200])
    cen, fr = [], []
    for lo, hi in zip(bins[:-1], bins[1:]):
        m = (se >= lo) & (se < hi)
        if m.any():
            cen.append(np.sqrt(lo * hi))
            fr.append(rec[m].mean())
    ax[1].plot(cen, fr, "-s", color=c.C[1], ms=5, label="frazione recuperata per bin")
    ax[1].axvline(SNR_MIN, color=c.INK2, ls="--", lw=0.8)
    ax[1].set_xlabel("SNR atteso = δ·√N_in / σ")
    ax[1].set_ylabel("recuperato")
    ax[1].set_title("Curva di rilevabilità")
    ax[1].legend(fontsize=7, loc="center right")
    fig.tight_layout()
    fig.savefig(c.FIG_DIR / "e6_injection_recovery.png")
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(6.5, 3.3))
    ns = np.array([r["noise_ppm"] for r in noise])
    sd = np.array([r["sde"] for r in noise])
    ok = np.array([r["recovered"] for r in noise])
    ax.plot(ns[ok], sd[ok], "o", color=c.C[0], ms=6, label="Kepler-10 b ritrovato")
    ax.plot(ns[~ok], sd[~ok], "x", color=c.C[7], ms=7, mew=2, label="perso (periodo sbagliato o sotto soglia)")
    ax.axhline(SDE_MIN, color=c.INK2, ls="--", lw=0.8)
    ax.set_xlabel("rumore bianco aggiunto per campione [ppm]")
    ax.set_ylabel("SDE del picco più alto")
    ax.set_title("'Slider del rumore' su Kepler-10 reale")
    ax.legend(fontsize=7)
    fig.tight_layout()
    fig.savefig(c.FIG_DIR / "e6_slider_rumore_kepler10.png")
    plt.close(fig)


if __name__ == "__main__":
    main()
