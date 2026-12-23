#!/bin/sh
# Builds every font in one command. Needs: pip install -r requirements.txt
set -e
cd "$(dirname "$0")/.."
python3 sources/make_light.py   # Light is derived from Regular
python3 sources/build.py
