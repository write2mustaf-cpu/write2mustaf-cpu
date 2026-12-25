"""assets/projects-card.png — the 8 apps as a visual grid with live GitHub numbers."""
import json
import os
import sys
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from live_stats import load as load_stats
from cardlib import (BLUE, INK, MUTED, PURPLE, VIOLET, canvas, card, chip, font, header, rtl,
                     save)

REPOS = ["app-modifier", "injector-pro", "tempmail-pro", "tahweel-pro",
         "ultragit-uploader", "ControlPhone", "Sketchware-IA", "CodeAssist"]
ACCENTS = [PURPLE, VIOLET, BLUE, (34, 197, 94), (245, 158, 11), (236, 72, 153), (20, 184, 166), (239, 68, 68)]
TOKEN = os.environ.get("GITHUB_TOKEN", "")


def api(url):
    headers = {"User-Agent": "projects-card", "Accept": "application/vnd.github+json"}
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as r:
        return json.load(r)


CACHED = {}


def stats(repo):
    base = f"https://api.github.com/repos/write2mustaf-cpu/{repo}"
    fallback = CACHED.get(repo, {"downloads": 0})
    try:
        releases = api(f"{base}/releases?per_page=100")
        downloads = sum(a.get("download_count", 0) for r in releases for a in r.get("assets", []))
        tag = releases[0]["tag_name"] if releases else "-"
        version = tag if tag.startswith("v") and len(tag) <= 12 else "CI"
        language = api(base).get("language") or "Android"
    except Exception as exc:
        print(f"{repo}: API failed ({exc}); using cached numbers")
        downloads, version, language = fallback["downloads"], fallback.get("version", "CI"), \
            fallback.get("language", "Android")
    return {"name": repo, "downloads": downloads, "version": version, "language": language}


def main():
    global CACHED
    live = load_stats()["per_app"]
    CACHED = {name: {"downloads": v["downloads"]} for name, v in live.items()}
    data = sorted((stats(r) for r in REPOS), key=lambda x: -x["downloads"])
    W, H = 1200, 640
    img, d = canvas(W, H)
    header(d, W, "المشاريع", "ثمانية تطبيقات — أرقام حقيقية من GitHub")

    tw, th, gx, gy = 560, 116, 26, 16
    x0 = (W - (tw * 2 + gx)) / 2
    for i, app in enumerate(data):
        col, row = i % 2, i // 2
        x = x0 + (1 - col) * (tw + gx)  # RTL: most downloaded on the right
        y = 112 + row * (th + gy)
        accent = ACCENTS[i % len(ACCENTS)]
        card(d, (x, y, x + tw, y + th), accent, radius=16)

        cx, cy = x + tw - 52, y + th / 2
        d.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], fill=(38, 33, 74), outline=accent, width=2)
        d.text((cx - 9, cy - 17), app["name"][0].upper(), font=font(30), fill=INK)

        rtl(d, x + tw - 100, y + 22, app["name"], font(26), INK)

        rx = x + tw - 100
        for label in (f'{app["downloads"]:,} تنزيل', app["version"], app["language"]):
            w = chip(d, rx, y + 62, label, accent, h=32, pad=13, size=17)
            rx -= w + 8

    save(img, "projects-card.png")


if __name__ == "__main__":
    main()
