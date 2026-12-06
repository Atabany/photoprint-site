#!/usr/bin/env python3
"""Generate Wave 2 high-intent guides & add FAQPage JSON-LD to the remaining 11 guides.

New guides generated:
  1. print-india-passport-oci-pan-photos.html      (ct=guide-india-id)
  2. print-canada-50x70-mm-passport-photo.html     (ct=guide-ca-50x70)
  3. print-5x7-8x10-photos-exact-size.html         (ct=guide-5x7-8x10)
  4. print-japan-resume-30x40-mm-l-size-photo.html (ct=guide-jp-30x40)

Run afterwards:
  python3 _ops/get_app.py && python3 _ops/update_rating.py --apply && python3 _ops/validate.py
"""
from pathlib import Path
import html, json, re

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://usephotoprint.com/"
DATE = "2026-12-06"
UPDATED = "6 December 2026"
OG_IMG = BASE + "assets/og-photo-print.png"
OG_ALT = "Photo Print: Size & Layout — exact photo sizes, passport sheets, cut shapes and framed previews"
CSS_V = "2026112605"
JS_V = "2026112604"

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


def build_guide(filename, title, desc, h1, toc_items, body_html, faqs, ct, cta_heading, cta_copy):
    assert len(title) <= 60, (filename, "title", len(title), title)
    assert len(desc) <= 155, (filename, "desc", len(desc), desc)
    assert len(ct) <= 30, ct
    url = BASE + filename
    article_schema = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": title,
        "name": title,
        "description": desc,
        "url": url,
        "datePublished": DATE,
        "dateModified": DATE,
        "author": {"@type": "Person", "name": "Mohamed Elatabany", "url": BASE + "about.html"},
        "mainEntityOfPage": url,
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
            {"@type": "ListItem", "position": 2, "name": "Printing guides", "item": BASE + "guides.html"},
            {"@type": "ListItem", "position": 3, "name": title, "item": url},
        ],
    }
    toc_html = (
        '<nav class="article-toc" aria-label="In this guide"><strong>In this guide</strong><ul>'
        + "".join(f'<li><a href="#{aid}">{html.escape(label)}</a></li>' for aid, label in toc_items)
        + '<li><a href="#faq">Frequently asked questions</a></li></ul></nav>'
    )
    faq_html = "\n".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in faqs)
    cta = (
        f'<p class="article-end">Written by <a href="about.html">Mohamed Elatabany</a>, developer of Photo Print. '
        f'<a href="support.html">Send a correction or ask for help</a>.</p>'
        f'<aside class="guide-cta"><h2 id="get-the-app">{html.escape(cta_heading)}</h2><p>{cta_copy}</p>'
        f'<div class="cta-row"><img src="assets/app-icon.png" width="56" height="56" alt="Photo Print app icon">'
        f'<a class="store" href="https://apps.apple.com/app/apple-store/id6808903369?pt=127826363&amp;ct={ct}&amp;mt=8" aria-label="Download Photo Print on the App Store"><img src="assets/app-store-badge.svg" width="168" height="56" alt="Download on the App Store"></a> '
        f'<a class="store store-play" href="https://play.google.com/store/apps/details?id=com.atabany.photoprint&amp;utm_source=usephotoprint&amp;utm_campaign={ct}" aria-label="Get Photo Print on Google Play"><img src="assets/google-play-badge.svg" width="189" height="56" alt="Get it on Google Play"></a></div>'
        f'<!--app-rating--><!--/app-rating-->'
        f'<div class="qr-card"><img src="assets/qr-page.svg" width="112" height="112" alt="QR code that opens Photo Print in your phone’s app store">'
        f'<p><strong>Scan to download</strong>Point your phone’s camera here. It opens the App Store on iPhone or Google Play on Android.</p></div></aside>'
    )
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
        f'<script type="application/ld+json">{json.dumps(article_schema, ensure_ascii=False)}</script>'
        f'<script type="application/ld+json">{json.dumps(faq_schema, ensure_ascii=False)}</script>'
        f'<script type="application/ld+json">{json.dumps(bc_schema, ensure_ascii=False)}</script>'
        f'<script src="assets/get-app.js?v={JS_V}" defer></script></head><body>{HEADER}'
        f'<nav class="breadcrumbs" aria-label="Breadcrumb"><a href="index.html">Photo Print</a><span aria-hidden="true">/</span><a href="guides.html">Printing guides</a></nav>'
        f'<h1>{html.escape(h1)}</h1>'
        f'<p class="updated">By <a href="about.html">Mohamed Elatabany</a> · Updated {UPDATED}</p>'
        f'{body_html.replace("<!--TOC-->", toc_html)}'
        f'<h2 id="faq">Frequently asked questions</h2>{faq_html}'
        f'{cta}{FOOTER}</body></html>'
    )
    (ROOT / filename).write_text(doc, encoding="utf-8")
    print(f"Built {filename:56s} | T:{len(title):2d}/60 | D:{len(desc):3d}/155")


