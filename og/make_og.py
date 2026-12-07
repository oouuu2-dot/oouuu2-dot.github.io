#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate OGP share cards (1200x630) for the three language versions."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
INK = (13, 11, 9)
INK2 = (22, 18, 14)
GOLD = (200, 169, 106)
GOLD_DIM = (200, 169, 106)
CREAM = (243, 236, 224)
MUTED = (150, 138, 120)

SERIF = "/usr/share/fonts/pickle-hwp/NotoSerifCJKkr-Regular.otf"
SANS = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf"

OUT = os.path.dirname(os.path.abspath(__file__))


def font(path, size):
    return ImageFont.truetype(path, size)


def radial_glow(img, cx, cy, r, color, alpha):
    glow = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(glow)
    steps = 60
    for i in range(steps, 0, -1):
        rr = int(r * i / steps)
        a = int(alpha * (1 - i / steps) ** 1.6)
        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=a)
    shade = Image.new("RGB", (W, H), color)
    img.paste(shade, (0, 0), glow)


def tracked(draw, xy, text, f, fill, tracking=0):
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=f, fill=fill)
        x += draw.textlength(ch, font=f) + tracking
    return x


def make(spec):
    img = Image.new("RGB", (W, H), INK)
    radial_glow(img, 930, 500, 560, GOLD, 34)
    radial_glow(img, 120, 40, 420, (40, 60, 90), 26)
    d = ImageDraw.Draw(img)

    # hairline frame
    d.rectangle([36, 36, W - 37, H - 37], outline=(64, 54, 38), width=1)
    # corner ticks
    for (cx, cy, dx, dy) in [(36, 36, 1, 1), (W - 37, 36, -1, 1), (36, H - 37, 1, -1), (W - 37, H - 37, -1, -1)]:
        d.line([cx, cy, cx + 26 * dx, cy], fill=GOLD, width=2)
        d.line([cx, cy, cx, cy + 26 * dy], fill=GOLD, width=2)

    # seal mark, top right
    sx, sy, ss = W - 96 - 92, 96, 92
    d.rounded_rectangle([sx, sy, sx + ss, sy + ss], radius=10, outline=GOLD, width=2)
    g = font(SERIF, 52)
    wm = spec["glyph"]
    gw = d.textlength(wm, font=g)
    d.text((sx + ss / 2 - gw / 2, sy + 14), wm, font=g, fill=GOLD)

    x = 96
    # kicker
    kf = font(SANS, 24)
    d.text((x, 118), spec["kicker"], font=kf, fill=GOLD)

    # title (brand)
    tf = font(SERIF, spec.get("title_size", 96))
    y = 168
    tx = x
    for part, gold in spec["title"]:
        d.text((tx, y), part, font=tf, fill=GOLD if gold else CREAM)
        tx += d.textlength(part, font=tf)

    # rule
    d.line([x, 318, x + 96, 318], fill=GOLD, width=3)

    # tagline lines
    gf = font(SANS, spec.get("tag_size", 34))
    y = 348
    for line in spec["tag"]:
        d.text((x, y), line, font=gf, fill=CREAM)
        y += spec.get("tag_lh", 48)

    # feature line
    ff = font(SANS, 22)
    y = max(y + 14, 470)
    d.text((x, y), spec["features"], font=ff, fill=MUTED)

    # footer url
    uf = font(SANS, 24)
    d.text((x, H - 92), spec["url"], font=uf, fill=GOLD)

    # small mark bottom right
    mf = font(SANS, 22)
    label = spec.get("badge", "")
    if label:
        bw = d.textlength(label, font=mf)
        d.text((W - 96 - bw, H - 92), label, font=mf, fill=MUTED)

    path = os.path.join(OUT, spec["file"])
    img.save(path, "PNG", optimize=True)
    print("saved", path, os.path.getsize(path), "bytes")


SPECS = [
    dict(
        file="og-ko.png",
        glyph="天",
        kicker="무료 · 설치 없이 브라우저에서",
        title=[("천기", False), (" 사주", True)],
        title_size=92,
        tag=["생년월일시로 읽는, 나의 결.", "정통 사주명식 · 오늘의 운세 · 궁합 · 맞춤 부적"],
        tag_size=36,
        tag_lh=54,
        features="만세력 기준 사주팔자 · 2026 신년운세 · 오행 분석 · 부적 배경화면",
        url="oouuu2-dot.github.io",
        badge="天機四柱",
    ),
    dict(
        file="og-ja.png",
        glyph="天",
        kicker="無料 · インストール不要、ブラウザだけで",
        title=[("天機", False), ("四柱", True)],
        title_size=104,
        tag=["生年月日と時刻から読む、わたしの輪郭。", "本格四柱推命 · 今日の運勢 · 相性 · お守り"],
        tag_size=34,
        tag_lh=52,
        features="万年暦の命式 · 五行の分析 · 2026年の運勢 · スマホ壁紙のお守り",
        url="oouuu2-dot.github.io/jp/",
        badge="四柱推命",
    ),
    dict(
        file="og-en.png",
        glyph="天",
        kicker="FREE · NO INSTALL, RIGHT IN YOUR BROWSER",
        title=[("Tenki", False), (" Saju", True)],
        title_size=96,
        tag=["Read the grain of who you are,", "from your birth date and time."],
        tag_size=34,
        tag_lh=50,
        features="FOUR PILLARS · DAILY FORTUNE · COMPATIBILITY · TALISMAN WALLPAPER",
        url="oouuu2-dot.github.io/en/",
        badge="天機四柱",
    ),
]

for s in SPECS:
    make(s)
