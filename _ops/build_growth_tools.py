#!/usr/bin/env python3
"""Generate the three Dec 2026 interactive browser tools on usephotoprint.com.

Tools generated (all 100% local, zero upload, zero cookies, server-rendered reference tables):
  1. locket-photo-size-calculator.html  (ct=tool-locket)
  2. passport-photo-size-checker.html   (ct=tool-passport-sizes)
  3. photo-frame-mat-calculator.html    (ct=tool-frame-mat)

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
OG_ALT = "Photo Print: Size & Layout — exact photo sizes, passport sheets, cut shapes and framed previews"
CSS_V = "2026112605"
JS_V = "2026112604"
TOOL_V = "20261206"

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


def cta_block(heading, copy, ct):
    assert len(ct) <= 30, ct
    return (
        f'<p class="article-end">Written by <a href="about.html">Mohamed Elatabany</a>, developer of Photo Print. '
        f'<a href="support.html">Send a correction or ask for help</a>.</p>'
        f'<aside class="guide-cta"><h2 id="get-the-app">{html.escape(heading)}</h2><p>{copy}</p>'
        f'<div class="cta-row"><img src="assets/app-icon.png" width="56" height="56" alt="Photo Print app icon">'
        f'<a class="store" href="https://apps.apple.com/app/apple-store/id6808903369?pt=127826363&amp;ct={ct}&amp;mt=8" aria-label="Download Photo Print on the App Store"><img src="assets/app-store-badge.svg" width="168" height="56" alt="Download on the App Store"></a> '
        f'<a class="store store-play" href="https://play.google.com/store/apps/details?id=com.atabany.photoprint&amp;utm_source=usephotoprint&amp;utm_campaign={ct}" aria-label="Get Photo Print on Google Play"><img src="assets/google-play-badge.svg" width="189" height="56" alt="Get it on Google Play"></a></div>'
        f'<!--app-rating--><!--/app-rating-->'
        f'<div class="qr-card"><img src="assets/qr-page.svg" width="112" height="112" alt="QR code that opens Photo Print in your phone’s app store">'
        f'<p><strong>Scan to download</strong>Point your phone’s camera here. It opens the App Store on iPhone or Google Play on Android.</p></div></aside>'
    )


def build_tool_page(filename, title, desc, h1, app_name, body_html, faqs, scripts, ct, cta_heading, cta_copy):
    assert len(title) <= 60, (filename, "title", len(title), title)
    assert len(desc) <= 155, (filename, "desc", len(desc), desc)
    url = BASE + filename
    web_schema = {
        "@context": "https://schema.org",
        "@type": "WebPage",
        "name": app_name,
        "headline": title,
        "description": desc,
        "url": url,
        "datePublished": DATE,
        "dateModified": DATE,
        "author": {"@type": "Person", "name": "Mohamed Elatabany", "url": BASE + "about.html"},
        "mainEntityOfPage": url,
        "mainEntity": {
            "@type": "WebApplication",
            "name": app_name,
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
            for q, a in faqs
        ],
    }
    bc_schema = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Photo Print", "item": BASE},
            {"@type": "ListItem", "position": 2, "name": "Tools", "item": BASE + "tools.html"},
            {"@type": "ListItem", "position": 3, "name": title, "item": url},
        ],
    }
    faq_html = "\n".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in faqs)
    script_tags = "".join(f'<script src="{s}" defer></script>' for s in scripts)
    doc = (
        f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">{OS_SCRIPT}'
        f'<title>{html.escape(title)}</title>'
        f'<meta name="description" content="{html.escape(desc)}">'
        f'<link rel="canonical" href="{url}">'
        f'<meta name="robots" content="index,follow,max-image-preview:large">'
        f'<meta property="og:type" content="article"><meta property="og:title" content="{html.escape(title)}">'
        f'<meta property="og:description" content="{html.escape(desc)}"><meta property="og:url" content="{url}">'
        f'<meta property="og:image" content="{OG_IMG}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{html.escape(OG_ALT)}">'
        f'<meta name="twitter:card" content="summary_large_image">'
        f'<meta name="apple-itunes-app" content="app-id=6808903369">'
        f'<link rel="icon" type="image/svg+xml" href="assets/favicon.svg"><link rel="apple-touch-icon" href="assets/app-icon.png">'
        f'<link rel="stylesheet" href="assets/style.css?v={CSS_V}">'
        f'<script type="application/ld+json">{json.dumps(web_schema, ensure_ascii=False)}</script>'
        f'<script type="application/ld+json">{json.dumps(faq_schema, ensure_ascii=False)}</script>'
        f'<script type="application/ld+json">{json.dumps(bc_schema, ensure_ascii=False)}</script>'
        f'<script src="assets/get-app.js?v={JS_V}" defer></script></head><body>{HEADER}'
        f'<nav class="breadcrumbs" aria-label="Breadcrumb"><a href="index.html">Photo Print</a><span aria-hidden="true">/</span><a href="tools.html">Tools</a></nav>'
        f'<h1>{html.escape(h1)}</h1>'
        f'<p class="updated">By <a href="about.html">Mohamed Elatabany</a> · Updated {UPDATED}</p>'
        f'{body_html}'
        f'<h2 id="faq">Frequently asked questions</h2>{faq_html}'
        f'{cta_block(cta_heading, cta_copy, ct)}'
        f'{FOOTER}{script_tags}</body></html>'
    )
    (ROOT / filename).write_text(doc, encoding="utf-8")
    print(f"Built {filename:40s} | T:{len(title):2d}/60 | D:{len(desc):3d}/155")


# 1. Locket, Heart & Circle Photo Sizer
locket_body = """
<p class="answer">Enter your locket insert’s exact width and height in millimetres or inches, pick a circle, oval, heart or rounded rectangle, and see the 300 PPI pixel size, how many copies fit on a 4 × 6, A4 or Letter sheet, and nearby ±1 mm and ±2 mm test sizes so the trimmed photo snaps in cleanly.</p>
<section class="calculator card" aria-labelledby="locket-calc-h">
<h2 id="locket-calc-h">Locket &amp; cut-shape sizer</h2>
<form id="locket-form">
<div class="tool-fields">
<label>Cut shape<select id="locket-shape">
  <option value="heart" selected>Heart</option>
  <option value="oval">Oval</option>
  <option value="circle">Circle (round)</option>
  <option value="rounded">Rounded rectangle</option>
