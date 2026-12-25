#!/bin/bash
# Run once per fresh machine, from the studio folder.
set -e
mkdir -p voice scenes out fonts ~/.fonts
pip install --break-system-packages -q cairocffi kokoro-onnx soundfile scipy opencv-python-headless fonttools brotli numpy 2>&1 | grep -v WARNING || true
B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -s voices.bin ] || curl -fsSL -o voices.bin $B/voices-v1.0.bin
[ -s kokoro.onnx ] || curl -fsSL -o kokoro.onnx $B/kokoro-v1.0.onnx
cd fonts; for p in lilita-one nunito; do npm pack @fontsource/$p >/dev/null 2>&1; mkdir -p $p; tar xzf fontsource-$p-*.tgz -C $p; done; cd ..
python3 - <<'P'
from fontTools.ttLib import TTFont
import glob,os
for f in glob.glob('fonts/lilita-one/package/files/*latin-400-normal.woff2')+glob.glob('fonts/nunito/package/files/nunito-latin-[89]00-normal.woff2'):
    t=TTFont(f); t.flavor=None; t.save(os.path.expanduser('~/.fonts/')+os.path.basename(f)[:-6]+'.ttf')
P
fc-cache -f; fc-list | grep -ciE "lilita|nunito"
