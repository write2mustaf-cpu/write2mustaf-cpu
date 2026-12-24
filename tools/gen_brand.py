"""Generates brand.html — the identity kit page — from the real files in assets/."""
import os
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "assets")

PALETTE = [
    ("#070A1C", "أزرق داكن — الخلفية الأساسية"),
    ("#0B1026", "كحلي — خلفية البطاقات"),
    ("#7C3AED", "بنفسجي أساسي"),
    ("#A855F7", "بنفسجي فاتح — التوهّج"),
    ("#C084FC", "بنفسجي نصّي"),
    ("#3B82F6", "أزرق — التدرّج الثاني"),
    ("#F8FAFC", "أبيض مائل — النص الأساسي"),
    ("#94A3B8", "رمادي — النص الثانوي"),
]

ASSETS = [
    ("logo.svg", "الشعار المتجهي (SVG)", "قابل للتكبير بلا فقدان جودة"),
    ("logo.png", "الشعار الكامل", "1024×1024 · PNG شفاف"),
    ("logo-512.png", "الشعار 512", "512×512"),
    ("logo-320.png", "الشعار 320 (الواجهة)", "320×320"),
    ("logo-64.png", "أيقونة 64", "64×64 — الهيدر"),
    ("avatar.png", "الصورة الشخصية", "1024×1024 · مقصوصة للدائرة"),
    ("avatar-460.png", "الصورة 460", "460×460 — GitHub"),
    ("avatar-96.png", "الصورة 96", "96×96 — صفحات المشاريع"),
    ("avatar-square.png", "الصورة المربّعة", "1080×1080 — إنستقرام/لينكدإن"),
    ("header-1584x396.png", "ترويسة GitHub", "1584×396"),
    ("banner.png", "بانر الملف الشخصي", "1280×420"),
    ("og.png", "صورة المشاركة", "1200×630 — OG/Twitter"),
    ("icon-192.png", "أيقونة PWA 192", "192×192"),
    ("icon-512.png", "أيقونة PWA 512", "512×512"),
    ("icon-maskable-512.png", "أيقونة Maskable", "512×512 — حواف آمنة"),
]

SWATCH = '  <li class="sw"><span class="dot-c" style="background:{hex}"></span><b>{hex}</b><small>{label}</small></li>'
CARD = '''    <li class="asset">
      <a class="thumb" href="../assets/{file}" target="_blank" rel="noopener">
        <img src="../assets/{file}" alt="{title}" loading="lazy" decoding="async" />
      </a>
      <div class="meta">
        <b>{title}</b>
        <small>{note} · {size}</small>
        <a class="dl" href="../assets/{file}" download>تحميل ↓</a>
      </div>
    </li>'''

cards = []
for file, title, note in ASSETS:
    path = os.path.join(A, file)
    if not os.path.exists(path):
        continue
    kb = max(1, round(os.path.getsize(path) / 1024))
    cards.append(CARD.format(file=file, title=title, note=note, size=f"{kb} KB"))