</select></label>
<label>Units<select id="locket-unit">
  <option value="mm" selected>Millimetres (mm)</option>
  <option value="in">Inches (in)</option>
</select></label>
<label>Width (or diameter)<input id="locket-w" type="number" min="5" max="300" step="0.5" value="20" inputmode="decimal"></label>
<label id="locket-h-wrap">Height<input id="locket-h" type="number" min="5" max="300" step="0.5" value="20" inputmode="decimal"></label>
<label class="wide">Paper to print on<select id="locket-paper">
  <option value="photo4x6" selected>4 × 6 in photo paper (borderless)</option>
  <option value="a4">A4 (210 × 297 mm, ¼ in margins)</option>
  <option value="usLetter">US Letter (8.5 × 11 in, ¼ in margins)</option>
  <option value="photo5x7">5 × 7 in photo paper (borderless)</option>
</select></label>
</div>
<noscript><p>Enable JavaScript for live calculations, or use the common locket size chart below.</p></noscript>
</form>
<div id="locket-result" class="tool-result" aria-live="polite"><span class="result-count">20 × 20 mm</span><p><strong>Heart cut size:</strong> 20 × 20 mm (0.79 × 0.79 in). Minimum sharp resolution at 300 PPI: <strong>237 × 237 px</strong>.</p></div>
<figure id="locket-preview" class="sheet-preview"></figure>
<p class="fine">Runs locally in your browser. Sheet counts use Photo Print’s layout rules with a 3 mm gap for easier trimming with scissors.</p>
</section>

