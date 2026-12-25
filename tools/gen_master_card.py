"""assets/master-card.png — one tall poster that explains the whole profile visually."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cardlib import (BLUE, CARD, INK, MUTED, PURPLE, VIOLET, canvas, card, chip, center, font,
                     header, number_chip, rtl, save, text_w)

W, H = 1200, 2360
M = 40
STATS = [("8", "تطبيقات", PURPLE), ("334", "إصداراً", VIOLET), ("2,677", "تنزيلاً", BLUE),
         ("9", "مستودعات", (34, 197, 94))]
WHY = [("من الفكرة إلى APK", "بناء · توقيع · نشر"), ("عربية أولاً", "RTL · Material 3"),
       ("أدوات APK", "تحليل · حقن · إعادة بناء"), ("تسليم موثّق", "SHA-256 لكل إصدار")]
STEPS = [("الفكرة", "تحديد المطلوب"), ("العرض", "خطة ووقت"), ("البناء", "كود واختبار"),
         ("التسليم", "APK موقّع")]
STACK = [("التطوير", ["Android SDK", "Kotlin", "Java", "Gradle"], PURPLE),
         ("الواجهات", ["Material 3", "Compose", "XML", "RTL"], VIOLET),
         ("البيانات", ["Room", "SQLite", "OkHttp", "REST"], BLUE),
         ("الحزم", ["apksigner", "zipalign", "aapt", "smali"], (34, 197, 94)),
         ("الأجهزة", ["ADB", "scrcpy"], (245, 158, 11)),
         ("الأتمتة", ["Actions", "Shell", "Python"], (236, 72, 153))]
APPS = [("Sketchware-IA", "800", "Java"), ("tahweel-pro", "507", "Smali"),
        ("ultragit-uploader", "420", "Kotlin"), ("tempmail-pro", "407", "Kotlin"),
        ("ControlPhone", "302", "C#"), ("app-modifier", "129", "Kotlin"),
        ("injector-pro", "67", "Kotlin"), ("CodeAssist", "10", "Kotlin")]
TRUST = [("توقيع رسمي", "كل إصدار موقّع"), ("بصمة SHA-256", "تحقّق محلي"),
         ("إصدارات مؤرّخة", "سجل كامل")]


def section(d, y, title, accent=PURPLE):
    f = font(30)
    rtl(d, W - M, y, title, f, INK)
    bx = W - M - text_w(d, title, f) - 18
    d.rounded_rectangle([bx, y + 4, bx + 6, y + 38], radius=3, fill=accent)


def divider(d, y):
    d.line([M, y, W - M, y], fill=(44, 38, 84), width=2)


def main():
    img, d = canvas(W, H)

    # ---------- header ----------
    cx, cy = W - 130, 110
    d.ellipse([cx - 70, cy - 70, cx + 70, cy + 70], fill=(30, 26, 66), outline=PURPLE, width=3)
    d.ellipse([cx - 56, cy - 56, cx + 56, cy + 56], outline=(70, 60, 130), width=1)
    rtl(d, cx + 34, cy - 40, "م", font(66), INK)

    rtl(d, W - 240, 34, "مصطفى أبو محمد", font(54), INK)
    rtl(d, W - 240, 110, "مطور تطبيقات أندرويد", font(30, bold=False), MUTED)
    rx = W - 240
    for label in ["Kotlin · Java", "Material 3", "RTL عربي", "APK Tools"]:
        w = chip(d, rx, 166, label, PURPLE, h=42, pad=17, size=20)
        rx -= w + 10
    divider(d, 240)

    # ---------- numbers ----------
    section(d, 266, "أرقامي")
    tw = (W - M * 2 - 3 * 20) / 4
    for i, (num, label, accent) in enumerate(STATS):
        x = W - M - tw - i * (tw + 20)
        card(d, (x, 326, x + tw, 440), accent)
        center(d, x + tw / 2, 340, num, font(46), INK, rtl_text=False)
        center(d, x + tw / 2, 400, label, font(21, bold=False), MUTED)
    divider(d, 470)

    # ---------- why ----------
    section(d, 496, "لماذا أنا")
    tw = (W - M * 2 - 3 * 20) / 4
    for i, (title, sub) in enumerate(WHY):
        x = W - M - tw - i * (tw + 20)
        accent = [PURPLE, VIOLET, BLUE, (34, 197, 94)][i]
        card(d, (x, 556, x + tw, 676), accent)
        rtl(d, x + tw - 20, 574, title, font(22), INK)
        rtl(d, x + tw - 20, 614, sub, font(18, bold=False), MUTED)
    divider(d, 706)

    # ---------- process ----------
    section(d, 732, "كيف نعمل")
    d.line([M + 60, 826, W - M - 60, 826], fill=(58, 50, 104), width=3)
    sw = (W - M * 2) / 4
    for i, (title, sub) in enumerate(STEPS):
        cxx = W - M - sw / 2 - i * sw
        number_chip(d, cxx, 826, i + 1, filled=(i == 0))
        center(d, cxx, 866, title, font(24), INK)
        center(d, cxx, 906, sub, font(18, bold=False), MUTED)
    divider(d, 950)

    # ---------- stack ----------
    section(d, 976, "التقنيات")
    tw, th = (W - M * 2 - 2 * 20) / 3, 112
    for i, (title, chips, accent) in enumerate(STACK):
        x = W - M - tw - (i % 3) * (tw + 20)
        y = 1036 + (i // 3) * (th + 18)
        card(d, (x, y, x + tw, y + th), accent)
        rtl(d, x + tw - 18, y + 14, title, font(20), INK)
        rx = x + tw - 18
        for c in chips:
            w = text_w(d, c, font(16, bold=False)) + 26
            if rx - w < x + 12:
                break
            chip(d, rx, y + 52, c, accent, h=34, pad=13, size=16)
            rx -= w + 8
    divider(d, 1296)

    # ---------- projects ----------
    section(d, 1322, "المشاريع")
    tw, th = (W - M * 2 - 24) / 2, 78
    for i, (name, dl, lang) in enumerate(APPS):
        x = W - M - tw - (i % 2) * (tw + 24)
        y = 1382 + (i // 2) * (th + 14)
        accent = [PURPLE, VIOLET, BLUE, (34, 197, 94), (245, 158, 11), (236, 72, 153),
                  (20, 184, 166), (239, 68, 68)][i]
        card(d, (x, y, x + tw, y + th), accent, radius=14)
        d.ellipse([x + tw - 58, y + 18, x + tw - 22, y + 54], fill=(38, 33, 74), outline=accent, width=2)
        d.text((x + tw - 48, y + 24), name[0].upper(), font=font(24), fill=INK)
        rtl(d, x + tw - 70, y + 12, name, font(22), INK)
        rx = x + tw - 70
        for label in (f"{dl} تنزيل", lang):
            w = chip(d, rx, y + 44, label, accent, h=26, pad=11, size=15)
            rx -= w + 6
    divider(d, 1798)

    # ---------- install ----------
    section(d, 1824, "التثبيت")
    sw = (W - M * 2) / 3
    for i, (title, sub) in enumerate([("نزّل APK", "من صفحة Releases"),
                                      ("افتح الملف", "من التنزيلات"),
                                      ("اسمح بالتثبيت", "مرة واحدة")]):
        cxx = W - M - sw / 2 - i * sw
        d.ellipse([cxx - 34, 1884, cxx + 34, 1952], fill=(38, 33, 74), outline=PURPLE, width=2)
        center(d, cxx, 1896, str(i + 1), font(34), INK, rtl_text=False)
        center(d, cxx, 1970, title, font(23), INK)
        center(d, cxx, 2008, sub, font(17, bold=False), MUTED)
    divider(d, 2050)

    # ---------- trust ----------
    section(d, 2076, "الثقة")
    tw = (W - M * 2 - 2 * 20) / 3
    for i, (title, sub) in enumerate(TRUST):
        x = W - M - tw - i * (tw + 20)
        accent = [PURPLE, VIOLET, BLUE][i]
        card(d, (x, 2136, x + tw, 2236), accent, radius=14)
        d.ellipse([x + tw - 44, 2152, x + tw - 20, 2176], outline=(34, 197, 94), width=2)
        d.line([(x + tw - 39, 2164), (x + tw - 34, 2170), (x + tw - 25, 2159)], fill=(34, 197, 94), width=3)
        rtl(d, x + tw - 56, 2150, title, font(21), INK)
        rtl(d, x + tw - 56, 2188, sub, font(17, bold=False), MUTED)

    # ---------- footer ----------
    center(d, W / 2, 2262, "حوّل فكرتك إلى تطبيق", font(40), INK)
    center(d, W / 2, 2312, "mwings740@gmail.com · t.me/SourceForging", font(20, bold=False), MUTED)

    save(img, "master-card.png")


if __name__ == "__main__":
    main()
