"""assets/process-card.png — the 4-step workflow as a horizontal timeline (RTL)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cardlib import (BLUE, INK, MUTED, PURPLE, VIOLET, canvas, font, header, number_chip,
                     rtl, save)

W, H = 1200, 330
STEPS = [
    ("1", "الفكرة", "وصف في رسالة", PURPLE),
    ("2", "العرض", "خطة ووقت واضح", VIOLET),
    ("3", "البناء", "APK لكل مرحلة", BLUE),
    ("4", "التسليم", "توقيع + بصمة", (34, 197, 94)),
]


def main():
    img, d = canvas(W, H)
    header(d, W, "كيف نعمل", "أربع مراحل — لا مفاجآت")

    cw, gap = 258, 22
    x0 = (W - (cw * 4 + gap * 3)) / 2
    cy = 140
    d.line([x0 + 40, cy, x0 + cw * 4 + gap * 3 - 40, cy], fill=(52, 46, 96), width=3)

    for i, (num, title, sub, accent) in enumerate(STEPS):
        x = x0 + (3 - i) * (cw + gap)  # RTL: step 1 on the right
        cx = x + cw / 2
        d.ellipse([cx - 34, cy - 34, cx + 34, cy + 34], fill=(18, 18, 40), outline=accent, width=3)
        number_chip(d, cx, cy, num, filled=i == 0)
        rtl(d, x + cw - 10, 196, title, font(30), INK)
        rtl(d, x + cw - 10, 244, sub, font(20, bold=False), MUTED)

    rtl(d, W - 40, H - 34, "ترى نسخة قابلة للتثبيت بعد كل مرحلة — لا في النهاية فقط",
        font(20, bold=False), MUTED)
    save(img, "process-card.png")


if __name__ == "__main__":
    main()