<h2 id="common-locket-sizes">Common locket &amp; ornament photo sizes</h2>
<p>Locket inserts vary by jeweller and rim lip, so always measure the clear plastic insert or inside opening with a millimetre ruler before printing.</p>
<div class="table-wrap"><table>
<caption>Typical locket, pendant and ornament sizes with 300 PPI pixel targets and copies per borderless 4 × 6 sheet (3 mm gap).</caption>
<thead><tr><th scope="col">Common item</th><th scope="col">Shape</th><th scope="col">Size (mm)</th><th scope="col">Size (in)</th><th scope="col">300 PPI pixels</th><th scope="col">Per 4 × 6</th></tr></thead>
<tbody>
<tr><th scope="row">Small round pendant</th><td>Circle</td><td>15 mm</td><td>0.59 in</td><td>178 × 178 px</td><td>40</td></tr>
<tr><th scope="row">Classic oval locket</th><td>Oval</td><td>15 × 20 mm</td><td>0.59 × 0.79 in</td><td>178 × 237 px</td><td>32</td></tr>
<tr><th scope="row">Medium heart locket</th><td>Heart</td><td>20 × 20 mm</td><td>0.79 × 0.79 in</td><td>237 × 237 px</td><td>24</td></tr>
<tr><th scope="row">Large oval locket</th><td>Oval</td><td>22 × 28 mm</td><td>0.87 × 1.10 in</td><td>260 × 331 px</td><td>20</td></tr>
<tr><th scope="row">Large round locket / pin</th><td>Circle</td><td>25 mm</td><td>0.98 in</td><td>296 × 296 px</td><td>15</td></tr>
<tr><th scope="row">Keychain / badge</th><td>Circle</td><td>38 mm</td><td>1.50 in</td><td>449 × 449 px</td><td>6</td></tr>
<tr><th scope="row">Round holiday ornament</th><td>Circle</td><td>70 mm</td><td>2.76 in</td><td>827 × 827 px</td><td>2</td></tr>
</tbody></table></div>

<h2 id="why-nearby-sizes">Why printing ±1 mm and ±2 mm copies saves paper</h2>
<p>A locket’s inner lip is often 0.5 to 1.5 mm narrower than the outside bezel. Printing five copies on one sheet — your measured size plus −2 mm, −1 mm, +1 mm and +2 mm — costs the same single 4 × 6 print and guarantees one fits snugly without trimming off a chin or forehead. In Photo Print (iOS 1.14+ and Android 1.15+), tap <strong>Add nearby sizes</strong> to place those sizes automatically on the same sheet, or hold your open locket against <strong>See actual size</strong> on your phone screen first.</p>

