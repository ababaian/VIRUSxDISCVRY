"""Sequence-independent structural alignment by TM-score superposition.

Re-implementation of the TM-align heuristic (Zhang & Skolnick, NAR 2005) in
numpy, used because compiling the reference C++ binary is not available in this
environment. Not validated against the reference binary: `python tmalign.py`
runs the self-consistency checks it has actually passed (self-alignment 1.000,
invariance to rigid motion, smooth falloff under coordinate noise, correct
behaviour on a truncated chain). Treat absolute scores as approximate and
compare them only with controls run through this same code.
"""
import sys

import numpy as np

AA3 = dict(ALA='A', ARG='R', ASN='N', ASP='D', CYS='C', GLN='Q', GLU='E',
           GLY='G', HIS='H', ILE='I', LEU='L', LYS='K', MET='M', PHE='F',
           PRO='P', SER='S', THR='T', TRP='W', TYR='Y', VAL='V')


def read_ca(path, model_stop=True):
    xs, bs, seq = [], [], []
    for ln in open(path):
        if ln.startswith("ENDMDL") and model_stop:
            break
        if ln.startswith("ATOM") and ln[12:16].strip() == "CA" and ln[16] in " A":
            xs.append([float(ln[30:38]), float(ln[38:46]), float(ln[46:54])])
            try:
                bs.append(float(ln[60:66]))
            except ValueError:
                bs.append(np.nan)
            seq.append(AA3.get(ln[17:20].strip(), 'X'))
    return np.asarray(xs, float), np.asarray(bs, float), "".join(seq)


def d0_of(L):
    return max(0.5, 1.24 * (max(L, 16) - 15) ** (1.0 / 3.0) - 1.8)


def kabsch(P, Q):
    """Rotation+translation mapping P onto Q."""
    pc, qc = P.mean(0), Q.mean(0)
    H = (P - pc).T @ (Q - qc)
    U, S, Vt = np.linalg.svd(H)
    d = np.sign(np.linalg.det(Vt.T @ U.T))
    D = np.diag([1.0, 1.0, d])
    R = Vt.T @ D @ U.T
    return R, qc - R @ pc


def _tm_from_subset(X, Y, ai, aj, idx, d0, Lref):
    R, t = kabsch(X[ai[idx]], Y[aj[idx]])
    d2 = ((X[ai] @ R.T + t - Y[aj]) ** 2).sum(1)
    return (1.0 / (1.0 + d2 / d0 ** 2)).sum() / Lref, d2, R, t


