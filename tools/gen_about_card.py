"""assets/about-card.png — the profile card: name, role, headline numbers (no prose)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cardlib import (BLUE, INK, MUTED, PURPLE, VIOLET, canvas, chip, font, rtl, save, text_w)
from live_stats import load as load_stats

W, H = 1200, 300
_S = load_stats()
CHIPS = [(f"{_S['apps']} تطبيقات", PURPLE), (f"{_S['releases']} إصداراً", VIOLET),
         (f"{_S['downloads']:,} تنزيلاً", BLUE),
         ("Kotlin · Java", (34, 197, 94)), ("RTL عربي", (245, 158, 11))]


def main():
    img, d = canvas(W, H)

    # monogram
    cx, cy = W - 150, 140
    d.ellipse([cx - 62, cy - 62, cx + 62, cy + 62], fill=(30, 26, 66), outline=PURPLE, width=3)
    d.ellipse([cx - 50, cy - 50, cx + 50, cy + 50], outline=(70, 60, 130), width=1)
    rtl(d, cx + 30, cy - 34, "م", font(58), INK)

    rtl(d, W - 250, 52, "مصطفى أبو محمد", font(48), INK)
    rtl(d, W - 250, 118, "مطور تطبيقات أندرويد", font(28, bold=False), MUTED)

    d.line([W - 250 - 520, 176, W - 250, 176], fill=(52, 46, 96), width=2)

    rx = W - 250
    for label, accent in CHIPS:
        w = chip(d, rx, 200, label, accent, h=44, pad=18, size=21)
        rx -= w + 10

    save(img, "about-card.png")


if __name__ == "__main__":
    main()