<h2 id="related">Related guides and tools</h2>
<ul>
<li><a href="print-locket-photos-iphone.html">How to print locket photos at the right size</a></li>
<li><a href="print-heart-circle-oval-photos.html">Print heart, circle and oval photos for lockets and ornaments</a></li>
<li><a href="photos-per-page-calculator.html">Photos per page calculator</a></li>
<li><a href="print-printer-test-sheet.html">Free printer test sheet with millimetre rulers</a></li>
</ul>
"""

locket_faqs = [
    ("How do I measure a locket for a photo?", "Remove the clear protective insert if your locket has one and measure its widest and tallest points with a millimetre ruler. If there is no insert, measure the inside recess and print nearby sizes (±1 mm and ±2 mm) on one test sheet."),
    ("What size is a standard heart locket photo?", "Heart lockets have no single universal size. Common small lockets measure roughly 14–16 mm wide, medium lockets 18–22 mm, and large pendants 24–28 mm. Always measure your specific locket."),
    ("Can I print a heart or circle photo with a cut line from my phone?", "Yes. Photo Print on iPhone, iPad and Android cuts photos into exact-size circle, oval, heart or rounded rectangle outlines with a thin cut line, automatic face centering and a nearby-sizes option."),
    ("Does this tool upload my photos?", "No. It only calculates dimensions, pixel targets and sheet counts directly in your browser without uploading anything."),
]

build_tool_page(
    "locket-photo-size-calculator.html",
    "Locket, Heart & Circle Photo Sizer (mm & in Calculator)",
    "Calculate exact mm and inch sizes, 300 PPI pixels, ±1–2 mm nearby test sizes and sheet counts for heart, circle and oval locket photos.",
    "Locket, heart & circle photo sizer",
    "Locket, Heart & Circle Photo Sizer",
    locket_body,
    locket_faqs,
    [f"assets/print-math.js?v={TOOL_V}", f"assets/locket-tool.js?v={TOOL_V}"],
    "tool-locket",
    "Print exact-mm hearts, circles and ovals from your phone.",
    "Photo Print cuts exact-size circles, ovals, hearts and rounded rectangles with cut lines, face centering, See actual size and Add nearby sizes. Your first completed print or PDF is free, with a 24-hour free reprint if the first sheet doesn’t come out right.",
)

# 2. Passport & Visa Photo Size Finder by Country
passport_body = """
<p class="answer">Look up standard passport, visa and ID photo dimensions for 20+ countries, check the minimum 300 PPI pixel size, and see how many upright copies fit on a single 4 × 6, A4 or US Letter sheet using Photo Print’s exact layout engine.</p>
<div class="card"><strong>Check official rules before submitting.</strong><p>Issuing offices update background, expression, paper finish and software-editing rules. Photo Print sets exact physical dimensions and provides a head-size guide, but does not verify or guarantee official government acceptance.</p></div>
<section class="calculator card" aria-labelledby="passport-calc-h">
<h2 id="passport-calc-h">Find passport &amp; visa photo dimensions</h2>
<form id="passport-form">
<div class="tool-fields">
<label class="wide">Country or document<select id="passport-country">
  <option value="us" selected>United States — Passport &amp; Visa (2 × 2 in)</option>
  <option value="uk">United Kingdom — Passport &amp; Driving Licence (35 × 45 mm)</option>
  <option value="eu">European Union / Schengen — Passport &amp; Visa (35 × 45 mm)</option>
  <option value="ca">Canada — Passport &amp; Citizenship (50 × 70 mm)</option>
  <option value="in-oci">India — Visa &amp; OCI (2 × 2 in)</option>
  <option value="in-pp">India — Passport (35 × 45 mm)</option>
  <option value="au">Australia — Passport (35 × 45 mm)</option>
  <option value="ph-2x2">Philippines — 2 × 2 ID Photo</option>
  <option value="ph-1x1">Philippines — 1 × 1 ID Photo</option>
  <option value="ph-pp">Philippines — Passport &amp; Visa (35 × 45 mm)</option>
  <option value="cn">China — Passport &amp; Visa (33 × 48 mm)</option>
  <option value="my">Malaysia — Passport &amp; Immigration (35 × 50 mm)</option>
  <option value="vn-th">Vietnam Passport &amp; Thailand Visa (40 × 60 mm)</option>
  <option value="tr">Türkiye — Biometric Passport &amp; ID (50 × 60 mm)</option>
  <option value="jp-res">Japan — Résumé / Rirekisho (30 × 40 mm)</option>
  <option value="jp-pp">Japan &amp; South Korea — Passport (35 × 45 mm)</option>
  <option value="br-3x4">Brazil — RG / CNH / Documentos (3 × 4 cm)</option>
  <option value="br-pp">Brazil — Passport (5 × 7 cm)</option>
  <option value="gulf">UAE &amp; Saudi Arabia — Passport / ID (35 × 45 mm)</option>
  <option value="mx">Mexico — Pasaporte (35 × 45 mm)</option>
</select></label>
<label class="wide">Filter reference table below<input id="passport-search" type="search" placeholder="Type a country or size, e.g. Canada, India, 35x45, 2x2…"></label>
</div>
<noscript><p>Enable JavaScript for the interactive picker, or read the full country table below.</p></noscript>
</form>
<div id="passport-result" class="tool-result" aria-live="polite"><span class="result-count">2 × 2 in (50.8 × 50.8 mm)</span><p><strong>United States — Passport &amp; Visa</strong> · Minimum 300 PPI pixels: <strong>600 × 600 px</strong> · 6 copies fit on a 4 × 6 sheet.</p></div>
<figure id="passport-preview" class="sheet-preview"></figure>
</section>

