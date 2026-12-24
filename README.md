# Javidnam جاویدنام · free Persian font (فونت فارسی رایگان)

![Javidnam, a free Persian headline font in five weights](docs/specimen.png)

**[Try it in your browser](https://daanial.github.io/javidnam/)** · **[Download the fonts](https://daanial.github.io/javidnam/Javidnam.zip)**

*Javidnam* means one whose name lives on. This typeface is dedicated to the people killed in the uprisings in Iran in 2022 and 2026.

A free, open-source Persian (Farsi), Arabic and Kurdish typeface in five weights for websites, mobile apps and print: interfaces, headlines, posters and book covers. Free for personal and commercial use.

If you like it, please give the repository a ⭐. It helps others find it.

<div dir="rtl">

## فارسی

جاویدنام یک فونت (قلم) فارسی رایگان و متن‌باز برای وب‌سایت، اپلیکیشن موبایل، تیتر، پوستر و جلد کتاب است، در پنج وزن، با پشتیبانی از فارسی، عربی و کردی. استفادهٔ شخصی و تجاری از آن آزاد است.

طراح: [دانیال کشانی](https://danialkeshani.com) · با همکاری [کیوبکس](https://cubexic.com) · انتشار: دی ماه ۱۴۰۵

</div>

## Credits
Designed by [Danial Keshani](https://danialkeshani.com) with [Cubexic](https://cubexic.com). Published December 2026.
Based on [Markazi Text](https://github.com/BornaIz/markazitext) by Borna Izadpanah, Florian Runge and Fiona Ross. Latin letters and figures are from [Inter](https://github.com/rsms/inter) (OFL), merged in by `sources/build.py`.

## Use it on the web
Add one line to your page. The files come from the free jsDelivr CDN, and the version number keeps the letters from changing under you.

```html
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/daanial/javidnam@1.0.6/javidnam.css">
```

Then use `font-family: Javidnam, sans-serif`. The browser downloads only the weights your page uses.

Or host it yourself: copy the files from `fonts/webfonts/` into your project.

```css
@font-face{font-family:Javidnam;src:url(Javidnam-Regular.woff2) format("woff2");font-weight:400;font-display:swap}
@font-face{font-family:Javidnam;src:url(Javidnam-Bold.woff2) format("woff2");font-weight:700;font-display:swap}
body{font-family:Javidnam,sans-serif}
```
Weights: Light 300, Regular 400, Medium 500, SemiBold 600, Bold 700. Light is optimized for smaller screens and small text on digital displays.

For long paragraphs use Regular at 16px or more with a line height of about 1.8. Medium suits labels, buttons and short emphasis.

**Upgrading from a version before 23 December 2026:** the letters are now 20% larger at the same font size. To keep an old layout, divide its font sizes by 1.2.

وزن نازک برای صفحه‌نمایش‌های کوچک و متن‌های ریز دیجیتال بهینه شده است.

## Use it in a mobile app
Take the files from `fonts/ttf/`.

- **iOS:** add them to the app target, list the file names under `UIAppFonts` in `Info.plist`, then use names such as `Javidnam-Regular`.
- **Android:** put them in `res/font/` with lowercase names (`javidnam_regular.ttf`) and use `@font/javidnam_regular`.
- **Flutter:** list them under `fonts:` in `pubspec.yaml`.
- **React Native:** put them in your assets folder and link them, or load them with `expo-font`.

The OFL allows you to ship the fonts inside your app. Include `OFL.txt` with it.

## What differs from Markazi Text
- Upright Arabic skeleton
- New drawings for ر ز ژ, isolated and medial ه, and initial ح خ ج چ, plus a new tail on و
- ن with a wider bowl and its dot set inside it, and a new head for isolated ی
- Tapered, pen-like endings on ن ی ل س ش ص ض ق ب پ ت ث ف ک گ, and thinned tails on ح ج چ خ ع غ
- ح ج چ خ sit 5% closer to the letter before them, and their beak ends in a fine hook
- Arabic and Kurdish (Sorani) support: ڕ ڵ ۆ ێ ە, the ڵا joins, ٪, and spacing measured for both languages. No Quranic marks
- A top stroke on ک گ that flows into the leg in one curve
- Short forms of ر ز ژ و that appear before letters they would collide with
- Measured spacing after ر ز ژ و د ذ ا آ لا
- Teeth on س ش and ب ت ن ی drawn as pen strokes: a nib cut on top, round cups between them, and a crisp point underneath
- Letters 20% larger in their em, wider word spaces in the text weights, and more room between dots and teeth, for small text on phones
- Unjoined neighbours never touch: a minimum gap is measured for each pair of letters
- Longer and sharper tails on ر ز و, and a pointed end on د ذ
- Heavier weights, and vowel marks combined with shadda that attach correctly

The changes were made with Python scripts and AI assistance, then converted once to the UFO files here.
From now on the UFO files are the source.

## Edit
`sources/` holds one UFO per weight. Light is generated from Regular by `sources/make_light.py` on every build. Black is kept there but not built or released until it is repaired. UFO is an open format that most font editors can open or import.
Letter shapes are the glyphs. Spacing and joining rules are in `features.fea` inside each UFO.

## Build
    python3 -m venv venv && source venv/bin/activate
    pip install -r requirements.txt
    sh sources/build.sh

## Website
`docs/` holds the website, served by GitHub Pages from branch `main`, folder `/docs`.

## License
SIL Open Font License 1.1, see OFL.txt.
