"""assets/trust-card.png — the trust guarantees as a shield + three checks (no prose)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cardlib import (BLUE, INK, MUTED, PURPLE, VIOLET, canvas, card, font, header, rtl, save)

W, H = 1200, 285
ITEMS = [
    ("توقيع رسمي", "كل إصدار موقّع", PURPLE),
    ("بصمة SHA-256", "تحقّق محلي", VIOLET),
    ("إصدارات مؤرّخة", "سجل كامل", BLUE),
]


def shield(d, cx, cy, w, h):
    pts = [(cx, cy - h / 2), (cx + w / 2, cy - h / 2 + h * 0.18), (cx + w / 2, cy + h * 0.12),
           (cx, cy + h / 2), (cx - w / 2, cy + h * 0.12), (cx - w / 2, cy - h / 2 + h * 0.18)]
    d.polygon(pts, fill=(30, 26, 66), outline=PURPLE)
    d.line([(cx - w / 2 + 6, cy - h / 2 + h * 0.2), (cx + w / 2 - 6, cy - h / 2 + h * 0.2)],
           fill=(70, 60, 130), width=1)
    d.line([(cx - 16, cy + 2), (cx - 4, cy + 16), (cx + 20, cy - 14)], fill=(34, 197, 94), width=6)


def main():
    img, d = canvas(W, H)
    header(d, W, "الثقة", "قابل للتحقق — لا وعود")

    shield(d, 96, 172, 92, 112)

    cw, ch, gx = 300, 112, 32
    x0 = 196
    for i, (title, sub, accent) in enumerate(ITEMS):
        x = x0 + (2 - i) * (cw + gx)
        card(d, (x, 116, x + cw, 116 + ch), accent, radius=16)
        d.ellipse([x + cw - 46, 134, x + cw - 18, 162], outline=(34, 197, 94), width=2)
        d.line([(x + cw - 40, 148), (x + cw - 34, 155), (x + cw - 24, 141)], fill=(34, 197, 94), width=3)
        rtl(d, x + cw - 72, 132, title, font(24), INK)
        rtl(d, x + cw - 72, 174, sub, font(19, bold=False), MUTED)

    save(img, "trust-card.png")


if __name__ == "__main__":
    main()