<h2 id="country-reference">Passport &amp; ID photo sizes by country</h2>
<div class="table-wrap"><table id="passport-table">
<caption>Common physical sizes, 300 PPI minimums and upright copies per borderless 4 × 6 in, A4 and US Letter sheet (¼ in margins on A4/Letter, no gap). L = landscape sheet.</caption>
<thead><tr><th scope="col">Country / Document</th><th scope="col">Size</th><th scope="col">300 PPI px</th><th scope="col">Per 4 × 6</th><th scope="col">Per A4</th><th scope="col">Per Letter</th><th scope="col">Guide</th></tr></thead>
<tbody>
<tr><th scope="row">United States (Passport / Visa)</th><td>2 × 2 in (50.8 × 50.8 mm)</td><td>600 × 600</td><td>6</td><td>15</td><td>20</td><td><a href="print-2x2-photos-iphone.html">2 × 2 guide</a></td></tr>
<tr><th scope="row">United Kingdom (Passport / Licence)</th><td>35 × 45 mm</td><td>414 × 532</td><td>8 L</td><td>32 L</td><td>28 L</td><td><a href="print-35x45-mm-photos-iphone.html">35 × 45 guide</a></td></tr>
<tr><th scope="row">EU / Schengen / Germany / France / Italy / Poland / Spain</th><td>35 × 45 mm</td><td>414 × 532</td><td>8 L</td><td>32 L</td><td>28 L</td><td><a href="print-35x45-mm-photos-iphone.html">35 × 45 guide</a></td></tr>
<tr><th scope="row">Canada (Passport / Citizenship)</th><td>50 × 70 mm</td><td>591 × 827</td><td>4</td><td>12</td><td>12</td><td><a href="print-passport-photos-at-home.html">Home guide</a></td></tr>
<tr><th scope="row">Australia &amp; New Zealand (Passport)</th><td>35 × 45 mm</td><td>414 × 532</td><td>8 L</td><td>32 L</td><td>28 L</td><td><a href="print-35x45-mm-photos-iphone.html">35 × 45 guide</a></td></tr>
<tr><th scope="row">India (OCI / Visa)</th><td>2 × 2 in (50.8 × 50.8 mm)</td><td>600 × 600</td><td>6</td><td>15</td><td>20</td><td><a href="print-2x2-photos-iphone.html">2 × 2 guide</a></td></tr>
<tr><th scope="row">India (Passport / PAN)</th><td>35 × 45 mm</td><td>414 × 532</td><td>8 L</td><td>32 L</td><td>28 L</td><td><a href="print-35x45-mm-photos-iphone.html">35 × 45 guide</a></td></tr>
<tr><th scope="row">Philippines (2 × 2 ID)</th><td>2 × 2 in</td><td>600 × 600</td><td>6</td><td>15</td><td>20</td><td><a href="print-2x2-photos-iphone.html">2 × 2 guide</a></td></tr>
<tr><th scope="row">Philippines (1 × 1 ID)</th><td>1 × 1 in (25.4 × 25.4 mm)</td><td>300 × 300</td><td>24</td><td>77</td><td>80</td><td><a href="print-1x1-id-photos-iphone.html">1 × 1 guide</a></td></tr>
<tr><th scope="row">China (Passport / Visa)</th><td>33 × 48 mm</td><td>390 × 567</td><td>9</td><td>32 L</td><td>32 L</td><td><a href="print-passport-photos-at-home.html">Home guide</a></td></tr>
<tr><th scope="row">Malaysia (Immigration / Passport)</th><td>35 × 50 mm</td><td>414 × 591</td><td>8 L</td><td>25</td><td>28 L</td><td><a href="print-35x50-mm-photos-malaysia.html">Malaysia guide</a></td></tr>
<tr><th scope="row">Vietnam Passport &amp; Thailand Visa</th><td>40 × 60 mm (4 × 6 cm)</td><td>473 × 709</td><td>4</td><td>21 L</td><td>20</td><td><a href="print-4x6-cm-photos-vietnam-thailand.html">4 × 6 cm guide</a></td></tr>
<tr><th scope="row">Türkiye (Biometric Passport / ID)</th><td>50 × 60 mm</td><td>591 × 709</td><td>4</td><td>15</td><td>16</td><td><a href="print-50x60-mm-biometric-photos-turkiye.html">Türkiye guide</a></td></tr>
<tr><th scope="row">Japan (Résumé / Rirekisho) &amp; Brazil (3 × 4)</th><td>30 × 40 mm</td><td>355 × 473</td><td>10 L</td><td>42</td><td>40 L</td><td><a href="print-photo-specific-size-iphone.html">Exact-size guide</a></td></tr>
<tr><th scope="row">Japan &amp; South Korea (Passport)</th><td>35 × 45 mm</td><td>414 × 532</td><td>8 L</td><td>32 L</td><td>28 L</td><td><a href="print-35x45-mm-photos-iphone.html">35 × 45 guide</a></td></tr>
<tr><th scope="row">Brazil (Passport)</th><td>50 × 70 mm (5 × 7 cm)</td><td>591 × 827</td><td>4</td><td>12</td><td>12</td><td><a href="print-passport-photos-at-home.html">Home guide</a></td></tr>
<tr><th scope="row">UAE &amp; Saudi Arabia (Passport / Visa)</th><td>35 × 45 mm / 40 × 60 mm</td><td>414 × 532</td><td>8 L / 4</td><td>32 L / 21 L</td><td>28 L / 20</td><td><a href="print-35x45-mm-photos-iphone.html">35 × 45 guide</a></td></tr>
</tbody></table></div>

