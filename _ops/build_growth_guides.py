#!/usr/bin/env python3
"""Generate the five Dec 2026 high-intent SEO & GEO guides and comparisons on usephotoprint.com.

Pages generated:
  1. best-app-to-print-photos-exact-size.html                 (ct=guide-best-exact)
  2. print-passport-wallet-photos-cvs-walgreens-walmart.html  (ct=guide-us-kiosk)
  3. print-passport-photos-boots-dm-photo-kiosk.html          (ct=guide-eu-kiosk)
  4. print-to-size-alternative.html                           (ct=guide-alt-pts)
  5. print-heart-circle-oval-photos.html                      (ct=guide-shapes)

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


# 1. Best App to Print Photos at Exact Size (iPhone & Android)
build_guide(
    "best-app-to-print-photos-exact-size.html",
    "Best Apps to Print Photos at Exact Size (iPhone & Android)",
    "Compare exact-size photo printing apps for iPhone and Android: Photo Print, Print to Size, Perfect Print, FreePrints and built-in phone printing.",
    "Best apps to print photos at exact size (iPhone & Android)",
    [
        ("why-built-in-printing-fails", "Why built-in phone printing stretches or shrinks photos"),
        ("side-by-side", "Side-by-side comparison"),
        ("when-to-pick-each", "Which workflow fits your job"),
        ("how-to-verify", "How to verify any app prints true to size"),
    ],
    """
<p class="answer">Standard phone photo galleries (Apple Photos and Google Photos) have no exact width-and-height box in millimetres or inches — they scale images to fill whatever paper is loaded. To print a photo at an exact physical size on iPhone or Android (such as 2 × 2 in, 35 × 45 mm, wallet prints, or custom frame and locket dimensions), use a dedicated physical-layout app like <strong>Photo Print: Size &amp; Layout</strong> (iOS &amp; Android), <strong>Print to Size</strong> (iOS), or <strong>Perfect Print</strong> (iOS &amp; Android).</p>
<p class="fine"><strong>Disclosure:</strong> This comparison is written by Mohamed Elatabany, the developer of Photo Print: Size &amp; Layout. Details for other apps are taken only from their public App Store and Google Play listings checked on 6 December 2026; unverified features are marked “—”.</p>
<!--TOC-->
<h2 id="why-built-in-printing-fails">Why built-in phone printing stretches or shrinks photos</h2>
<p>Before installing any app, try your phone’s built-in Print sheet if you only need a single full-page photo on matching photo paper (for example, one 4 × 6 photo on 4 × 6 paper). In Apple Photos, tap <strong>Share → Print</strong>; on Android, open the photo and choose <strong>Print</strong> from the menu.</p>
<p>Built-in printing runs into trouble the moment you need a specific physical dimension smaller than the paper — such as six 2 × 2 inch passport photos on a 4 × 6 sheet, four wallet photos on a page, a 15 × 20 mm heart for a locket, or an 8 × 10 print on US Letter — because the system print panel automatically fits images to the printable area rather than letting you type centimetres, millimetres or inches.</p>

<h2 id="side-by-side">Side-by-side comparison</h2>
<div class="table-wrap"><table>
<caption>Exact-size photo printing apps and built-in workflows compared (checked 6 December 2026; “—” means not established from public store listings).</caption>
<thead><tr><th scope="col">App / Workflow</th><th scope="col">Platforms</th><th scope="col">Exact in/cm/mm sizing</th><th scope="col">Cut shapes (heart/circle)</th><th scope="col">Framed preview</th><th scope="col">300 dpi lab JPEG &amp; PDF</th><th scope="col">On-device / no account</th></tr></thead>
<tbody>
<tr><th scope="row">Photo Print: Size &amp; Layout</th><td>iPhone, iPad, Android</td><td>Yes (never shrinks; warns if too large)</td><td>Yes (circle, oval, heart, rounded + cut line)</td><td>Yes (shelf &amp; wall)</td><td>Yes (AirPrint/Android, PDF, 4 × 6 300 dpi JPEG)</td><td>Yes (no upload, no account)</td></tr>
<tr><th scope="row">Print to Size</th><td>iPhone, iPad</td><td>Yes (cm/in on standard sheets)</td><td>—</td><td>—</td><td>AirPrint &amp; PDF</td><td>—</td></tr>
<tr><th scope="row">Perfect Print: Exact Photo</th><td>iPhone, Android</td><td>Yes (cm/in for A4 &amp; ID)</td><td>—</td><td>—</td><td>Print / image export</td><td>—</td></tr>
<tr><th scope="row">FreePrints</th><td>iPhone, Android</td><td>Mail-order fixed lab sizes</td><td>—</td><td>—</td><td>Mail-order delivery only</td><td>No (account &amp; upload to order)</td></tr>
<tr><th scope="row">Apple Photos / Android Print</th><td>Built-in</td><td>No custom mm/in box</td><td>No</td><td>No</td><td>Direct printer only</td><td>Yes</td></tr>
</tbody></table></div>

