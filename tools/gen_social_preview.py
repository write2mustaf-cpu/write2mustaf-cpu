"""SUPERSEDED by tools/gen_og_card.py (writes og.png + social-preview.png).

Renders assets/social-preview.png (1280x640) — what Telegram/Facebook/X show when the profile is shared."""
import json
import os
import urllib.request
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H = 1280, 640
NAVY, NAVY2 = (11, 16, 38), (28, 14, 58)
PURPLE, BLUE = (168, 85, 247), (59, 130, 246)
INK, MUTED, DIM = (248, 250, 252), (165, 180, 205), (120, 132, 160)
F_BOLD = os.path.join(ROOT, "assets/fonts/Cairo-Bold.ttf")
F_MED = os.path.join(ROOT, "assets/fonts/Tajawal-Medium.ttf")
OWNER = "write2mustaf-cpu"
TOKEN = os.environ.get("GITHUB_TOKEN", "")


def api(path):
    h = {"Accept": "application/vnd.github+json", "User-Agent": "social-preview"}
    if TOKEN:
        h["Authorization"] = f"Bearer {TOKEN}"
    with urllib.request.urlopen(urllib.request.Request("https://api.github.com" + path, headers=h), timeout=30) as r:
        return json.load(r)


def live_numbers():
    repos = [r for r in api(f"/users/{OWNER}/repos?per_page=100&type=owner") if not r.get("fork")]
    releases = downloads = 0
    for r in repos:
        page = 1
        while True:
            batch = api(f"/repos/{OWNER}/{r['name']}/releases?per_page=100&page={page}")
            releases += len(batch)
            downloads += sum(a.get("download_count", 0) for rel in batch for a in rel.get("assets", []))
            if len(batch) < 100:
                break
            page += 1
    return len(repos), releases, downloads


def put(d, x_right, y_top, t, font, fill):
    b = d.textbbox((0, 0), t, font=font, direction="rtl", language="ar")
    d.text((x_right - (b[2] - b[0]) - b[0], y_top - b[1]), t, font=font,
           fill=fill, direction="rtl", language="ar")


def main():
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=tuple(int(NAVY[i] + (NAVY2[i] - NAVY[i]) * t) for i in range(3)))

    glow = Image.new("RGB", (W, H), (0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([-200, -260, 620, 420], fill=(50, 22, 115))
    gd.ellipse([W - 420, H - 380, W + 220, H + 160], fill=(40, 18, 95))
    glow = glow.filter(ImageFilter.GaussianBlur(150))
    img = Image.blend(img, Image.composite(glow, img, glow.convert("L")), 0.55)
    d = ImageDraw.Draw(img)

    for x in range(0, W, 32):
        for y in range(0, H, 32):
            d.ellipse([x, y, x + 2, y + 2], fill=(60, 54, 108))
    d.rounded_rectangle([10, 10, W - 11, H - 11], radius=28, outline=(46, 38, 90), width=3)

    logo = Image.open(os.path.join(ROOT, "assets/logo.png")).convert("RGBA")
    logo.thumbnail((320, 320), Image.LANCZOS)
    halo = Image.new("RGBA", (420, 420), (0, 0, 0, 0))
    ImageDraw.Draw(halo).ellipse([0, 0, 419, 419], fill=(124, 58, 237, 90))
    halo = halo.filter(ImageFilter.GaussianBlur(60))
    img.paste(halo, (96, 110), halo)
    img.paste(logo, (146, 160), logo)

    R = W - 110
    put(d, R, 96, "مصطفى أبو محمد", ImageFont.truetype(F_BOLD, 76), INK)
    put(d, R, 210, "مطور تطبيقات أندرويد", ImageFont.truetype(F_BOLD, 40), PURPLE)
    put(d, R, 272, "أصنع تطبيقات عربية أنيقة وأدوات ذكية", ImageFont.truetype(F_MED, 30), MUTED)

    for i in range(330):
        t = i / 330
        col = tuple(int(PURPLE[j] + (BLUE[j] - PURPLE[j]) * t) for j in range(3))
        d.rounded_rectangle([R - 330 + i, 344, R - 330 + i + 1, 349], radius=1, fill=col)

    apps, rels, dls = live_numbers()
    put(d, R, 382, f"{apps} تطبيقات  ·  {rels} إصداراً  ·  {dls:,} تنزيل", ImageFont.truetype(F_BOLD, 32), INK)
    put(d, R, 444, "Kotlin · Java · Material 3 · RTL", ImageFont.truetype(F_MED, 27), MUTED)
    put(d, R, 512, "github.com/write2mustaf-cpu", ImageFont.truetype(F_MED, 26), DIM)

    out = os.path.join(ROOT, "assets/social-preview.png")
    img.save(out, optimize=True)
    print(f"social-preview.png {img.size} {os.path.getsize(out)//1024} KB")


if __name__ == "__main__":
    main()