<h2 id="print-options">Printing at home vs. a store photo kiosk</h2>
<p>You do not need a home printer to get exact-size ID prints. Build a 4 × 6 inch sheet with cut guides in Photo Print, export the 300 PPI JPEG, and order a regular 4 × 6 print at a photo lab or store kiosk with <strong>no border</strong> and <strong>auto-crop off</strong>. See our <a href="print-passport-wallet-photos-cvs-walgreens-walmart.html">CVS, Walgreens &amp; Walmart 4 × 6 guide</a> or our <a href="print-passport-photos-boots-dm-photo-kiosk.html">Boots &amp; dm European kiosk guide</a>.</p>
"""

passport_faqs = [
    ("How many 2 × 2 US passport photos fit on a 4 × 6 print?", "Six 2 × 2 inch photos fit edge-to-edge on a single borderless 4 × 6 inch sheet (3 rows of 2), with zero shrinking."),
    ("How many 35 × 45 mm passport photos fit on a 4 × 6 sheet?", "Six fit in portrait orientation, and eight fit when the 4 × 6 sheet is turned to landscape with every face still upright."),
    ("Can I use background replacement for US or UK passports?", "No. Both the US State Department and HM Passport Office reject photos altered by computer software or background-removal tools. Take US and UK passport photos directly against a plain white or off-white wall and keep the original photo."),
    ("What pixel size is required for US online passport renewal?", "The US online renewal portal asks for a square colour JPEG; Photo Print Pro exports a 1200 × 1200 pixel 2 × 2 inch JPEG locally on your device. Always check travel.state.gov for current rules."),
]

build_tool_page(
    "passport-photo-size-checker.html",
    "Passport & Visa Photo Size Finder by Country (mm, in, 4×6)",
    "Check passport and visa photo sizes for 20+ countries: exact mm and inches, 300 PPI pixels, and how many fit on 4×6, A4 or US Letter paper.",
    "Passport & visa photo size finder",
    "Passport & Visa Photo Size Finder",
    passport_body,
    passport_faqs,
    [f"assets/print-math.js?v={TOOL_V}", f"assets/passport-tool.js?v={TOOL_V}"],
    "tool-passport-sizes",
    "Build your passport sheet in seconds — on your phone.",
    "Photo Print includes 9 built-in passport & ID presets, on-device auto-framing, head-size guides, cut lines, AirPrint/Android printing, true-size PDF and 300 dpi 4 × 6 lab JPEGs.",
)

# 3. Photo Frame & Mat Size Calculator
frame_body = """
<p class="answer">Choose your photo print size and mat border to get the exact frame size to buy, the mat window opening (with a 3 mm overlap so the print stays secure behind the bevel), the outer wall footprint, and the minimum photo resolution needed for a sharp print.</p>
<section class="calculator card" aria-labelledby="frame-calc-h">
<h2 id="frame-calc-h">Calculate frame &amp; mat dimensions</h2>
<form id="frame-form">
<div class="tool-fields">
<label class="wide">Photo print size<select id="frame-preset">
  <option value="4x6" data-w="4" data-h="6" data-unit="in" data-label="4 × 6 in">4 × 6 in (10.2 × 15.2 cm)</option>
  <option value="5x7" data-w="5" data-h="7" data-unit="in" data-label="5 × 7 in" selected>5 × 7 in (12.7 × 17.8 cm)</option>
  <option value="8x10" data-w="8" data-h="10" data-unit="in" data-label="8 × 10 in">8 × 10 in (20.3 × 25.4 cm)</option>
  <option value="a4" data-w="21" data-h="29.7" data-unit="cm" data-label="A4 (21 × 29.7 cm)">A4 (21 × 29.7 cm)</option>
  <option value="11x14" data-w="11" data-h="14" data-unit="in" data-label="11 × 14 in">11 × 14 in (27.9 × 35.6 cm)</option>
  <option value="13x18" data-w="13" data-h="18" data-unit="cm" data-label="13 × 18 cm">13 × 18 cm</option>
  <option value="20x25" data-w="20" data-h="25" data-unit="cm" data-label="20 × 25 cm">20 × 25 cm</option>
  <option value="30x40" data-w="30" data-h="40" data-unit="cm" data-label="30 × 40 cm">30 × 40 cm</option>
  <option value="custom">Custom print size…</option>