<h2 id="when-to-pick-each">Which workflow fits your job</h2>
<ul>
<li><strong>Choose built-in Apple Photos / Android Print</strong> if you have a home printer loaded with 4 × 6 photo paper and only need one ordinary 4 × 6 print.</li>
<li><strong>Choose Photo Print: Size &amp; Layout</strong> if you want exact measurements in inches, centimetres or millimetres across iPhone, iPad and Android — with a strict never-shrink layout engine, nine built-in passport/ID presets, exact-size cut shapes (circle, oval, heart, rounded) for lockets and ornaments, a <em>See it framed</em> room preview, print-quality PPI warnings, a free printer test sheet, and export to AirPrint/Android Print, true-size PDF, or a 300 dpi 4 × 6 JPEG for store kiosks. Your first completed output (plus a 24-hour free reprint of those same photos if the first try didn’t come out) and three layouts are included; optional Pro unlocks unlimited exports via subscription or a one-time lifetime unlock.</li>
<li><strong>Choose Print to Size</strong> if you are exclusively on iOS and only need straightforward rectangular custom-size sheet printing without Android parity, cut shapes or framed room previews. (See our full <a href="print-to-size-alternative.html">Print to Size alternative breakdown</a>.)</li>
<li><strong>Choose FreePrints or a mail-order lab app</strong> if you want dozens of ordinary 4 × 6 prints mailed to your door rather than printing exact custom dimensions yourself.</li>
</ul>

<h2 id="how-to-verify">How to verify any app prints true to size</h2>
<ol>
<li>Print a single proof sheet first — or print our <a href="print-printer-test-sheet.html">free printer test sheet</a> with built-in millimetre and inch rulers.</li>
<li>When printing an exported PDF from a Mac or PC, always select <strong>100%</strong> or <strong>Actual Size</strong> and disable <em>Fit to Page</em>.</li>
<li>Measure one printed photo with a ruler before cutting. If a 2 × 2 inch photo measures 49 mm instead of 50.8 mm, check <a href="photo-printed-wrong-size.html">why photos print the wrong size</a>.</li>
</ol>
<p>Want to plan a sheet right in your browser first? Try our free <a href="photos-per-page-calculator.html">photos per page calculator</a>, <a href="passport-photo-size-checker.html">passport photo size finder</a> or <a href="locket-photo-size-calculator.html">locket photo sizer</a>.</p>
""",
    [
        ("What is the best app to print photos at exact size on both iPhone and Android?", "Photo Print: Size & Layout runs natively on iPhone, iPad and Android with the same exact-size layout engine, inches/cm/mm measurements, passport presets, cut shapes, framed previews, PDF and 300 dpi photo-lab JPEG export — all processed locally on your device."),
        ("Why does my phone printer app shrink my photos?", "Most built-in and printer-maker apps turn on Fit to Page or add hidden margins that scale the entire sheet down by 3–6%. Use an exact-size layout app, export at 100% scale, and confirm with a ruler on a test sheet."),
        ("Can I print exact-size photos without owning a home printer?", "Yes. Export a borderless 4 × 6 inch JPEG at 300 dpi (1200 × 1800 px) containing your measured photos, then order a regular 4 × 6 print at any photo kiosk or pharmacy with no border and auto-crop turned off."),
        ("Do exact-size photo apps upload my pictures to the cloud?", "Photo Print processes all photo importing, cropping, face centering, background replacement, PDF and JPEG generation locally on your phone with no account required. Always check each app’s privacy policy before uploading sensitive ID photos."),
    ],
    "guide-best-exact",
    "Print exact sizes on iPhone, iPad & Android.",
    "Enter any width and height in inches, cm or mm — never shrunk to fit. First completed print, PDF or photo-lab JPEG included (with a 24-hour free reprint if your first sheet doesn’t come out right).",
)

# 2. CVS, Walgreens & Walmart 4x6 Passport & Wallet Print Guide (US)
build_guide(
    "print-passport-wallet-photos-cvs-walgreens-walmart.html",
    "Print 4×6 Passport Photos at CVS, Walgreens & Walmart",
    "Save money by printing a 4×6 sheet of six 2×2 passport photos or four wallet prints at CVS, Walgreens or Walmart. Exact upload settings & ruler check.",
    "How to print a 4 × 6 passport or wallet photo sheet at CVS, Walgreens or Walmart",
    [
        ("how-it-works", "How the 4 × 6 photo-sheet method works"),
        ("prepare-sheet", "Step 1: Create an exact 1200 × 1800 px 4 × 6 sheet"),
        ("order-settings", "Step 2: Exact settings at CVS, Walgreens & Walmart"),
        ("measure-and-cut", "Step 3: Measure with a ruler before cutting"),
        ("passport-rules", "Important US passport photo rules to check"),
    ],
    """
