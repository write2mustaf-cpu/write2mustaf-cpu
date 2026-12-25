"""assets/verify-card.png — the SHA-256 check as a terminal window (visual, copy-free)."""
import os
import sys

from PIL import ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cardlib import INK, MUTED, PURPLE, VIOLET, canvas, font, header, rtl, save

W, H = 1200, 320
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
LINES = [
    ("PS>", "Get-FileHash .\\app.apk -Algorithm SHA256", (200, 200, 220)),
    ("$", "sha256sum app.apk", (200, 200, 220)),
    ("", "4F2A91C3D8E1  app.apk", (134, 239, 172)),
]


def main():
    img, d = canvas(W, H)
    header(d, W, "تحقّق بنفسك", "بصمة SHA-256 لكل إصدار")

    tw, th = 700, 168
    x, y = 60, 112
    d.rounded_rectangle([x, y, x + tw, y + th], radius=14, fill=(14, 12, 32), outline=(58, 50, 104), width=2)
    d.rounded_rectangle([x, y, x + tw, y + 34], radius=14, fill=(26, 22, 54))
    for i, c in enumerate([(239, 68, 68), (245, 158, 11), (34, 197, 94)]):
        d.ellipse([x + 16 + i * 20, y + 12, x + 26 + i * 20, y + 22], fill=c)

    fm = ImageFont.truetype(MONO, 19)
    for i, (prompt, cmd, color) in enumerate(LINES):
        ly = y + 52 + i * 38
        if prompt:
            d.text((x + 24, ly), prompt, font=fm, fill=PURPLE)
        d.text((x + 24 + (40 if prompt else 20), ly), cmd, font=fm, fill=color)

    # result panel on the right
    px, pw = 800, 340
    d.rounded_rectangle([px, y, px + pw, y + th], radius=14, fill=(26, 22, 54), outline=(34, 197, 94), width=2)
    rtl(d, px + pw - 24, y + 22, "النتيجة", font(24), INK)
    d.ellipse([px + pw - 84, y + 64, px + pw - 36, y + 112], outline=(34, 197, 94), width=2)
    d.line([(px + pw - 76, y + 88), (px + pw - 66, y + 99), (px + pw - 46, y + 75)],
           fill=(34, 197, 94), width=4)
    rtl(d, px + pw - 100, y + 70, "مطابقة", font(26), (134, 239, 172))
    rtl(d, px + pw - 24, y + 118, "الملف لم يُعدّل", font(20, bold=False), MUTED)

    save(img, "verify-card.png")


if __name__ == "__main__":
    main()
