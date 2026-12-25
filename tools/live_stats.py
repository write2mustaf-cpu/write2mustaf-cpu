"""Single source of truth for the profile numbers (GitHub API + on-disk cache)."""
import json
import os
import time
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OWNER = "write2mustaf-cpu"
APPS = ["Sketchware-IA", "tahweel-pro", "ultragit-uploader", "tempmail-pro",
        "ControlPhone", "app-modifier", "injector-pro", "CodeAssist"]
CACHE = os.path.join(ROOT, "tools/live_stats.json")
TOKEN = os.environ.get("GITHUB_TOKEN", "")


def _api(path, attempts=4):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "profile-stats"}
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    for i in range(attempts):
        try:
            req = urllib.request.Request("https://api.github.com" + path, headers=headers)
            with urllib.request.urlopen(req, timeout=45) as r:
                return json.load(r)
        except urllib.error.HTTPError as exc:
            if exc.code < 500 or i == attempts - 1:
                raise
        except Exception:
            if i == attempts - 1:
                raise
        time.sleep(2 ** i)


def fetch():
    per_app, langs = {}, set()
    for app in APPS:
        releases = _api(f"/repos/{OWNER}/{app}/releases?per_page=100")
        per_app[app] = {
            "releases": len(releases),
            "downloads": sum(a["download_count"] for r in releases for a in r["assets"]),
        }
        langs |= set(_api(f"/repos/{OWNER}/{app}/languages").keys())
    data = {
        "apps": len(APPS),
        "releases": sum(v["releases"] for v in per_app.values()),
        "downloads": sum(v["downloads"] for v in per_app.values()),
        "repos": _api(f"/users/{OWNER}")["public_repos"],
        "languages": len(langs),
        "per_app": per_app,
    }
    with open(CACHE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1, sort_keys=True)
    return data


def load():
    try:
        return fetch()
    except Exception as exc:  # offline / rate-limited: keep the last good numbers
        print(f"live stats unavailable ({exc}); using cache")
        with open(CACHE, encoding="utf-8") as f:
            return json.load(f)


if __name__ == "__main__":
    d = load()
    print(f"{d['apps']} apps · {d['releases']} releases · {d['downloads']:,} downloads "
          f"· {d['repos']} repos · {d['languages']} languages")
