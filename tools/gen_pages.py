import json
import time, re, html, urllib.request, os, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
API = "https://api.github.com"
OWNER = "write2mustaf-cpu"
TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("UPAT") or ""

REPOS = [
    ("app-modifier", "📦", "Android · Java/Kotlin", "أداة استنساخ وإعادة بناء وتوقيع تطبيقات أندرويد على الجهاز."),
    ("injector-pro", "💉", "Android · Kotlin", "استوديو حقن أدوات داخل تطبيق تملكه، ثم إعادة البناء والتوقيع."),
    ("tempmail-pro", "📧", "Kotlin · Material 3", "بريد مؤقت عربي بلا إعلانات ولا متتبّعات."),
    ("tahweel-pro", "💳", "Android · Arabic UI", "تحويل الرصيد والوحدات والفواتير والكاش لشبكتي MTN وسيريتل."),
    ("ultragit-uploader", "⬆️", "Kotlin · REST", "رفع الأرشيفات الكبيرة إلى GitHub Releases مع استكمال حقيقي."),
    ("ControlPhone", "🎛️", "C# · ADB", "مركز تحكم لأجهزة أندرويد متعددة: شاشة حية وتحكم جماعي."),
    ("Sketchware-IA", "🧩", "Java · IDE", "استوديو بناء تطبيقات على الهاتف ببلوكات مرئية ومساعد AI."),
    ("CodeAssist", "🛠️", "Kotlin · IDE", "بيئة تطوير متكاملة لبناء تطبيقات أندرويد على أندرويد."),
]


def api(path, raw=False):
    headers = {
        "Accept": "application/vnd.github.raw" if raw else "application/vnd.github+json",
        "User-Agent": "profile-site",
    }
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    last = None
    for attempt in range(4):
        try:
            req = urllib.request.Request(API + path, headers=headers)
            with urllib.request.urlopen(req, timeout=45) as r:
                data = r.read()
            return data.decode("utf-8", "replace") if raw else json.loads(data)
        except Exception as exc:
            last = exc
            if attempt == 3:
                raise
            time.sleep(2 ** attempt)
    raise last


def clean(t):
    t = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", t)
    t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"\1", t)
    t = re.sub(r"<[^>]+>", "", t)
    t = t.replace("**", "").replace("__", "").replace("`", "")
    t = re.sub(r"\s+", " ", t).strip(" -–—•\t")
    return html.escape(t)


JUNK_ITEM = re.compile(
    r"(test|fixture|assert|junit|gradle|workflow|\bci\b|screenshot|licen[cs]e|"
    r"اختبار|الاختبار|اختبارات|ترخيص|لقطة شاشة|لقطات|\bCI\b|"
    r"^(الموقع|أحدث إصدار|التنزيل|المصدر)\s*:)", re.I)

JUNK_TITLE = re.compile(
    r"(دعم|مساهم|contribut|licen[cs]e|ترخيص|اختبار|test|build|بناء|تثبيت|install|"
    r"usage|استخدام|download|تنزيل|تحميل|faq|أسئلة|لقطات|screenshot|معمارية|architecture|"
    r"محتويات|فهرس|contents|roadmap|حقوق|copyright|دعم وتواصل|security|أمان)", re.I)

FEATURE_TITLE = re.compile(r"(مميز|مزايا|features|highlights|what'?s new|ما يفعله|ماذا يفعل)", re.I)
INTRO_TITLE = re.compile(r"(نبذة|مقدمة|introduction|about|overview|نظرة)", re.I)


def bullets(block):
    lines, out, i = block.splitlines(), [], 0
    while i < len(lines):
        m = re.match(r"^\s{0,3}(?:[-*+]\s+|\d+\.\s+)(.+)$", lines[i])
        if not m:
            i += 1
            continue
        buf, j = [m.group(1)], i + 1
        while j < len(lines):
            nxt = lines[j]
            if not nxt.strip() or re.match(r"^\s{0,3}(?:[-*+]\s+|\d+\.\s+|#|>|\|)", nxt):
                break
            buf.append(nxt.strip())
            j += 1
        i = j
        out.append(" ".join(buf))
    return out


CODEY = re.compile(r"[\w\-]+\.(kt|java|xml|gradle|json|md|png|apk)\b|\(\)|→|=>|\bres/|\bui/")
META = re.compile(r"^(الحزمة|الإصدار|أندرويد|Package|Version|Android)\s*[/:]", re.I)


