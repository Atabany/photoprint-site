#!/usr/bin/env python3
"""Generate see-it-framed-preview.html — interactive browser version of Photo Print's 'See it framed' feature.

Run afterwards:
  python3 _ops/get_app.py && python3 _ops/update_rating.py --apply && python3 _ops/validate.py
"""
from pathlib import Path
import html, json

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://usephotoprint.com/"
DATE = "2026-12-06"
UPDATED = "6 December 2026"
OG_IMG = BASE + "assets/og-photo-print.png"
OG_ALT = "See your photo framed on a shelf or wall to scale — Photo Print"
CSS_V = "2026112605"
JS_V = "2026112604"
TOOL_V = "2026120602"

FILENAME = "see-it-framed-preview.html"
TITLE = "See Your Photo Framed on a Wall or Shelf — Free Preview"
DESC = "Preview any photo print or cut shape in a black, white, oak or walnut frame on a shelf or wall to scale in your browser. 100% local, zero upload."
H1 = "See your photo framed on a shelf or wall"
APP_NAME = "See It Framed — Photo Print Room Preview"
CT = "tool-see-framed"

assert len(TITLE) <= 60, len(TITLE)
assert len(DESC) <= 155, len(DESC)
assert len(CT) <= 30, len(CT)

OS_SCRIPT = (
    "<script>(function(d,n){var u=n.userAgent,o=/iPhone|iPad|iPod/.test(u)||(/Macintosh/.test(u)&&n.maxTouchPoints>1)"
    "?'ios':/Android/.test(u)?'android':'desktop';d.documentElement.setAttribute('data-os',o)})(document,navigator)</script>"
)

HEADER = (
    '<a class="skip" href="#main">Skip to content</a><div class="wrap">'
    '<header class="site-header"><a class="brand" href="index.html"><img src="assets/app-icon.png" width="40" height="40" alt="">Photo Print<span>.</span></a>'
    '<nav aria-label="Main"><a href="guides.html">Printing guides</a><a href="tools.html">Tools</a><a href="support.html">Support</a></nav>'
    '<div class="get-app">'
    '<a class="nav-store" href="https://apps.apple.com/app/apple-store/id6808903369?pt=127826363&amp;ct=website-nav&amp;mt=8" aria-label="Download Photo Print on the App Store"><img src="assets/app-store-badge.svg" width="120" height="40" alt="Download on the App Store"></a>'
    '<a class="nav-store store-play" href="https://play.google.com/store/apps/details?id=com.atabany.photoprint&amp;utm_source=usephotoprint&amp;utm_campaign=website-nav" aria-label="Get Photo Print on Google Play"><img src="assets/google-play-badge.svg" width="135" height="40" alt="Get it on Google Play"></a>'
    '<details class="qr-pop"><summary>Get the app</summary><div class="qr-pop-panel">'
    '<img src="assets/qr-nav.svg" width="160" height="160" alt="QR code that opens Photo Print in your phone’s app store">'
    '<p><strong>Scan with your phone’s camera</strong>It opens the App Store on iPhone or Google Play on Android.</p>'
    '<div class="qr-pop-badges">'
    '<a href="https://apps.apple.com/app/apple-store/id6808903369?pt=127826363&amp;ct=website-nav-pop&amp;mt=8" aria-label="Download Photo Print on the App Store"><img src="assets/app-store-badge.svg" width="120" height="40" alt="Download on the App Store"></a>'
    '<a href="https://play.google.com/store/apps/details?id=com.atabany.photoprint&amp;utm_source=usephotoprint&amp;utm_campaign=website-nav-pop" aria-label="Get Photo Print on Google Play"><img src="assets/google-play-badge.svg" width="135" height="40" alt="Get it on Google Play"></a>'
    '</div></div></details></div></header><main id="main">'
)