# 1. India Passport, OCI & PAN Card Photos
build_guide(
    "print-india-passport-oci-pan-photos.html",
    "Print Indian Passport, OCI & PAN Photos (Exact Size)",
    "Exact sizes for Indian passport (35×45 mm), OCI & visa (2×2 in / 51×51 mm) and PAN card (25×35 mm) sheets on 4×6 or A4 from iPhone and Android.",
    "How to print Indian passport, OCI and PAN card photos at exact size",
    [
        ("india-sizes", "Indian passport, OCI, visa and PAN sizes compared"),
        ("copies-per-sheet", "How many copies fit on 4 × 6 and A4 paper"),
        ("step-by-step", "Print at home or export a 4 × 6 studio JPEG"),
        ("check-before-submitting", "Measure and verify before submitting"),
    ],
    """
<p class="answer">Indian document applications use three distinct physical photo sizes: <strong>2 × 2 inches (51 × 51 mm)</strong> for Indian passports, OCI cards and US visas applied through Passport Seva / VFS Global, <strong>35 × 45 mm</strong> for standard Indian/Schengen visa and exam forms, and <strong>25 × 35 mm</strong> for PAN card applications. On a single borderless 4 × 6 inch print, you can fit <strong>6 copies of 2 × 2 in</strong>, <strong>8 copies of 35 × 45 mm</strong> (with 2 mm cut spacing), or <strong>14 copies of 25 × 35 mm</strong>.</p>
<!--TOC-->
<h2 id="india-sizes">Indian passport, OCI, visa and PAN sizes compared</h2>
<div class="table-wrap"><table>
<caption>Common Indian ID and visa photo dimensions at 300 PPI (check your current application form before printing).</caption>
<thead><tr><th scope="col">Document</th><th scope="col">Physical size</th><th scope="col">Pixels at 300 PPI</th><th scope="col">4 × 6 borderless</th><th scope="col">A4 (5 mm margin, 2 mm gap)</th></tr></thead>
<tbody>
<tr><th scope="row">Indian Passport / OCI / US Visa</th><td>2 × 2 in (50.8 × 50.8 mm)</td><td>600 × 600 px</td><td>6 copies (0 mm gap)</td><td>15 copies</td></tr>
<tr><th scope="row">Indian e-Visa / Schengen / Exam ID</th><td>35 × 45 mm</td><td>413 × 531 px</td><td>8 copies (2 mm gap)</td><td>30 copies</td></tr>
<tr><th scope="row">PAN Card (NSDL / UTIITSL)</th><td>25 × 35 mm</td><td>295 × 413 px</td><td>14 copies (2 mm gap)</td><td>54 copies</td></tr>
</tbody></table></div>
<p class="fine">Dimensions follow standard published portal guidance; Passport Seva, VFS Global, NSDL and exam boards occasionally update background or head-proportion rules. Photo Print sets exact physical dimensions and does not verify official acceptance.</p>

<h2 id="copies-per-sheet">How many copies fit on 4 × 6 and A4 paper</h2>
<ul>
  <li><strong>4 × 6 inch glossy/matte photo paper (101.6 × 152.4 mm):</strong> Best for local photo studios, online print services and home photo printers. Choose 0 mm margins and 0 mm spacing for six exact 2 × 2 inch photos (2 × 3 grid), or 2 mm spacing for eight 35 × 45 mm photos.</li>
  <li><strong>A4 paper (210 × 297 mm):</strong> Best for home inkjet printers and printing multiple family members on one sheet. With standard 5 mm printer margins and 2 mm cut spacing, A4 fits <strong>15 copies of 2 × 2 in</strong>, <strong>30 copies of 35 × 45 mm</strong>, or <strong>54 copies of 25 × 35 mm</strong>.</li>
</ul>
<p>Want to test another exam or visa size? Check our <a href="passport-photo-size-checker.html">Country Passport Size Finder</a> or <a href="photos-per-page-calculator.html">Photos Per Page Calculator</a>.</p>

<h2 id="step-by-step">Print at home or export a 4 × 6 studio JPEG</h2>
<ol>
  <li>Open <strong>Photo Print: Size &amp; Layout</strong> on iPhone, iPad or Android and choose <strong>Passport &amp; ID</strong>.</li>
  <li>Select the built-in <strong>2 × 2 in</strong> or <strong>35 × 45 mm</strong> preset — or enter custom <strong>25 × 35 mm</strong> for PAN cards.</li>
  <li>Pick a clear front-facing portrait taken against a plain wall in even daylight. Use the head-size guide and optional on-device white background if allowed by your issuing authority.</li>
  <li>Turn on <strong>Cut guides</strong> so trimming with scissors or a trimmer stays straight.</li>
  <li>Print directly on A4 or 4 × 6 at home, save a <strong>true-size PDF</strong> (print at <strong>Actual Size / 100%</strong>), or tap <strong>No printer? Use a photo lab</strong> to export a borderless <strong>300 dpi 4 × 6 JPEG</strong> for any local photo shop.</li>
</ol>

<h2 id="check-before-submitting">Measure and verify before submitting</h2>
<p>Always measure one cut photo with a centimetre/millimetre ruler before sticking it onto a PAN or passport form. If prints come out slightly enlarged or shrunk, disable <em>Fit to page</em> or <em>Borderless auto-enlargement</em> and test once with our <a href="print-printer-test-sheet.html">free 100% scale printer test sheet</a>. Also see our <a href="print-2x2-photos-iphone.html">2 × 2 inch guide</a> and <a href="print-35x45-mm-photos-iphone.html">35 × 45 mm guide</a>.</p>
""",
    [
        ("What is the photo size for an Indian passport and OCI card?", "Indian passport and OCI physical applications generally require 2 × 2 inch (51 × 51 mm) square photos with a plain white background and full face visible. Always check the latest Passport Seva or VFS Global checklist before printing."),
        ("What size is a PAN card photo in millimetres?", "Standard Indian PAN card applications (NSDL / Protean and UTIITSL) specify 25 × 35 mm (2.5 × 3.5 cm). You can enter 25 × 35 mm as a custom size in Photo Print and fit 14 copies on one 4 × 6 sheet or 54 on A4."),
        ("How many 35 × 45 mm photos fit on one 4 × 6 sheet?", "With borderless 4 × 6 paper and 2 mm cut spacing, up to 8 copies of 35 × 45 mm fit when rotated cleanly across the sheet, or 6 copies in a wide-margin grid. On A4 with 5 mm margins, 30 copies fit."),
        ("Does Photo Print upload my passport photo to a server?", "No. Cropping, face auto-framing, background replacement, PDF creation and 300 dpi JPEG export run 100% on your iPhone, iPad or Android phone with no account required."),
    ],
    "guide-india-id",
    "Make exact Indian passport, OCI & PAN sheets",
    "Choose 2 × 2 in, 35 × 45 mm or custom 25 × 35 mm, pack copies onto 4 × 6 or A4 with cut guides, and print at home or export a 300 dpi studio JPEG.",
)

