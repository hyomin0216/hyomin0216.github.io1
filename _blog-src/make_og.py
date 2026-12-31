#!/usr/bin/env python3
"""글마다 공유·검색용 대표 이미지(1200x630 JPG)를 만듭니다. 글의 첫 그림을 잘리지 않게 줄여 넣어요.

사용법 (사이트 루트에서):  python3 _blog-src/make_og.py        # 없는 것만
                          python3 _blog-src/make_og.py --all  # 전부 다시
"""
import glob
import json
import os
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
W, H = 1200, 630

for path in sorted(glob.glob(os.path.join(HERE, "posts", "[a-z]*.json"))):
    post = json.load(open(path, encoding="utf-8"))
    src = next((b["img"]["src"] for b in post["content"] if isinstance(b, dict) and "img" in b), None)
    out = os.path.join(ROOT, "images", "blog", post["slug"], "og.jpg")
    if not src or (os.path.exists(out) and "--all" not in sys.argv):
        continue
    im = Image.open(os.path.join(ROOT, src.lstrip("/"))).convert("RGB")
    im.thumbnail((W, H), Image.LANCZOS)
    canvas = Image.new("RGB", (W, H), im.getpixel((2, 2)))
    canvas.paste(im, ((W - im.width) // 2, (H - im.height) // 2))
    canvas.save(out, quality=86, optimize=True, progressive=True)
    print("만듦:", os.path.relpath(out, ROOT))
