"""Render the ORF7 AlphaFold3 model as three cartoon panels."""
import csv, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cartoon import build_mesh, render

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = "C:/Windows/Fonts/"

rows = list(csv.DictReader(open(os.path.join(HERE, "orf7_ca.tsv")), delimiter="\t"))
P = np.array([[float(r["x"]), float(r["y"]), float(r["z"])] for r in rows])
plddt = np.array([float(r["plddt"]) for r in rows])
one = dict(ALA="A", ARG="R", ASN="N", ASP="D", CYS="C", GLN="Q", GLU="E", GLY="G",
           HIS="H", ILE="I", LEU="L", LYS="K", MET="M", PHE="F", PRO="P", SER="S",
           THR="T", TRP="W", TYR="Y", VAL="V")
seq = [one[r["aa"]] for r in rows]
n = len(P)

def measure_helices(P, min_len=6):
    """Helical where CA(i)-CA(i+3) and CA(i)-CA(i+4) match alpha-helix geometry."""
    m = len(P)

    def gap(k):
        v = np.full(m, np.nan)
        v[:m - k] = np.linalg.norm(P[k:] - P[:m - k], axis=1)
        return v

    d3, d4 = gap(3), gap(4)
    h = (d3 > 4.6) & (d3 < 6.3) & (d4 > 5.2) & (d4 < 7.2)
    h = np.nan_to_num(h.astype(float)).astype(bool)
    out, i = [], 0
    while i < m:
        if h[i]:
            j = i
            while j + 1 < m and h[j + 1]:
                j += 1
            if j - i + 1 >= min_len:
                out.append((i + 1, j + 1))
            i = j + 1
        else:
            i += 1
    return out


HELICES = measure_helices(P)
print("measured helices:", HELICES)
helix = np.zeros(n, bool)
for a, b in HELICES:
    helix[a - 1:b] = True


def hexc(h):
    h = h.lstrip("#")
    return np.array([int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)], np.float32)


def plddt_cols():
    return np.array([hexc("0053D6" if p >= 90 else "65CBF3" if p >= 70
                          else "FFDB13" if p >= 50 else "FF7D45") for p in plddt])


def ss_cols():
    pal = ["4C72B0", "DD8452", "55A868", "8E6BBF"]
    out = np.tile(hexc("C8C8C8"), (n, 1))
    for k, (a, b) in enumerate(HELICES):
        out[a - 1:b] = hexc(pal[k % len(pal)])
    return out


def charge_cols():
    return np.array([hexc("2166AC" if a in "KR" else "B2182B" if a in "DE"
                          else "B4B4B4") for a in seq])


def orient(P):
    Q = P - P.mean(0)
    _, _, vt = np.linalg.svd(Q, full_matrices=False)
    Q = Q @ vt.T

    def rot(ax, deg):
        t = np.radians(deg)
        c, s = np.cos(t), np.sin(t)
        return {"x": np.array([[1, 0, 0], [0, c, -s], [0, s, c]]),
                "y": np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]]),
                "z": np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])}[ax]

    return Q @ rot("y", 25).T @ rot("x", -15).T


PV = orient(P)
PANELS = [
    ("A", "AlphaFold3 confidence", plddt_cols(), True,
     [("very high >90", "0053D6"), ("confident 70-90", "65CBF3"),
      ("low 50-70", "FFDB13"), ("very low <50", "FF7D45")]),
    ("B", "secondary structure", ss_cols(), False,
     [(f"H{k + 1} {a}-{b}", c) for k, ((a, b), c) in
      enumerate(zip(HELICES, ["4C72B0", "DD8452", "55A868", "8E6BBF"]))]
     + [("loop", "C8C8C8")]),
    ("C", "side-chain charge", charge_cols(), False,
     [("Lys / Arg", "2166AC"), ("Asp / Glu", "B2182B"), ("other", "B4B4B4")]),
]

PW, PH, SS = 1250, 1250, 3
panels = []
for tag, title, cols, smooth, legend in PANELS:
    V, N, C, tris = build_mesh(PV, helix, cols, per_res=10, k=18, smooth_col=smooth)
    im, mask, pxy = render(V, N, C, tris, PW, PH, ss=SS, probe=PV)
    panels.append([tag, title, im, mask, pxy, legend])
    print(f"panel {tag}: {len(tris):,} triangles rendered", flush=True)

union = np.logical_or.reduce([p[3] for p in panels])
ys, xs = np.nonzero(union)
pad = 26
x0, x1 = max(xs.min() - pad, 0), min(xs.max() + pad + 1, PW)
y0, y1 = max(ys.min() - pad, 0), min(ys.max() + pad + 1, PH)
CW, CH = x1 - x0, y1 - y0
print(f"cropped panel: {CW} x {CH}")

GAP, TOP, BOT = 46, 112, 112
canvas = Image.new("RGB", (CW * 3 + GAP * 2, CH + TOP + BOT), (255, 255, 255))
d = ImageDraw.Draw(canvas)
f_tag = ImageFont.truetype(FONT + "arialbd.ttf", 50)
f_ttl = ImageFont.truetype(FONT + "arial.ttf", 44)
f_leg = ImageFont.truetype(FONT + "arial.ttf", 31)
f_lbl = ImageFont.truetype(FONT + "arialbd.ttf", 33)

TERM = [(1, "N"), (n, "C")]
for i, (tag, title, im, mask, pxy, legend) in enumerate(panels):
    ox = i * (CW + GAP)
    canvas.paste(Image.fromarray((im[y0:y1, x0:x1] * 255).astype(np.uint8)), (ox, TOP))
    d.text((ox + 14, 30), tag, font=f_tag, fill=(15, 15, 15))
    d.text((ox + 70, 37), title, font=f_ttl, fill=(15, 15, 15))
    for res, nm in TERM:
        px, py = pxy[res - 1]
        px, py = ox + px - x0, TOP + py - y0
        dx, dy = (-46, -30) if nm == "N" else (30, 22)
        d.line([px, py, px + dx, py + dy], fill=(110, 110, 110), width=3)
        d.text((px + dx + (0 if dx > 0 else -34), py + dy - 16), nm,
               font=f_lbl, fill=(25, 25, 25))
    lx, ly = ox + 14, TOP + CH + 22
    for lab, col in legend:
        d.rectangle([lx, ly + 6, lx + 28, ly + 30],
                    fill=tuple(int(col[j:j + 2], 16) for j in (0, 2, 4)))
        d.text((lx + 38, ly + 2), lab, font=f_leg, fill=(50, 50, 50))
        lx += 38 + int(d.textlength(lab, font=f_leg)) + 30
        if lx > ox + CW - 170:
            lx, ly = ox + 14, ly + 40

out = os.path.join(HERE, "f10_orf7_structure.png")
canvas.save(out, dpi=(300, 300))
print("wrote", out, canvas.size)
