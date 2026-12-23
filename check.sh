#!/bin/sh
# Google Fonts checks. First time: python3 -m venv .check && .check/bin/pip install 'fontbakery[googlefonts]'
# Then: sh sources/build.sh && sh check.sh   (report: fontbakery-report.md)
cd "$(dirname "$0")" && PATH="$PWD/.check/bin:$PATH" fontbakery check-googlefonts --skip-network -C -l WARN --ghmarkdown fontbakery-report.md fonts/ttf/*.ttf
