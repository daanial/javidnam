"""Builds every font in fonts/ from the UFO files in sources/. Run: python build.py"""
import glob, os, subprocess, sys
from fontTools.ttLib import TTFont, newTable
from fontTools.ttLib.tables import ttProgram
here = os.path.dirname(os.path.abspath(__file__))
for d in ("fonts/ttf", "fonts/webfonts"): os.makedirs(os.path.join(here, d), exist_ok=True)
for ufo in sorted(glob.glob(os.path.join(here, "sources", "*.ufo"))):
    if ufo.endswith("-Black.ufo"): continue  # not released until its drawing is fixed
    name = os.path.basename(ufo)[:-4]; ttf = os.path.join(here, "fonts/ttf", name + ".ttf")
    subprocess.run([sys.executable, "-m", "fontmake", "-u", ufo, "-o", "ttf", "--output-path", ttf, "--no-production-names", "--verbose", "ERROR"], check=True)
    f = TTFont(ttf)
    # unhinted fonts: smooth rendering at all sizes, plus dropout control
    f["prep"] = p = newTable("prep"); p.program = ttProgram.Program()
    p.program.fromAssembly(["PUSHW[]", "511", "SCANCTRL[]", "PUSHB[]", "4", "SCANTYPE[]"])
    f["gasp"] = g = newTable("gasp"); g.version = 1; g.gaspRange = {0xFFFF: 0x000F}
    f["head"].flags |= 1 << 3
    f.save(ttf); f.flavor = "woff2"; f.save(os.path.join(here, "fonts/webfonts", name + ".woff2"))
    print("built", name)
