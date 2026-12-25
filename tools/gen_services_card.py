"""assets/services-card.png — the 4 services as tiles (replaces a prose table)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cardlib import (BLUE, INK, MUTED, PURPLE, VIOLET, canvas, card, font, header, rtl, save)

W, H = 1200, 350
SERVICES = [
    ("تطبيق أندرويد كامل", ("من الفكرة إلى التوقيع", "Material 3 · RTL"), PURPLE),
    ("أدوات APK", ("استنساخ · حقن", "إعادة توقيع · أتمتة"), VIOLET),
    ("بوتات تلجرام", ("دعم عربي 24/7", "قواعد بيانات · APIs"), BLUE),
    ("واجهات عربية", ("تصميم RTL احترافي", "تحويل واجهات"), (34, 197, 94)),
]


def main():
    img, d = canvas(W, H)
    header(d, W, "ماذا أبني لك", "أربع خدمات — تسليم واضح")

    cw, ch, gap = 262, 190, 22
    x0 = (W - (cw * 4 + gap * 3)) / 2
    for i, (title, lines, accent) in enumerate(SERVICES):
        x = x0 + (3 - i) * (cw + gap)  # RTL: service 1 on the right
        card(d, (x, 124, x + cw, 124 + ch), accent)
        rtl(d, x + cw - 22, 168, title, font(26), INK)
        y = 228
        for line in lines:
            rtl(d, x + cw - 22, y, line, font(19, bold=False), MUTED)
            y += 32

    save(img, "services-card.png")


if __name__ == "__main__":
    main()