</select></label>
<div class="tool-fields wide" id="frame-custom" hidden>
  <label>Width<input id="frame-w" type="number" min="2" max="200" step="0.5" value="15" inputmode="decimal"></label>
  <label>Height<input id="frame-h" type="number" min="2" max="200" step="0.5" value="20" inputmode="decimal"></label>
  <label>Units<select id="frame-unit"><option value="in">Inches</option><option value="cm" selected>Centimetres</option><option value="mm">Millimetres</option></select></label>
</div>
<label>Mat border<select id="frame-mat-mode">
  <option value="recommended" selected>Recommended mat (⅕ shorter side, 2.5–6 cm)</option>
  <option value="none">No mat (full-bleed frame)</option>
  <option value="custom">Custom mat width (cm)</option>
</select></label>
<label id="frame-mat-custom-wrap" hidden>Custom mat width (cm)<input id="frame-mat-custom" type="number" min="0" max="15" step="0.5" value="4" inputmode="decimal"></label>
<label>Frame moulding width (cm)<input id="frame-moulding" type="number" min="0.5" max="10" step="0.2" value="2.0" inputmode="decimal"></label>
</div>
<noscript><p>Enable JavaScript for interactive frame calculations, or use the standard mat &amp; frame pairing table below.</p></noscript>
</form>
<div id="frame-result" class="tool-result" aria-live="polite"><span class="result-count">17.8 × 22.9 cm</span><p><strong>Frame size to buy (inside rabbet):</strong> 17.8 × 22.9 cm (7 × 9 in) for a 5 × 7 in print with a 2.5 cm mat.</p></div>
<figure id="frame-preview" class="sheet-preview"></figure>
<p class="fine">Recommended mat uses the same rule as Photo Print’s <strong>See it framed</strong> preview: one-fifth of the print’s shorter side, clamped between 2.5 cm and 6 cm.</p>
</section>

