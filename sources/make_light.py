"""Writes sources/Javidnam-Light.ufo by thinning Regular. Run after changing Regular: sh sources/build.sh"""
import math, os, plistlib, re, shutil
import pathops
from fontTools.pens.pointPen import SegmentToPointPen
from fontTools.pens.basePen import decomposeQuadraticSegment
from fontTools.pens.recordingPen import RecordingPen
from ufoLib2 import Font
here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # repository root
SRC, OUT = (os.path.join(here, "sources", f"Javidnam-{w}.ufo") for w in ("Regular", "Light"))
D, MIN = 12, 50          # units each edge moves inward; never thin a stroke below this (protects tails and joins)

def add(a, b, k=1): return (a[0] + b[0] * k, a[1] + b[1] * k)
def unit(a, b):
    l = math.dist(a, b) or 1; return ((b[0] - a[0]) / l, (b[1] - a[1]) / l)
def bez(q, t):
    while len(q) > 1: q = [add((0, 0), add(a, add(b, a, -1), t)) for a, b in zip(q, q[1:])]
    return q[0]
def tangents(q):
    """travel direction at the start and end of a segment"""
    start = next((p for p in q[1:] if math.dist(p, q[0]) > .5), q[-1])
    end = next((p for p in q[-2::-1] if math.dist(p, q[-1]) > .5), q[0])
    return unit(q[0], start), unit(end, q[-1])

def contours(glyph):
    """overlaps removed, then every contour as a list of segments [p0, (c1, c2,) p3]"""
    path = pathops.Path(); glyph.draw(path.getPen()); path.simplify()
    rec = RecordingPen(); path.draw(rec)
    out, cur, first, last = [], [], None, None
    for op, pts in rec.value:
        if op == "moveTo": first = last = pts[0]; cur = []
        elif op in ("lineTo", "curveTo"):
            if any(math.dist(p, last) > .5 for p in pts): cur.append([last, *pts])
            last = pts[-1]
        elif op == "qCurveTo":                                              # a few Latin glyphs are quadratic
            for c, p in decomposeQuadraticSegment(pts):
                cur.append([last, add(last, add(c, last, -1), 2 / 3), add(p, add(c, p, -1), 2 / 3), p]); last = p
        elif op in ("closePath", "endPath"):
            if first and math.dist(first, last) > .5: cur.append([last, first])
            if len(cur) > 1: out.append(cur)
            first = None
        else: raise SystemExit(f"unexpected {op} in {glyph.name}")
    return out

def room(p, d, edges):
    """ink thickness from edge point p going in direction d"""
    best = 1e9
    for a, b in edges:
        ex, ey = b[0] - a[0], b[1] - a[1]; den = d[0] * ey - d[1] * ex
        if abs(den) < 1e-9: continue
        t = ((a[0] - p[0]) * ey - (a[1] - p[1]) * ex) / den
        u = ((a[0] - p[0]) * d[1] - (a[1] - p[1]) * d[0]) / den
        if 2 < t < best and 0 <= u <= 1: best = t
    return best

