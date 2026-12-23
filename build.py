"""Builds every font in fonts/ from the UFO files in sources/. Run: python build.py"""
import glob, os, subprocess, sys, tempfile
from fontTools.ttLib import TTFont, newTable
from fontTools.ttLib.tables import ttProgram
from fontTools import subset
from fontTools.merge import Merger
from fontTools.ttLib.scaleUpem import scale_upem
from fontTools.varLib import instancer
here = os.path.dirname(os.path.abspath(__file__))
for d in ("fonts/ttf", "fonts/webfonts"): os.makedirs(os.path.join(here, d), exist_ok=True)
WEIGHTS = {"Regular": 400, "Medium": 500, "SemiBold": 600, "Bold": 700}
# codepoints that always stay with the Arabic font: Arabic blocks, spaces, joiners, bidi controls, dotted circle
ARABIC = [(0x20, 0x20), (0xA0, 0xA0), (0x600, 0x6FF), (0x750, 0x77F), (0x8A0, 0x8FF), (0x2000, 0x200F),
          (0x2028, 0x202F), (0x2060, 0x206F), (0x25CC, 0x25CC), (0xFB50, 0xFDFF), (0xFE70, 0xFEFF)]

def only(font, unicodes, **extra):
    o = subset.Options(layout_features="*", notdef_outline=True, glyph_names=True, name_IDs="*", name_languages="*", **extra)
    s = subset.Subsetter(o); s.populate(unicodes=unicodes); s.subset(font)

def swap_latin(path, weight):
    """Replace every non-Arabic character that Inter has with Inter's drawing of it."""
    ours = TTFont(path)
    inter = instancer.instantiateVariableFont(TTFont(os.path.join(here, "sources/latin/Inter.ttf")), {"wght": weight, "opsz": 14})
    have = set(ours.getBestCmap())
    latin = {c for c in have & set(inter.getBestCmap()) if not any(a <= c <= b for a, b in ARABIC)}
    cap = lambda f: f["glyf"][f.getBestCmap()[ord("H")]].yMax
    k, upm = cap(ours) / cap(inter), ours["head"].unitsPerEm   # match the old cap height
    only(inter, latin, hinting=False)
    for t in ("STAT", "MVAR", "HVAR"):
        if t in inter: del inter[t]
    scale_upem(inter, round(upm * k)); inter["head"].unitsPerEm = upm
    only(ours, have - latin)
    with tempfile.TemporaryDirectory() as d:
        a, b = os.path.join(d, "a.ttf"), os.path.join(d, "b.ttf"); ours.save(a); inter.save(b)
        merged = Merger().merge([a, b])
    for tag, keys in (("hhea", ("ascent", "descent", "lineGap")),   # line spacing must not move
                      ("OS/2", ("sTypoAscender", "sTypoDescender", "sTypoLineGap", "usWinAscent", "usWinDescent"))):
        for key in keys: setattr(merged[tag], key, getattr(ours[tag], key))
    assert have == set(merged.getBestCmap()), "merge lost characters"
    for r in merged["name"].names:
        if r.nameID == 0 and "Inter Project" not in r.toUnicode():
            r.string = r.toUnicode() + " Latin glyphs copyright 2020 The Inter Project Authors (https://github.com/rsms/inter)"
    merged.save(path)
    print("  Latin from Inter:", len(latin), "characters")

for ufo in sorted(glob.glob(os.path.join(here, "sources", "*.ufo"))):
    if ufo.endswith("-Black.ufo"): continue  # not released until its drawing is fixed
    name = os.path.basename(ufo)[:-4]; ttf = os.path.join(here, "fonts/ttf", name + ".ttf")
    subprocess.run([sys.executable, "-m", "fontmake", "-u", ufo, "-o", "ttf", "--output-path", ttf, "--no-production-names", "--verbose", "ERROR"], check=True)
    swap_latin(ttf, WEIGHTS[name.split("-")[1]])
    f = TTFont(ttf)
    # unhinted fonts: smooth rendering at all sizes, plus dropout control
    f["prep"] = p = newTable("prep"); p.program = ttProgram.Program()
    p.program.fromAssembly(["PUSHW[]", "511", "SCANCTRL[]", "PUSHB[]", "4", "SCANTYPE[]"])
    f["gasp"] = g = newTable("gasp"); g.version = 1; g.gaspRange = {0xFFFF: 0x000F}
    f["head"].flags |= 1 << 3
    f.save(ttf)
    for flavor in ("woff", "woff2"):
        f.flavor = flavor; f.save(os.path.join(here, "fonts/webfonts", name + "." + flavor))
    print("built", name)