# 2. Canada 50 × 70 mm Passport & Visa Photos
build_guide(
    "print-canada-50x70-mm-passport-photo.html",
    "Print Canada 50 × 70 mm Passport & Visa Photos",
    "Exact Canadian passport and visa photo size (50 × 70 mm), head height (31–36 mm), copies per 4×6 or Letter sheet, and commercial stamp rules.",
    "How to size and print Canada 50 × 70 mm passport and visa photos",
    [
        ("canada-spec", "Canada 50 × 70 mm exact dimensions and head height"),
        ("studio-stamp-rule", "Important IRCC rule: commercial photographer stamp"),
        ("sheet-counts", "How many 50 × 70 mm photos fit on 4 × 6, Letter and A4"),
        ("step-by-step", "Making a 50 × 70 mm sheet on iPhone or Android"),
    ],
    """
<p class="answer">Canadian passport, citizenship and permanent resident photos are larger than US (2 × 2 in) and UK/EU (35 × 45 mm) photos: the exact physical size is <strong>50 × 70 mm (2 × 2¾ inches)</strong> with a head height from chin to crown of <strong>31 to 36 mm</strong>. On borderless <strong>4 × 6 inch</strong> paper, <strong>4 copies</strong> fit cleanly when spacing is set to 0 mm (or <strong>2 copies</strong> with a 2 mm gap); US Letter holds <strong>13 copies</strong> and A4 holds <strong>14 copies</strong>.</p>
<!--TOC-->
<h2 id="canada-spec">Canada 50 × 70 mm exact dimensions and head height</h2>
<div class="table-wrap"><table>
<caption>Canadian 50 × 70 mm photo measurements and print sheet capacity (verify current IRCC rules before submission).</caption>
<thead><tr><th scope="col">Metric</th><th scope="col">Specification</th></tr></thead>
<tbody>
<tr><th scope="row">Physical print size</th><td>50 mm wide × 70 mm high (approx. 1.97 × 2.76 in)</td></tr>
<tr><th scope="row">Head height (chin to crown)</th><td>31 mm to 36 mm (1¼ to 1 7/16 in)</td></tr>
<tr><th scope="row">Pixels at 300 PPI</th><td>591 × 827 px minimum</td></tr>
<tr><th scope="row">Copies on borderless 4 × 6 in</th><td>4 copies (0 mm gap) · 2 copies (2 mm gap)</td></tr>
<tr><th scope="row">Copies on US Letter (¼ in margin, 2 mm gap)</th><td>13 copies (landscape)</td></tr>
<tr><th scope="row">Copies on A4 (5 mm margin, 2 mm gap)</th><td>14 copies (landscape)</td></tr>
</tbody></table></div>

<h2 id="studio-stamp-rule">Important IRCC rule: commercial photographer stamp</h2>
<p>Before printing Canadian passport photos at home, check which Canadian application you are submitting:</p>
<ul>
  <li><strong>Canadian paper passport, citizenship and PR card applications:</strong> Immigration, Refugees and Citizenship Canada (IRCC) requires paper photos to be taken by a <strong>commercial photographer or studio</strong>, with the studio’s name, address and date stamped or written on the back of one photo. Self-printed home photos without a commercial studio stamp are rejected for paper Canadian passports.</li>
  <li><strong>Digital uploads, non-passport Canadian visas, work/study permits, school/work badges and international IDs using 50 × 70 mm:</strong> Many secondary ID cards, club passes, foreign visa forms and test layouts accept exact 50 × 70 mm prints prepared on your own phone or printed at a lab.</li>
</ul>
<p class="fine">Photo Print formats exact physical dimensions with a built-in <strong>50 × 70 mm</strong> preset and head-size guide; it does not certify compliance with IRCC rules.</p>

<h2 id="sheet-counts">Why 50 × 70 mm spacing matters on 4 × 6 paper</h2>
<p>A 4 × 6 inch sheet measures <strong>101.6 × 152.4 mm</strong>. Two 50 mm photos side by side measure <strong>100 mm</strong> — leaving only <strong>1.6 mm</strong> of total width. If you leave spacing at 2 mm, two columns become 102 mm and exceed 101.6 mm, dropping the sheet from 4 copies to 2 copies. Setting spacing to <strong>0 mm</strong> (or <strong>1 mm</strong>) with borderless margins fits all <strong>4 exact 50 × 70 mm copies</strong> on one 4 × 6 sheet without shrinking a single millimetre.</p>
<p>Compare every country’s dimensions in our <a href="passport-photo-size-checker.html">Country Passport Size Finder</a> or verify sheet packing in the <a href="photos-per-page-calculator.html">Photos Per Page Calculator</a>.</p>

<h2 id="step-by-step">Making a 50 × 70 mm sheet on iPhone or Android</h2>
<ol>
  <li>Open <strong>Photo Print: Size &amp; Layout</strong> and tap <strong>Passport &amp; ID</strong>.</li>
  <li>Choose the built-in <strong>50 × 70 mm (Canada)</strong> preset.</li>
  <li>Position your portrait using the head-size guide, then set your sheet to <strong>4 × 6</strong> (0 mm spacing for 4 copies), <strong>US Letter</strong> (13 copies), or <strong>A4</strong> (14 copies).</li>
  <li>Print via AirPrint / Android Print, save a true-size PDF (print at <strong>Actual Size / 100%</strong>), or export a <strong>300 dpi 4 × 6 lab JPEG</strong>. Measure with a ruler after printing.</li>
</ol>
""",
    [
        ("Can I print Canadian passport photos at home?", "For official paper Canadian passports and PR cards, IRCC requires photos taken by a commercial photographer with the studio’s name, address and date on the back. Self-printed 50 × 70 mm sheets are useful for secondary IDs, passes, test layouts, or applications that do not require a commercial studio stamp."),
        ("Why do only 2 copies of 50 × 70 mm fit on 4 × 6 sometimes?", "Because 4 × 6 inches is 101.6 mm wide and two 50 mm photos need 100 mm. Any gap wider than 1.6 mm forces the second column off the page unless you shrink the photos (which Photo Print refuses to do). Set spacing to 0 mm or 1 mm to fit 4 exact copies."),
        ("How many pixels is 50 × 70 mm at 300 DPI?", "At 300 pixels per inch, 50 × 70 mm equals 591 × 827 pixels. Photo Print checks your image’s effective PPI before printing so you know whether it will look sharp."),
        ("What is the required head height for Canada 50 × 70 mm photos?", "IRCC specifies a head height from chin to crown of the head between 31 mm and 36 mm on a 50 × 70 mm print."),
    ],
    "guide-ca-50x70",
    "Built-in 50 × 70 mm preset, never shrunk",
    "Photo Print includes a dedicated 50 × 70 mm preset with head-size guide, exact 4 × 6 / Letter / A4 layouts, true-size PDF and 300 dpi lab JPEG.",
)