FOOTER = (
    '</main><footer class="site-footer"><a class="brand" href="index.html">Photo Print<span>.</span></a>'
    '<p>Made by Mohamed Elatabany for iPhone, iPad &amp; Android.</p>'
    '<nav aria-label="Footer"><a href="guides.html">Guides</a><a href="tools.html">Tools</a><a href="privacy.html">Privacy</a><a href="support.html">Support</a><a href="about.html">About</a></nav>'
    '<small>No cookies or analytics. Your photos stay on your device.</small></footer></div>'
)

FAQS = [
    ("Is my photo uploaded when I preview it in a frame?", "No. Everything runs locally in your browser using HTML5 Canvas and FileReader. Your image never leaves your phone or computer."),
    ("How accurate is the shelf and wall room scale?", "Both rooms are photographed straight-on beside real reference objects: the shelf holds 24 cm books (65.9 cm wide picture) and the wall hangs above a 160 cm sideboard (172.8 cm wide picture). Frame moulding is 1.8 cm and mat width is 1/5 of the shorter print side (2.5–6 cm), matching Photo Print’s iOS and Android apps. The scale is approximate to help you judge proportions before printing."),
    ("Does the frame print onto my photo paper?", "No. See it framed is strictly a preview so you can pick the right print size, frame colour and mat before printing. In the Photo Print app, only your photo (and optional cut outline) is printed."),
    ("Can I preview heart, circle or oval cutouts in a frame?", "Yes. Pick Circle, Oval, Heart or Rounded in the Shape picker to see how a cut shape looks mounted on the mat card behind the glass — or bare with No frame."),
]

url = BASE + FILENAME
web_schema = {
    "@context": "https://schema.org",
    "@type": "WebPage",
    "name": APP_NAME,
    "headline": TITLE,
    "description": DESC,
    "url": url,
    "datePublished": DATE,
    "dateModified": DATE,
    "author": {"@type": "Person", "name": "Mohamed Elatabany", "url": BASE + "about.html"},
    "mainEntityOfPage": url,
    "mainEntity": {
        "@type": "WebApplication",
        "name": APP_NAME,
        "url": url,
        "applicationCategory": "UtilitiesApplication",
        "operatingSystem": "Any",
        "browserRequirements": "Requires JavaScript",
        "isAccessibleForFree": True,
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "author": {"@type": "Person", "name": "Mohamed Elatabany", "url": BASE + "about.html"},
    },
}
faq_schema = {
    "@context": "https://schema.org",
    "@type": "FAQPage",
    "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
        for q, a in FAQS
    ],
}
bc_schema = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Photo Print", "item": BASE},
        {"@type": "ListItem", "position": 2, "name": "Tools", "item": BASE + "tools.html"},
        {"@type": "ListItem", "position": 3, "name": APP_NAME, "item": url},
    ],
}