<p class="answer">Prepare a single <strong>4 × 6 inch JPEG (1200 × 1800 pixels at 300 PPI)</strong> holding six 2 × 2 inch passport photos or four 2 × 3 inch wallet photos, then order it as an ordinary <strong>4 × 6 glossy or matte photo print</strong> through CVS Photo, Walgreens Photo, Walmart Photo, or an in-store kiosk — with <strong>borders off</strong> and <strong>auto-crop disabled</strong>.</p>
<div class="card"><strong>Independent guide.</strong><p>Photo Print creates the print-ready 4 × 6 file on your phone; it is not affiliated with CVS, Walgreens or Walmart, does not place print orders, and does not certify government passport acceptance. Check current store kiosk options and <a href="https://travel.state.gov/content/travel/en/passports/how-apply/photos.html">travel.state.gov</a> rules before submitting.</p></div>
<!--TOC-->
<h2 id="how-it-works">How the 4 × 6 photo-sheet method works</h2>
<p>If you upload a single square 2 × 2 inch photo to a pharmacy print kiosk, the printer stretches it to fill the entire 4 × 6 inch sheet. Instead, placing multiple exact-size photos onto a true 4 × 6 inch canvas lets you print them at standard 4 × 6 photo-print rates and trim them apart at home:</p>
<div class="table-wrap"><table>
<caption>How many exact-size prints fit on one borderless 4 × 6 in (1200 × 1800 px) lab JPEG.</caption>
<thead><tr><th scope="col">Photo size</th><th scope="col">Copies per 4 × 6 sheet</th><th scope="col">Gap setting</th><th scope="col">Measured cut size</th></tr></thead>
<tbody>
<tr><th scope="row">2 × 2 in (US passport / visa / India OCI)</th><td>6 (3 rows × 2)</td><td>0 mm (shared cut lines)</td><td>50.8 × 50.8 mm</td></tr>
<tr><th scope="row">35 × 45 mm (EU / UK / international)</th><td>8 (landscape sheet) or 6 (portrait)</td><td>0 mm</td><td>35 × 45 mm</td></tr>
<tr><th scope="row">2 × 3 in (standard wallet)</th><td>4 (2 × 2 grid)</td><td>0 mm</td><td>50.8 × 76.2 mm</td></tr>
<tr><th scope="row">2.5 × 3.5 in (large wallet)</th><td>2</td><td>0 mm</td><td>63.5 × 88.9 mm</td></tr>
</tbody></table></div>

<h2 id="prepare-sheet">Step 1: Create an exact 1200 × 1800 px 4 × 6 sheet</h2>
<ol>
<li>Take a well-lit portrait against a plain white or off-white wall (no harsh shadows, neutral expression, eyes open). <strong>Do not use software background removal for US passports</strong> — the US State Department rejects digitally altered photos.</li>
<li>Open <strong>Photo Print: Size &amp; Layout</strong> (iPhone, iPad or Android), tap <strong>ID photos → 2 × 2 in</strong> (or choose <strong>Wallet 2 × 3 in</strong> and set <em>Space between photos</em> to <strong>0</strong> for four wallets on 4 × 6).</li>
<li>Check the head-size guide (1 to 1⅜ inches from chin to top of head on a 2 × 2 photo) and enable <strong>Cut guides</strong> on the Page tab.</li>
<li>Go to <strong>Export → No printer? Use a photo lab</strong> and save the borderless <strong>4 × 6 inch 300 PPI JPEG</strong> (1200 × 1800 px) directly to your Photos library.</li>
</ol>

<h2 id="order-settings">Step 2: Exact settings at CVS, Walgreens &amp; Walmart</h2>
<p>Whether you upload from the retailer’s website, mobile app, or a Kodak/Fujifilm in-store kiosk, follow the same four checks:</p>
<ul>
<li><strong>Choose Standard 4 × 6 Print — NOT “Passport Photo”:</strong> Select ordinary <em>Photo Prints → 4 × 6</em>. Choosing the counter passport product routes your order to their full-price counter service.</li>
<li><strong>Turn OFF Auto-Crop / Zoom-to-Fill:</strong> Confirm all six (or four) photos sit comfortably inside the preview without edges zoomed in. Slight kiosk overscan (borderless bleed of 1–2%) can trim outer edges, so verify the preview carefully.</li>
<li><strong>Select No Border (Full Bleed):</strong> Adding a white border shrinks the entire 4 × 6 canvas inside the border, making every 2 × 2 photo smaller than 2 inches.</li>
<li><strong>Turn OFF Auto-Enhance / Red-Eye / Colour Fix:</strong> Keep your original skin tones and lighting intact, and choose matte or glossy thin photo paper as required by your application.</li>
</ul>

