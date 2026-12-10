#!/usr/bin/env python3
"""투아이 초등 영어영상 앱 아이콘 — 소스 PNG(1254²)에서 192/512/apple-touch/maskable 생성.

사용법: python3 tools/make_icons_from_source.py <source.png>
maskable은 안드로이드 적응형 안전 영역(가운데 지름 80% 원) 안에 그림이 들어오도록
아트워크를 74%로 줄이고, 남는 여백은 원본 테두리 색(크림)으로 채운 뒤
가장자리를 페더링해 이음새 없이 붙인다.
"""
import pathlib
import statistics
import sys
from PIL import Image, ImageFilter

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(
    "/workspace/downloads/engplus_icon_2_clapper.png")

base = Image.open(SRC).convert("RGB")
side = min(base.size)
base = base.crop(((base.width - side) // 2, (base.height - side) // 2,
                  (base.width + side) // 2, (base.height + side) // 2))


def save(img, size, name):
    img.resize((size, size), Image.LANCZOS).save(ROOT / name, optimize=True)
    print("wrote", name, size)


def _border_color(art):
    w = art.width
    px = art.load()
    ring = [px[p] for i in range(w) for p in ((i, 0), (i, w - 1), (0, i), (w - 1, i))]
    return tuple(int(statistics.median(v[c] for v in ring)) for c in range(3))


def maskable(size=512, art_ratio=0.74, feather=10):
    art = base.resize((int(size * art_ratio),) * 2, Image.LANCZOS)
    w = art.width
    off = (size - w) // 2
    canvas = Image.new("RGB", (size, size), _border_color(art))
    mask = Image.new("L", (w, w), 255).filter(ImageFilter.GaussianBlur(feather))
    canvas.paste(art, (off, off), mask)
    return canvas


save(base, 512, "icon-512.png")
save(base, 192, "icon-192.png")
save(base, 180, "apple-touch-icon.png")
save(maskable(), 512, "icon-maskable-512.png")