TOOL_CSS = """<style>
.ft-app{background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:24px;margin:24px 0 36px}
.ft-grid{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,0.95fr);gap:24px;align-items:start}
@media(max-width:760px){.ft-grid{grid-template-columns:1fr}.ft-app{padding:16px}}
.ft-stage{position:relative;border-radius:12px;overflow:hidden;border:1px solid var(--line);background:#ece6dc}
.ft-stage canvas{display:block;width:100%;height:auto}
.ft-room-note{position:absolute;left:0;right:0;bottom:0;background:rgba(250,248,243,.92);color:var(--ink);font-size:.82rem;text-align:center;padding:9px 14px;border-top:1px solid var(--line)}
.ft-controls{display:flex;flex-direction:column;gap:14px}
.ft-head{border-bottom:1px solid var(--line);padding-bottom:10px}
.ft-head h2{font-size:1.35rem;margin:0 0 4px}
.ft-head p{margin:0;font-size:.88rem;color:var(--muted)}
.ft-drop{border:1.5px dashed var(--line);border-radius:10px;padding:12px 14px;background:var(--paper);display:flex;flex-wrap:wrap;align-items:center;gap:10px}
.ft-drop.is-drag{border-color:var(--accent);background:#fff8f4}
.ft-upload-btn{display:inline-flex;align-items:center;gap:6px;background:var(--accent);color:#fff;font-weight:600;font-size:.88rem;padding:8px 14px;border-radius:8px;cursor:pointer;border:0}
.ft-upload-btn input{position:absolute;width:1px;height:1px;opacity:0;overflow:hidden}
.ft-secondary-btn{background:var(--white);color:var(--ink);border:1px solid var(--line);border-radius:8px;padding:7px 12px;font-size:.84rem;font-weight:600;cursor:pointer}
.ft-secondary-btn:hover{border-color:var(--accent)}
.ft-status{width:100%;font-size:.8rem;color:var(--muted);margin:0}
.ft-ppi{font-size:.86rem;background:#eef5f0;color:var(--green);border:1px solid #c9dcd0;border-radius:8px;padding:8px 12px;margin:0}
.ft-seg{display:grid;grid-template-columns:1fr 1fr;gap:6px;background:var(--paper);padding:4px;border-radius:10px;border:1px solid var(--line)}
.ft-seg button{border:0;background:transparent;padding:9px 10px;border-radius:7px;font:inherit;font-size:.9rem;font-weight:600;color:var(--muted);cursor:pointer}
.ft-seg button[aria-pressed="true"]{background:var(--white);color:var(--ink);box-shadow:0 1px 4px rgba(0,0,0,.09)}
.ft-label{font-size:.76rem;font-weight:700;text-transform:uppercase;letter-spacing:.08em;color:var(--muted);margin-bottom:6px;display:block}
.ft-swatches{display:grid;grid-template-columns:repeat(5,1fr);gap:6px}
.ft-swatch{display:flex;flex-direction:column;align-items:center;gap:5px;padding:8px 4px;border-radius:8px;border:1.5px solid transparent;background:var(--paper);cursor:pointer;font:inherit;font-size:.75rem;color:var(--muted)}
.ft-swatch[aria-pressed="true"]{border-color:var(--accent);color:var(--ink);font-weight:700;background:var(--white)}
.ft-box{width:30px;height:30px;border-radius:4px;position:relative;border:1px solid rgba(0,0,0,.15)}
.ft-box::after{content:"";position:absolute;inset:6px;background:var(--paper);border-radius:1px}
.ft-box.black{background:linear-gradient(135deg,#29292b,#141417)}
.ft-box.white{background:linear-gradient(135deg,#fcfbf7,#e6e3db)}
.ft-box.oak{background:linear-gradient(135deg,#d6b07a,#b88c59)}
.ft-box.walnut{background:linear-gradient(135deg,#704a30,#4d301f)}
.ft-box.none{background:transparent;border:1.5px dashed var(--muted)}
.ft-box.none::after{display:none}
.ft-chips{display:flex;flex-wrap:wrap;gap:6px}
.ft-chip{border:1px solid var(--line);background:var(--paper);color:var(--ink);padding:6px 10px;border-radius:999px;font:inherit;font-size:.8rem;cursor:pointer}
.ft-chip[aria-pressed="true"],.ft-chip:hover{border-color:var(--accent);background:#fff8f4;color:var(--accent);font-weight:600}
.ft-size-row{display:grid;grid-template-columns:1fr auto 1fr auto;gap:8px;align-items:center}
.ft-size-row input,.ft-size-row select,.ft-fit-row select{width:100%;padding:8px 10px;border:1px solid var(--line);border-radius:8px;background:var(--white);font:inherit;font-size:.92rem;color:var(--ink)}
.ft-fit-row{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px}
.ft-toggle{display:inline-flex;align-items:center;gap:8px;font-size:.92rem;font-weight:600;color:var(--ink);cursor:pointer}
.ft-toggle input{width:18px;height:18px;accent-color:var(--accent)}
.ft-actions{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin-top:4px}
</style>"""