def tidy(items, limit=6):
    out = []
    for raw in items:
        txt = clean(raw)
        if len(txt) < 18 or JUNK_ITEM.search(txt) or CODEY.search(txt) or META.search(txt):
            continue
        if txt.lower().startswith(("http", "build", "download")):
            continue
        if len(txt) > 165:
            txt = txt[:162].rsplit(" ", 1)[0].rstrip(" ,،.;:") + "…"
        if txt not in out:
            out.append(txt)
        if len(out) >= limit:
            break
    return out


def features(md, limit=6):
    lines = md.splitlines()
    heads = [(i, len(m.group(1)), m.group(2).strip())
             for i, line in enumerate(lines)
             for m in [re.match(r"^\s{0,3}(#{1,6})\s+(.*)$", line)] if m]

    candidates = []
    for idx, (pos, level, title) in enumerate(heads):
        if JUNK_TITLE.search(title):
            continue
        end = len(lines)
        for pos2, level2, _ in heads[idx + 1:]:
            if level2 <= level:
                end = pos2
                break
        score = 3 if FEATURE_TITLE.search(title) else (2 if INTRO_TITLE.search(title) else 1)
        candidates.append((score, pos, lines[pos + 1:end]))

    if not heads:
        return tidy(bullets(md), limit)

    for score, pos, block in sorted(candidates, key=lambda c: (-c[0], c[1])):
        items = tidy(bullets("\n".join(block)), limit)
        if len(items) >= 3:
            return items

    for score, pos, block in sorted(candidates, key=lambda c: (-c[0], c[1])):
        items = tidy(bullets("\n".join(block)), limit)
        if items:
            return items
    return tidy(bullets(md), limit)


CURATED = {
    "app-modifier": [
        "استنساخ أي تطبيق مثبّت على الجهاز، ثم إعادة تسميته وتغيير حزمته.",
        "إعادة توقيع الحزمة الناتجة لتثبيتها بجانب التطبيق الأصلي.",
        "إضافة شاشة بداية وأكواد تنشيط لحماية تطبيقك من النسخ.",
        "يعمل كلياً على الهاتف دون الحاجة إلى حاسوب أو استوديو.",
    ],
    "injector-pro": [
        "حقن دايلوك أو زر عائم داخل تطبيق تملكه، ثم إعادة البناء والتوقيع.",
        "ستة محرّكات مستقلة داخل الاستوديو لإدارة الحقن والتقوية والقفل.",
        "واجهة بأربع لغات مع دعم RTL كامل للنصوص والاتجاهات.",
        "التحقق من الحزمة الناتجة وتثبيتها مباشرة من التطبيق.",
    ],
    "tempmail-pro": [
        "عناوين بريد مؤقتة تُسلَّم فوراً على نطاق نظيف.",
        "لا إعلانات ولا تحليلات ولا متتبّعات، وأذونات في الحد الأدنى.",
        "حفظ مشفّر على الجهاز عبر Android Keystore.",
        "واجهة عربية أولاً بتصميم Material 3.",
    ],
    "tahweel-pro": [
        "تحويل وحدات وباقات لشبكتي MTN وسيريتل مع قوائم أسعار قابلة للتحديث.",
        "تحويل رصيد مباشر، أو باسم شخص آخر، أو تسجيل العملية فقط.",
        "خيار «بالدين» لمتابعة الرصيد المستحق على العميل.",
        "واجهة عربية كاملة مناسبة للاستخدام اليومي في نقاط البيع.",
    ],
    "ultragit-uploader": [
        "رفع الأرشيفات الكبيرة (ZIP / 7z / APK / ISO) إلى GitHub Releases.",
        "استكمال حقيقي بعد انقطاع الشبكة دون إعادة الرفع من البداية.",
        "رفع مجزّأ متوازٍ مع إعادة محاولة تلقائية واحترام حدود الـ API.",
        "التحقق من سلامة الملف عبر SHA-256 قبل النشر وبعده.",
    ],
    "ControlPhone": [
        "شاشة حية لكل هاتف في شبكة قابلة للتحجيم.",
        "تحكم جماعي متزامن في عدة أجهزة في آن واحد.",
        "عرض مكبّر عالي الدقة للجهاز الذي تعمل عليه.",
        "أدوات ADB مدمجة، مبنية على scrcpy، وبلا إعلانات.",
    ],
    "Sketchware-IA": [
        "بناء تطبيقات أندرويد على الهاتف ببلوكات مرئية.",
        "كتابة Java / Kotlin داخل محرّر مدمج مع مساعد AI.",
        "محرك ألعاب 2D مدمج لصناعة الألعاب البسيطة.",
        "إنتاج APK موقّع جاهز للتثبيت دون حاسوب.",
    ],
    "CodeAssist": [
        "تحرير Kotlin وJava مع إكمال تلقائي وإصلاحات سريعة.",
        "إكمال وتحقق XML للتخطيطات والمانيفست وملفات الموارد.",
        "معاينة Compose وXML مباشرة بجانب الكود أثناء الكتابة.",
        "مشاريع متعددة الوحدات مع بناء وتوقيع APK على الجهاز.",
    ],
}


