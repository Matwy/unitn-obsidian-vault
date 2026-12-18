"""Shared functions for the Exoplanet Hunter feasibility test.

Pipeline: download -> clean -> normalise per quarter -> detrend (high-pass)
-> upper sigma clip -> BLS -> phase fold -> parameters.

All downloaded data lives OUTSIDE the vault (default: DEFAULT_DATA below,
override with --data on every script).
"""
import os
import json
import time
import argparse
import urllib.parse
import urllib.request
from pathlib import Path

import numpy as np

DEFAULT_DATA = Path("C:/Users/mattia/Documents/unitn/exoplanet-hunter-cache/data")
HERE = Path(__file__).resolve().parent
FIG_DIR = HERE / "figure"
RES_DIR = HERE / "risultati"

# Colours (fixed categorical order) and text inks
C = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
INK, INK2, GRID = "#191919", "#666666", "#e5e5e5"

KEPLER_CADENCE = 29.4244 / 60 / 24  # days


# ----------------------------------------------------------------------------
# setup
# ----------------------------------------------------------------------------
def get_args(description, extra=None):
    p = argparse.ArgumentParser(description=description)
    p.add_argument("--data", type=Path, default=DEFAULT_DATA,
                   help="directory for downloaded FITS / catalogue files")
    if extra:
        extra(p)
    a = p.parse_args()
    import sys
    sys.stdout.reconfigure(encoding="utf-8")  # Windows console/file: allow σ, δ ...
    setup_cache(a.data)
    FIG_DIR.mkdir(exist_ok=True)
    RES_DIR.mkdir(exist_ok=True)
    return a


def setup_cache(data_dir):
    """Point astropy/astroquery/lightkurve caches to data_dir (outside the vault)."""
    data_dir = Path(data_dir)
    (data_dir / "astropy_cache" / "astropy").mkdir(parents=True, exist_ok=True)
    (data_dir / "astropy_config" / "astropy").mkdir(parents=True, exist_ok=True)
    os.environ["XDG_CACHE_HOME"] = str(data_dir / "astropy_cache")
    os.environ["XDG_CONFIG_HOME"] = str(data_dir / "astropy_config")
    import lightkurve as lk
    lk.conf.cache_dir = str(data_dir / "lightkurve")


def plot_style():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({
        "figure.dpi": 110, "savefig.dpi": 130, "savefig.bbox": "tight",
        "font.size": 9, "axes.titlesize": 10, "axes.labelsize": 9,
        "axes.edgecolor": INK2, "axes.labelcolor": INK, "text.color": INK,
        "xtick.color": INK2, "ytick.color": INK2,
        "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6,
        "axes.spines.top": False, "axes.spines.right": False,
        "lines.linewidth": 1.2, "legend.frameon": False,
    })
    return plt


