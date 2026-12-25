"""Generates downloads.html from the latest GitHub release of every featured project."""
import json, os, sys, urllib.request, html, datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from live_stats import load as load_stats

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OWNER = "write2mustaf-cpu"
TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("UPAT") or ""

REPOS = [
    ("injector-pro", "💉", "حاقن برو — استوديو الحقن المحلي"),
    ("tempmail-pro", "📧", "بريد مؤقت برو"),
    ("app-modifier", "📦", "معدّل التطبيقات"),
    ("tahweel-pro", "💳", "تحويل برو"),
    ("ultragit-uploader", "⬆️", "UltraGit Uploader"),
    ("ControlPhone", "🎛️", "ControlPhone"),
    ("Sketchware-IA", "🧩", "Sketchware IA"),
    ("CodeAssist", "🛠️", "CodeAssist"),
]

SKIP = ("sha256", "sha256sums", "build-info", "metadata", ".json", ".txt", ".sig", ".sha")
PLATFORM = [
    ((".apk",), "أندرويد", "🤖"),
    ((".exe", ".msi"), "ويندوز", "🪟"),
    ((".deb", ".rpm", ".appimage", ".tar.gz"), "لينكس", "🐧"),
    ((".zip",), "حزمة", "📁"),
]


def api(path):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "profile-site"}
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    req = urllib.request.Request("https://api.github.com" + path, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def human(n):
    for unit in ("B", "KB", "MB", "GB"):
        if n < 1024 or unit == "GB":
            return f"{n:.0f} {unit}" if unit == "B" else f"{n:.1f} {unit}"
        n /= 1024


def platform_of(name):
    low = name.lower()
    for exts, label, icon in PLATFORM:
        if any(low.endswith(e) for e in exts):
            return label, icon
    return "ملف", "📄"


rows, total_dl, apps = [], 0, 0
grand_total = load_stats()["downloads"]
for slug, emoji, title in REPOS:
    try:
        rel = api(f"/repos/{OWNER}/{slug}/releases/latest")
    except Exception:
        continue
    if not rel or rel.get("message"):
        continue
    assets = [a for a in rel.get("assets", []) if not any(s in a["name"].lower() for s in SKIP)]
    def rank(a):
        low = a["name"].lower()
        pri = 0 if low.endswith(".apk") else 1 if low.endswith((".exe", ".msi")) else 2
        debug = 1 if "debug" in low else 0
        return (pri, debug, -a["size"])

    assets.sort(key=rank)
    if not assets:
        continue
    apps += 1
    dl = sum(a["download_count"] for a in rel.get("assets", []))
    total_dl += dl
    date = (rel.get("published_at") or "")[:10]

    items = []
    for a in assets[:3]:
        label, icon = platform_of(a["name"])
        items.append(
            f'<li><a href="{a["browser_download_url"]}" title="{html.escape(a["name"])}">'
            f'<span>{html.escape(a["name"])}</span>'
            f'<small>{icon} {label} · {human(a["size"])} · {a["download_count"]} تنزيل</small></a></li>'
        )

    rows.append(f'''  <article class="app">
    <div class="app-top">
      <span class="emoji">{emoji}</span>
      <div>
        <h3>{html.escape(title)}</h3>
        <small class="ver">{html.escape(rel["tag_name"])} · {date} · {dl} تنزيل</small>
      </div>
    </div>
    <ul class="files">
{chr(10).join("      " + i for i in items)}
    </ul>
    <a class="more" href="https://github.com/{OWNER}/{slug}/releases">كل الإصدارات ←</a>
  </article>''')

today = datetime.date.today().isoformat()

page = f'''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>التنزيلات — مصطفى أبو محمد</title>
<meta name="description" content="أحدث إصدارات تطبيقات مصطفى أبو محمد: أندرويد وويندوز ولينكس، بروابط مباشرة وأحجام الملفات." />
<meta property="og:title" content="التنزيلات — مصطفى أبو محمد" />
<meta property="og:description" content="أحدث إصدارات التطبيقات بروابط مباشرة." />
<meta property="og:image" content="https://write2mustaf-cpu.github.io/write2mustaf-cpu/assets/og.png" />
<meta property="og:url" content="https://write2mustaf-cpu.github.io/write2mustaf-cpu/downloads.html" />
<meta name="twitter:card" content="summary_large_image" />
<link rel="icon" href="./assets/logo-64.png" />
<link rel="stylesheet" href="./assets/site.css" />
<style>
  .bar{{display:flex; align-items:center; gap:14px; padding:22px 0; flex-wrap:wrap}}
  .bar a.back{{color:var(--muted); font-size:14px}}
  .bar a.back:hover{{color:var(--purple-3)}}
  .stats{{display:grid; grid-template-columns:repeat(auto-fit,minmax(160px,1fr)); gap:14px; margin:26px 0 0}}
  .stat{{padding:18px; border-radius:16px; border:1px solid var(--line); background:rgba(255,255,255,.04); text-align:center}}
  [data-theme="light"] .stat{{background:#fff}}
  .stat b{{display:block; font-size:28px; color:var(--purple-3)}}
  [data-theme="light"] .stat b{{color:#6D28D9}}
  .stat small{{color:var(--muted); font-size:13px}}
  .apps{{display:grid; grid-template-columns:repeat(auto-fill,minmax(320px,1fr)); gap:18px; margin:26px 0 0; padding:0; list-style:none}}
  .app{{border:1px solid var(--line); border-radius:18px; padding:18px; background:rgba(255,255,255,.03); display:flex; flex-direction:column; gap:14px}}
  [data-theme="light"] .app{{background:#fff}}
  .app-top{{display:flex; align-items:center; gap:12px}}
  .app-top .emoji{{font-size:26px}}
  .app-top h3{{margin:0; font-size:18px}}
  .ver{{color:var(--muted); font-size:12px; direction:ltr; display:block; text-align:right}}
  .files{{list-style:none; padding:0; margin:0; display:grid; gap:8px}}
  .files a{{display:flex; flex-direction:column; gap:2px; padding:10px 12px; border-radius:12px;
    border:1px solid var(--line); background:rgba(124,58,237,.10); font-size:13px; color:inherit}}
  .files a:hover{{border-color:var(--purple-2); background:rgba(124,58,237,.20)}}
  .files span{{direction:ltr; text-align:right; font-family:ui-monospace,monospace; font-size:12px;
    white-space:nowrap; overflow:hidden; text-overflow:ellipsis}}
  .files small{{color:var(--muted); font-size:11px}}
  .more{{font-size:13px; color:var(--purple-3); font-weight:700}}
  [data-theme="light"] .more{{color:#6D28D9}}
</style>
</head>
<body>
<header>
  <div class="wrap bar">
    <a class="brand" href="./index.html"><picture>
      <source srcset="./assets/logo-64.webp" type="image/webp" />
      <img src="./assets/logo-64.png" width="64" height="64" alt="الشعار" decoding="async" />
    </picture> مصطفى أبو محمد</a>
    <a class="back" href="./index.html">← الرئيسية</a>
    <div class="hdr-actions">
      <button id="themeToggle" class="ico-btn" type="button" aria-label="تبديل المظهر" aria-pressed="false" title="تبديل المظهر">🌙</button>
    </div>
  </div>
</header>

<main class="wrap">
  <div class="kicker">⬇️ التنزيلات</div>
  <h1 style="margin:6px 0 10px; font-size:clamp(28px,5vw,42px)">أحدث الإصدارات</h1>
  <p class="lead" style="margin:0; max-width:70ch">روابط مباشرة لأحدث إصدار من كل تطبيق، بأحجام الملفات وعدد التنزيلات — محدَّثة تلقائياً من GitHub.</p>

  <div class="stats">
    <div class="stat"><b>{apps}</b><small>تطبيقاً متاحاً</small></div>
    <div class="stat"><b>{grand_total:,}</b><small>تنزيلاً إجمالاً</small></div>
    <div class="stat"><b>3</b><small>منصات: أندرويد · ويندوز · لينكس</small></div>
  </div>

  <ul class="apps">
{chr(10).join(rows)}
  </ul>

  <p style="margin-top:24px; color:var(--muted); font-size:13px">آخر تحديث للبيانات: {today} — تُحدَّث هذه الصفحة تلقائياً كل أسبوع.</p>
</main>

<footer>
  <div class="wrap">مصطفى أبو محمد · مطور تطبيقات — <a href="./index.html">الصفحة الرئيسية</a> · <a href="./brand.html">حزمة الهوية</a></div>
</footer>

<script>
  (function () {{
    var root = document.documentElement, btn = document.getElementById('themeToggle'), K = 'w2m-theme';
    function apply(t) {{
      root.setAttribute('data-theme', t);
      var dark = t !== 'light';
      btn.textContent = dark ? '🌙' : '☀️';
      btn.setAttribute('aria-pressed', String(!dark));
    }}
    apply(localStorage.getItem(K) || (window.matchMedia('(prefers-color-scheme: light)').matches ? 'light' : 'dark'));
    btn.addEventListener('click', function () {{
      var n = root.getAttribute('data-theme') === 'light' ? 'dark' : 'light';
      localStorage.setItem(K, n); apply(n);
    }});
  }})();
</script>
</body>
</html>
'''

open(os.path.join(ROOT, "downloads.html"), "w", encoding="utf-8").write(page)
print(f"downloads.html written: {apps} apps, {grand_total:,} downloads total")
