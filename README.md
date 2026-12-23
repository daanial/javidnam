# Javidnam جاویدنام

*Javidnam* means one whose name lives on. This typeface is dedicated to the people killed in the uprisings in Iran in 2022 and 2026.

A Persian, Arabic and Kurdish headline typeface in five weights, by Danial Keshani (cubexic.com).
Based on [Markazi Text](https://github.com/BornaIz/markazitext) by Borna Izadpanah, Florian Runge and Fiona Ross.

## What differs from Markazi Text
- Upright Arabic skeleton
- New drawings for ر ز ژ, isolated ه, and initial ح خ ج چ, plus a new tail on و
- ن with a wider bowl and its dot set inside it, and a new head for isolated ی
- Tapered, pen-like endings on ن ی ل س ش ص ض ق ب پ ت ث ف ک گ, and thinned tails on ح ج چ خ ع غ
- ح ج چ خ sit 5% closer to the letter before them, and their beak ends in a fine hook
- Arabic and Kurdish (Sorani) support: ڕ ڵ ۆ ێ ە, the ڵا joins, ٪, and spacing measured for both languages. No Quranic marks
- A top stroke on ک گ that flows into the leg in one curve
- Short forms of ر ز ژ و that appear before letters they would collide with
- Measured spacing after ر ز ژ و د ذ ا آ لا
- Heavier weights, and vowel marks combined with shadda that attach correctly

The changes were made with Python scripts and AI assistance, then converted once to the UFO files here.
From now on the UFO files are the source.

## Edit
`sources/` holds one UFO per weight. UFO is an open format that most font editors can open or import.
Letter shapes are the glyphs. Spacing and joining rules are in `features.fea` inside each UFO.

## Build
    python3 -m venv venv && source venv/bin/activate
    pip install -r requirements.txt
    python build.py

## Website
`docs/` holds the dedication page, ready for GitHub Pages (Settings, Pages, branch `main`, folder `/docs`).

## License
SIL Open Font License 1.1, see OFL.txt.
