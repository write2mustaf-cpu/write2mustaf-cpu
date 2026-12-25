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


def save(img, name, quantize=False):
    out = os.path.join(ROOT, "assets", name)
    if quantize:
        img = img.quantize(colors=256, method=Image.MEDIANCUT, dither=Image.FLOYDSTEINBERG)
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


def vgrad(size, c1, c2):
    """Vertical gradient image."""
    w, h = int(size[0]), int(size[1])
    g = Image.new("RGB", (1, h))
    gd = ImageDraw.Draw(g)
    for y in range(h):
        t = y / max(h - 1, 1)
        gd.point((0, y), tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3)))
    return g.resize((w, h))


def mix(c1, c2, t):
    return tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3))


def soft_card(img, d, box, accent, radius=18, tint=0.26, bar=True):
    """Card with a top-down accent-tinted gradient and a hairline border."""
    x0, y0, x1, y1 = [int(v) for v in box]
    w, h = x1 - x0, y1 - y0
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, w - 1, h - 1], radius=radius, fill=255)
    top = mix(CARD, accent, tint)
    grad = vgrad((w, h), top, mix(CARD, (8, 8, 22), 0.35))
    img.paste(grad, (x0, y0), mask)
    d.rounded_rectangle([x0, y0, x1, y1], radius=radius, outline=mix(BORDER, accent, 0.45), width=1)
    if bar:
        d.rounded_rectangle([x0 + 1, y0 + 1, x1 - 1, y0 + 4], radius=2, fill=accent)


def glow(img, cx, cy, r, color, strength=0.55):
    layer = Image.new("RGB", img.size, (0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)
    layer = layer.filter(ImageFilter.GaussianBlur(r / 2.2))
    mask = layer.convert("L").point(lambda v: int(v * strength))
    img.paste(layer, (0, 0), mask)


def ring(d, cx, cy, r, color, width=3):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=color, width=width)


def grad_ellipse(img, box, c1, c2):
    w, h = int(box[2] - box[0]), int(box[3] - box[1])
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).ellipse([0, 0, w - 1, h - 1], fill=255)
    img.paste(vgrad((w, h), c1, c2), (int(box[0]), int(box[1])), mask)
