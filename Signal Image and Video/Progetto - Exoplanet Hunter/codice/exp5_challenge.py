"""Experiment 5 - Discovery Challenge on a small labelled set.

Same automatic pipeline for every star. Two rule sets:

v1 (fixed BEFORE looking at the results)
  detection : SDE >= 9 and SNR >= 7.1
  EB        : odd/even differ > 3 sigma, or secondary > 3 sigma, or depth > 3 %
v2 (revised AFTER the v1 run on set A -> must be judged on set B only)
  detection : as v1, plus duty cycle D/P <= 0.2 and plus
              median single-transit depth >= 0.5 x mean (no single-event signals)
  EB        : odd/even > 3 sigma AND > 10 % relative, or
              secondary > 3 sigma AND > 1 % of the primary, or depth > 3 %
Set A = the 11 stars used to design v2; set B = 6 new stars never looked at.
Label from the KOI cumulative table (koi_disposition).
"""
import sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))  # needed with python -I
import numpy as np
import common as c
from concurrent.futures import ProcessPoolExecutor

STARS_A = [  # (KIC, short name, note)
    (11446443, "Kepler-1 (TrES-2)", "Giove caldo"),
    (11904151, "Kepler-10", "2 pianeti piccoli"),
    (8700771, "Kepler-806", "super-Terra, SNR~38"),
    (11811193, "Kepler-1163", "taglia Terra, SNR~26"),
    (9071386, "KOI-23", "FP: binaria a eclisse"),
    (10960993, "KOI-1284", "FP: binaria a eclisse"),
    (7255336, "KOI-19", "FP: binaria, eclisse poco profonda"),
    (7700871, "KOI-88", "FP: solo spostamento del centroide"),
    (10972507, "KIC 10972507", "nessun KOI, quieta"),
    (10592770, "KIC 10592770", "nessun KOI, quieta"),
    (10323195, "KIC 10323195", "nessun KOI, molto variabile"),
]
STARS_B = [
    (6922244, "Kepler-8", "Giove caldo"),
    (11337566, "Kepler-1298", "super-Terra, SNR~22"),
    (8801343, "KOI-1247", "FP: binaria a eclisse"),
    (10488450, "KOI-290", "FP: solo spostamento del centroide"),
    (10002817, "KIC 10002817", "nessun KOI, quieta"),
    (10130724, "KIC 10130724", "nessun KOI, quieta"),
]
LABELS = ["pianeta", "falso positivo", "nessun segnale"]


def truth(kois):
    disp = {k["koi_disposition"] for k in kois}
    if disp & {"CONFIRMED", "CANDIDATE"}:
        return "pianeta"
    if disp == {"FALSE POSITIVE"}:
        return "falso positivo"
    return "nessun segnale"


def classify_v1(b, v):
    snr = v["depth"] / v["depth_err"]
    if not (b["sde"] >= 9 and snr >= 7.1):
        return "nessun segnale", "sotto soglia"
    why = []
    if v["odd_even_sigma"] > 3:
        why.append(f"pari/dispari {v['odd_even_sigma']:.1f}σ")
    if v["secondary_sigma"] > 3:
        why.append(f"secondaria {v['secondary_sigma']:.1f}σ")
    if v["depth"] > 0.03:
        why.append(f"profondità {100 * v['depth']:.1f}%")
    return ("falso positivo", ", ".join(why)) if why else ("pianeta", "transito pulito")


def classify_v2(b, v):
    snr = v["depth"] / v["depth_err"]
    if not (b["sde"] >= 9 and snr >= 7.1):
        return "nessun segnale", "sotto soglia"
    if b["duration"] / b["period"] > 0.2:
        return "nessun segnale", f"D/P = {b['duration'] / b['period']:.2f}: variabilità, non transito"
    if not v["epoch_median_over_mean"] >= 0.5:
        return "nessun segnale", f"evento singolo (mediana/media = {v['epoch_median_over_mean']:.2f})"
    why = []
    rel_oe = abs(v["depth_odd"] - v["depth_even"]) / v["depth"]
    if v["odd_even_sigma"] > 3 and rel_oe > 0.10:
        why.append(f"pari/dispari {v['odd_even_sigma']:.1f}σ, {100 * rel_oe:.0f}%")
    if v["secondary_sigma"] > 3 and v["depth_secondary"] > 0.01 * v["depth"]:
        why.append(f"secondaria {v['secondary_sigma']:.1f}σ, {100 * v['depth_secondary'] / v['depth']:.1f}% del primario")
    if v["depth"] > 0.03:
        why.append(f"profondità {100 * v['depth']:.1f}%")
    return ("falso positivo", ", ".join(why)) if why else ("pianeta", "transito pulito")


def match_period(P, kois):
    for k in kois:
        Pk = float(k["koi_period"])
        for r in (1, 0.5, 2, 1 / 3, 3):
            if abs(P / (Pk * r) - 1) < 0.005:
                return f"{k['kepoi_name']} ×{r:g}" if r != 1 else k["kepoi_name"]
    return None


def analyse(a):
    """Runs in a worker process: preprocess + blind BLS + vetting."""
    kic, data_dir = a
    d = c.load_local(kic, data_dir, verbose=False)
    t0 = time.perf_counter()
    t, y, e, *_ = c.preprocess(d, "pdc", 1.0, "biweight")
    t_prep = time.perf_counter() - t0
    b, *_ = c.run_bls(t, y, None)
    v = c.vet(t, y, b["period"], b["t0"], b["duration"])
    return {"t": t, "y": y, "bls": b, "vet": v, "t_preprocess_s": t_prep,
            "n_points": len(t), "cdpp_ppm": c.cdpp(t, y)}