def save_json(name, obj):
    RES_DIR.mkdir(exist_ok=True)
    with open(RES_DIR / name, "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=2, default=float)


# ----------------------------------------------------------------------------
# catalogue (NASA Exoplanet Archive TAP)
# ----------------------------------------------------------------------------
TAP = "https://exoplanetarchive.ipac.caltech.edu/TAP/sync"


def tap_query(adql, data_dir, cache_name):
    """Run an ADQL query, cache the CSV in data_dir/catalog, return list of dicts."""
    import csv
    cdir = Path(data_dir) / "catalog"
    cdir.mkdir(parents=True, exist_ok=True)
    path = cdir / cache_name
    if not path.exists():
        url = TAP + "?" + urllib.parse.urlencode({"query": adql, "format": "csv"})
        with urllib.request.urlopen(url, timeout=120) as r:
            path.write_bytes(r.read())
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def koi_for_kic(kic, data_dir):
    cols = ("kepid,kepoi_name,kepler_name,koi_disposition,koi_period,koi_time0bk,"
            "koi_depth,koi_duration,koi_model_snr,koi_prad,koi_fpflag_nt,"
            "koi_fpflag_ss,koi_fpflag_co,koi_fpflag_ec")
    return tap_query(f"select {cols} from cumulative where kepid={int(kic)}",
                     data_dir, f"koi_{int(kic)}.csv")


# ----------------------------------------------------------------------------
# data download / loading
# ----------------------------------------------------------------------------
def download_lc(target, data_dir, verbose=True):
    """Download all long-cadence Kepler LC files for target.

    Returns dict of numpy arrays (time, sap, pdc, pdc_err, quality, quarter)
    with NO quality masking applied yet, plus timing info.
    """
    import lightkurve as lk
    import warnings
    warnings.filterwarnings("ignore")
    t0 = time.perf_counter()
    sr = lk.search_lightcurve(target, mission="Kepler", author="Kepler",
                              cadence="long")
    t_search = time.perf_counter() - t0
    t1 = time.perf_counter()
    coll = sr.download_all(download_dir=str(Path(data_dir) / "lightkurve"),
                           quality_bitmask="none")
    t_dl = time.perf_counter() - t1
    out = {k: [] for k in ("time", "sap", "pdc", "pdc_err", "quality", "quarter")}
    for lc in coll:
        n = len(lc)
        out["time"].append(np.asarray(lc.time.value, float))
        out["sap"].append(np.asarray(lc.sap_flux.value, float))
        out["pdc"].append(np.asarray(lc.pdcsap_flux.value, float))
        out["pdc_err"].append(np.asarray(lc.pdcsap_flux_err.value, float))
        out["quality"].append(np.asarray(lc.quality.value, int))
        out["quarter"].append(np.full(n, int(lc.meta.get("QUARTER", -1))))
    d = {k: np.concatenate(v) for k, v in out.items()}
    d["kic"] = int(coll[0].meta.get("KEPLERID", 0))
    d["n_files"] = len(coll)
    d["t_search"], d["t_download"] = t_search, t_dl
    if verbose:
        print(f"[{target}] {len(coll)} files, {len(d['time'])} samples, "
              f"search {t_search:.1f}s, download/load {t_dl:.1f}s")
    return d


def load_local(kic, data_dir, verbose=True):
    """Read already-downloaded long-cadence FITS files (no network at all)."""
    from astropy.io import fits
    t0 = time.perf_counter()
    found = (Path(data_dir) / "lightkurve").rglob(f"kplr{int(kic):09d}-*_llc.fits")
    files = sorted({f.name: f for f in found}.values())  # de-duplicate by file name
    if not files:
        return None
    out = {k: [] for k in ("time", "sap", "pdc", "pdc_err", "quality", "quarter")}
    for fn in files:
        with fits.open(fn, memmap=False) as h:
            dd, q = h[1].data, h[0].header.get("QUARTER", -1)
            out["time"].append(np.asarray(dd["TIME"], float))
            out["sap"].append(np.asarray(dd["SAP_FLUX"], float))
            out["pdc"].append(np.asarray(dd["PDCSAP_FLUX"], float))
            out["pdc_err"].append(np.asarray(dd["PDCSAP_FLUX_ERR"], float))
            out["quality"].append(np.asarray(dd["SAP_QUALITY"], int))
            out["quarter"].append(np.full(len(dd), int(q)))
    d = {k: np.concatenate(v) for k, v in out.items()}
    d["kic"], d["n_files"] = int(kic), len(files)
    d["t_search"], d["t_download"] = 0.0, time.perf_counter() - t0
    if verbose:
        print(f"[KIC {kic}] local: {len(files)} files, {len(d['time'])} samples, "
              f"{d['t_download']:.2f}s")
    return d


def get_lc(kic, data_dir):
    """Local files if present (offline, fast), otherwise download from MAST."""
    d = load_local(kic, data_dir)
    return d if d is not None else download_lc(f"KIC {int(kic)}", data_dir)


# ----------------------------------------------------------------------------
# preprocessing
# ----------------------------------------------------------------------------
def quality_mask(d, flux_key="pdc"):
    """Keep samples with finite time/flux and no 'default' quality flags."""
    from lightkurve.utils import KeplerQualityFlags
    bad = (d["quality"] & KeplerQualityFlags.DEFAULT_BITMASK) != 0
    good = (~bad) & np.isfinite(d["time"]) & np.isfinite(d[flux_key])
    return good


def normalise_per_quarter(t, f, quarter):
    """Divide every quarter by its median -> removes the jumps between quarters."""
    out = np.empty_like(f)
    for q in np.unique(quarter):
        m = quarter == q
        out[m] = f[m] / np.nanmedian(f[m])
    return out


def segments(t, gap=0.5):
    """Split indices into continuous segments (gaps longer than `gap` days)."""
    br = np.where(np.diff(t) > gap)[0] + 1
    return np.split(np.arange(len(t)), br)


def _trend_segment(f, L, method, cadence_days):
    """Low-pass estimate of the trend on one (quasi-uniform) segment."""
    from scipy import ndimage, signal
    n = len(f)
    if n < 5:
        return np.full(n, np.median(f))
    L = int(L) | 1  # odd
    if L >= n:
        L = n - 1 if n % 2 == 0 else n
        if L < 5:
            return np.full(n, np.median(f))
    if method == "mean":
        return ndimage.uniform_filter1d(f, L, mode="reflect")
    if method == "median":
        return ndimage.median_filter(f, size=L, mode="reflect")
    if method == "savgol":
        return signal.savgol_filter(f, L, polyorder=2, mode="interp")
    if method == "fft":
        # ideal low-pass at fc = 1/(L*Ts), with reflect padding against edge effects
        pad = min(L, n - 1)
        x = np.concatenate([f[pad:0:-1], f, f[-2:-pad - 2:-1]])
        X = np.fft.rfft(x - x.mean())
        fr = np.fft.rfftfreq(len(x), d=cadence_days)
        X[fr > 1.0 / (L * cadence_days)] = 0
        return (np.fft.irfft(X, len(x)) + x.mean())[pad:pad + n]
    raise ValueError(method)


def detrend(t, f, window_days, method="biweight", gap=0.5):
    """High-pass filtering by division: y = f / trend.

    method: mean | median | savgol | fft (index-based within each segment)
            biweight (wotan, time-windowed)
    """
    if method == "biweight":
        from wotan import flatten
        flat, trend = flatten(t, f, method="biweight", window_length=window_days,
                              edge_cutoff=0.0, break_tolerance=gap, return_trend=True)
        return flat, trend
    trend = np.empty_like(f)
    L = max(3, int(round(window_days / KEPLER_CADENCE)))
    for idx in segments(t, gap):
        trend[idx] = _trend_segment(f[idx], L, method, KEPLER_CADENCE)
    return f / trend, trend


def sigma_clip_upper(f, k=4.0):
    """Remove only POSITIVE outliers (flares, cosmic rays): transits are dips."""
    med = np.nanmedian(f)
    sig = 1.4826 * np.nanmedian(np.abs(f - med))
    return np.isfinite(f) & (f < med + k * sig)


def preprocess(d, flux_key="pdc", window=1.0, method="biweight", k_clip=4.0):
    """Full preprocessing. Returns t, y (flattened, ~1), err, trend, info."""
    g = quality_mask(d, flux_key)
    t, f, q = d["time"][g], d[flux_key][g], d["quarter"][g]
    e = d["pdc_err"][g] if flux_key == "pdc" else np.full(g.sum(), np.nan)
    fn = normalise_per_quarter(t, f, q)
    e = e / np.nanmedian(f)
    flat, trend = detrend(t, fn, window, method)
    keep = sigma_clip_upper(flat, k_clip) & np.isfinite(flat)
    info = {"n_raw": int(len(d["time"])), "n_quality": int(g.sum()),
            "n_final": int(keep.sum()), "n_clipped": int((~keep).sum())}
    return t[keep], flat[keep], e[keep], fn[keep], trend[keep], info


def cdpp(t, y, hours=6.5):
    """CDPP-like noise: std of the running mean over `hours`, in ppm."""
    from scipy import ndimage
    L = max(1, int(round(hours / 24 / KEPLER_CADENCE)))
    vals = []
    for idx in segments(t):
        if len(idx) > 3 * L:
            m = ndimage.uniform_filter1d(y[idx], L)[L:-L]
            vals.append(m)
    v = np.concatenate(vals)
    return 1e6 * 1.4826 * np.median(np.abs(v - np.median(v)))


# ----------------------------------------------------------------------------
# BLS
# ----------------------------------------------------------------------------
def period_grid(baseline, pmin=0.5, pmax=100.0, oversample=3,
                m_star=1.0, r_star=1.0):
    """Optimal frequency sampling of Ofir (2014): uniform in f^(1/3).

    Transit duration scales as P^(1/3), so the needed step is finer at
    short periods. Returns periods in days (ascending).
    """
    G = 6.674e-11
    Ms, Rs = 1.989e30 * m_star, 6.957e8 * r_star
    S = baseline * 86400.0
    A = (2 * np.pi) ** (2 / 3) / np.pi * Rs / (G * Ms) ** (1 / 3) / (S * oversample)
    fmin, fmax = 1 / (pmax * 86400.0), 1 / (pmin * 86400.0)
    C = fmin ** (1 / 3) - A / 3
    n = int(np.ceil((fmax ** (1 / 3) - fmin ** (1 / 3) + A / 3) * 3 / A))
    f = (A / 3 * np.arange(1, n + 1) + C) ** 3
    return np.sort(1 / f / 86400.0)


DURATIONS = np.array([1, 1.5, 2, 3, 4, 5, 6.5, 8, 10]) / 24.0  # days


def run_bls(t, y, dy=None, periods=None, durations=DURATIONS, pmin=0.5, pmax=100.0):
    """Blind BLS with astropy. Returns dict with best params and the spectrum."""
    from astropy.timeseries import BoxLeastSquares
    if periods is None:
        periods = period_grid(t.max() - t.min(), pmin, pmax)
    bls = BoxLeastSquares(t, y, dy)
    t0 = time.perf_counter()
    res = bls.power(periods, durations, objective="likelihood")
    dt = time.perf_counter() - t0
    p = np.asarray(res.power)
    i = int(np.argmax(p))
    sde = sde_of(p)
    out = {
        "period": float(res.period[i]), "t0": float(res.transit_time[i]),
        "duration": float(res.duration[i]), "depth": float(res.depth[i]),
        "depth_err": float(res.depth_err[i]), "snr": float(res.depth_snr[i]),
        "sde": float(sde[i]), "power_max": float(p[i]),
        "n_periods": int(len(periods)), "runtime_s": dt,
    }
    return out, np.asarray(res.period), p, sde


def run_bls_qmax(t, y, dy=None, periods=None, durations=DURATIONS, qmax=0.2,
                 pmin=0.5, pmax=100.0, edges=(1.0, 2.0, 3.0, 5.0)):
    """BLS where every trial period only uses durations D <= qmax * P.

    astropy uses the same duration list for all periods, so the period grid
    is split in chunks and each chunk gets its allowed durations.
    This stops long 'boxes' from fitting stellar variability.
    """
    from astropy.timeseries import BoxLeastSquares
    if periods is None:
        periods = period_grid(t.max() - t.min(), pmin, pmax)
    bls = BoxLeastSquares(t, y, dy)
    cuts = [periods.min()] + [e for e in edges if periods.min() < e < periods.max()] + [periods.max() * 1.0001]
    P_all, pw_all, rows = [], [], []
    t0 = time.perf_counter()
    for lo, hi in zip(cuts[:-1], cuts[1:]):
        m = (periods >= lo) & (periods < hi)
        if not m.any():
            continue
        durs = durations[durations <= qmax * lo]
        if len(durs) == 0:
            durs = durations[:1]
        r = bls.power(periods[m], durs, objective="likelihood")
        P_all.append(np.asarray(r.period)); pw_all.append(np.asarray(r.power)); rows.append(r)
    dt = time.perf_counter() - t0
    per, p = np.concatenate(P_all), np.concatenate(pw_all)
    sde = sde_of(p)
    i = int(np.argmax(p))
    # locate the chunk result holding the best period
    k, off = 0, i
    while off >= len(P_all[k]):
        off -= len(P_all[k]); k += 1
    r = rows[k]
    out = {"period": float(r.period[off]), "t0": float(r.transit_time[off]),
           "duration": float(r.duration[off]), "depth": float(r.depth[off]),
           "sde": float(sde[i]), "n_periods": int(len(per)), "runtime_s": dt}
    return out, per, p, sde


def sde_of(power):
    """Signal Detection Efficiency, computed on a detrended BLS spectrum.

    The raw BLS power grows with period (fewer transits -> more freedom),
    so a running median is removed first, as in TLS (Hippke & Heller 2019).
    """
    from scipy import ndimage
    p = np.asarray(power, float)
    w = max(3, (len(p) // 200) | 1)
    base = ndimage.median_filter(p, size=w, mode="nearest")
    r = p - base
    return (r - r.mean()) / r.std()


def transit_mask(t, period, t0, duration, factor=1.5):
    """True for samples inside (factor x duration) around each transit."""
    ph = ((t - t0 + 0.5 * period) % period) - 0.5 * period
    return np.abs(ph) < 0.5 * factor * duration


def fold(t, period, t0):
    """Phase in days, centred on transit (range -P/2 .. P/2)."""
    return ((t - t0 + 0.5 * period) % period) - 0.5 * period


def binned(x, y, nbins=200, xr=None):
    xr = xr if xr is not None else (x.min(), x.max())
    edges = np.linspace(xr[0], xr[1], nbins + 1)
    idx = np.digitize(x, edges) - 1
    ok = (idx >= 0) & (idx < nbins)
    s = np.bincount(idx[ok], y[ok], nbins)
    c = np.bincount(idx[ok], None, nbins)
    with np.errstate(invalid="ignore", divide="ignore"):
        return 0.5 * (edges[1:] + edges[:-1]), s / c


def vet(t, y, period, t0, duration):
    """Simple false-positive tests on a detection.

    - odd/even: depth of odd vs even transits (EB with P found at P/2 -> differ)
    - secondary: dip at phase 0.5 with same duration
    Depths and errors from in-transit vs out-of-transit means.
    """
    ph = fold(t, period, t0)
    n = np.round((t - t0) / period).astype(int)
    intr = np.abs(ph) < 0.5 * duration
    out_ = (np.abs(ph) > duration) & (np.abs(np.abs(ph) - 0.5 * period) > duration)
    if out_.sum() < 10:          # very long "transit" (D > P/2): no room for a secondary window
        out_ = np.abs(ph) > 0.5 * duration
    base = np.median(y[out_])
    sig = 1.4826 * np.median(np.abs(y[out_] - base))

    def depth(m):
        k = m.sum()
        if k < 3:
            return np.nan, np.nan
        return base - np.mean(y[m]), sig / np.sqrt(k)

    d_odd, e_odd = depth(intr & (n % 2 == 1))
    d_even, e_even = depth(intr & (n % 2 == 0))
    sec = np.abs(np.abs(ph) - 0.5 * period) < 0.5 * duration
    d_sec, e_sec = depth(sec)
    d_all, e_all = depth(intr)
    oe_sigma = abs(d_odd - d_even) / np.hypot(e_odd, e_even)
    # depth of every single transit: a real planet gives similar values,
    # one bad event (systematic) gives a median much smaller than the mean
    ep = [base - np.mean(y[intr & (n == k)]) for k in np.unique(n[intr])
          if (intr & (n == k)).sum() >= 2]
    ep = np.array(ep) if ep else np.array([np.nan])
    return {"n_epochs": int(np.isfinite(ep).sum()),
            "epoch_median_over_mean": float(np.median(ep) / np.mean(ep)),
            "depth": d_all, "depth_err": e_all, "depth_odd": d_odd, "depth_even": d_even,
            "odd_even_sigma": oe_sigma, "depth_secondary": d_sec,
            "secondary_sigma": d_sec / e_sec if e_sec > 0 else np.nan}


def inject_box(t, y, period, t0, depth, duration):
    """Multiply the light curve by a box transit train."""
    m = transit_mask(t, period, t0, duration, factor=1.0)
    out = y.copy()
    out[m] *= (1 - depth)
    return out