<h2 id="measure-and-cut">Step 3: Measure with a ruler before cutting</h2>
<p>Before cutting all copies, lay a ruler across one printed photo. A US passport photo must measure <strong>2 × 2 inches (50.8 × 50.8 mm)</strong> with the head height between <strong>25 and 35 mm</strong>. If the print came out noticeably smaller (for instance 48–49 mm), the kiosk scaled or bordered the sheet — ask the counter to reprint at true 4 × 6 with no border and no fit-to-frame scaling, then cut cleanly with a paper trimmer or sharp scissors.</p>

<h2 id="passport-rules">Important US passport photo rules to check</h2>
<p>Exact dimensions are only one requirement. Confirm your photo also meets current <a href="https://travel.state.gov/content/travel/en/passports/how-apply/photos.html">US State Department photo guidelines</a>: taken within the last 6 months, no eyeglasses, plain white or off-white physical background, no filters or software background replacement, and printed on matte or glossy photo-quality paper. Need a general lab walkthrough or European kiosk advice? Read our <a href="print-passport-photos-photo-lab.html">photo-lab walkthrough</a> or <a href="print-passport-photos-boots-dm-photo-kiosk.html">Boots &amp; dm UK/EU kiosk guide</a>.</p>
""",
    [
        ("Can I print my own 4 × 6 passport photo sheet at CVS, Walgreens or Walmart?", "Yes. Export a 4 × 6 inch (1200 × 1800 px) JPEG containing six 2 × 2 inch photos and order it as an ordinary 4 × 6 print with no border and auto-crop turned off. Always measure the finished print with a ruler."),
        ("Will the store kiosk automatically crop my 4 × 6 sheet?", "Some kiosks apply slight borderless overscan or auto-crop by default. Check the preview screen before paying, turn off auto-crop or auto-fit, and confirm none of the outer photos are clipped."),
        ("How many wallet photos fit on one 4 × 6 print?", "Four 2 × 3 inch wallet photos fit edge-to-edge on one 4 × 6 print (set Space between photos to 0 in Photo Print), or two 2.5 × 3.5 inch wallet photos."),
        ("Should I use matte or glossy paper for passport photos?", "The US State Department accepts both matte and glossy photo-quality paper as long as there are no creases, smudges or ink lines. Check your specific embassy or agency if applying for a non-US visa."),
    ],
    "guide-us-kiosk",
    "Make your 4 × 6 lab sheet in seconds.",
    "Photo Print exports a borderless 4 × 6 inch JPEG at 300 dpi (1200 × 1800 px) for any photo kiosk or lab — plus AirPrint, Android printing and true-size PDFs.",
)

# 3. Boots, dm, Rossmann & CEWE UK/EU Kiosk Guide
build_guide(
    "print-passport-photos-boots-dm-photo-kiosk.html",
    "Print 35×45 mm Passport Photos at Boots, dm & EU Kiosks",
    "Print 35×45 mm UK and EU passport photos on a 6×4 or 10×15 cm sheet at Boots, dm, Rossmann or CEWE. Avoid the 10×15 cm vs 4×6 inch shrinking trap.",
    "How to print 35 × 45 mm passport photos at Boots, dm and European photo kiosks",
    [
        ("uk-eu-sheet", "How many 35 × 45 mm photos fit on 6 × 4 / 10 × 15 cm"),
        ("scaling-trap", "Watch out: 4 × 6 in (101.6 × 152.4 mm) vs literal 10 × 15 cm"),
        ("boots-dm-steps", "Exact steps for Boots (UK) and dm / Rossmann / CEWE (EU)"),
        ("official-warnings", "UK & EU biometric photo rules to verify"),
    ],
    """
<p class="answer">Place <strong>six (portrait) or eight (landscape) 35 × 45 mm passport photos</strong> onto a <strong>6 × 4 inch (101.6 × 152.4 mm) 300 PPI JPEG</strong>, order a standard 6 × 4 or 10 × 15 cm borderless print at a Boots, dm, Rossmann or CEWE kiosk with auto-crop turned off, and measure one photo with a millimetre ruler before cutting.</p>
<div class="card"><strong>Independent guide.</strong><p>Photo Print is an independent layout app and is not affiliated with Boots, dm, Rossmann or CEWE. It sets exact physical sizes and does not verify official UK or EU biometric compliance. Always check <a href="https://www.gov.uk/photos-for-passports">gov.uk/photos-for-passports</a> or your local issuing authority — note that some German passport offices now require digital transmission from certified photographers/studios for certain e-ID documents.</p></div>
<!--TOC-->
<h2 id="uk-eu-sheet">How many 35 × 45 mm photos fit on 6 × 4 / 10 × 15 cm</h2>
<p>Most UK and European passports, driving licences and Schengen visas use <strong>35 × 45 mm</strong> (414 × 532 pixels minimum at 300 PPI). On a borderless 6 × 4 inch (4 × 6 in) sheet with no spacing between photos:</p>
<ul>
<li><strong>Portrait 4 × 6 sheet:</strong> fits <strong>6</strong> upright 35 × 45 mm photos (2 across × 3 down), leaving clean outer breathing room that helps protect against slight kiosk overscan.</li>
<li><strong>Landscape 6 × 4 sheet:</strong> fits <strong>8</strong> upright 35 × 45 mm photos (4 across × 2 down) with every face still upright.</li>
</ul>
<p>Check exact counts on A4, 5 × 7 or 13 × 18 cm paper with our <a href="photos-per-page-calculator.html">photos per page calculator</a> or look up other countries in our <a href="passport-photo-size-checker.html">passport photo size finder</a>.</p>

