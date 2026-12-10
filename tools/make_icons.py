#!/usr/bin/env python3
"""투아이 초등 영어영상 앱 아이콘 생성 (192/512/apple-touch/maskable)."""
import math, pathlib
from PIL import Image, ImageDraw

ROOT = pathlib.Path(__file__).resolve().parent.parent
CREAM = (255, 251, 244)
INK = (58, 68, 56)          # sage-deep 계열 먹색
DOTS = [(222, 122, 82), (190, 148, 57), (78, 147, 119), (79, 127, 196), (169, 113, 179)]

S = 2048
def make(scale=1.0, bg=CREAM):
    img = Image.new("RGB", (S, S), bg)
    d = ImageDraw.Draw(img)
    cx = cy = S / 2
    r_c = 0.300 * S * scale
    # 가운데 원
    d.ellipse([cx - r_c, cy - r_c, cx + r_c, cy + r_c], fill=INK)
    # 재생 삼각형
    tri = 0.42 * r_c
    d.polygon([(cx - tri * 0.78, cy - tri), (cx - tri * 0.78, cy + tri), (cx + tri * 1.02, cy)], fill=CREAM)
    # 주제 5개 점
    orbit, r_d = 0.404 * S * scale, 0.056 * S * scale
    for i, col in enumerate(DOTS):
        a = math.radians(-90 + i * 72)
        x, y = cx + orbit * math.cos(a), cy + orbit * math.sin(a)
        d.ellipse([x - r_d, y - r_d, x + r_d, y + r_d], fill=col)
    return img

def save(img, size, name):
    img.resize((size, size), Image.LANCZOS).save(ROOT / name, optimize=True)
    print("wrote", name, size)

base = make()
save(base, 512, "icon-512.png")
save(base, 192, "icon-192.png")
save(base, 180, "apple-touch-icon.png")
save(make(scale=0.74), 512, "icon-maskable-512.png")