# 3. Print 5×7 and 8×10 Photos at Exact Size
build_guide(
    "print-5x7-8x10-photos-exact-size.html",
    "Print 5×7 & 8×10 Photos at Exact Size (Letter & A4 Guide)",
    "How to print exact 5×7 and 8×10 photos on US Letter or A4 without shrinking, why 8×10 fails with A4 margins, and how to preview prints framed.",
    "How to print 5 × 7 and 8 × 10 photos at exact size on Letter or A4",
    [
        ("exact-measurements", "5 × 7 and 8 × 10 exact sizes and pixel minimums"),
        ("a4-margin-trap", "Why 8 × 10 fails on A4 with normal margins (and the fix)"),
        ("aspect-ratio-crop", "Avoid surprise head cuts: 3:2 phone photos vs 5×7 and 8×10"),
        ("frame-and-mat", "Choose a frame and mat before you print"),
    ],
    """
<p class="answer">Two <strong>5 × 7 inch</strong> (127 × 177.8 mm) photos fit cleanly on one <strong>US Letter</strong> or <strong>A4</strong> sheet with standard margins. An <strong>8 × 10 inch</strong> (203.2 × 254 mm) photo fits on US Letter with ¼-inch margins, but on <strong>A4 paper (210 × 297 mm)</strong> its 203.2 mm width exceeds standard 5 mm margins (200 mm printable area) — so you must set margins to <strong>0–3 mm</strong> on A4 so your printer doesn’t quietly shrink it.</p>
<!--TOC-->
<h2 id="exact-measurements">5 × 7 and 8 × 10 exact sizes and pixel minimums</h2>
<div class="table-wrap"><table>
<caption>Exact physical dimensions, minimum sharp pixel counts, and sheet capacity for standard frame sizes.</caption>
<thead><tr><th scope="col">Print size</th><th scope="col">Exact mm</th><th scope="col">Aspect ratio</th><th scope="col">Sharp at 300 PPI</th><th scope="col">Good at 200 PPI</th><th scope="col">Copies on US Letter</th><th scope="col">Copies on A4</th></tr></thead>
<tbody>
<tr><th scope="row">4 × 6 in (10 × 15 cm)</th><td>101.6 × 152.4 mm</td><td>2 : 3</td><td>1200 × 1800 px</td><td>800 × 1200 px</td><td>2 (with margin)</td><td>2 (with margin)</td></tr>
<tr><th scope="row">5 × 7 in (13 × 18 cm)</th><td>127.0 × 177.8 mm</td><td>5 : 7</td><td>1500 × 2100 px</td><td>1000 × 1400 px</td><td>2 (¼ in margin)</td><td>2 (5 mm margin)</td></tr>
<tr><th scope="row">8 × 10 in (20 × 25 cm)</th><td>203.2 × 254.0 mm</td><td>4 : 5</td><td>2400 × 3000 px</td><td>1600 × 2000 px</td><td>1 (¼ in margin)</td><td>1 (0–3 mm margin only)</td></tr>
</tbody></table></div>

<h2 id="a4-margin-trap">Why 8 × 10 fails on A4 with normal margins (and the fix)</h2>
<p>A4 paper is slightly narrower than US Letter: <strong>210 mm</strong> vs <strong>215.9 mm</strong>. An 8 × 10 inch print is <strong>203.2 mm wide</strong>, leaving only <strong>6.8 mm total</strong> (3.4 mm left + 3.4 mm right) across an A4 sheet. Most desktop print dialogs apply a 5 mm or 6 mm default margin and silently scale the image down to 96–98%, leaving a gap inside your 8 × 10 frame.</p>
<p>To keep an 8 × 10 print true to size on A4: set page margins to <strong>0 mm</strong> (borderless mode) or <strong>3 mm</strong> in Photo Print, export or print at <strong>100% / Actual Size</strong>, and verify the 203.2 mm width with a ruler. Photo Print refuses to shrink a photo when margins are too tight — it warns you immediately instead.</p>

<h2 id="aspect-ratio-crop">Avoid surprise head cuts: 3:2 phone photos vs 5×7 and 8×10</h2>
<p>Most iPhone and Android cameras shoot in <strong>4:3</strong> (or 3:2 on DSLRs), which matches neither 5:7 nor 4:5 (8×10) exactly. Standard photo apps auto-crop from the center and slice off foreheads or feet.</p>
<ul>
  <li><strong>Fill mode (drag &amp; zoom):</strong> Covers the entire 5 × 7 or 8 × 10 area while letting you position the exact crop before printing.</li>
  <li><strong>Fit mode:</strong> Keeps 100% of your photo intact inside the chosen frame dimension with clean white margins on the narrower sides.</li>
</ul>
<p>Check exactly how much will be cropped before printing with our <a href="photo-crop-calculator.html">Photo Crop Calculator</a> and <a href="photo-print-quality-checker.html">Print Quality (PPI) Checker</a>.</p>

<h2 id="frame-and-mat">Choose a frame and mat before you print</h2>
<p>Not sure whether a 5 × 7 print with a white mat or a full 8 × 10 looks better on your wall or shelf? Use our free <a href="photo-frame-mat-calculator.html">Photo Frame &amp; Mat Size Calculator</a> to check outer frame sizes, or open <strong>See it framed</strong> inside <strong>Photo Print: Size &amp; Layout</strong> to picture your actual photo inside a black, white, oak or walnut frame — with or without a mat — on a shelf or wall before using photo paper.</p>
""",
    [
        ("How many 5 × 7 photos fit on one A4 or US Letter page?", "Two exact 5 × 7 inch (127 × 177.8 mm) photos fit on one US Letter or A4 sheet when placed side by side in landscape orientation with standard margins."),
        ("Can I print an exact 8 × 10 photo on A4 paper?", "Yes, because A4 is 210 × 297 mm and 8 × 10 inches is 203.2 × 254 mm. However, you must reduce A4 margins to 3 mm or 0 mm (borderless) and disable Fit-to-Page scaling so the printer does not shrink it."),
        ("How many megapixels do I need for a sharp 8 × 10 print?", "For crisp 300 PPI gallery quality, 8 × 10 requires 2400 × 3000 pixels (7.2 MP). For normal wall-viewing distance at 200 PPI, 1600 × 2000 pixels (3.2 MP) still prints cleanly."),
        ("Can I preview my 5 × 7 or 8 × 10 print in a frame first?", "Yes. Photo Print includes See it framed on iPhone, iPad and Android so you can view any photo or cut shape in a black, white, oak or walnut frame on a shelf or wall before printing."),
    ],
    "guide-5x7-8x10",
    "Print exact 5 × 7 & 8 × 10 sheets — see them framed first",
    "Type any inch, cm or mm size, check print PPI, preview your photo framed on a shelf or wall, and print at 100% scale with AirPrint, Android Print or PDF.",
)

