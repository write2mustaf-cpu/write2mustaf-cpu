"""Fills the README screenshot gallery from each repo's own README (verified live)."""
import html
import os
import re
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OWNER = "write2mustaf-cpu"
APPS = ["Sketchware-IA", "ControlPhone", "tahweel-pro", "ultragit-uploader",
        "tempmail-pro", "injector-pro", "CodeAssist", "app-modifier"]
SKIP = ("shields", "badge", "/actions/", "user-images", "camo.", ".svg", "github.com/", "logo")
START, END = "<!-- gallery:start -->", "<!-- gallery:end -->"
TOKEN = os.environ.get("GITHUB_TOKEN", "")


def get(url, accept="application/vnd.github+json"):
    headers = {"User-Agent": "profile-gallery", "Accept": accept}
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=40) as r:
        return r.read().decode("utf-8", "replace"), r.headers


def readme(slug):
    try:
        return get(f"https://api.github.com/repos/{OWNER}/{slug}/readme",
                   "application/vnd.github.raw")[0]
    except Exception:
        return ""


def pick(slug, md):
    cands = re.findall(r"!\[[^\]]*\]\(([^)\s]+)", md)
    cands += re.findall(r"<img[^>]+src=\"([^\"]+)\"", md)
    for path in cands:
        path = path.strip().strip("'\"")
        if not path or path.startswith(("http", "//", "data:")):
            continue
        if any(bad in path.lower() for bad in SKIP):
            continue
        url = f"https://raw.githubusercontent.com/{OWNER}/{slug}/HEAD/{path.lstrip('./')}"
        try:
            _, h = get(url, "image/*")
            size = int(h.get("Content-Length") or 0)
            if h.get("Content-Type", "").startswith("image/") and 20_000 <= size <= 400 * 1024:
                return url
        except Exception:
            continue
    return ""


def main():
    cells = []
    for slug in APPS:
        url = pick(slug, readme(slug))
        if not url:
            print(f"{slug}: no usable image")
            continue
        cells.append((slug, url))
        print(f"{slug}: {url.rsplit('/', 1)[-1]}")
    rows = []
    for i in range(0, len(cells), 2):
        pair = cells[i:i + 2]
        tds = "".join(
            f'<td align="center" width="50%"><a href="https://github.com/{OWNER}/{s}">'
            f'<img src="{u}" width="440" alt="{html.escape(s)}"></a>'
            f'<br><sub><b>{html.escape(s)}</b></sub></td>' for s, u in pair)
        rows.append(f"<tr>{tds}</tr>")
    table = "<table>\n" + "\n".join(rows) + "\n</table>"
    readme_path = os.path.join(ROOT, "README.md")
    text = open(readme_path, encoding="utf-8").read()
    if START not in text or END not in text:
        raise SystemExit("gallery markers missing from README.md")
    text = re.sub(re.escape(START) + r".*?" + re.escape(END),
                  f"{START}\n{table}\n{END}", text, flags=re.S)
    open(readme_path, "w", encoding="utf-8").write(text)
    print(f"gallery: {len(cells)} screenshots")


if __name__ == "__main__":
    main()
