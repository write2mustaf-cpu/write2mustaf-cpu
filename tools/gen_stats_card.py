"""Renders assets/stats-card.png — a branded stats strip for the profile README."""
import json, os, urllib.request, datetime
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OWNER = "write2mustaf-cpu"
TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("UPAT") or ""

W, H = 1720, 500
NAVY, NAVY2 = (11, 16, 38), (26, 12, 54)
PURPLE, PURPLE2, BLUE = (124, 58, 237), (168, 85, 247), (59, 130, 246)
INK, MUTED = (248, 250, 252), (148, 163, 184)

F_BOLD = os.path.join(ROOT, "assets/fonts/Cairo-Bold.ttf")
F_MED = os.path.join(ROOT, "assets/fonts/Tajawal-Medium.ttf")


def api(path):
    h = {"Accept": "application/vnd.github+json", "User-Agent": "profile-card"}
    if TOKEN:
        h["Authorization"] = f"Bearer {TOKEN}"
    req = urllib.request.Request("https://api.github.com" + path, headers=h)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def collect():
    repos = api(f"/users/{OWNER}/repos?per_page=100&type=owner")
    downloads = releases = stars = 0
    langs = set()
    for repo in repos:
        stars += repo.get("stargazers_count", 0)
        if repo.get("language"):
            langs.add(repo["language"])
        if repo.get("fork"):
            continue
        try:
            rels = api(f"/repos/{OWNER}/{repo['name']}/releases?per_page=100")
        except Exception:
            continue
        releases += len(rels)
        for rel in rels:
            for a in rel.get("assets", []):
                downloads += a.get("download_count", 0)
    return {
        "repos": len([r for r in repos if not r.get("fork")]),
        "apps": len({r["name"] for r in repos if not r.get("fork")}),
        "downloads": downloads,
        "releases": releases,
        "stars": stars,
        "langs": len(langs),
    }


def ar(text, size, bold=True):
    return ImageFont.truetype(F_BOLD if bold else F_MED, size)


def put(d, x_right, y_top, t, font, fill):
    """Draw RTL text so its right edge sits exactly at x_right and its top at y_top."""
    b = d.textbbox((0, 0), t, font=font, direction="rtl", language="ar")
    d.text((x_right - (b[2] - b[0]) - b[0], y_top - b[1]), t, font=font,
           fill=fill, direction="rtl", language="ar")


def main():
    s = collect()

    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=tuple(int(NAVY[i] + (NAVY2[i] - NAVY[i]) * t) for i in range(3)))

    glow = Image.new("RGB", (W, H), (0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([-260, -220, 520, 340], fill=(60, 30, 130))
    gd.ellipse([W - 420, H - 260, W + 240, H + 200], fill=(30, 45, 130))
    glow = glow.filter(ImageFilter.GaussianBlur(150))
    img = Image.blend(img, Image.composite(glow, img, glow.convert("L").point(lambda v: min(255, v * 2))), 0.55)
    d = ImageDraw.Draw(img)

    for x in range(0, W, 34):
        for y in range(0, H, 34):
            d.ellipse([x, y, x + 2, y + 2], fill=(60, 55, 110))

    d.rounded_rectangle([8, 8, W - 9, H - 9], radius=26, outline=(44, 36, 86), width=3)

    PAD = 70
    put(d, W - PAD, 40, "مصطفى أبو محمد", ar("x", 56), INK)
    put(d, W - PAD, 120, "مطور تطبيقات أندرويد — أرقام تُحدَّث تلقائياً", ar("x", 27, False), PURPLE2)

    for i in range(340):
        t = i / 340
        col = tuple(int(PURPLE[j] + (BLUE[j] - PURPLE[j]) * t) for j in range(3))
        d.rounded_rectangle([W - PAD - 340 + i, 182, W - PAD - 340 + i + 1, 188], radius=1, fill=col)

    stats = [
        (f"{s['downloads']:,}", "تنزيل"),
        (str(s["releases"]), "إصداراً منشوراً"),
        (str(s["repos"]), "مستودعاً"),
        (str(s["langs"]), "لغة برمجية"),
    ]
    BLOCK, GAP = 372, 26
    for i, (num, label) in enumerate(stats):
        x_right = W - PAD - i * (BLOCK + GAP)
        put(d, x_right, 214, num, ar("x", 96), INK)
        put(d, x_right, 368, label, ar("x", 31, False), MUTED)
        if i < len(stats) - 1:
            x = x_right - BLOCK - GAP // 2
            d.rounded_rectangle([x, 232, x + 3, 398], radius=2, fill=(58, 48, 104))

    logo_path = os.path.join(ROOT, "assets/logo-320.png")
    if os.path.exists(logo_path):
        logo = Image.open(logo_path).convert("RGBA").resize((250, 250), Image.LANCZOS)
        mask = Image.new("L", (250, 250), 0)
        ImageDraw.Draw(mask).rounded_rectangle([0, 0, 249, 249], radius=40, fill=255)
        halo = Image.new("RGB", (W, H), (0, 0, 0))
        ImageDraw.Draw(halo).ellipse([PAD - 40, 105, PAD + 290, 435], fill=(70, 35, 150))
        halo = halo.filter(ImageFilter.GaussianBlur(90))
        img = Image.blend(img, Image.composite(halo, img, halo.convert("L")), 0.5)
        d = ImageDraw.Draw(img)
        img.paste(logo, (PAD, 105), mask)
        d = ImageDraw.Draw(img)

    MONTHS = ["يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو",
              "يوليو", "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر"]
    now = datetime.date.today()
    put(d, W - PAD, 434, f"آخر تحديث: {now.day} {MONTHS[now.month - 1]} {now.year}",
        ar("x", 23, False), (124, 136, 162))

    out = os.path.join(ROOT, "assets/stats-card.png")
    img.save(out, optimize=True)
    print(f"stats-card.png -> {s} | {os.path.getsize(out)//1024} KB")


if __name__ == "__main__":
    main()