SHOT_SKIP = ("shields", "badge", "/actions/", "badge.svg", "raw.githubusercontent", "user-images",
             "camo.", ".svg", "github.com/")


def screenshot(slug, readme):
    """First real image inside the repo README, only if it actually loads."""
    cands = re.findall(r"!\[[^\]]*\]\(([^)\s]+)", readme)
    cands += re.findall(r"<img[^>]+src=\"([^\"]+)\"", readme)
    for path in cands:
        path = path.strip().strip('"').strip("'")
        if not path or path.startswith(("http", "//", "data:")):
            continue
        if any(bad in path.lower() for bad in SHOT_SKIP):
            continue
        url = f"https://raw.githubusercontent.com/{OWNER}/{slug}/HEAD/{path.lstrip('./')}"
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "profile-site"})
            with urllib.request.urlopen(req, timeout=25) as r:
                size = int(r.headers.get("Content-Length") or 0)
                if (r.status == 200 and r.headers.get("Content-Type", "").startswith("image/")
                        and 0 < size <= 400 * 1024):
                    return url
        except Exception:
            continue
    return ""


TMPL = """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{name} — مصطفى أبو محمد</title>
<meta name="description" content="{desc_plain}" />
<meta property="og:title" content="{name} — مصطفى أبو محمد" />
<meta property="og:description" content="{desc_plain}" />
<meta property="og:image" content="https://write2mustaf-cpu.github.io/write2mustaf-cpu/assets/social/{slug}.png" />
<meta property="og:url" content="https://write2mustaf-cpu.github.io/write2mustaf-cpu/p/{slug}.html" />
<meta name="twitter:card" content="summary_large_image" />
<link rel="icon" href="../assets/logo-64.png" />
<link rel="stylesheet" href="../assets/site.css" />
{jsonld}
<style>
  .top{{display:flex; align-items:center; gap:14px; padding:22px 0}}
  .top a.back{{color:var(--muted); font-size:14px}}
  .top a.back:hover{{color:var(--purple-3)}}
  .head{{padding:28px 0 8px; display:flex; align-items:center; gap:18px; flex-wrap:wrap}}
  .head img{{width:64px; height:64px; border-radius:16px}}
  .head h1{{margin:0; font-size:clamp(28px,5vw,44px); direction:ltr}}
  .sub{{color:var(--muted); font-size:17px; max-width:70ch; margin:14px 0 0}}
  .feat{{display:grid; gap:12px; margin:22px 0 0; padding:0; list-style:none}}
  .feat li{{display:flex; gap:12px; padding:14px 18px; border-radius:14px; background:rgba(255,255,255,.04);
    border:1px solid var(--line)}}
  [data-theme="light"] .feat li{{background:#fff}}
  .feat li b{{color:var(--purple-3); flex:none}}
  [data-theme="light"] .feat li b{{color:#6D28D9}}
  .acts{{display:flex; gap:12px; flex-wrap:wrap; margin-top:26px}}
  .shot{{margin:26px 0 0; border-radius:18px; overflow:hidden; border:1px solid var(--line);
    background:rgba(255,255,255,.04); box-shadow:0 24px 60px rgba(88,28,235,.22)}}
  .shot img{{display:block; width:100%; height:auto; max-height:min(58vh,520px); object-fit:cover;
    object-position:center top}}
  .note{{color:var(--muted); font-size:13px; margin-top:26px}}
</style>
</head>
<body>
<header>
  <div class="wrap top">
    <a class="brand" href="../index.html"><picture><source srcset="../assets/logo-64.webp" type="image/webp" /><img src="../assets/logo-64.png" width="64" height="64" alt="الشعار" decoding="async" /></picture> مصطفى أبو محمد</a>
    <a class="back" href="../index.html#projects">← كل المشاريع</a>
    <div class="hdr-actions">
      <button id="themeToggle" class="ico-btn" type="button" aria-label="تبديل المظهر" aria-pressed="false" title="تبديل المظهر">🌙</button>
    </div>
  </div>
</header>

<main class="wrap">
  <div class="head">
    <picture><source srcset="../assets/avatar-96.webp" type="image/webp" /><img src="../assets/avatar-96.png" width="96" height="96" alt="" decoding="async" /></picture>
    <div>
      <div class="kicker">{emoji} مشروع مفتوح المصدر</div>
      <h1>{name}</h1>
    </div>
  </div>
  <p class="sub">{desc}</p>
  <div class="chips" style="margin-top:18px">{topic_chips}</div>

  {shot_block}

  {feature_block}

  <div class="acts">
    <a class="btn btn-primary" href="https://github.com/{owner}/{slug}">💻 الكود على GitHub</a>
    <a class="btn btn-ghost" href="https://github.com/{owner}/{slug}/releases/latest">⬇️ أحدث إصدار</a>
    <a class="btn btn-ghost" href="https://github.com/{owner}/{slug}/issues">🐞 مشكلة أو اقتراح</a>
    {home_btn}
  </div>

  <p class="note">المعلومات مأخوذة من مستودع المشروع على GitHub — قد تتغيّر مع التحديثات.</p>
</main>

<footer>
  <div class="wrap">مصطفى أبو محمد · مطور تطبيقات — <a href="../index.html">الصفحة الرئيسية</a></div>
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
"""