def thin(conts):
    """Offset inward keeping every node and tangent direction; only handle lengths are refitted."""
    pts = [[[bez(q, k / 16) for k in range(17)] for q in c] for c in conts]
    edges = [e for c in pts for s in c for e in zip(s, s[1:])]
    area = lambda c: sum(a[0] * b[1] - b[0] * a[1] for s in c for a, b in zip(s, s[1:]))
    side = 1 if area(max(pts, key=lambda c: abs(area(c)))) > 0 else -1      # which side of travel is ink
    normal = lambda t: (-t[1] * side, t[0] * side)
    out = []
    for c in conts:
        xs = [p[0] for q in c for p in q]; ys = [p[1] for q in c for p in q]
        if all(len(q) == 2 for q in c) and max(ys) - min(ys) <= 340 and max(xs) - min(xs) <= 650:
            out.append(c); continue                                          # diamond dots stay
        if max(ys) - min(ys) <= 150 and max(xs) - min(xs) <= 150:
            out.append(c); continue                                          # tiny dots (dotted circle) too
        samples = []                                                         # per segment: (t, point, normal, depth)
        for q in c:
            row = []
            for k in range(1, 16):
                t = k / 16; p = bez(q, t)
                n = normal(unit(bez(q, t - .01), bez(q, t + .01)))
                row.append((t, p, n, max(0, min(D, (room(p, n, edges) - MIN) / 2))))
            samples.append(row)
        nodes = []
        for i, q in enumerate(c):                                            # node i starts segment i
            d = (samples[i - 1][-1][3] + samples[i][0][3]) / 2
            a, b = normal(tangents(c[i - 1])[1]), normal(tangents(q)[0])
            s = max(1 + a[0] * b[0] + a[1] * b[1], .5)
            nodes.append(add(q[0], ((a[0] + b[0]) / s, (a[1] + b[1]) / s), d))
        new = []
        for i, q in enumerate(c):
            p0, p3 = nodes[i], nodes[(i + 1) % len(c)]
            if len(q) == 2: new.append([p0, p3]); continue
            t1, t2 = tangents(q); t2 = (-t2[0], -t2[1])
            len1, len2 = math.dist(q[0], q[1]), math.dist(q[3], q[2])
            m = [[0, 0], [0, 0]]; r = [0, 0]
            for t, p, n, d in samples[i]:                                    # least squares for the two handle lengths
                u = 1 - t; b1, b2 = 3 * u * u * t, 3 * u * t * t
                a1, a2 = (t1[0] * b1, t1[1] * b1), (t2[0] * b2, t2[1] * b2)
                rest = add(add(add(p, n, d), p0, -(u ** 3 + b1)), p3, -(t ** 3 + b2))
                for x in (0, 1):
                    m[0][0] += a1[x] * a1[x]; m[0][1] += a1[x] * a2[x]; m[1][1] += a2[x] * a2[x]
                    r[0] += a1[x] * rest[x]; r[1] += a2[x] * rest[x]
            det = m[0][0] * m[1][1] - m[0][1] ** 2
            k = math.dist(p0, p3) / (math.dist(q[0], q[3]) or 1)
            l1, l2 = len1 * k, len2 * k
            if det > 1e-6:
                l1 = (r[0] * m[1][1] - r[1] * m[0][1]) / det
                l2 = (r[1] * m[0][0] - r[0] * m[0][1]) / det
            clamp = lambda v, ref: max(ref * k * .7, min(ref * k * 1.3, v))  # never far from the drawn shape
            new.append([p0, add(p0, t1, clamp(l1, len1)), add(p3, t2, clamp(l2, len2)), p3])
        out.append(new)
    return out

def draw(glyph, conts, shift):
    glyph.clearContours(); pen = glyph.getPointPen()
    at = lambda p: (round(p[0] - shift), round(p[1]))
    for c in conts:
        pen.beginPath()
        for i, q in enumerate(c):
            prev = c[i - 1]
            smooth = math.dist(tangents(prev)[1], tangents(q)[0]) < .05
            pen.addPoint(at(q[0]), "line" if len(prev) == 2 else "curve", smooth=smooth)
            for p in q[1:-1]: pen.addPoint(at(p))
        pen.endPath()

shutil.copytree(SRC, OUT, dirs_exist_ok=True)
font = Font.open(OUT)
shifted = set()
for g in font:
    narrow = g.width > 2 * D and len(g) > 0
    if narrow:       # keep Regular's side spacing: thinner ink, so shift left and shorten the advance
        shifted.add(g.name); g.width -= 2 * D
    if len(g): draw(g, thin(contours(g)), D if narrow else 0)
font.save()

def move_anchors(m):
    return m[0] if m[2] not in shifted else re.sub(r"<anchor (-?\d+) ", lambda a: f"<anchor {int(a[1]) - D} ", m[0])
fea = open(SRC + "/features.fea", encoding="utf-8").read()
open(OUT + "/features.fea", "w", encoding="utf-8").write(re.sub(r"pos (base|ligature) (\S+)[^;]*;", move_anchors, fea))

info = plistlib.load(open(SRC + "/fontinfo.plist", "rb"))
info = {k: v.replace("Regular", "Light") if isinstance(v, str) else v for k, v in info.items()}
info.update(openTypeOS2WeightClass=300, styleName="Light", styleMapFamilyName="Javidnam Light", styleMapStyleName="regular")
plistlib.dump(info, open(OUT + "/fontinfo.plist", "wb"))
print("wrote", OUT, "-", len(shifted), "glyphs narrowed")