<h2 id="scaling-trap">Watch out: 4 × 6 in (101.6 × 152.4 mm) vs literal 10 × 15 cm</h2>
<p>European photo kiosks frequently label 6 × 4 inch paper as <strong>“10 × 15 cm”</strong>. Many labs actually cut true <strong>101.6 × 152.4 mm</strong> (4 × 6 in) paper, while some print onto literal <strong>100 × 150 mm</strong>:</p>
<div class="table-wrap"><table>
<caption>Effect of paper width on a 35 × 45 mm photo exported on a 4 × 6 in (101.6 × 152.4 mm) sheet.</caption>
<thead><tr><th scope="col">Actual lab paper</th><th scope="col">Scale vs 4 × 6 sheet</th><th scope="col">Printed 35 × 45 mm result</th></tr></thead>
<tbody>
<tr><th scope="row">True 6 × 4 in (101.6 × 152.4 mm)</th><td>100%</td><td><strong>35.0 × 45.0 mm</strong> (exact)</td></tr>
<tr><th scope="row">Literal 100 × 150 mm (fitted)</th><td>98.43%</td><td>34.4 × 44.3 mm (~0.6 mm smaller)</td></tr>
</tbody></table></div>
<p>If your kiosk trims to literal 100 × 150 mm, either print a true-size A4 PDF at 100% scale on a home/copy-shop printer or measure the kiosk proof before cutting.</p>

<h2 id="boots-dm-steps">Exact steps for Boots (UK) and dm / Rossmann / CEWE (EU)</h2>
<ol>
<li>Take a plain-background portrait in even daylight (no shadows behind the head, neutral expression). <strong>Do not apply software background replacement for UK passports</strong> — HM Passport Office states photos must be unaltered by computer software.</li>
<li>In <strong>Photo Print</strong> (iPhone, iPad or Android), choose <strong>ID photos → 35 × 45 mm</strong>. Photo Print auto-frames the face inside the 32–34 mm head-height guide (inside both UK 29–34 mm and EU 32–36 mm bands) and fills a 4 × 6 sheet with cut guides.</li>
<li>Open <strong>Export → No printer? Use a photo lab</strong> and save the 300 PPI 6 × 4 JPEG to your phone.</li>
<li>At the kiosk or online portal (Boots Photo, dm-Fotoparadies, Rossmann Fotowelt, CEWE): pick <strong>Standard Prints → 6 × 4 in / 10 × 15 cm</strong>, set <strong>Border: Off</strong>, turn <strong>Auto-Crop / Bildoptimierung: Off</strong>, and choose smooth photo paper.</li>
<li>Measure one print with a millimetre ruler (must read 35 × 45 mm) before trimming cleanly along the cut guides.</li>
</ol>

<h2 id="official-warnings">UK &amp; EU biometric photo rules to verify</h2>
<ul>
<li><strong>United Kingdom:</strong> Many UK adult online renewals accept a digital photo taken with a phone directly; printed 35 × 45 mm photos remain used for paper forms, children’s applications and visas. Never alter the background with software for UK passports.</li>
<li><strong>Germany:</strong> Check whether your local Bürgeramt requires a certified digital E-Passbild code for German national ID/passport renewals; printed 35 × 45 mm photos are still widely used for foreign visas, rail cards, student IDs and international applications.</li>
<li><strong>Home printing option:</strong> Have an AirPrint or Android printer? Follow our <a href="print-35x45-mm-photos-iphone.html">35 × 45 mm home printing guide</a> and verify scale with our <a href="print-printer-test-sheet.html">free A4 test sheet</a>.</li>
</ul>
""",
    [
        ("How many 35 × 45 mm photos fit on a 6 × 4 print at Boots or dm?", "Six fit on a portrait 6 × 4 sheet (extra edge margin against overscan) and eight fit on a landscape 6 × 4 sheet, all upright with shared cut guides."),
        ("Does 10 × 15 cm equal 6 × 4 inches?", "Not literally: 6 × 4 inches is 101.6 × 152.4 mm, whereas 10 × 15 cm is 100 × 150 mm. Many labs use “10 × 15 cm” as a rounded name for 6 × 4 paper; measure your proof with a millimetre ruler to confirm."),
        ("Can I print a 35 × 45 mm sheet on A4 paper instead?", "Yes. An A4 sheet with ¼ in margins holds up to 32 upright 35 × 45 mm photos in landscape (30 in portrait). Export a true-size PDF and print at 100% scale."),
        ("Should I turn off automatic image optimisation at dm or CEWE?", "Yes. Turning off automatic colour/brightness enhancement and auto-crop keeps skin tones natural and prevents the kiosk from zooming in and changing the 35 × 45 mm scale."),
    ],
    "guide-eu-kiosk",
    "Prepare your 35 × 45 mm sheet in seconds.",
    "Photo Print includes 35 × 45 mm, head-size guides, cut lines, A4/6 × 4 layouts and 300 dpi photo-lab JPEG export — on iPhone, iPad and Android.",
)

# 4. Print to Size Alternative
build_guide(
    "print-to-size-alternative.html",
    "Print to Size Alternative for iPhone, iPad & Android",
    "Looking for a Print to Size alternative on iPhone or Android? Compare exact mm/in sizing, cut shapes, framed previews, passport sheets and lab JPEGs.",
    "Looking for a Print to Size alternative? Compare workflows on iPhone & Android",
    [
        ("why-people-search", "Why people look for a Print to Size alternative"),
        ("feature-comparison", "Feature-by-feature comparison"),
        ("what-photoprint-adds", "What Photo Print: Size & Layout adds"),
        ("try-before-paying", "Try a finished sheet before unlocking Pro"),
    ],
    """
