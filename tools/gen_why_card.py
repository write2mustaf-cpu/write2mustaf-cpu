"""assets/why-card.png — the 4 differentiators as visual tiles (replaces a prose table)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cardlib import (BLUE, DIM, INK, MUTED, PURPLE, VIOLET, canvas, card, font, header,
                     number_chip, rtl, save)

W, H = 1200, 440
ITEMS = [
    ("1", "من الفكرة للنشر", "تطبيق موقّع جاهز للتثبيت", PURPLE),
    ("2", "عربية أولاً", "RTL يُصمَّم، لا يُترجم", VIOLET),
    ("3", "أدوات APK", "استنساخ · حقن · إعادة توقيع", BLUE),
    ("4", "تسليم موثّق", "بصمة SHA-256 لكل إصدار", (34, 197, 94)),
]


def main():
    img, d = canvas(W, H)
    header(d, W, "لماذا أنا", "أربع نقاط — بلا كلام زائد")

    cw, ch, gap = 262, 240, 22
    x0 = (W - (cw * 4 + gap * 3)) / 2
    for i, (num, title, sub, accent) in enumerate(ITEMS):
        x = x0 + (3 - i) * (cw + gap)  # RTL: item 1 on the right
        card(d, (x, 128, x + cw, 128 + ch), accent)
        number_chip(d, x + cw / 2, 182, num, filled=i == 0)
        rtl(d, x + cw - 22, 236, title, font(29), INK)
        rtl(d, x + cw - 22, 296, sub, font(20, bold=False), MUTED)

    rtl(d, W - 40, H - 44, "كل ادعاء أعلاه قابل للتحقق في مستودعاتي", font(20, bold=False), DIM)
    save(img, "why-card.png")


if __name__ == "__main__":
    main()