def main():
    args = c.get_args(__doc__)
    plt = c.plot_style()
    stars = [(s, "A") for s in STARS_A] + [(s, "B") for s in STARS_B]

    # 1) data: sequential downloads (network), timed
    rows = []
    for (kic, name, note), st in stars:
        row = {"kic": kic, "name": name, "note": note, "set": st}
        if c.load_local(kic, args.data, verbose=False) is None:
            d = c.download_lc(f"KIC {kic}", args.data)
            row["t_first_search_s"], row["t_first_download_s"] = d["t_search"], d["t_download"]
        row["t_cached_load_s"] = c.load_local(kic, args.data, verbose=False)["t_download"]
        kois = c.koi_for_kic(kic, args.data)
        row["truth"] = truth(kois)
        row["kois"] = [(k["kepoi_name"], k["koi_disposition"], float(k["koi_period"]),
                        float(k["koi_depth"] or "nan")) for k in kois]
        row["_kois"] = kois
        rows.append(row)

    # 2) analysis in parallel (one star per process)
    t0 = time.perf_counter()
    with ProcessPoolExecutor(max_workers=min(14, len(rows))) as ex:
        outs = list(ex.map(analyse, [(r["kic"], args.data) for r in rows]))
    wall = time.perf_counter() - t0
    print(f"analysis of {len(rows)} stars in parallel: {wall:.0f}s")

    folds = []
    for row, o in zip(rows, outs):
        b, v = o["bls"], o["vet"]
        row.update({k: o[k] for k in ("t_preprocess_s", "n_points", "cdpp_ppm")})
        row["bls"], row["vet"] = b, v
        row["snr"] = v["depth"] / v["depth_err"]
        row["pred_v1"], row["why_v1"] = classify_v1(b, v)
        row["pred_v2"], row["why_v2"] = classify_v2(b, v)
        row["period_match"] = match_period(b["period"], row.pop("_kois"))
        folds.append((o["t"], o["y"], b))
        print(f"[{row['set']}] {row['name']:18s} vero={row['truth']:15s} v1={row['pred_v1']:15s} "
              f"v2={row['pred_v2']:15s} P={b['period']:.4f} D={24 * b['duration']:.1f}h SDE={b['sde']:.1f} "
              f"SNR={row['snr']:.1f} δ={1e6 * v['depth']:.0f} odd/even={1e6 * v['depth_odd']:.0f}/"
              f"{1e6 * v['depth_even']:.0f} sec={1e6 * v['depth_secondary']:.1f} "
              f"ep_med/mean={v['epoch_median_over_mean']:.2f} match={row['period_match']} "
              f"| v1: {row['why_v1']} | v2: {row['why_v2']}")

    conf = {}
    for st in ("A", "B"):
        for ver in ("v1", "v2"):
            cm = np.zeros((3, 3), int)
            for r in rows:
                if r["set"] == st:
                    cm[LABELS.index(r["truth"]), LABELS.index(r[f"pred_{ver}"])] += 1
            conf[f"{st}_{ver}"] = cm.tolist()
            print(f"set {st} {ver}: correct {np.trace(cm)}/{cm.sum()}  (rows=truth, cols=pred {LABELS})")
            print(cm)
    c.save_json("e5_challenge.json", {"parallel_wall_s": wall, "confusion": conf, "labels": LABELS,
                                      "stars": rows})

    # folded curves grid
    n, nc = len(rows), 3
    nr = int(np.ceil(n / nc))
    fig, axs = plt.subplots(nr, nc, figsize=(12, 2.5 * nr))
    for ax, r, (t, y, b) in zip(axs.flat, rows, folds):
        ph = c.fold(t, b["period"], b["t0"]) / b["period"]
        ax.plot(ph, 1e6 * (y - 1), ".", ms=0.8, color="#bdbdbd", rasterized=True)
        xb, yb = c.binned(ph, 1e6 * (y - 1), 200, (-0.5, 0.5))
        ok = r["pred_v2"] == r["truth"]
        ax.plot(xb, yb, "-", color=c.C[0] if ok else c.C[7], lw=1)
        lo = min(np.nanmin(yb) * 1.3, -50)
        ax.set_ylim(lo, -0.4 * lo)
        ax.set_title(f"[{r['set']}] {r['name']} — vero: {r['truth']}\nv1: {r['pred_v1']} · v2: {r['pred_v2']} "
                     f"(P={b['period']:.3f} d, SDE {b['sde']:.0f})", fontsize=8, color=c.INK)
        ax.tick_params(labelsize=7)
        ax.set_ylabel("ppm", fontsize=7)
    for ax in list(axs.flat)[n:]:
        ax.axis("off")
    for ax in list(axs.flat)[n - nc:n]:
        ax.set_xlabel("fase (0 = transito, ±0.5 = eventuale eclisse secondaria)", fontsize=7)
    fig.tight_layout()
    fig.savefig(c.FIG_DIR / "e5_challenge_curve_ripiegate.png")
    plt.close(fig)


if __name__ == "__main__":
    main()
