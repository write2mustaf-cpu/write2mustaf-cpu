"""Renders assets/latest-card.png — the four most recent releases across repos."""
import json, os, urllib.request, datetime
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OWNER = "write2mustaf-cpu"
TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("UPAT") or ""

W, H = 1720, 400
NAVY, NAVY2 = (11, 16, 38), (24, 12, 52)
PURPLE, BLUE = (168, 85, 247), (59, 130, 246)
INK, MUTED, DIM = (248, 250, 252), (148, 163, 184), (110, 122, 150)
F_BOLD = os.path.join(ROOT, "assets/fonts/Cairo-Bold.ttf")
F_MED = os.path.join(ROOT, "assets/fonts/Tajawal-Medium.ttf")

MONTHS = ["يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو",
          "يوليو", "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر"]


def api(path):
    h = {"Accept": "application/vnd.github+json", "User-Agent": "profile-card"}
    if TOKEN:
        h["Authorization"] = f"Bearer {TOKEN}"
    req = urllib.request.Request("https://api.github.com" + path, headers=h)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def when(iso):
    d = datetime.datetime.fromisoformat(iso.replace("Z", "+00:00")).date()
    days = (datetime.date.today() - d).days
    if days <= 0:
        return "اليوم"
    if days == 1:
        return "أمس"
    if days < 14:
        return f"قبل {days} أيام"
    if days < 60:
        return f"قبل {days // 7} أسابيع"
    return f"{d.day} {MONTHS[d.month - 1]} {d.year}"


APPS = ["Sketchware-IA", "tahweel-pro", "ultragit-uploader", "tempmail-pro",
        "ControlPhone", "app-modifier", "injector-pro", "CodeAssist"]


def collect(limit=4):
    rows = []
    for repo in api(f"/users/{OWNER}/repos?per_page=100&type=owner"):
        if repo.get("fork") or repo["name"] not in APPS:   # apps only, not the profile repo
            continue
        try:
            rels = api(f"/repos/{OWNER}/{repo['name']}/releases?per_page=5")
        except Exception:
            continue
        rels = [r for r in rels if not r.get("draft")]
        if not rels:            # one row per project: its newest release
            continue
        rel = max(rels, key=lambda r: r.get("published_at") or "")
        rows.append({
            "repo": repo["name"],
            "tag": rel.get("tag_name") or "",
            "at": rel.get("published_at") or rel.get("created_at"),
            "dl": sum(a.get("download_count", 0) for a in rel.get("assets", [])),
        })
    rows.sort(key=lambda r: r["at"] or "", reverse=True)
    return rows[:limit]


def put(d, x_right, y_top, t, font, fill):
    b = d.textbbox((0, 0), t, font=font, direction="rtl", language="ar")
    d.text((x_right - (b[2] - b[0]) - b[0], y_top - b[1]), t, font=font,
           fill=fill, direction="rtl", language="ar")


def main():
    rows = collect()
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=tuple(int(NAVY[i] + (NAVY2[i] - NAVY[i]) * t) for i in range(3)))

    glow = Image.new("RGB", (W, H), (0, 0, 0))
    ImageDraw.Draw(glow).ellipse([W - 620, -240, W + 200, 300], fill=(55, 25, 120))
    glow = glow.filter(ImageFilter.GaussianBlur(140))
    img = Image.blend(img, Image.composite(glow, img, glow.convert("L")), 0.5)
    d = ImageDraw.Draw(img)

    for x in range(0, W, 34):
        for y in range(0, H, 34):
            d.ellipse([x, y, x + 2, y + 2], fill=(58, 52, 105))
    d.rounded_rectangle([8, 8, W - 9, H - 9], radius=26, outline=(44, 36, 86), width=3)

    PAD = 70
    put(d, W - PAD, 34, "آخر الإصدارات", ImageFont.truetype(F_BOLD, 44), INK)
    put(d, W - PAD, 96, "أحدث ما نُشر على GitHub", ImageFont.truetype(F_MED, 25), PURPLE)

    for i in range(300):
        t = i / 300
        col = tuple(int(PURPLE[j] + (BLUE[j] - PURPLE[j]) * t) for j in range(3))
        d.rounded_rectangle([W - PAD - 300 + i, 140, W - PAD - 300 + i + 1, 145], radius=1, fill=col)

    BLOCK, GAP = 386, 26
    for i, r in enumerate(rows):
        x_right = W - PAD - i * (BLOCK + GAP)
        put(d, x_right, 176, r["repo"], ImageFont.truetype(F_BOLD, 34), INK)
        put(d, x_right, 228, r["tag"][:26], ImageFont.truetype(F_MED, 26), PURPLE)
        put(d, x_right, 280, when(r["at"]), ImageFont.truetype(F_MED, 24), MUTED)
        put(d, x_right, 318, f"{r['dl']} تنزيلاً", ImageFont.truetype(F_MED, 22), DIM)
        if i < len(rows) - 1:
            x = x_right - BLOCK - GAP // 2
            d.rounded_rectangle([x, 190, x + 3, 348], radius=2, fill=(58, 48, 104))

    out = os.path.join(ROOT, "assets/latest-card.png")
    img.save(out, optimize=True)
    print(f"latest-card.png -> {[r['repo'] + ' ' + r['tag'] for r in rows]} | {os.path.getsize(out)//1024} KB")


if __name__ == "__main__":
    main()
