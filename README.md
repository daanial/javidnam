# Javidnam جاویدنام · free Persian font (فونت فارسی رایگان)

![Javidnam, a free Persian headline font in five weights](docs/specimen.png)

**[Try it in your browser](https://daanial.github.io/javidnam/)** · **[Download the fonts](https://daanial.github.io/javidnam/Javidnam.zip)**

*Javidnam* means one whose name lives on. This typeface is dedicated to the people killed in the uprisings in Iran in 2022 and 2026.

A free, open-source Persian (Farsi), Arabic and Kurdish headline typeface in five weights, for posters, book covers, mastheads and titles. Free for personal and commercial use.

If you like it, please give the repository a ⭐. It helps others find it.

<div dir="rtl">

## فارسی

جاویدنام یک فونت (قلم) فارسی رایگان و متن‌باز برای تیتر، پوستر و جلد کتاب است، در پنج وزن، با پشتیبانی از فارسی، عربی و کردی. استفادهٔ شخصی و تجاری از آن آزاد است.

طراح: [دانیال کشانی](https://danialkeshani.com) · با همکاری [کیوبکس](https://cubexic.com) · انتشار: دی ماه ۱۴۰۵

</div>

## Credits
Designed by [Danial Keshani](https://danialkeshani.com) with [Cubexic](https://cubexic.com). Published December 2026.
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
- Sharper teeth on س ش, longer and sharper tails on ر ز و, and a pointed end on د ذ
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
`docs/` holds the website, served by GitHub Pages from branch `main`, folder `/docs`.

## License
SIL Open Font License 1.1, see OFL.txt.