cards = []
for slug, emoji, tech, blurb in REPOS:
    meta = api(f"/repos/{OWNER}/{slug}")
    try:
        readme = api(f"/repos/{OWNER}/{slug}/readme", raw=True)
    except Exception:
        readme = ""
    feats = CURATED.get(slug) or features(readme)
    desc = clean(meta.get("description") or blurb)
    topics = meta.get("topics") or []
    topic_chips = "".join(f'<span class="chip">{html.escape(t)}</span>' for t in topics[:12])
    shot = screenshot(slug, readme)
    shot_block = (f'<figure class="shot"><img src="{html.escape(shot)}" alt="لقطة من {html.escape(slug)}" '
                  f'loading="lazy" decoding="async" /></figure>') if shot else ""
    feature_block = ""
    if feats:
        lis = "".join(f"<li><b>◆</b><span>{f}</span></li>" for f in feats)
        feature_block = f'<h2 style="margin-top:34px">✨ أبرز المميزات</h2><ul class="feat">{lis}</ul>'
    home = meta.get("homepage") or ""
    home_btn = ""
    self_ref = f"/p/{slug}.html"
    if home and "github.com/write2mustaf-cpu" not in home and self_ref not in home:
        home_btn = f'<a class="btn btn-ghost" href="{html.escape(home)}">🌐 الموقع</a>'
    jsonld = '<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org",
        "@type": "SoftwareSourceCode",
        "name": slug,
        "description": re.sub(r"<[^>]+>", "", desc),
        "codeRepository": f"https://github.com/{OWNER}/{slug}",
        "programmingLanguage": meta.get("language") or "Android",
        "keywords": ", ".join(topics[:10]),
        "author": {"@type": "Person", "name": "مصطفى أبو محمد",
                   "url": "https://write2mustaf-cpu.github.io/write2mustaf-cpu/"},
    }, ensure_ascii=False, indent=2) + "</script>"
    page = TMPL.format(jsonld=jsonld, name=html.escape(slug), slug=slug, emoji=emoji, desc=desc,
                       desc_plain=html.escape(re.sub(r"<[^>]+>", "", desc))[:180],
                       topic_chips=topic_chips, feature_block=feature_block, shot_block=shot_block,
                       owner=OWNER, home_btn=home_btn)
    open(f"{ROOT}/p/{slug}.html", "w", encoding="utf-8").write(page)
    cards.append((slug, emoji, tech, blurb, len(feats), bool(home_btn)))
    print(f"{slug}: features={len(feats)} topics={len(topics)} shot={'yes' if shot else 'no'}")

BASE = "https://write2mustaf-cpu.github.io/write2mustaf-cpu/"
today = datetime.date.today().isoformat()
urls = [""] + [f"p/{slug}.html" for slug, *_ in REPOS] + ["brand.html", "downloads.html"]
body = "".join(
    f"  <url>\n    <loc>{BASE}{u}</loc>\n    <lastmod>{today}</lastmod>\n"
    f"    <changefreq>monthly</changefreq>\n    <priority>{'1.0' if not u else '0.8'}</priority>\n  </url>\n"
    for u in urls
)
open(f"{ROOT}/sitemap.xml", "w", encoding="utf-8").write(
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + body + "</urlset>\n"
)
print("done:", len(cards), "pages +", len(urls), "sitemap urls")
