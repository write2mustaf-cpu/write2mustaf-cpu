"""assets/og.png (1200x630) + assets/social-preview.png (1280x640) — share cards."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cardlib import (BLUE, INK, MUTED, PURPLE, VIOLET, canvas, center, chip, font, glow,
                     grad_ellipse, mix, ring, rtl, save, text_w, vgrad)

from live_stats import load as load_stats

S = load_stats()
STATS = [(str(S["apps"]), "تطبيقات"), (str(S["releases"]), "إصداراً"),
         (f"{S['downloads']:,}", "تنزيلاً"), (str(S["languages"]), "لغة برمجة")]
CHIPS = [("Android", PURPLE), ("Kotlin", VIOLET), ("Java", BLUE), ("Material 3", (34, 197, 94))]


def draw(w, h, name):
    k = h / 630
    img, d = canvas(w, h)
    m = int(56 * k)

    glow(img, w * 0.86, h * 0.24, int(300 * k), (96, 46, 180), 0.8)
    glow(img, w * 0.1, h * 0.86, int(260 * k), (30, 46, 130), 0.55)
    img.paste(vgrad((w, h), (22, 13, 52), (11, 16, 38)), (0, 0), None) if False else None

    # frame
    d.rounded_rectangle([int(10 * k), int(10 * k), w - int(10 * k), h - int(10 * k)],
                        radius=int(26 * k), outline=mix(PURPLE, (11, 16, 38), 0.45), width=2)

    # phone
    pw, ph = int(150 * k), int(268 * k)
    px0, py0 = m, (h - ph) // 2 - int(16 * k)
    glow(img, px0 + pw // 2, py0 + ph // 2, int(110 * k), (120, 70, 200), 0.4)
    d.rounded_rectangle([px0, py0, px0 + pw, py0 + ph], radius=int(30 * k), fill=(16, 13, 36),
                        outline=mix(PURPLE, (16, 13, 36), 0.3), width=3)
    d.rounded_rectangle([px0 + int(9 * k), py0 + int(9 * k), px0 + pw - int(9 * k),
                         py0 + ph - int(9 * k)], radius=int(24 * k), fill=(26, 21, 58))
    d.rounded_rectangle([px0 + pw // 2 - int(24 * k), py0 + int(18 * k),
                         px0 + pw // 2 + int(24 * k), py0 + int(27 * k)], radius=int(4 * k),
                        fill=(58, 50, 104))
    center(d, px0 + pw // 2, py0 + ph // 2 - int(40 * k), ">_", font(int(50 * k)), PURPLE, rtl_text=False)
    center(d, px0 + pw // 2, py0 + ph // 2 + int(24 * k), "APK", font(int(24 * k), bold=False),
           MUTED, rtl_text=False)

    # identity
    rx = w - m
    rtl(d, rx, int(58 * k), "مصطفى أبو محمد", font(int(64 * k)), INK)
    rtl(d, rx, int(158 * k), "مطور تطبيقات أندرويد", font(int(32 * k), bold=False), (198, 208, 232))
    cx = rx
    for label, accent in CHIPS:
        cw = chip(d, cx, int(216 * k), label, accent, h=int(44 * k), pad=int(18 * k), size=int(20 * k))
        cx -= cw + int(10 * k)

    # numbers
    ny = int(300 * k)
    for i, (num, label) in enumerate(STATS):
        bx = rx - i * int(190 * k)
        rtl(d, bx, ny, num, font(int(46 * k)), INK)
        rtl(d, bx, ny + int(58 * k), label, font(int(20 * k), bold=False), MUTED)
        if i:
            d.line([bx + int(16 * k), ny + int(6 * k), bx + int(16 * k), ny + int(84 * k)],
                   fill=(48, 41, 90), width=2)

    # evidence pills (all verifiable in the repos)
    py = int(412 * k)
    px = rx
    for label, accent in [("SHA-256 لكل إصدار", (34, 197, 94)), ("توقيع رسمي", PURPLE),
                          ("بلا متجر", BLUE)]:
        cw = chip(d, px, py, label, accent, h=int(40 * k), pad=int(16 * k), size=int(19 * k))
        px -= cw + int(10 * k)

    # footer line
    d.line([m, h - int(96 * k), w - m, h - int(96 * k)], fill=(44, 38, 84), width=2)
    rtl(d, rx, h - int(78 * k), "write2mustaf-cpu.github.io", font(int(22 * k), bold=False), PURPLE)
    rtl(d, m + int(150 * k), h - int(78 * k), "أبني تطبيقات قوية", font(int(22 * k)), INK)

    save(img, name, quantize=True)


def main():
    draw(1200, 630, "og.png")
    draw(1280, 640, "social-preview.png")


if __name__ == "__main__":
    main()
