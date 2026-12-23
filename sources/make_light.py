"""Writes sources/Javidnam-Light.ufo by thinning Regular. Run after changing Regular: sh sources/build.sh"""
import glob, math, os, plistlib, re, shutil
here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # repository root
SRC, OUT = (os.path.join(here, "sources", f"Javidnam-{w}.ufo") for w in ("Regular", "Light"))
D, MIN = 18, 30          # units each edge moves inward; never thin a stroke below this (protects tails and joins)
PT = re.compile(r"<point [^>]*/>")
num = lambda t, a: float(re.search(rf' {a}="([^"]*)"', t)[1])

def unit(a, b):
    l = math.dist(a, b); return ((b[0] - a[0]) / l, (b[1] - a[1]) / l)

def segments(P, on):
    """the contour as short straight pieces, curves sampled"""
    n = len(P); start = next(i for i in range(n) if on[i]); last, off = P[start], []
    for k in range(1, n + 1):
        i = (start + k) % n
        if not on[i]: off.append(P[i]); continue
        prev = last
        for s in range(1, 9 if off else 2):
            t = s / (8 if off else 1); q = [last] + off + [P[i]]
            while len(q) > 1: q = [tuple((1 - t) * a[j] + t * b[j] for j in (0, 1)) for a, b in zip(q, q[1:])]
            yield prev, q[0]; prev = q[0]
        last, off = P[i], []

def room(p, d, segs):
    """ink thickness from edge point p going in direction d"""
    best = 1e9
    for a, b in segs:
        ex, ey = b[0] - a[0], b[1] - a[1]; den = d[0] * ey - d[1] * ex
        if abs(den) < 1e-9: continue
        t = ((a[0] - p[0]) * ey - (a[1] - p[1]) * ex) / den
        u = ((a[0] - p[0]) * d[1] - (a[1] - p[1]) * d[0]) / den
        if 2 < t < best and 0 <= u <= 1: best = t
    return best

def thin(glif, shift):
    conts = re.findall(r"<contour>.*?</contour>", glif, re.S)
    data = []
    for c in conts:
        tags = PT.findall(c)
        data.append(([(num(t, "x"), num(t, "y")) for t in tags], [' type="' in t for t in tags], tags))
    segs = [s for P, on, _ in data if len(P) > 2 for s in segments(P, on)]
    for c, (P, on, tags) in zip(conts, data):
        n = len(P); xs, ys = [p[0] for p in P], [p[1] for p in P]
        dot = all(' type="line"' in t for t in tags) and max(ys) - min(ys) <= 340 and max(xs) - min(xs) <= 650
        move = [(0.0, 0.0)] * n
        if n > 2 and not dot:
            for i, p in enumerate(P):
                prev = next((P[(i - k) % n] for k in range(1, n) if math.dist(P[(i - k) % n], p) > 1), p)
                nxt = next((P[(i + k) % n] for k in range(1, n) if math.dist(P[(i + k) % n], p) > 1), p)
                if prev == p or nxt == p: continue
                a, b = unit(prev, p), unit(p, nxt)
                na, nb = (-a[1], a[0]), (-b[1], b[0])              # left of travel = inside the ink
                s = max(1 + na[0] * nb[0] + na[1] * nb[1], 0.5)
                v = ((na[0] + nb[0]) / s, (na[1] + nb[1]) / s); l = math.hypot(*v)
                if l < 1e-6: continue
                d = D if not on[i] else max(0, min(D, (room(p, (v[0] / l, v[1] / l), segs) - MIN) / 2))
                move[i] = (v[0] * d, v[1] * d)
            for i in range(n):                                      # handles follow the protection of their curve
                if on[i]: continue
                ends = [next((i + s * k) % n for k in range(1, n) if on[(i + s * k) % n]) for s in (-1, 1)]
                f = min(1, sum(math.hypot(*move[e]) for e in ends) / (2 * D))
                move[i] = (move[i][0] * f, move[i][1] * f)
        it = iter(zip(P, move))
        def sub(m):
            (x, y), (dx, dy) = next(it)
            t = re.sub(r' x="[^"]*"', f' x="{round(x + dx - shift)}"', m[0])
            return re.sub(r' y="[^"]*"', f' y="{round(y + dy)}"', t)
        glif = glif.replace(c, PT.sub(sub, c), 1)
    return glif

shutil.copytree(SRC, OUT, dirs_exist_ok=True)
shifted = set()
for name, fn in plistlib.load(open(SRC + "/glyphs/contents.plist", "rb")).items():
    s = open(SRC + "/glyphs/" + fn, encoding="utf-8").read()
    w = re.search(r'<advance width="(\d+)"', s)
    narrow = bool(w) and int(w[1]) > 2 * D and "<contour>" in s
    if narrow:       # keep Regular's side spacing: thinner ink, so shift left and shorten the advance
        shifted.add(name); s = s.replace(w[0], f'<advance width="{int(w[1]) - 2 * D}"')
    open(OUT + "/glyphs/" + fn, "w", encoding="utf-8").write(thin(s, D if narrow else 0))

def move_anchors(m):
    return m[0] if m[2] not in shifted else re.sub(r"<anchor (-?\d+) ", lambda a: f"<anchor {int(a[1]) - D} ", m[0])
fea = open(SRC + "/features.fea", encoding="utf-8").read()
open(OUT + "/features.fea", "w", encoding="utf-8").write(re.sub(r"pos (base|ligature) (\S+)[^;]*;", move_anchors, fea))

info = plistlib.load(open(SRC + "/fontinfo.plist", "rb"))
info = {k: v.replace("Regular", "Light") if isinstance(v, str) else v for k, v in info.items()}
info.update(openTypeOS2WeightClass=300, styleName="Light", styleMapFamilyName="Javidnam Light", styleMapStyleName="regular")
plistlib.dump(info, open(OUT + "/fontinfo.plist", "wb"))
print("wrote", OUT, "-", len(shifted), "glyphs narrowed")