<h2 id="standard-frame-mat-pairings">Standard photo, mat &amp; frame pairings</h2>
<div class="table-wrap"><table>
<caption>Common ready-made frame sizes paired with standard print sizes and 300 PPI pixel minimums.</caption>
<thead><tr><th scope="col">Photo print</th><th scope="col">Common matted frame</th><th scope="col">Mat border (approx.)</th><th scope="col">300 PPI pixels</th></tr></thead>
<tbody>
<tr><th scope="row">4 × 6 in (10.2 × 15.2 cm)</th><td>5 × 7 in or 8 × 10 in</td><td>1.3 cm (½ in) or 5.1 cm (2 in)</td><td>1200 × 1800 px</td></tr>
<tr><th scope="row">5 × 7 in (12.7 × 17.8 cm)</th><td>8 × 10 in</td><td>3.8 cm (1.5 in)</td><td>1500 × 2100 px</td></tr>
<tr><th scope="row">8 × 10 in (20.3 × 25.4 cm)</th><td>11 × 14 in</td><td>3.8–5.1 cm (1.5–2 in)</td><td>2400 × 3000 px</td></tr>
<tr><th scope="row">A4 (21 × 29.7 cm)</th><td>30 × 40 cm</td><td>4.5–5.1 cm</td><td>2481 × 3508 px</td></tr>
<tr><th scope="row">13 × 18 cm</th><td>21 × 30 cm (A4 frame)</td><td>4–6 cm</td><td>1536 × 2126 px</td></tr>
</tbody></table></div>

<h2 id="see-it-framed-in-app">Preview your actual photo in a frame before printing</h2>
<p>Numbers tell you whether a frame fits your wall, but seeing the photo itself inside black, white, oak or walnut moulding — on a shelf or hanging on a wall — makes picking the right size effortless. Photo Print 1.15 on iPhone, iPad and Android includes <strong>See it framed</strong> right on the Photo detail and Export screens, including for circle, oval and heart cut shapes.</p>

<h2 id="more-frame-tools">More tools and guides</h2>
<ul>
<li><a href="photo-print-quality-checker.html">Check whether your photo is sharp enough for a larger frame</a></li>
<li><a href="photo-crop-calculator.html">See what 5 × 7, 8 × 10 or A4 crops off your photo</a></li>
<li><a href="print-photo-specific-size-iphone.html">How to print a photo at a specific size for any frame</a></li>
<li><a href="tools.html">All free photo printing tools</a></li>
</ul>
"""

frame_faqs = [
    ("How wide should a photo mat border be?", "A balanced mat is typically around one-fifth of the print’s shorter side (about 2.5 to 6 cm, or 1 to 2.5 inches). Larger frames often pair a 5 × 7 print with an 8 × 10 frame, or an 8 × 10 print with an 11 × 14 frame."),
    ("Should the mat opening be the exact same size as the print?", "No — make the mat window opening about 3 mm (⅛ inch) smaller on every side (6 mm smaller overall in width and height) so the edges of the photo stay tucked behind the mat bevel instead of falling through."),
    ("Can I preview my photo in a frame on my phone before printing?", "Yes. Photo Print 1.15 on iPhone, iPad and Android includes See it framed, showing any placed photo or cut shape inside a black, white, oak or walnut frame (with or without a mat) on a shelf or wall."),
    ("What if my frame has an unusual opening like 14 × 19 cm?", "Measure the frame’s inside opening in mm or cm, enter that exact custom size in Photo Print, and print on A4 or Letter at 100% scale. Photo Print never shrinks your photo to fit."),
]

build_tool_page(
    "photo-frame-mat-calculator.html",
    "Photo Frame & Mat Size Calculator (Exact Print & Border)",
    "Calculate exact frame size, mat border width, mat window opening (with 3 mm overlap) and 300 PPI resolution for any photo print in inches or cm.",
    "Photo frame & mat size calculator",
    "Photo Frame & Mat Size Calculator",
    frame_body,
    frame_faqs,
    [f"assets/frame-mat-tool.js?v={TOOL_V}"],
    "tool-frame-mat",
    "Preview your photo framed — then print the exact size.",
    "Photo Print lets you enter any frame size in inches, cm or mm, preview your print framed on a shelf or wall, and print via AirPrint, Android Print, PDF or a 300 dpi photo-lab JPEG.",
)
