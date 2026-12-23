"""Rename the family in every source. Run: python rename.py "New Name"   then: python build.py"""
import glob, os, sys
import ufoLib2
new = sys.argv[1].strip(); here = os.path.dirname(os.path.abspath(__file__))
for p in sorted(glob.glob(os.path.join(here, "sources", "*.ufo"))):
    u = ufoLib2.Font.open(p, lazy=False); i = u.info; s = i.styleName; old = i.familyName
    i.familyName = new
    i.styleMapFamilyName = new if s in ("Regular", "Bold") else f"{new} {s}"
    i.postscriptFontName = f"{new.replace(' ', '')}-{s}"
    u.features.text = u.features.text.replace(f"# {old} ", f"# {new} ", 1)
    u.save(p, overwrite=True)
    os.rename(p, os.path.join(here, "sources", i.postscriptFontName + ".ufo"))
    print(old, s, "->", new, s)
print("Now run build.py. Fonts built under the old name stay in fonts/ until you delete them.")
