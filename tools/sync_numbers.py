"""Rewrite the numbers in README.md from live_stats so prose and badges never drift."""
import re
import sys

from live_stats import load as load_stats

README = "README.md"


def main():
    s = load_stats()
    text = open(README, encoding="utf-8").read()
    subs = [
        (r"[\d,]+ تنزيلاً?", f"{s['downloads']:,} تنزيلاً"),
        (r"\b\d+ إصداراً?", f"{s['releases']} إصداراً"),
        (r"[\d,]+_DOWNLOADS", f"{s['downloads']:,}_DOWNLOADS"),
        (r"[\d,]+ downloads", f"{s['downloads']:,} downloads"),
        (r"\b\d+ releases", f"{s['releases']} releases"),
        (r"\b\d+ مستودعات", f"{s['repos']} مستودعات"),
    ]
    changed = 0
    for pattern, repl in subs:
        text, n = re.subn(pattern, repl, text)
        changed += n
    open(README, "w", encoding="utf-8").write(text)

    page = open("index.html", encoding="utf-8").read()
    page = re.sub(r"<b>[\d,]+</b><span>تنزيلاً حتى الآن</span>",
                  f"<b>{s['downloads']:,}</b><span>تنزيلاً حتى الآن</span>", page)
    page = re.sub(r"<b>\d+</b><span>تطبيقات منشورة</span>",
                  f"<b>{s['apps']}</b><span>تطبيقات منشورة</span>", page)
    page = re.sub(r"\d+ إصداراً · [\d,]+ تنزيلاً",
                  f"{s['releases']} إصداراً · {s['downloads']:,} تنزيلاً", page)
    open("index.html", "w", encoding="utf-8").write(page)
    print(f"README numbers synced: {changed} replacements "
          f"({s['apps']} apps · {s['releases']} releases · {s['downloads']:,} downloads · "
          f"{s['repos']} repos)")


if __name__ == "__main__":
    sys.path.insert(0, "tools")
    main()
