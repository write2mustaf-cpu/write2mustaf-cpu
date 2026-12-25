"""Renders assets/install-steps.png (1200x420): the 3-step APK install flow, RTL."""
import os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H = 1200, 420
NAVY, NAVY2 = (11, 16, 38), (30, 16, 62)
CARD, BORDER = (22, 22, 48), (58, 48, 110)
PURPLE, BLUE = (168, 85, 247), (59, 130, 246)
INK, MUTED = (248, 250, 252), (168, 180, 205)
F_BOLD = os.path.join(ROOT, "assets/fonts/Cairo-Bold.ttf")
F_MED = os.path.join(ROOT, "assets/fonts/Tajawal-Medium.ttf")

STEPS = [
    ("1", "نزّل ملف APK", "من صفحة Releases"),
    ("2", "افتح الملف", "اضغط على التنزيل"),
    ("3", "اسمح بالتثبيت", "للمتصفح فقط"),
]


def put(d, x_right, y_top, t, font, fill):
    b = d.textbbox((0, 0), t, font=font, direction="rtl", language="ar")
    d.text((x_right - (b[2] - b[0]) - b[0], y_top - b[1]), t, font=font,
           fill=fill, direction="rtl", language="ar")


def center(d, cx, y_top, t, font, fill):
    b = d.textbbox((0, 0), t, font=font, direction="rtl", language="ar")
    d.text((cx - (b[2] - b[0]) / 2 - b[0], y_top - b[1]), t, font=font,
           fill=fill, direction="rtl", language="ar")


def main():
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=tuple(int(NAVY[i] + (NAVY2[i] - NAVY[i]) * t) for i in range(3)))

    glow = Image.new("RGB", (W, H), (0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([W - 520, -220, W + 120, 260], fill=(52, 24, 118))
    gd.ellipse([-180, H - 260, 420, H + 120], fill=(34, 22, 92))
    glow = glow.filter(ImageFilter.GaussianBlur(120))
    img = Image.blend(img, Image.composite(glow, img, glow.convert("L")), 0.5)
    d = ImageDraw.Draw(img)

    center(d, W / 2, 26, "التثبيت في ثلاث خطوات", ImageFont.truetype(F_BOLD, 34), INK)

    cw, ch, gap, top = 330, 250, 30, 108
    total = cw * 3 + gap * 2
    x0 = (W - total) / 2
    for i, (num, title, sub) in enumerate(STEPS):
        x = x0 + (len(STEPS) - 1 - i) * (cw + gap)  # RTL: step 1 on the right
        d.rounded_rectangle([x, top, x + cw, top + ch], radius=22, fill=CARD, outline=BORDER, width=2)
        d.rounded_rectangle([x, top, x + cw, top + 5], radius=3,
                            fill=tuple(int(PURPLE[j] + (BLUE[j] - PURPLE[j]) * i / 2) for j in range(3)))
        cx = x + cw / 2
        d.ellipse([cx - 30, top + 32, cx + 30, top + 92],
                  fill=(124, 58, 237) if i == 0 else (40, 34, 78),
                  outline=(168, 85, 247), width=2)
        center(d, cx, top + 48, num, ImageFont.truetype(F_BOLD, 34), INK)
        center(d, cx, top + 118, title, ImageFont.truetype(F_BOLD, 28), INK)
        center(d, cx, top + 176, sub, ImageFont.truetype(F_MED, 22), MUTED)

    out = os.path.join(ROOT, "assets/install-steps.png")
    img.save(out, optimize=True)
    print(f"install-steps.png {img.size} {os.path.getsize(out)//1024} KB")


if __name__ == "__main__":
    main()
