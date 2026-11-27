#!/bin/zsh
# Renders assets/share-{en,pt}.svg to 1200x630 PNGs with headless Chrome.
set -e
HERE=${0:A:h}; A=$HERE/../assets
CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
python3 $HERE/share_image.py
for l in en pt; do
  "$CH" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 \
    --window-size=1200,630 --screenshot=$A/share-$l.png "file://$A/share-$l.svg" >/dev/null 2>&1
  sips -g pixelWidth -g pixelHeight $A/share-$l.png | tail -2 | tr '\n' ' '; echo
done