<p class="answer">If you need an alternative to <strong>Print to Size</strong> that works across both <strong>iPhone/iPad and Android</strong>, prints exact-size <strong>circle, oval and heart cut shapes</strong> for lockets and crafts, previews your photo <strong>framed on a wall or shelf</strong>, and exports <strong>300 dpi 4 × 6 JPEGs for photo labs</strong>, <strong>Photo Print: Size &amp; Layout</strong> is built specifically for exact-dimension photo sheets.</p>
<p class="fine"><strong>Disclosure:</strong> Written by Mohamed Elatabany, developer of Photo Print: Size &amp; Layout. Information about Print to Size reflects its public App Store listing checked on 6 December 2026; unverified features are marked “—”.</p>
<!--TOC-->
<h2 id="why-people-search">Why people look for a Print to Size alternative</h2>
<p>Print to Size is a well-known iOS utility for placing rectangular photos at custom inch or centimetre dimensions on a page. People commonly look for an alternative when they need:</p>
<ul>
<li><strong>Android + iOS support:</strong> Sharing the same exact-size workflow across iPhone, iPad and Android phones or tablets.</li>
<li><strong>Non-rectangular cut shapes:</strong> Printing exact-millimetre hearts, circles, ovals or rounded rectangles for lockets, pins and ornaments.</li>
<li><strong>A room preview before printing:</strong> Seeing how a print looks inside a frame and mat on a shelf or wall before committing photo paper.</li>
<li><strong>A no-printer photo-lab path:</strong> Exporting a true 4 × 6 inch 300 PPI JPEG sheet ready for CVS, Walgreens, Walmart, Boots or dm kiosks.</li>
<li><strong>Built-in passport &amp; ID tools:</strong> Nine country presets, head-size guides, on-device auto-framing and on-device white/light-grey backgrounds.</li>
</ul>

<h2 id="feature-comparison">Feature-by-feature comparison</h2>
<div class="table-wrap"><table>
<caption>Photo Print: Size &amp; Layout compared with Print to Size (checked 6 December 2026; “—” where not established from public store listings).</caption>
<thead><tr><th scope="col">Capability</th><th scope="col">Photo Print: Size &amp; Layout</th><th scope="col">Print to Size</th></tr></thead>
<tbody>
<tr><th scope="row">Platforms</th><td>iPhone, iPad &amp; Android (incl. tablets &amp; foldables)</td><td>iPhone &amp; iPad</td></tr>
<tr><th scope="row">Exact mm / cm / inch sizing</th><td>Yes (never shrinks; warns if a photo won’t fit)</td><td>Yes</td></tr>
<tr><th scope="row">Cut shapes (circle, oval, heart, rounded)</th><td>Yes, with printed cut outline &amp; face centering</td><td>—</td></tr>
<tr><th scope="row">See it framed (wall &amp; shelf preview)</th><td>Yes (black, white, oak, walnut; with or without mat)</td><td>—</td></tr>
<tr><th scope="row">See actual size on screen + ±1/±2 mm nearby sizes</th><td>Yes</td><td>—</td></tr>
<tr><th scope="row">Passport &amp; ID presets + head-size guides</th><td>Yes (9 country presets + on-device auto-frame &amp; background)</td><td>—</td></tr>
<tr><th scope="row">300 dpi 4 × 6 photo-lab JPEG export</th><td>Yes (1200 × 1800 px sRGB)</td><td>—</td></tr>
<tr><th scope="row">Direct printing &amp; true-size PDF</th><td>AirPrint / Android Print + true-size PDF</td><td>AirPrint + PDF</td></tr>
<tr><th scope="row">Free printer test sheet with rulers</th><td>Yes (in app &amp; free on website)</td><td>—</td></tr>
<tr><th scope="row">Privacy</th><td>100% on-device photo processing; no account, no ads</td><td>—</td></tr>
</tbody></table></div>

