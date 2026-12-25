"""assets/master-card.png — one premium poster that explains the whole profile visually."""
import os
import sys

from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cardlib import (BLUE, BORDER, CARD, INK, MUTED, PURPLE, VIOLET, canvas, center, chip, font,
                     glow, grad_ellipse, mix, number_chip, ring, rtl, save, soft_card, text_w,
                     vgrad)
from live_stats import load as load_stats

W, H = 1200, 2500
M = 44

S = load_stats()
STATS = [(str(S["apps"]), "تطبيقات", PURPLE), (str(S["releases"]), "إصداراً", VIOLET),
         (f"{S['downloads']:,}", "تنزيلاً", BLUE), (str(S["repos"]), "مستودعات", (34, 197, 94))]
WHY = [("من الفكرة إلى APK", "بناء · توقيع · نشر", PURPLE),
       ("عربية أولاً", "RTL · Material 3", VIOLET),
       ("أدوات APK", "تحليل · حقن · إعادة بناء", BLUE),
       ("تسليم موثّق", "SHA-256 لكل إصدار", (34, 197, 94))]
STEPS = [("الفكرة", "تحديد المطلوب"), ("العرض", "خطة ووقت"),
         ("البناء", "كود واختبار"), ("التسليم", "APK موقّع")]
STACK = [("التطوير", ["Android SDK", "Kotlin", "Java", "Gradle"], PURPLE),
         ("الواجهات", ["Material 3", "Compose", "XML", "RTL"], VIOLET),
         ("البيانات", ["Room", "SQLite", "OkHttp", "REST"], BLUE),
         ("الحزم", ["apksigner", "zipalign", "aapt", "smali"], (34, 197, 94)),
         ("الأجهزة", ["ADB", "scrcpy"], (245, 158, 11)),
         ("الأتمتة", ["Actions", "Shell", "Python"], (236, 72, 153))]
APPS = [(name, f"{S['per_app'][name]['downloads']:,}", lang, accent) for name, lang, accent in [
    ("Sketchware-IA", "Java", (168, 85, 247)), ("tahweel-pro", "Smali", (124, 58, 237)),
    ("ultragit-uploader", "Kotlin", (59, 130, 246)), ("tempmail-pro", "Kotlin", (34, 197, 94)),
    ("ControlPhone", "C#", (245, 158, 11)), ("app-modifier", "Kotlin", (236, 72, 153)),
    ("injector-pro", "Kotlin", (20, 184, 166)), ("CodeAssist", "Kotlin", (239, 68, 68))]]
TRUST = [("توقيع رسمي", "كل إصدار موقّع", PURPLE), ("بصمة SHA-256", "تحقّق محلي", VIOLET),
         ("إصدارات مؤرّخة", "سجل كامل", BLUE)]


def section(d, y, title, accent):
    f = font(32)
    tw = text_w(d, title, f)
    d.line([M, y - 26, W - M - tw - 30, y - 26], fill=(40, 35, 74), width=1)
    rtl(d, W - M, y - 12, title, f, INK)
    bx = W - M - tw - 22
    d.rounded_rectangle([bx, y - 4, bx + 10, y + 30], radius=4, fill=accent)
    d.rounded_rectangle([bx + 3, y - 4, bx + 7, y + 12], radius=2, fill=mix(accent, INK, 0.55))