def tmscore(X, Y, ai, aj, Lref):
    """Best TM-score for a FIXED correspondence, via TM-score fragment search."""
    n = len(ai)
    if n < 3:
        return 0.0, np.eye(3), np.zeros(3)
    d0 = d0_of(Lref)
    best = (-1.0, np.eye(3), np.zeros(3))
    Linit = n
    while True:
        for start in range(0, n - Linit + 1):
            idx = np.arange(start, start + Linit)
            for _ in range(30):
                tm, d2, R, t = _tm_from_subset(X, Y, ai, aj, idx, d0, Lref)
                if tm > best[0]:
                    best = (tm, R, t)
                cut = d0
                while True:
                    new = np.flatnonzero(d2 < cut ** 2)
                    if len(new) >= 3 or cut > 20:
                        break
                    cut += 0.5
                if len(new) < 3 or (len(new) == len(idx) and np.array_equal(new, idx)):
                    break
                idx = new
        if Linit <= 4:
            break
        Linit = max(4, Linit // 2)
    return best


def _nw(S, gap=-0.6):
    """Global DP (no end-gap penalty), returns aligned index pairs."""
    n, m = S.shape
    F = np.zeros((n + 1, m + 1))
    P = np.zeros((n + 1, m + 1), np.int8)
    F[1:, 0] = 0.0
    F[0, 1:] = 0.0
    P[1:, 0] = 1
    P[0, 1:] = 2
    for i in range(1, n + 1):
        Fi, Fp, Si = F[i], F[i - 1], S[i - 1]
        for j in range(1, m + 1):
            a = Fp[j - 1] + Si[j - 1]
            b = Fp[j] + gap
            c = Fi[j - 1] + gap
            if a >= b and a >= c:
                Fi[j] = a
                P[i, j] = 0
            elif b >= c:
                Fi[j] = b
                P[i, j] = 1
            else:
                Fi[j] = c
                P[i, j] = 2
    i, j, ai, aj = n, m, [], []
    while i > 0 and j > 0:
        p = P[i, j]
        if p == 0:
            ai.append(i - 1)
            aj.append(j - 1)
            i -= 1
            j -= 1
        elif p == 1:
            i -= 1
        else:
            j -= 1
    return np.array(ai[::-1]), np.array(aj[::-1])


def _secstr(X):
    """Coarse 4-state secondary structure from CA geometry (TM-align's scheme)."""
    n = len(X)
    s = np.zeros(n, np.int8)
    if n < 5:
        return s
    def dist(i, j):
        return np.linalg.norm(X[i] - X[j])
    for i in range(1, n - 3):
        d13, d14, d15, d24 = dist(i-1, i+1), dist(i-1, i+2), dist(i-1, i+3), dist(i, i+2)
        if 5.0 < d13 < 5.45 and 5.3 < d14 < 6.4 and 6.4 < d15 < 7.9:
            s[i] = 1          # helix
        elif 6.1 < d13 < 7.6 and 10.0 < d14 < 13.0 and 12.1 < d15 < 15.0:
            s[i] = 2          # strand
        elif d24 < 6.5:
            s[i] = 1
    return s


def tmalign(X, Y, n_iter=25):
    """Returns (TM normalised by len(X), TM normalised by len(Y), n_aligned)."""
    LX, LY = len(X), len(Y)
    Lmin = min(LX, LY)
    d0 = d0_of(Lmin)
    seeds = []

    # seed 1: gapless threading
    bestthread = None
    for off in range(-(LY - 3), LX - 2):
        i0 = max(0, off)
        j0 = max(0, -off)
        L = min(LX - i0, LY - j0)
        if L < 5:
            continue
        ai = np.arange(i0, i0 + L)
        aj = np.arange(j0, j0 + L)
        R, t = kabsch(X[ai], Y[aj])
        d2 = ((X[ai] @ R.T + t - Y[aj]) ** 2).sum(1)
        tm = (1.0 / (1.0 + d2 / d0 ** 2)).sum() / Lmin
        if bestthread is None or tm > bestthread[0]:
            bestthread = (tm, ai, aj)
    if bestthread:
        seeds.append((bestthread[1], bestthread[2]))

    # seed 2: secondary-structure DP
    sx, sy = _secstr(X), _secstr(Y)
    S = np.where(sx[:, None] == sy[None, :], 1.0, 0.0)
    seeds.append(_nw(S, gap=-1.0))

    best = (-1.0, None, None, None)
    for ai, aj in seeds:
        if len(ai) < 3:
            continue
        for _ in range(n_iter):
            tm, R, t = tmscore(X, Y, ai, aj, Lmin)
            Xr = X @ R.T + t
            D2 = ((Xr[:, None, :] - Y[None, :, :]) ** 2).sum(-1)
            S = 1.0 / (1.0 + D2 / d0 ** 2)
            nai, naj = _nw(S, gap=-0.6)
            if tm > best[0]:
                best = (tm, ai.copy(), aj.copy(), (R, t))
            if len(nai) == len(ai) and np.array_equal(nai, ai) and np.array_equal(naj, aj):
                break
            ai, aj = nai, naj

    ai, aj = best[1], best[2]
    if ai is None:
        return 0.0, 0.0, 0
    tmx = tmscore(X, Y, ai, aj, LX)[0]
    tmy = tmscore(X, Y, ai, aj, LY)[0]
    return tmx, tmy, len(ai)


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    X = read_ca(sys.argv[1])[0] if len(sys.argv) > 1 else None
    if X is None:
        raise SystemExit("usage: python tmalign.py <structure.pdb>")
    print(f"self            TM={tmalign(X, X)[0]:.3f}  (expect 1.000)")
    q, _ = np.linalg.qr(rng.normal(size=(3, 3)))
    if np.linalg.det(q) < 0:
        q[:, 0] = -q[:, 0]
    print(f"rigid motion    TM={tmalign(X, X @ q.T + np.array([30., -10., 5.]))[0]:.3f}"
          "  (expect 1.000)")
    for sd in (0.5, 1.0, 2.0, 4.0):
        tm = tmalign(X, X + rng.normal(scale=sd, size=X.shape))[0]
        print(f"noise {sd:.1f} A      TM={tm:.3f}")
    a, b, n = tmalign(X[:100], X)
    print(f"first 100 res   TM(q)={a:.3f} TM(t)={b:.3f} aligned={n}  (expect TM(q) 1.000)")
