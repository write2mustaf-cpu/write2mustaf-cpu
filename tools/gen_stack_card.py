"""assets/stack-card.png — the tech stack as 6 tiles of chips (replaces a prose table)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cardlib import (BLUE, INK, PURPLE, VIOLET, canvas, card, chip, font, header, rtl, save,
                     text_w)

W, H = 1200, 460
GROUPS = [
    ("التطوير", ["Android SDK", "Kotlin", "Java", "Gradle"], PURPLE),
    ("الواجهات", ["Material 3", "Compose", "XML", "RTL"], VIOLET),
    ("البيانات والشبكة", ["Room", "SQLite", "OkHttp", "REST"], BLUE),
    ("الحزم والتوقيع", ["apksigner", "zipalign", "aapt", "smali"], (34, 197, 94)),
    ("الأجهزة والاختبار", ["ADB", "scrcpy"], (245, 158, 11)),
    ("الأتمتة", ["GitHub Actions", "Shell", "Python"], (236, 72, 153)),
]
CHIP_H, CHIP_PAD, CHIP_SIZE, CHIP_GAP = 38, 14, 18, 8


def main():
    img, d = canvas(W, H)
    header(d, W, "التقنيات", "كل تقنية هنا مستخدمة في مستودع منشور")

    tw, th, gx, gy = 360, 148, 24, 22
    x0 = (W - (tw * 3 + gx * 2)) / 2
    for i, (title, chips, accent) in enumerate(GROUPS):
        col, row = i % 3, i // 3
        x = x0 + (2 - col) * (tw + gx)  # RTL: first group on the right
        y = 116 + row * (th + gy)
        card(d, (x, y, x + tw, y + th), accent, radius=18)
        rtl(d, x + tw - 18, y + 16, title, font(22), INK)

        # 2-column grid keeps every tile visually balanced (2x2 / 1x2)
        slot = (tw - 32 - CHIP_GAP) / 2
        for j, c in enumerate(chips):
            cx = x + tw - 16 - (j % 2) * (slot + CHIP_GAP)
            cy = y + 54 + (j // 2) * (CHIP_H + CHIP_GAP)
            chip(d, cx, cy, c, accent, h=CHIP_H, pad=CHIP_PAD, size=CHIP_SIZE)

    save(img, "stack-card.png")


if __name__ == "__main__":
    main()
