"""Cartoon-style molecular renderer: ribbon geometry, z-buffer, Phong shading.

Written because PyMOL has no win-arm64 build and cannot be installed here.
Geometry follows Carson & Bugg (1986): the ribbon width vector is
cross(tangent, bisector), which lays helix ribbons flat against the helix
cylinder the way PyMOL's cartoon does.
"""
import numpy as np


def unit(v, axis=-1):
    n = np.linalg.norm(v, axis=axis, keepdims=True)
    return v / np.maximum(n, 1e-9)


def catmull_rom(P, per_seg):
    P = np.asarray(P, float)
    ext = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]])
    out = []
    t = np.linspace(0, 1, per_seg, endpoint=False)[:, None]
    for i in range(len(P) - 1):
        p0, p1, p2, p3 = ext[i], ext[i + 1], ext[i + 2], ext[i + 3]
        out.append(0.5 * ((2 * p1) + (-p0 + p2) * t +
                          (2 * p0 - 5 * p1 + 4 * p2 - p3) * t ** 2 +
                          (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    out.append(P[-1][None, :])
    return np.vstack(out)


def guide_frames(P):
    n = len(P)
    T = np.zeros_like(P)
    T[1:-1] = P[2:] - P[:-2]
    T[0], T[-1] = P[1] - P[0], P[-1] - P[-2]
    T = unit(T)
    W = np.zeros_like(P)
    for i in range(1, n - 1):
        a, b = P[i - 1] - P[i], P[i + 1] - P[i]
        bis = a + b
        w = np.cross(T[i], bis)
        if np.linalg.norm(w) < 1e-6:
            w = np.cross(T[i], [0.0, 0.0, 1.0])
        W[i] = w
    W[0], W[-1] = W[1], W[-2]
    W = unit(W)
    for i in range(1, n):
        if W[i] @ W[i - 1] < 0:
            W[i] = -W[i]
    W = unit(W - T * (np.sum(W * T, 1, keepdims=True)))
    return T, W


def superellipse(k, hw, ht, p):
    th = np.linspace(0, 2 * np.pi, k, endpoint=False)
    c, s = np.cos(th), np.sin(th)
    x = hw * np.sign(c) * np.abs(c) ** p
    y = ht * np.sign(s) * np.abs(s) ** p
    return np.stack([x, y], 1)


def build_mesh(P_ca, is_helix, colors_ca, per_res=10, k=16, smooth_col=True):
    """Tube/ribbon mesh over the CA trace. Returns verts, normals, cols, tris."""
    T_ca, W_ca = guide_frames(P_ca)
    C = catmull_rom(P_ca, per_res)
    W = unit(catmull_rom(W_ca, per_res))
    col = (catmull_rom(colors_ca, per_res) if smooth_col
           else np.repeat(colors_ca, per_res, 0)[:len(catmull_rom(P_ca, per_res))])
    hel = catmull_rom(np.asarray(is_helix, float)[:, None], per_res)[:, 0]
    hel = np.clip(hel, 0, 1)

    T = np.zeros_like(C)
    T[1:-1] = C[2:] - C[:-2]
    T[0], T[-1] = C[1] - C[0], C[-1] - C[-2]
    T = unit(T)
    W = unit(W - T * np.sum(W * T, 1, keepdims=True))
    N = unit(np.cross(T, W))

    m = len(C)
    hw = 0.50 + hel * (1.45 - 0.50)
    ht = 0.50 + hel * (0.28 - 0.50)
    pw = 1.0 + hel * (0.42 - 1.0)

    verts = np.empty((m, k, 3), np.float32)
    norms = np.empty((m, k, 3), np.float32)
    for i in range(m):
        xy = superellipse(k, hw[i], ht[i], pw[i])
        verts[i] = C[i] + xy[:, :1] * W[i] + xy[:, 1:] * N[i]
        d = np.roll(xy, -1, 0) - np.roll(xy, 1, 0)
        nn = np.stack([d[:, 1], -d[:, 0]], 1)
        nn /= np.maximum(np.linalg.norm(nn, axis=1, keepdims=True), 1e-9)
        norms[i] = nn[:, :1] * W[i] + nn[:, 1:] * N[i]

    cols = np.repeat(col[:, None, :], k, axis=1).astype(np.float32)
    idx = np.arange(m * k).reshape(m, k)
    a = idx[:-1, :]
    b = idx[:-1, (np.arange(k) + 1) % k]
    c = idx[1:, :]
    d = idx[1:, (np.arange(k) + 1) % k]
    tris = np.concatenate([np.stack([a, b, d], -1).reshape(-1, 3),
                           np.stack([a, d, c], -1).reshape(-1, 3)])

    V = verts.reshape(-1, 3)
    Nn = norms.reshape(-1, 3)
    Cc = cols.reshape(-1, 3)
    caps, capn, capc = [], [], []
    for end, sgn in ((0, -1), (m - 1, 1)):
        ctr = C[end]
        base = len(V) + len(caps)
        caps.append(ctr)
        capn.append(sgn * T[end])
        capc.append(col[end])
        ring = idx[end]
        fan = np.stack([np.full(k, base), ring, ring[(np.arange(k) + 1) % k]], -1)
        tris = np.concatenate([tris, fan if sgn > 0 else fan[:, ::-1]])
    V = np.vstack([V, np.asarray(caps, np.float32)])
    Nn = np.vstack([Nn, np.asarray(capn, np.float32)])
    Cc = np.vstack([Cc, np.asarray(capc, np.float32)])
    return V, unit(Nn), Cc, tris


def render(V, N, C, tris, W, H, ss=3, margin=0.07, bg=(1.0, 1.0, 1.0),
           light=(-0.42, 0.56, 0.72), ao=True, probe=None):
    w, h = W * ss, H * ss
    P = V - V.mean(0)
    span = max(np.ptp(P[:, 0]), np.ptp(P[:, 1]))
    s = (1 - 2 * margin) * min(w, h) / max(span, 1e-6)
    x = w / 2 + s * P[:, 0]
    y = h / 2 - s * P[:, 1]
    z = P[:, 2]

    zbuf = np.full((h, w), -np.inf, np.float32)
    nbuf = np.zeros((h, w, 3), np.float32)
    cbuf = np.zeros((h, w, 3), np.float32)

    X = np.stack([x, y], 1)
    t0, t1, t2 = tris[:, 0], tris[:, 1], tris[:, 2]
    area = ((X[t1, 0] - X[t0, 0]) * (X[t2, 1] - X[t0, 1]) -
            (X[t2, 0] - X[t0, 0]) * (X[t1, 1] - X[t0, 1]))
    keep = np.abs(area) > 1e-9
    tris, area = tris[keep], area[keep]
    order = np.argsort(-np.maximum.reduce(z[tris], axis=1))
    tris, area = tris[order], area[order]

    for tri, ar in zip(tris, area):
        i0, i1, i2 = tri
        xs, ys = X[tri, 0], X[tri, 1]
        x0 = max(int(np.floor(xs.min())), 0)
        x1 = min(int(np.ceil(xs.max())) + 1, w)
        y0 = max(int(np.floor(ys.min())), 0)
        y1 = min(int(np.ceil(ys.max())) + 1, h)
        if x0 >= x1 or y0 >= y1:
            continue
        px = np.arange(x0, x1) + 0.5
        py = np.arange(y0, y1) + 0.5
        gx, gy = np.meshgrid(px, py)
        w0 = ((xs[1] - xs[0]) * (gy - ys[0]) - (gx - xs[0]) * (ys[1] - ys[0])) / ar
        w1 = ((xs[2] - xs[1]) * (gy - ys[1]) - (gx - xs[1]) * (ys[2] - ys[1])) / ar
        w2 = 1.0 - w0 - w1
        inside = (w0 >= 0) & (w1 >= 0) & (w2 >= 0)
        if not inside.any():
            continue
        la, lb, lc = w1[inside], w2[inside], w0[inside]
        zz = la * z[i0] + lb * z[i1] + lc * z[i2]
        sub = (slice(y0, y1), slice(x0, x1))
        cur = zbuf[sub][inside]
        better = zz > cur
        if not better.any():
            continue
        yy, xx = np.nonzero(inside)
        yy, xx = yy[better] + y0, xx[better] + x0
        la, lb, lc = la[better], lb[better], lc[better]
        zbuf[yy, xx] = zz[better]
        nbuf[yy, xx] = (la[:, None] * N[i0] + lb[:, None] * N[i1] + lc[:, None] * N[i2])
        cbuf[yy, xx] = (la[:, None] * C[i0] + lb[:, None] * C[i1] + lc[:, None] * C[i2])

    hit = np.isfinite(zbuf)
    nrm = nbuf / np.maximum(np.linalg.norm(nbuf, axis=2, keepdims=True), 1e-9)
    L = np.asarray(light, np.float32)
    L /= np.linalg.norm(L)
    ndl = np.clip(nrm @ L, 0, 1)
    view = np.array([0, 0, 1], np.float32)
    hv = L + view
    hv /= np.linalg.norm(hv)
    spec = np.clip(nrm @ hv, 0, 1) ** 48

    shade = 0.26 + 0.70 * ndl
    if ao:
        zf = np.where(hit, zbuf, np.nan)
        occ = _blur_nan(zf, 11) - zf
        a = np.clip(1.0 - np.clip(occ, 0, None) / 7.0, 0.45, 1.0)
        shade = shade * np.where(np.isnan(a), 1.0, a)

    img = cbuf * shade[..., None] + 0.42 * spec[..., None]
    img = np.where(hit[..., None], img, np.asarray(bg, np.float32))
    img = np.clip(img, 0, 1)
    out = _downsample(img, ss)
    mask = _downsample(hit[..., None].astype(np.float32), ss)[..., 0] > 0.02
    if probe is None:
        return out, mask
    Q = np.asarray(probe, float) - V.mean(0)
    pxy = np.stack([(w / 2 + s * Q[:, 0]) / ss, (h / 2 - s * Q[:, 1]) / ss], 1)
    return out, mask, pxy


def _blur_nan(a, r):
    m = np.isfinite(a).astype(np.float32)
    v = np.where(np.isfinite(a), a, 0).astype(np.float32)

    def box(z):
        for ax in (0, 1):
            c = np.cumsum(np.moveaxis(z, ax, 0), 0)
            c = np.concatenate([np.zeros_like(c[:1]), c])
            n = c.shape[0] - 1
            lo = np.clip(np.arange(n) - r, 0, n)
            hi = np.clip(np.arange(n) + r + 1, 0, n)
            z = np.moveaxis(c[hi] - c[lo], 0, ax)
        return z

    vs, ms = box(v), box(m)
    return np.where(ms > 0, vs / np.maximum(ms, 1e-6), np.nan)


def _downsample(img, ss):
    h, w, c = img.shape
    return img.reshape(h // ss, ss, w // ss, ss, c).mean((1, 3))