BODY = f"""
<nav class="breadcrumbs" aria-label="Breadcrumb"><a href="index.html">Photo Print</a><span aria-hidden="true">/</span><a href="tools.html">Tools</a></nav>
<h1>{html.escape(H1)}</h1>
<p class="updated">By <a href="about.html">Mohamed Elatabany</a> · Updated {UPDATED}</p>
<p class="answer">Try Photo Print’s <strong>See it framed</strong> feature right in your browser. Pick any photo from your device (stays 100% local — never uploaded), enter an exact print size in inches, cm or mm, choose a <strong>Black, White, Oak, Walnut or No frame</strong> finish with or without a mat, and compare how it looks standing on a shelf or hanging on a wall before you print.</p>

<section class="ft-app" id="framed-tool" aria-label="Interactive framed photo preview">
  <div class="ft-grid">
    <div>
      <div class="ft-stage">
        <canvas id="ft-canvas" width="1024" height="1280" aria-label="To-scale room preview of your framed print"></canvas>
        <div id="ft-room-note" class="ft-room-note" hidden></div>
      </div>
      <div class="ft-actions" style="margin-top:12px">
        <button type="button" class="ft-secondary-btn" id="ft-download">Download preview PNG</button>
        <span class="fine">Scale is approximate; the frame is not printed.</span>
      </div>
    </div>

    <div class="ft-controls">
      <div class="ft-head">
        <h2 id="ft-headline">5 × 7 in print</h2>
        <p id="ft-caption">Black frame with a 1 in mat — about 8.4 × 10.4 in (21.3 × 26.4 cm) overall.</p>
      </div>

      <div class="ft-drop" id="ft-drop">
        <label class="ft-upload-btn">
          Choose your photo
          <input type="file" id="ft-file" accept="image/*">
        </label>
        <button type="button" class="ft-secondary-btn" id="ft-sample-btn" hidden>Use sample photo</button>
        <p class="ft-status" id="ft-file-status">Showing sample landscape — pick or drop any photo from your device (stays 100% local).</p>
      </div>
      <p class="ft-ppi" id="ft-ppi" hidden></p>

      <div>
        <span class="ft-label">Room</span>
        <div class="ft-seg" role="group" aria-label="Room">
          <button type="button" data-scene="shelf" aria-pressed="true">On a shelf</button>
          <button type="button" data-scene="wall" aria-pressed="false">On the wall</button>
        </div>
      </div>

      <div>
        <span class="ft-label">Frame style</span>
        <div class="ft-swatches" role="group" aria-label="Frame style">
          <button type="button" class="ft-swatch" data-style="black" aria-pressed="true"><span class="ft-box black"></span>Black</button>
          <button type="button" class="ft-swatch" data-style="white" aria-pressed="false"><span class="ft-box white"></span>White</button>
          <button type="button" class="ft-swatch" data-style="oak" aria-pressed="false"><span class="ft-box oak"></span>Oak</button>
          <button type="button" class="ft-swatch" data-style="walnut" aria-pressed="false"><span class="ft-box walnut"></span>Walnut</button>
          <button type="button" class="ft-swatch" data-style="none" aria-pressed="false"><span class="ft-box none"></span>No frame</button>
        </div>
      </div>

      <div>
        <span class="ft-label">Cut shape</span>
        <div class="ft-chips" role="group" aria-label="Cut shape">
          <button type="button" class="ft-chip" data-shape="rectangle" aria-pressed="true">Rectangle</button>
          <button type="button" class="ft-chip" data-shape="circle" aria-pressed="false">Circle</button>
          <button type="button" class="ft-chip" data-shape="oval" aria-pressed="false">Oval</button>
          <button type="button" class="ft-chip" data-shape="heart" aria-pressed="false">Heart</button>
          <button type="button" class="ft-chip" data-shape="rounded" aria-pressed="false">Rounded</button>
        </div>
      </div>

      <div>
        <span class="ft-label">Print size (quick presets)</span>
        <div class="ft-chips" id="ft-presets"></div>
      </div>

      <div>
        <span class="ft-label">Exact print dimensions</span>
        <div class="ft-size-row">
          <input type="number" id="ft-w" min="1" step="0.1" value="5" aria-label="Print width">
          <button type="button" class="ft-secondary-btn" id="ft-swap" title="Swap portrait and landscape" aria-label="Swap width and height">⇄</button>
          <input type="number" id="ft-h" min="1" step="0.1" value="7" aria-label="Print height">
          <select id="ft-unit" aria-label="Units">
            <option value="in" selected>in</option>
            <option value="cm">cm</option>
            <option value="mm">mm</option>
          </select>
        </div>
      </div>

      <div class="ft-fit-row">
        <label class="ft-toggle"><input type="checkbox" id="ft-mat" checked> Mat around the photo</label>
        <label style="font-size:.86rem;color:var(--muted)">Crop:
          <select id="ft-fit" style="width:auto;margin-left:4px">
            <option value="fill" selected>Fill frame</option>
            <option value="fit">Fit whole photo</option>
          </select>
        </label>
      </div>
    </div>
  </div>
  <noscript><p>Enable JavaScript to use the interactive framed preview. Standard framed dimensions are listed in the table below.</p></noscript>
</section>

<h2 id="framed-sizes-table">Standard print &amp; framed sizes compared</h2>
<p>Every measurement below uses the exact same geometry as Photo Print’s <strong>See it framed</strong> screen on iPhone, iPad and Android: <strong>1.8 cm moulding</strong> and a <strong>mat border equal to ⅕ of the print’s shorter side</strong> (clamped between 2.5 cm and 6 cm).</p>
<div class="table-wrap"><table>
<caption>Print size, recommended mat border, overall outside frame size and best room view.</caption>
<thead><tr><th scope="col">Print size</th><th scope="col">Mat border (each side)</th><th scope="col">Overall framed (with mat)</th><th scope="col">Overall framed (no mat)</th><th scope="col">Best room</th></tr></thead>
<tbody>
<tr><th scope="row">4 × 6 in (10.2 × 15.2 cm)</th><td>2.5 cm (1.0 in)</td><td>18.8 × 23.8 cm (7.4 × 9.4 in)</td><td>13.8 × 18.8 cm (5.4 × 7.4 in)</td><td>On a shelf</td></tr>
<tr><th scope="row">5 × 7 in (12.7 × 17.8 cm)</th><td>2.5 cm (1.0 in)</td><td>21.4 × 26.5 cm (8.4 × 10.4 in)</td><td>16.3 × 21.4 cm (6.4 × 8.4 in)</td><td>On a shelf or wall</td></tr>
<tr><th scope="row">8 × 10 in (20.3 × 25.4 cm)</th><td>4.1 cm (1.6 in)</td><td>32.1 × 37.1 cm (12.6 × 14.6 in)</td><td>23.9 × 29.0 cm (9.4 × 11.4 in)</td><td>On the wall</td></tr>
<tr><th scope="row">A4 (21.0 × 29.7 cm)</th><td>4.2 cm (1.7 in)</td><td>33.0 × 41.7 cm (13.0 × 16.4 in)</td><td>24.6 × 33.3 cm (9.7 × 13.1 in)</td><td>On the wall</td></tr>
<tr><th scope="row">11 × 14 in (27.9 × 35.6 cm)</th><td>5.6 cm (2.2 in)</td><td>42.7 × 50.3 cm (16.8 × 19.8 in)</td><td>31.5 × 39.2 cm (12.4 × 15.4 in)</td><td>On the wall</td></tr>
<tr><th scope="row">30 × 40 cm (11.8 × 15.7 in)</th><td>6.0 cm (2.4 in)</td><td>45.6 × 55.6 cm (18.0 × 21.9 in)</td><td>33.6 × 43.6 cm (13.2 × 17.2 in)</td><td>On the wall</td></tr>
</tbody></table></div>

<p>Need exact mat window dimensions (including the 3 mm frame overlap) or want to print two 5 × 7 photos on one sheet? Try our <a href="photo-frame-mat-calculator.html">Frame &amp; Mat Size Calculator</a>, read the <a href="print-5x7-8x10-photos-exact-size.html">5 × 7 &amp; 8 × 10 Exact Print Guide</a>, or explore <a href="print-heart-circle-oval-photos.html">Heart, Circle &amp; Oval Cut Shapes</a>.</p>

<h2 id="faq">Frequently asked questions</h2>
{"".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in FAQS)}

<p class="article-end">Written by <a href="about.html">Mohamed Elatabany</a>, developer of Photo Print. <a href="support.html">Send a correction or ask for help</a>.</p>
<aside class="guide-cta"><h2 id="get-the-app">Preview framed &amp; print at exact size on your phone</h2><p>Photo Print includes <strong>See it framed</strong> free on iPhone, iPad and Android — compare every photo on your sheet in a frame, then print at 100% scale via AirPrint, Android Print, true-size PDF or 300 dpi lab JPEG.</p>
<div class="cta-row"><img src="assets/app-icon.png" width="56" height="56" alt="Photo Print app icon"><a class="store" href="https://apps.apple.com/app/apple-store/id6808903369?pt=127826363&amp;ct={CT}&amp;mt=8" aria-label="Download Photo Print on the App Store"><img src="assets/app-store-badge.svg" width="168" height="56" alt="Download on the App Store"></a> <a class="store store-play" href="https://play.google.com/store/apps/details?id=com.atabany.photoprint&amp;utm_source=usephotoprint&amp;utm_campaign={CT}" aria-label="Get Photo Print on Google Play"><img src="assets/google-play-badge.svg" width="189" height="56" alt="Get it on Google Play"></a></div><!--app-rating--><!--/app-rating--><div class="qr-card"><img src="assets/qr-page.svg" width="112" height="112" alt="QR code that opens Photo Print in your phone’s app store"><p><strong>Scan to download</strong>Point your phone’s camera here. It opens the App Store on iPhone or Google Play on Android.</p></div></aside>
"""