html_out = f'''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>حزمة الهوية — مصطفى أبو محمد</title>
<meta name="description" content="الشعار والألوان والخطوط وصور المنصات — كل أصول الهوية البصرية لمصطفى أبو محمد في مكان واحد." />
<meta property="og:title" content="حزمة الهوية — مصطفى أبو محمد" />
<meta property="og:description" content="الشعار والألوان والخطوط وصور المنصات في مكان واحد." />
<meta property="og:image" content="https://write2mustaf-cpu.github.io/write2mustaf-cpu/assets/og.png" />
<meta property="og:url" content="https://write2mustaf-cpu.github.io/write2mustaf-cpu/brand.html" />
<meta name="twitter:card" content="summary_large_image" />
<link rel="icon" href="./assets/logo-64.png" />
<link rel="stylesheet" href="./assets/site.css" />
<style>
  .bar{{display:flex; align-items:center; gap:14px; padding:22px 0; flex-wrap:wrap}}
  .bar a.back{{color:var(--muted); font-size:14px}}
  .bar a.back:hover{{color:var(--purple-3)}}
  .pal{{display:grid; grid-template-columns:repeat(auto-fill,minmax(190px,1fr)); gap:12px; list-style:none; padding:0; margin:20px 0 0}}
  .sw{{display:flex; align-items:center; gap:10px; padding:12px 14px; border-radius:14px;
    background:rgba(255,255,255,.04); border:1px solid var(--line); font-size:14px}}
  [data-theme="light"] .sw{{background:#fff}}
  .dot-c{{width:26px; height:26px; border-radius:9px; flex:none; border:1px solid rgba(255,255,255,.25)}}
  .sw b{{direction:ltr; font-family:ui-monospace,monospace; font-size:13px}}
  .sw small{{color:var(--muted); font-size:12px}}
  .assets{{display:grid; grid-template-columns:repeat(auto-fill,minmax(240px,1fr)); gap:16px; list-style:none; padding:0; margin:20px 0 0}}
  .asset{{border:1px solid var(--line); border-radius:18px; overflow:hidden; background:rgba(255,255,255,.03)}}
  [data-theme="light"] .asset{{background:#fff}}
  .thumb{{display:grid; place-items:center; padding:14px; background:
    repeating-conic-gradient(rgba(255,255,255,.05) 0% 25%, transparent 0% 50%) 50%/18px 18px}}
  .thumb img{{max-width:100%; max-height:130px; border-radius:10px}}
  .meta{{padding:12px 14px 14px; display:grid; gap:4px}}
  .meta small{{color:var(--muted); font-size:12px}}
  .dl{{margin-top:6px; font-size:13px; color:var(--purple-3); font-weight:700}}
  [data-theme="light"] .dl{{color:#6D28D9}}
  .rules{{display:grid; gap:10px; margin:18px 0 0; padding:0; list-style:none}}
  .rules li{{padding:12px 16px; border-radius:12px; border:1px solid var(--line); font-size:15px}}
  .rules li b{{color:var(--purple-3)}}
  [data-theme="light"] .rules li b{{color:#6D28D9}}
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
  <div class="kicker">🎨 الهوية البصرية</div>
  <h1 style="margin:6px 0 10px; font-size:clamp(28px,5vw,42px)">حزمة الهوية</h1>
  <p class="lead" style="margin:0; max-width:70ch">كل أصول العلامة في مكان واحد: الشعار، الصور الشخصية، ترويسة GitHub، صور المشاركة، والألوان والخطوط — جاهزة للتحميل والاستخدام على أي منصة.</p>

  <h2 style="margin-top:38px">🎨 الألوان</h2>
  <ul class="pal">
{chr(10).join(SWATCH.format(hex=h, label=l) for h, l in PALETTE)}
  </ul>

  <h2 style="margin-top:38px">✍️ الخطوط</h2>
  <p class="lead" style="margin:0">Cairo و Tajawal — خطوط عربية هندسية واضحة، تُستخدم في الموقع وفي الصور المولّدة. الوزنان: Bold للعناوين و Medium للنصوص.</p>

  <h2 style="margin-top:38px">📦 الملفات</h2>
  <ul class="assets">
{chr(10).join(cards)}
  </ul>
  <p style="margin-top:18px"><a class="btn btn-ghost" href="./assets/social/_all.png" target="_blank" rel="noopener">🖼️ بطاقات معاينة المشاريع (8 بطاقات)</a></p>

  <h2 style="margin-top:38px">📐 قواعد الاستخدام</h2>
  <ul class="rules">
    <li><b>افعل:</b> استخدم الشعار على خلفية داكنة أو بيضاء نظيفة، مع مساحة فارغة حوله لا تقل عن 15%.</li>
    <li><b>افعل:</b> حافظ على نسب الأبعاد — التكبير بالسحب يفسد الشعار.</li>
    <li><b>لا تفعل:</b> لا تضف ظلاً أو تدرّجاً خارجياً على الشعار، ولا تغيّر ألوانه البنفسجية.</li>
    <li><b>لا تفعل:</b> لا تضع النص العربي فوق منطقة التوهّج مباشرة — استخدم الجهة الهادئة من الخلفية.</li>
  </ul>
</main>

<footer>
  <div class="wrap">مصطفى أبو محمد · مطور تطبيقات — <a href="./index.html">الصفحة الرئيسية</a></div>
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

open(os.path.join(ROOT, "brand.html"), "w", encoding="utf-8").write(html_out)
print("brand.html written:", len(cards), "assets")