<h2 id="what-photoprint-adds">What Photo Print: Size &amp; Layout adds</h2>
<p>Three product rules guide Photo Print:</p>
<ol>
<li><strong>Never shrink a photo to fit:</strong> If an 8 × 10 photo cannot fit on A4 with your chosen margins, Photo Print reports it and shows the maximum printable area instead of quietly shrinking it.</li>
<li><strong>One rendering engine everywhere:</strong> The preview on screen, the PDF, the AirPrint/Android print job and the 300 dpi lab JPEG are drawn by the exact same geometry code — also ported to our <a href="tools.html">free browser calculators</a>.</li>
<li><strong>Finish a real sheet before paying:</strong> Your first completed print, PDF or photo-lab export is included — and if that first sheet didn’t come out right, you can print or save those same photos again free for 24 hours.</li>
</ol>

<h2 id="try-before-paying">Try a finished sheet before unlocking Pro</h2>
<p>Download Photo Print free, build up to three saved layouts, use <em>See it framed</em>, <em>See actual size</em>, Cut Shapes and the printer test sheet with no purchase, and complete your first full output free. Photo Print Pro (weekly, yearly, or a one-time lifetime purchase) unlocks unlimited exports, unlimited layouts and saved page setups. Also read our broader <a href="best-app-to-print-photos-exact-size.html">best exact-size photo printing apps comparison</a>.</p>
""",
    [
        ("Is there a Print to Size alternative that works on Android too?", "Yes. Photo Print: Size & Layout runs natively on both iPhone/iPad (iOS 17+) and Android (8.0+) with the same exact-size layout rules, cut shapes, framed previews, PDF export and 300 dpi photo-lab JPEGs."),
        ("Does Photo Print ever shrink a photo to make it fit the page?", "No. If a photo is larger than the printable area in either orientation, Photo Print warns you and shows the maximum printable size instead of shrinking it."),
        ("Can I pay once instead of subscribing?", "Yes. Photo Print Pro offers weekly and yearly plans as well as a one-time lifetime unlock. Current local prices appear inside the app."),
        ("Can I test whether my printer scales accurately first?", "Yes. Both the app (Settings → Check your printer’s size) and our website include a free printer test sheet with millimetre and inch rulers."),
    ],
    "guide-alt-pts",
    "Try Photo Print free on your first sheet.",
    "Exact inches, cm or mm on iPhone, iPad and Android — with cut shapes, See it framed, 9 passport presets, 300 dpi lab JPEGs and a 24-hour free reprint if your first try doesn’t come out.",
)

# 5. Print Heart, Circle & Oval Photos (Lockets, Ornaments & Crafts)
build_guide(
    "print-heart-circle-oval-photos.html",
    "How to Print Heart, Circle & Oval Photos at Exact Size",
    "Print exact-millimetre heart, circle, oval and rounded photos on iPhone or Android for lockets, ornaments, pins and scrapbooks — with cut lines.",
    "How to print heart, circle & oval photos at exact size (iPhone & Android)",
    [
        ("measuring", "Step 1: Measure your locket, ornament or frame opening"),
        ("shape-steps", "Step 2: Set the shape and exact size on your phone"),
        ("common-sizes", "Common circle, oval and heart print sizes"),
        ("cutting-tips", "Step 3: Print at 100% and trim cleanly"),
    ],
    """
<p class="answer">To print a heart, circle or oval photo at an exact millimetre or inch size for a locket, Christmas ornament, badge or scrapbook, choose <strong>Circle, Oval, Heart or Rounded</strong> in <strong>Photo Print</strong> (iPhone, iPad or Android), enter the measured dimensions, turn on <strong>Cut guides</strong> for a thin outline, and add <strong>±1 and ±2 mm nearby sizes</strong> on the same sheet before printing at 100% scale.</p>
<!--TOC-->
<h2 id="measuring">Step 1: Measure your locket, ornament or frame opening</h2>
<p>Every pendant, locket bezel, button pin and round holiday ornament has slightly different inner tolerances. Measure the clear insert (or the inside recess behind the rim) with a millimetre ruler at its widest and tallest points. You can immediately check pixels, nearby sizes and how many fit per sheet with our free <a href="locket-photo-size-calculator.html">locket, heart &amp; circle photo sizer</a>.</p>