doc = (
    f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">{OS_SCRIPT}'
    f'<title>{html.escape(TITLE)}</title>'
    f'<meta name="description" content="{html.escape(DESC)}">'
    f'<link rel="canonical" href="{url}">'
    f'<meta name="robots" content="index,follow,max-image-preview:large">'
    f'<meta property="og:type" content="website"><meta property="og:title" content="{html.escape(TITLE)}">'
    f'<meta property="og:description" content="{html.escape(DESC)}"><meta property="og:url" content="{url}">'
    f'<meta property="og:image" content="{OG_IMG}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{html.escape(OG_ALT)}">'
    f'<meta name="twitter:card" content="summary_large_image"><meta name="apple-itunes-app" content="app-id=6808903369">'
    f'<link rel="icon" type="image/svg+xml" href="assets/favicon.svg"><link rel="apple-touch-icon" href="assets/app-icon.png">'
    f'<link rel="stylesheet" href="assets/style.css?v={CSS_V}">{TOOL_CSS}'
    f'<script type="application/ld+json">{json.dumps(web_schema, ensure_ascii=False)}</script>'
    f'<script type="application/ld+json">{json.dumps(faq_schema, ensure_ascii=False)}</script>'
    f'<script type="application/ld+json">{json.dumps(bc_schema, ensure_ascii=False)}</script>'
    f'<script src="assets/get-app.js?v={JS_V}" defer></script>'
    f'<script src="assets/framed-tool.js?v={TOOL_V}" defer></script></head><body>{HEADER}{BODY}{FOOTER}</body></html>'
)

(ROOT / FILENAME).write_text(doc, encoding="utf-8")
print(f"Built {FILENAME} | T:{len(TITLE)}/60 | D:{len(DESC)}/155")