def main():
    img, d = canvas(W, H)

    # ---------------- hero ----------------
    glow(img, W - 210, 150, 300, (86, 40, 170), 0.75)
    glow(img, 150, 210, 240, (26, 40, 120), 0.5)
    img.paste(vgrad((W, 330), (26, 15, 62), (11, 16, 38)), (0, 0))

    # phone silhouette with a code prompt (left of the hero)
    px0, py0, px1, py1 = 96, 62, 236, 282
    d.rounded_rectangle([px0, py0, px1, py1], radius=30, fill=(16, 13, 36),
                        outline=mix(PURPLE, (16, 13, 36), 0.35), width=3)
    d.rounded_rectangle([px0 + 8, py0 + 8, px1 - 8, py1 - 8], radius=24,
                        fill=mix((30, 24, 66), (11, 16, 38), 0.3))
    d.rounded_rectangle([(px0 + px1) / 2 - 22, py0 + 16, (px0 + px1) / 2 + 22, py0 + 24],
                        radius=4, fill=(58, 50, 104))
    glow(img, (px0 + px1) / 2, (py0 + py1) / 2, 90, (120, 70, 200), 0.3)
    center(d, (px0 + px1) / 2, (py0 + py1) / 2 - 26, ">_", font(44), PURPLE, rtl_text=False)
    center(d, (px0 + px1) / 2, (py0 + py1) / 2 + 34, "APK", font(22, bold=False), MUTED,
           rtl_text=False)

    cx, cy = W - 152, 152
    ring(d, cx, cy, 84, (70, 56, 130), 2)
    grad_ellipse(img, (cx - 66, cy - 66, cx + 66, cy + 66), (60, 30, 120), (26, 22, 58))
    ring(d, cx, cy, 66, PURPLE, 3)
    rtl(d, cx + 38, cy - 44, "م", font(70), INK)

    rtl(d, W - 268, 56, "مصطفى أبو محمد", font(62), INK)
    rtl(d, W - 268, 146, "مطور تطبيقات أندرويد", font(32, bold=False), (198, 208, 232))
    rx = W - 268
    for label, accent in [("Kotlin · Java", PURPLE), ("Material 3", VIOLET),
                          ("RTL عربي", BLUE), ("APK Tools", (34, 197, 94))]:
        w = chip(d, rx, 208, label, accent, h=44, pad=18, size=20)
        rx -= w + 10
    d.line([0, 330, W, 330], fill=mix(PURPLE, (11, 16, 38), 0.4), width=2)

    # ---------------- numbers ----------------
    section(d, 386, "أرقامي", PURPLE)
    tw = (W - M * 2 - 3 * 18) / 4
    for i, (num, label, accent) in enumerate(STATS):
        x = W - M - tw - i * (tw + 18)
        soft_card(img, d, (x, 426, x + tw, 564), accent, radius=20, tint=0.3)
        glow(img, x + tw / 2, 500, 90, mix(accent, (0, 0, 0), 0.35), 0.18)
        center(d, x + tw / 2, 442, num, font(56), INK, rtl_text=False)
        center(d, x + tw / 2, 514, label, font(22, bold=False), MUTED)

    # ---------------- why ----------------
    section(d, 668, "لماذا أنا", VIOLET)
    for i, (title, sub, accent) in enumerate(WHY):
        x = W - M - tw - i * (tw + 18)
        soft_card(img, d, (x, 708, x + tw, 848), accent, radius=20)
        d.rounded_rectangle([x + tw - 30, 726, x + tw - 12, 744], radius=4, fill=accent)
        rtl(d, x + tw - 42, 720, title, font(23), INK)
        rtl(d, x + tw - 42, 774, sub, font(19, bold=False), MUTED)
        d.line([x + tw - 42, 816, x + tw - 42 - 120, 816], fill=mix(accent, CARD, 0.3), width=3)

    # ---------------- process ----------------
    section(d, 928, "كيف نعمل", BLUE)
    d.line([M + 70, 1022, W - M - 70, 1022], fill=(52, 45, 96), width=2)
    sw = (W - M * 2) / 4
    for i, (title, sub) in enumerate(STEPS):
        cxx = W - M - sw / 2 - i * sw
        glow(img, cxx, 1022, 70, (90, 50, 170) if i == 0 else (40, 34, 80), 0.5 if i == 0 else 0.2)
        number_chip(d, cxx, 1022, i + 1, filled=(i == 0))
        center(d, cxx, 1062, title, font(25), INK)
        center(d, cxx, 1104, sub, font(19, bold=False), MUTED)

    # ---------------- stack ----------------
    section(d, 1176, "التقنيات", (236, 72, 153))
    sw3 = (W - M * 2 - 2 * 18) / 3
    for i, (title, chips, accent) in enumerate(STACK):
        x = W - M - sw3 - (i % 3) * (sw3 + 18)
        y = 1216 + (i // 3) * 130
        soft_card(img, d, (x, y, x + sw3, y + 118), accent, radius=18, tint=0.22)
        rtl(d, x + sw3 - 18, y + 14, title, font(21), INK)
        rx = x + sw3 - 18
        for c in chips:
            w = text_w(d, c, font(16, bold=False)) + 26
            if rx - w < x + 12:
                break
            chip(d, rx, y + 58, c, accent, h=36, pad=13, size=16)
            rx -= w + 8

    # ---------------- projects ----------------
    section(d, 1500, "المشاريع", PURPLE)
    tw2 = (W - M * 2 - 22) / 2
    for i, (name, dl, lang, accent) in enumerate(APPS):
        x = W - M - tw2 - (i % 2) * (tw2 + 22)
        y = 1540 + (i // 2) * 88
        soft_card(img, d, (x, y, x + tw2, y + 74), accent, radius=14, tint=0.2, bar=False)
        d.rounded_rectangle([x + tw2 - 4, y + 12, x + tw2, y + 62], radius=2, fill=accent)
        grad_ellipse(img, (x + tw2 - 62, y + 15, x + tw2 - 26, y + 51),
                     mix(accent, (30, 26, 62), 0.45), (28, 24, 58))
        d.text((x + tw2 - 51, y + 21), name[0].upper(), font=font(24), fill=INK)
        rtl(d, x + tw2 - 76, y + 10, name, font(22), INK)
        rx = x + tw2 - 76
        for label in (f"{dl} تنزيل", lang):
            w = chip(d, rx, y + 42, label, accent, h=26, pad=11, size=15)
            rx -= w + 6

    # ---------------- install ----------------
    section(d, 1944, "التثبيت", (34, 197, 94))
    sw = (W - M * 2) / 3
    for i, (title, sub) in enumerate([("نزّل APK", "من صفحة Releases"),
                                      ("افتح الملف", "من التنزيلات"),
                                      ("اسمح بالتثبيت", "مرة واحدة")]):
        cxx = W - M - sw / 2 - i * sw
        glow(img, cxx, 2024, 80, (34, 120, 90), 0.22)
        grad_ellipse(img, (cxx - 38, 1986, cxx + 38, 2062), (52, 40, 96), (26, 22, 58))
        ring(d, cxx, 2024, 38, (34, 197, 94), 2)
        center(d, cxx, 2004, str(i + 1), font(36), INK, rtl_text=False)
        center(d, cxx, 2078, title, font(24), INK)
        center(d, cxx, 2118, sub, font(18, bold=False), MUTED)

    # ---------------- trust ----------------
    section(d, 2176, "الثقة", VIOLET)
    for i, (title, sub, accent) in enumerate(TRUST):
        x = W - M - sw3 - i * (sw3 + 18)
        soft_card(img, d, (x, 2214, x + sw3, 2310), accent, radius=16, tint=0.22)
        ring(d, x + sw3 - 36, 2244, 15, (34, 197, 94), 2)
        d.line([(x + sw3 - 43, 2244), (x + sw3 - 37, 2252), (x + sw3 - 27, 2237)],
               fill=(34, 197, 94), width=3)
        rtl(d, x + sw3 - 62, 2230, title, font(22), INK)
        rtl(d, x + sw3 - 62, 2272, sub, font(18, bold=False), MUTED)

    # ---------------- footer ----------------
    foot = vgrad((W, 150), (76, 29, 149), (44, 20, 92))
    img.paste(foot, (0, H - 150))
    glow(img, W / 2, H - 60, 260, (140, 80, 220), 0.45)
    d.line([0, H - 150, W, H - 150], fill=PURPLE, width=2)
    center(d, W / 2, H - 122, "حوّل فكرتك إلى تطبيق", font(44), INK)
    center(d, W / 2, H - 58, "mwings740@gmail.com  ·  t.me/SourceForging", font(21, bold=False),
           (226, 220, 246))

    save(img, "master-card.png", quantize=True)


if __name__ == "__main__":
    main()