<h2 id="shape-steps">Step 2: Set the shape and exact size on your phone</h2>
<ol>
<li>Open <strong>Photo Print: Size &amp; Layout</strong> (iOS 1.14+ or Android 1.15+), pick your photos and open a photo’s detail screen.</li>
<li>Under <strong>Shape</strong>, choose <strong>Circle</strong> (one Diameter field), <strong>Oval</strong>, <strong>Heart</strong>, or <strong>Rounded</strong>. The shape outline always touches all four sides of the box you type, so a 20 × 20 mm heart prints at exactly 20 × 20 mm.</li>
<li>Tap <strong>Centre the face</strong> so on-device face detection centres the portrait cleanly inside the curve of a heart or oval (manual drag and zoom always win if you fine-tune it).</li>
<li>Tap <strong>See actual size</strong> to hold a small locket directly against your phone screen, or tap <strong>Add nearby sizes</strong> to add −2 mm, −1 mm, +1 mm and +2 mm copies onto the same sheet.</li>
<li>Want to preview a larger circle or heart print as a gift? Tap <strong>See it framed</strong> to see the cut shape mounted on a mat inside a frame on a shelf or wall.</li>
<li>On the <strong>Page</strong> tab, ensure <strong>Cut guides</strong> is on so Photo Print draws a thin 0.5 pt outline around every shape.</li>
</ol>

<h2 id="common-sizes">Common circle, oval and heart print sizes</h2>
<div class="table-wrap"><table>
<caption>Popular craft, locket and ornament dimensions with 300 PPI minimums and copies per borderless 4 × 6 sheet (3 mm gap).</caption>
<thead><tr><th scope="col">Project</th><th scope="col">Shape</th><th scope="col">Typical size</th><th scope="col">300 PPI pixels</th><th scope="col">Copies per 4 × 6</th></tr></thead>
<tbody>
<tr><th scope="row">Small oval locket</th><td>Oval</td><td>15 × 20 mm</td><td>178 × 237 px</td><td>32</td></tr>
<tr><th scope="row">Heart locket pendant</th><td>Heart</td><td>20 × 20 mm</td><td>237 × 237 px</td><td>24</td></tr>
<tr><th scope="row">Round locket / cameo</th><td>Circle</td><td>25 mm diameter</td><td>296 × 296 px</td><td>15</td></tr>
<tr><th scope="row">Pin-back button / keychain</th><td>Circle</td><td>38 mm or 58 mm</td><td>449 × 449 / 686 × 686 px</td><td>6 / 2</td></tr>
<tr><th scope="row">Holiday tree ornament</th><td>Circle / Heart</td><td>70 mm or 75 mm</td><td>827 × 827 / 886 × 886 px</td><td>2 / 1</td></tr>
<tr><th scope="row">Framed heart keepsake</th><td>Heart</td><td>100 × 100 mm (4 × 4 in)</td><td>1182 × 1182 px</td><td>1</td></tr>
</tbody></table></div>

<h2 id="cutting-tips">Step 3: Print at 100% and trim cleanly</h2>
<ul>
<li><strong>At home:</strong> Print directly via AirPrint or Android Print, or save a PDF and print at <strong>Actual Size / 100%</strong>. Confirm scale first on plain paper or our <a href="print-printer-test-sheet.html">free printer test sheet</a>.</li>
<li><strong>At a photo lab:</strong> Export a borderless 4 × 6 inch 300 PPI JPEG with 20+ tiny locket shapes on one print, order a standard 4 × 6 print (no border, auto-crop off), and cut with small curved embroidery or cuticle scissors right inside the printed 0.5 pt cut line.</li>
<li>For step-by-step locket trimming tips, also read <a href="print-locket-photos-iphone.html">how to print locket photos at the right size</a>.</li>
</ul>
""",
    [
        ("How do I print a photo in a heart shape at an exact size?", "In Photo Print on iPhone, iPad or Android, choose Heart under Shape, type the exact width and height in millimetres or inches, turn on Cut guides for a thin outline, and print at 100% scale or export a 4 × 6 lab JPEG."),
        ("How do I make sure a circle or oval photo fits inside a locket?", "Measure the locket’s inner insert in millimetres, check it against the phone screen with See actual size, and tap Add nearby sizes to print −2 mm, −1 mm, exact, +1 mm and +2 mm copies on the same sheet."),
        ("Can I print round photos for Christmas ornaments or keychains?", "Yes. Set Circle shape and enter your ornament’s exact diameter (for example 70 mm or 2.75 in), centre the face, and print on 4 × 6 photo paper, A4 or US Letter."),
        ("Does a standard heart shape guarantee a fit in every heart locket?", "No — jewellers use slightly different heart curves and rim depths. Measure your insert, print nearby sizes on one proof sheet, and test-fit before final trimming."),
    ],
    "guide-shapes",
    "Cut hearts, circles & ovals at exact mm sizes.",
    "Photo Print cuts exact-size circle, oval, heart and rounded photos with thin cut outlines, face centering, nearby sizes and See it framed — on iPhone, iPad and Android.",
)
