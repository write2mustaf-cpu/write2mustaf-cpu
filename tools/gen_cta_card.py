"""assets/cta-card.png — closing call-to-action banner (visual, no prose)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cardlib import (INK, MUTED, PURPLE, VIOLET, canvas, center, font, rtl, save)

W, H = 1200, 280


def main():
    img, d = canvas(W, H)

    center(d, W / 2, 54, "حوّل فكرتك إلى تطبيق", font(52), INK)
    center(d, W / 2, 130, "أرسل الفكرة · خطة ووقت · APK موقّع", font(26, bold=False), MUTED)

    # drawn primary button
    bw, bh = 360, 66
    x0, y0 = (W - bw) / 2, 186
    d.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], radius=bh // 2, fill=VIOLET, outline=PURPLE, width=2)
    center(d, W / 2, y0 + 16, "اطلب تطبيقك الآن", font(30), INK)

    save(img, "cta-card.png")


if __name__ == "__main__":
    main()