# 4. Japan 30 × 40 mm Résumé (Rirekisho) & L-Size Photo Guide
build_guide(
    "print-japan-resume-30x40-mm-l-size-photo.html",
    "Print Japan 30 × 40 mm Résumé & L-Size ID Photos",
    "Exact sizes for Japanese résumé (rirekisho 30×40 mm), passport & My Number (35×45 mm) and driver’s license (24×30 mm) on L-size, 4×6 or A4.",
    "How to print Japan 30 × 40 mm résumé and ID photos on L-size or A4",
    [
        ("japan-id-table", "Japan ID & résumé photo sizes (mm, pixels and sheet counts)"),
        ("l-size-vs-4x6", "Japanese L-size (89 × 127 mm) vs standard 4 × 6 paper"),
        ("konbini-and-home", "Printing at home or at a convenience-store kiosk"),
        ("step-by-step", "Make an exact 30 × 40 mm sheet on your phone"),
    ],
    """
<p class="answer">Japanese job résumés (<em>rirekisho</em> / 履歴書) require exact <strong>30 × 40 mm</strong> portraits, Japanese passports and My Number cards require <strong>35 × 45 mm</strong>, and Japanese driver’s licenses require <strong>24 × 30 mm</strong>. On standard Japanese <strong>L-size (89 × 127 mm)</strong> photo paper with 2 mm cut spacing, you can fit <strong>8 copies of 30 × 40 mm</strong>, <strong>5 copies of 35 × 45 mm</strong>, or <strong>12 copies of 24 × 30 mm</strong>; on standard <strong>4 × 6 inch</strong> paper, <strong>9 copies of 30 × 40 mm</strong> fit.</p>
<!--TOC-->
<h2 id="japan-id-table">Japan ID &amp; résumé photo sizes (mm, pixels and sheet counts)</h2>
<div class="table-wrap"><table>
<caption>Standard Japanese ID photo dimensions and exact copies per sheet (verified with 2 mm cut spacing).</caption>
<thead><tr><th scope="col">Document</th><th scope="col">Exact size</th><th scope="col">300 PPI pixels</th><th scope="col">L-size (89 × 127 mm)</th><th scope="col">4 × 6 in (101.6 × 152.4 mm)</th><th scope="col">A4 (5 mm margin)</th></tr></thead>
<tbody>
<tr><th scope="row">Résumé (履歴書 / Rirekisho)</th><td>30 × 40 mm</td><td>354 × 472 px</td><td>8 copies</td><td>9 copies</td><td>42 copies</td></tr>
<tr><th scope="row">Passport / My Number (パスポート・マイナンバー)</th><td>35 × 45 mm</td><td>413 × 531 px</td><td>5 copies</td><td>8 copies</td><td>30 copies</td></tr>
<tr><th scope="row">Driver’s License (運転免許証)</th><td>24 × 30 mm</td><td>283 × 354 px</td><td>12 copies</td><td>16 copies</td><td>63 copies</td></tr>
</tbody></table></div>

<h2 id="l-size-vs-4x6">Japanese L-size (89 × 127 mm) vs standard 4 × 6 paper</h2>
<p>In Japan, the default photo print size at home printers and convenience-store multi-copy machines is <strong>L-size (L判: 89 × 127 mm / 3.5 × 5 in)</strong>, which is smaller than international 4 × 6 inch (KG / ハガキ-adjacent 101.6 × 152.4 mm) paper. If you export a 4 × 6 layout and print it onto L-size paper with auto-fit turned on, every 30 × 40 mm portrait shrinks to ~25 × 33 mm.</p>
<p>Always match your layout paper size to the physical paper you will print on — use <strong>A4</strong> or <strong>4 × 6 (KG)</strong> in Photo Print when printing on those sheets, and turn off borderless auto-enlargement whenever possible.</p>

<h2 id="konbini-and-home">Printing at home or at a convenience-store kiosk</h2>
<ul>
  <li><strong>Home printer (AirPrint / Android Print):</strong> Print directly onto A4 glossy/matte photo paper or 4 × 6 photo paper at 100% scale with cut guides enabled.</li>
  <li><strong>True-size PDF (A4):</strong> Export a true-size A4 PDF from Photo Print and print it on A4 paper at a convenience store or office printer with <strong>Actual Size / 等倍 (100%)</strong> selected. Measure one cut portrait (30 × 40 mm) with a millimetre ruler before attaching it to your résumé.</li>
</ul>
<p>Looking for Japanese-language overview? Visit our <a href="ja/">Japanese Photo Print page (日本語)</a> or check all country sizes in the <a href="passport-photo-size-checker.html">Country Passport Size Finder</a>.</p>

<h2 id="step-by-step">Make an exact 30 × 40 mm sheet on your phone</h2>
<ol>
  <li>Open <strong>Photo Print: Size &amp; Layout</strong> on iPhone, iPad or Android and choose <strong>Passport &amp; ID</strong>.</li>
  <li>Pick the built-in <strong>30 × 40 mm (Japan résumé)</strong> or <strong>35 × 45 mm</strong> preset — or type custom <strong>24 × 30 mm</strong> for a driver’s license.</li>
  <li>Frame your portrait cleanly on device, enable thin cut guides, and export a true-size PDF or 300 dpi lab JPEG.</li>
</ol>
""",
    [
        ("What size is a Japanese résumé (rirekisho) photo?", "Standard Japanese résumés require a 30 × 40 mm portrait (3 × 4 cm). Photo Print includes 30 × 40 mm as a built-in ID preset."),
        ("How many 30 × 40 mm photos fit on an A4 or 4 × 6 sheet?", "With 2 mm cut spacing, 9 copies of 30 × 40 mm fit on a borderless 4 × 6 sheet and 42 copies fit on an A4 sheet with 5 mm margins."),
        ("Can I print a 4 × 6 JPEG onto Japanese L-size paper?", "No — L-size is 89 × 127 mm while 4 × 6 is 101.6 × 152.4 mm. Printing a 4 × 6 sheet on L-size shrinks every photo by about 14%. Match your layout paper to the physical paper (or export an A4 true-size PDF printed at 100%)."),
        ("What size is a Japanese passport and My Number card photo?", "Both Japanese passports and My Number cards use 35 × 45 mm with a plain light background and unobstructed face. Always verify current MOFA / J-LIS guidelines before applying."),
    ],
    "guide-jp-30x40",
    "Built-in 30 × 40 mm & 35 × 45 mm presets",
    "Make exact-millimetre Japanese résumé, passport and ID sheets on iPhone, iPad and Android — 100% private on your device.",
)

