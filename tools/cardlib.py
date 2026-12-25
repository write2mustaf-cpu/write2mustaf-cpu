"""Shared drawing helpers for the profile cards (dark navy + purple brand)."""
import os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT_BOLD = os.path.join(ROOT, "assets/fonts/Cairo-Bold.ttf")
FONT_MED = os.path.join(ROOT, "assets/fonts/Tajawal-Medium.ttf")

NAVY, NAVY2 = (11, 16, 38), (30, 16, 62)
CARD, BORDER = (21, 21, 46), (56, 47, 108)
PURPLE, VIOLET, BLUE = (168, 85, 247), (124, 58, 237), (59, 130, 246)
INK, MUTED, DIM = (248, 250, 252), (170, 182, 208), (124, 136, 168)


def font(size, bold=True):
    return ImageFont.truetype(FONT_BOLD if bold else FONT_MED, size)


def canvas(w, h, dots=True):
    img = Image.new("RGB", (w, h), NAVY)
    d = ImageDraw.Draw(img)
    for y in range(h):
        t = y / h
        d.line([(0, y), (w, y)], fill=tuple(int(NAVY[i] + (NAVY2[i] - NAVY[i]) * t) for i in range(3)))

    glow = Image.new("RGB", (w, h), (0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([w - 560, -240, w + 140, 300], fill=(54, 25, 122))
    gd.ellipse([-200, h - 280, 460, h + 140], fill=(34, 22, 92))
    glow = glow.filter(ImageFilter.GaussianBlur(130))
    img = Image.blend(img, Image.composite(glow, img, glow.convert("L")), 0.5)

    d = ImageDraw.Draw(img)
    if dots:
        for x in range(0, w, 30):
            for y in range(0, h, 30):
                d.ellipse([x, y, x + 2, y + 2], fill=(56, 51, 100))
    return img, d


def rtl(d, x_right, y_top, text, f, fill):
    b = d.textbbox((0, 0), text, font=f, direction="rtl", language="ar")
    d.text((x_right - (b[2] - b[0]) - b[0], y_top - b[1]), text, font=f, fill=fill,
           direction="rtl", language="ar")


def center(d, cx, y_top, text, f, fill, rtl_text=True):
    if rtl_text:
        b = d.textbbox((0, 0), text, font=f, direction="rtl", language="ar")
        d.text((cx - (b[2] - b[0]) / 2 - b[0], y_top - b[1]), text, font=f, fill=fill,
               direction="rtl", language="ar")
    else:
        b = d.textbbox((0, 0), text, font=f)
        d.text((cx - (b[2] - b[0]) / 2 - b[0], y_top - b[1]), text, font=f, fill=fill)


def header(d, w, title, sub=None):
    center(d, w / 2, 26, title, font(36), INK)
    if sub:
        center(d, w / 2, 76, sub, font(22, bold=False), MUTED)


def card(d, box, accent, radius=20):
    x0, y0, x1, y1 = box
    d.rounded_rectangle([x0, y0, x1, y1], radius=radius, fill=CARD, outline=BORDER, width=2)
    d.rounded_rectangle([x0, y0, x1, y0 + 5], radius=3, fill=accent)


def number_chip(d, cx, cy, n, filled=False):
    d.ellipse([cx - 26, cy - 26, cx + 26, cy + 26],
              fill=VIOLET if filled else (38, 33, 74), outline=PURPLE, width=2)
    center(d, cx, cy - 17, str(n), font(30), INK, rtl_text=False)


def save(img, name):
    out = os.path.join(ROOT, "assets", name)
    img.save(out, optimize=True)
    print(f"{name} {img.size} {os.path.getsize(out)//1024} KB")
    return out


def text_w(d, text, f, rtl_text=True):
    if rtl_text:
        b = d.textbbox((0, 0), text, font=f, direction="rtl", language="ar")
    else:
        b = d.textbbox((0, 0), text, font=f)
    return b[2] - b[0]


def chip(d, x_right, y, text, accent=PURPLE, h=38, pad=16, size=19):
    """Right-aligned pill; returns its width so callers can flow leftwards."""
    f = font(size, bold=False)
    w = text_w(d, text, f) + pad * 2
    d.rounded_rectangle([x_right - w, y, x_right, y + h], radius=h // 2,
                        fill=(30, 28, 60), outline=(58, 50, 104), width=1)
    d.ellipse([x_right - w + 10, y + h / 2 - 3, x_right - w + 16, y + h / 2 + 3], fill=accent)
    rtl(d, x_right - pad + 2, y + 9, text, f, INK)
    return w
