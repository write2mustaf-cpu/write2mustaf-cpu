"""Quality gate for the profile README: links, anchors, tags, local assets."""
import concurrent.futures as cf
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
README = os.path.join(ROOT, "README.md")
SKIP_HOSTS = ("img.shields.io/badge/",)  # generated on demand, checked separately
errors, notes = [], []


def read():
    with open(README, encoding="utf-8") as f:
        return f.read()


def check_local_assets(text):
    for src in re.findall(r'src="(\./[^"]+)"', text):
        path = os.path.join(ROOT, src[2:])
        if not os.path.exists(path):
            errors.append(f"missing asset: {src}")
    notes.append(f"local assets referenced: {len(set(re.findall(r'src=.(\./[^\"]+)', text)))}")


def check_tags(text):
    for tag in ("div", "table", "details", "picture"):
        diff = text.count(f"<{tag}") - text.count(f"</{tag}>")
        if diff:
            errors.append(f"unbalanced <{tag}>: {diff:+d}")


AR_PUNCT = "\u060c-\u061f\u066a-\u066d\u06d4"


def slug(heading):
    h = re.sub(r"[^\w\s\u0600-\u06ff-]", "", heading)
    h = re.sub(f"[{AR_PUNCT}]", "", h).strip().lower()
    return re.sub(r"\s+", "-", h)


def check_anchors(text):
    headings = [m.group(1) for m in re.finditer(r"^#{2,3}\s+(.+)$", text, re.M)]
    slugs = set()
    for h in headings:
        s = slug(h)
        slugs.add(s)
        slugs.add("-" + s.lstrip("-"))  # GitHub keeps a leading dash after stripping emoji
    raw = re.findall(r'href="#([^"]+)"', text) + re.findall(r'\]\(#([^)]+)\)', text)
    links = [urllib.parse.unquote(m) for m in raw]
    links = [l for l in links if l not in ("start-of-content", "readme-ov-file", "#")]
    for l in dict.fromkeys(links):
        if l.lstrip("-") not in {s.lstrip("-") for s in slugs}:
            errors.append(f"broken in-page link: #{l}")
    notes.append(f"in-page links checked: {len(set(links))}")


def fetch(u, attempts=2):
    """Network hiccups on badge hosts (komarev, shields) must not fail the build."""
    last = None
    for attempt in range(attempts):
        for method in ("HEAD", "GET"):
            try:
                req = urllib.request.Request(u, method=method, headers={"User-Agent": "readme-check"})
                with urllib.request.urlopen(req, timeout=25) as r:
                    return u, r.status
            except urllib.error.HTTPError as e:
                last = e.code
            except Exception as e:  # network flake, DNS, timeout
                last = type(e).__name__
        if attempt + 1 < attempts:
            time.sleep(3)
    return u, last


def check_links(text):
    urls = {u.rstrip(".,،)") for u in re.findall(r'https?://[^\s"\)\]<]+', text)}
    urls = {u for u in urls if not any(h in u for h in SKIP_HOSTS)}
    unreachable = 0
    with cf.ThreadPoolExecutor(max_workers=12) as ex:
        for u, st in ex.map(fetch, sorted(urls)):
            if isinstance(st, int) and st < 400:
                continue
            if isinstance(st, int):  # real HTTP answer -> genuinely broken
                errors.append(f"dead link ({st}): {u}")
            else:  # DNS/timeout on this runner is not proof of a dead link
                unreachable += 1
    notes.append(f"external links checked: {len(urls)}")
    if unreachable:
        notes.append(f"unverified (network error, retried): {unreachable}")


AR_RULES = [
    (re.compile(r"\u060C(?=\S)"), "Arabic comma without a following space"),
    (re.compile(r"\s[\u060C\u061F]"), "space before an Arabic comma/question mark"),
    (re.compile(r"[\u0600-\u06FF]\s*\?"), "Latin '?' after Arabic text"),
    (re.compile(r"[\u0600-\u06FF]\s*,"), "Latin ',' after Arabic text"),
]


def check_arabic(text):
    clean = re.sub(r"```.*?```", "", text, flags=re.S)
    clean = re.sub(r"<[^>]+>", "", clean)
    clean = re.sub(r"https?://\S+", "", clean)
    hits = 0
    for i, line in enumerate(clean.split("\n"), 1):
        for rx, msg in AR_RULES:
            if rx.search(line):
                errors.append(f"Arabic typography (line ~{i}): {msg} — {line.strip()[:60]}")
                hits += 1
    notes.append(f"Arabic typography: {hits} issue(s)")


def main():
    text = read()
    check_tags(text)
    check_local_assets(text)
    check_anchors(text)
    check_links(text)
    check_arabic(text)

    for n in notes:
        print("·", n)
    if errors:
        print(f"\n✗ {len(errors)} problem(s):")
        for e in errors:
            print("  -", e)
        sys.exit(1)
    print("\n✓ README is healthy")


if __name__ == "__main__":
    main()