# ---------------------------------------------------------------------------
# Inject FAQPage JSON-LD (and matching concise visible FAQ if none exists)
# into the remaining 11 English content pages so 100% of guides/tools have FAQPage!
# ---------------------------------------------------------------------------
EXTRA_FAQS = {
    "airprint-photo-printing-troubleshooting.html": [
        ("Why does AirPrint shrink or crop my photo?", "iOS AirPrint dialogs can apply borderless auto-enlargement or fit a photo to a mismatched paper tray. Exporting a true-size PDF or checking your printer tray’s selected paper size (A4, US Letter or 4 × 6) prevents silent scaling."),
        ("How do I check if my AirPrint printer prints at true 100% size?", "Print Photo Print’s free 100% scale printer test sheet and measure the printed centimetre and inch bars with a ruler before loading photo paper."),
    ],
    "photo-print-resolution-ppi.html": [
        ("What PPI do I need for sharp photo prints?", "300 PPI is the standard benchmark for close-up prints such as passport photos, wallets and 4 × 6 prints. 200–250 PPI still prints well for 5 × 7 and 8 × 10 framed prints viewed from arm’s length."),
        ("Can I check print PPI before using photo paper?", "Yes. Use our free Print Quality Checker tool or check the built-in quality badge inside Photo Print before printing."),
    ],
    "photo-size-calculator.html": [
        ("How do I convert photo inches to millimetres accurately?", "Multiply inches by 25.4 to get exact millimetres (for example, 4 × 6 inches is 101.6 × 152.4 mm and 2 × 2 inches is 50.8 × 50.8 mm)."),
        ("How many pixels do I need at 300 DPI?", "Multiply width and height in inches by 300 (or millimetres divided by 25.4 times 300). For example, 4 × 6 inches at 300 DPI is 1200 × 1800 pixels."),
    ],
    "print-1x1-id-photos-iphone.html": [
        ("What is the exact size of a 1 × 1 inch ID photo in millimetres?", "A 1 × 1 inch photo measures exactly 25.4 × 25.4 mm (300 × 300 pixels at 300 PPI). It is widely used for school, employment and local ID cards in the Philippines and elsewhere."),
        ("How many 1 × 1 photos fit on a 4 × 6 sheet?", "On borderless 4 × 6 inch photo paper with thin cut spacing, up to 20 copies of 1 × 1 inch fit (or 24 copies with 0 mm spacing)."),
    ],
    "print-2x2-photos-iphone.html": [
        ("What is 2 × 2 inches in centimetres and millimetres?", "2 × 2 inches equals 5.08 × 5.08 cm or 50.8 × 50.8 mm (600 × 600 pixels at 300 PPI)."),
        ("How many 2 × 2 passport photos fit on a 4 × 6 sheet?", "Exactly 6 copies of 2 × 2 inches fit in a 2 × 3 grid on a borderless 4 × 6 inch print with 0 mm spacing."),
    ],
    "print-35x45-mm-photos-iphone.html": [
        ("Where is the 35 × 45 mm passport photo size used?", "35 × 45 mm is the standard ICAO passport and visa size used across the UK, EU/Schengen, Australia, New Zealand, Singapore, Japan, South Korea and many other countries."),
        ("How many 35 × 45 mm photos fit on a 4 × 6 or A4 sheet?", "Up to 8 copies fit on a borderless 4 × 6 inch sheet (2 mm spacing) and 30 copies fit on an A4 sheet with 5 mm margins and 2 mm spacing."),
    ],
    "print-35x50-mm-photos-malaysia.html": [
        ("What size is a Malaysian passport photo?", "Malaysian passports require 35 × 50 mm portraits with a plain white background. Photo Print includes a built-in 35 × 50 mm preset."),
        ("How many 35 × 50 mm photos fit on 4 × 6 or A4?", "Up to 6 copies of 35 × 50 mm fit on borderless 4 × 6 paper and 25+ copies fit on A4 with standard margins and cut guides."),
    ],
    "print-4x6-cm-photos-vietnam-thailand.html": [
        ("What is a 4 × 6 cm ID photo in millimetres?", "A 4 × 6 cm portrait used for Vietnam visas, passports and Thai ID/visa applications measures 40 × 60 mm (472 × 709 pixels at 300 PPI) — not to be confused with 4 × 6 inch paper."),
        ("How many 4 × 6 cm (40 × 60 mm) photos fit on a 4 × 6 inch sheet?", "Four exact 40 × 60 mm photos fit cleanly on one 4 × 6 inch (101.6 × 152.4 mm) print with cut guides."),
    ],
    "print-50x60-mm-biometric-photos-turkiye.html": [
        ("What size is a Turkish biometric passport photo?", "Türkiye biometric passports and ID cards use 50 × 60 mm portraits (591 × 709 pixels at 300 PPI) with a plain white background."),
        ("How many 50 × 60 mm photos fit on a 10 × 15 cm (4 × 6 in) sheet?", "Four exact 50 × 60 mm photos fit on a borderless 4 × 6 inch print when spacing is set to 0–1 mm."),
    ],
    "print-photo-pdf-actual-size.html": [
        ("What print setting keeps a PDF at true physical size?", "In Adobe Acrobat, macOS Preview, Chrome or Windows print dialogs, always choose Actual Size or Scale: 100% and turn off Fit to Printable Area or Shrink Oversized Pages."),
        ("Why print a PDF instead of a raw JPEG from a computer?", "A raw JPEG has no fixed physical page size until a print driver guesses it, whereas a true-size PDF locks each photo to exact physical points (72 pt = 1 inch) on a defined A4, Letter or 4 × 6 sheet."),
    ],
    "print-printer-test-sheet.html": [
        ("How do I know if my printer is scaling my photos?", "Print the free A4, US Letter or 4 × 6 test sheet at 100% / Actual Size and measure the printed 10 cm or 4 inch reference bar with a physical ruler. Even a 2–3 mm difference means the printer driver is scaling."),
        ("Is the printer test sheet free inside Photo Print?", "Yes. The printer test sheet is always free in Photo Print (Settings → Check your printer’s size) and does not count against your first free photo output."),
    ],
}

patched = 0
for fname, faqs in EXTRA_FAQS.items():
    p = ROOT / fname
    s = p.read_text(encoding="utf-8")
    if '"FAQPage"' in s:
        continue
    faq_schema = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in faqs
        ],
    }
    script_tag = f'<script type="application/ld+json">{json.dumps(faq_schema, ensure_ascii=False)}</script>'
    s = s.replace("</head>", script_tag + "</head>", 1)
    # Add visible FAQ section right before <p class="article-end"> or <aside class="guide-cta"> so schema matches visible page content!
    if 'id="faq"' not in s:
        faq_block = '<h2 id="faq">Frequently asked questions</h2>' + "".join(
            f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in faqs
        )
        if '<p class="article-end">' in s:
            s = s.replace('<p class="article-end">', faq_block + '<p class="article-end">', 1)
        elif '<aside class="guide-cta">' in s:
            s = s.replace('<aside class="guide-cta">', faq_block + '<aside class="guide-cta">', 1)
    p.write_text(s, encoding="utf-8")
    patched += 1

print(f"Added FAQPage JSON-LD + visible FAQ to {patched} existing pages.")
