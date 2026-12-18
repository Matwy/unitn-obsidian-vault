"""Box Least Squares written from scratch with numpy (Kovacs, Zucker & Mazeh 2002).

For every trial period P:
  1. fold the light curve: phase = t mod P
  2. bin the folded curve in bins of width ~ (shortest duration / oversample)
  3. slide a box of k bins over the folded curve (with wrap-around) using
     cumulative sums -> in-transit weight W_in and weighted sum S_in for every start
  4. the improvement of chi^2 of "box" vs "flat line" is

         dchi2 = S_in^2 * W / (W_in * (W - W_in))        (residuals r = y - mean)

     depth = -S_in * W / (W_in * (W - W_in)).  We keep only dips (S_in < 0).
The returned power is 0.5*dchi2, the same as astropy's objective="likelihood",
so the two spectra can be compared directly.

This is exactly a matched filter: correlation of the folded signal with a
rectangular template, for every template width and position.
"""
import numpy as np


def bls_numpy(t, y, dy, periods, durations, oversample=5):
    t = np.asarray(t, float)
    w = np.ones_like(t) if dy is None else 1.0 / np.asarray(dy, float) ** 2
    W = w.sum()
    r = y - np.sum(w * y) / W           # residuals around the weighted mean
    wr = w * r
    dmin = np.min(durations)
    tref = t.min()
    tt = t - tref

    n = len(periods)
    power = np.zeros(n)
    best_t0 = np.zeros(n)
    best_dur = np.zeros(n)
    best_depth = np.zeros(n)

    for j, P in enumerate(periods):
        nb = int(np.ceil(P / (dmin / oversample)))
        bw = P / nb
        idx = np.minimum((np.mod(tt, P) / bw).astype(np.int64), nb - 1)
        sw = np.bincount(idx, w, nb)
        sr = np.bincount(idx, wr, nb)
        ks = np.unique(np.maximum(1, np.round(durations / bw).astype(int)))
        kmax = ks.max()
        cw = np.concatenate([[0.0], np.cumsum(np.concatenate([sw, sw[:kmax]]))])
        cr = np.concatenate([[0.0], np.cumsum(np.concatenate([sr, sr[:kmax]]))])
        best = 0.0
        for k in ks:
            win = cw[k:k + nb] - cw[:nb]          # in-transit weight for each start bin
            sin = cr[k:k + nb] - cr[:nb]          # in-transit sum of residuals
            ok = (win > 0) & (win < W) & (sin < 0)
            if not ok.any():
                continue
            p = np.zeros(nb)
            p[ok] = 0.5 * sin[ok] ** 2 * W / (win[ok] * (W - win[ok]))
            i = int(np.argmax(p))
            if p[i] > best:
                best = p[i]
                best_t0[j] = tref + (i + 0.5 * k) * bw
                best_dur[j] = k * bw
                best_depth[j] = -sin[i] * W / (win[i] * (W - win[i]))
        power[j] = best
    return power, best_t0, best_dur, best_depth
