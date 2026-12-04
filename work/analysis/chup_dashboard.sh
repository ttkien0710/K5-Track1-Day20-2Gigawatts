#!/usr/bin/env bash
# Chụp work/dashboard/dashboard.html thành dashboard.png bằng Edge headless, rồi cắt phần nền trống ở cuối.
set -e
cd "$(dirname "$0")/../.."
EDGE="/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"
"$EDGE" --headless=new --disable-gpu --hide-scrollbars --window-size=1400,6400 \
  --screenshot="$(cygpath -w "$PWD/work/dashboard/dashboard.png")" "file:///$(cygpath -m "$PWD/work/dashboard/dashboard.html")" 2>/dev/null
python -I - "$PWD/work/dashboard/dashboard.png" <<'PY'
import sys
from PIL import Image, ImageChops
im = Image.open(sys.argv[1]).convert("RGB")
bg = Image.new("RGB", im.size, im.getpixel((5, im.height - 5)))
box = ImageChops.difference(im, bg).getbbox()
im.crop((0, 0, im.width, min(im.height, box[3] + 30))).save(sys.argv[1], optimize=True)
print("dashboard.png", im.width, "x", min(im.height, box[3] + 30))
PY
