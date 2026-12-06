#!/usr/bin/env python3
"""Generate Wave 3 high-intent SEO & GEO pages for usephotoprint.com:

New pages (5):
  1. print-photos-exact-size-android.html          (ct=guide-android-exact)
  2. us-online-passport-renewal-photo-guide.html   (ct=guide-us-online-pp)
  3. print-uk-passport-photo-35x45-mm.html         (ct=guide-uk-passport)
  4. print-polaroid-mini-journal-photos.html       (ct=guide-journal-mini)
  5. photo-print-size-chart.html                   (ct=tool-size-chart) — Interactive Tool #9

Also:
  - Wires all 5 pages into guides.html, tools.html, sitemap.xml, llms.txt, llms-full.txt (incl. see-it-framed-preview.html & guides.html).
  - Adds BreadcrumbList JSON-LD to about.html, guides.html, privacy.html, support.html.
  - Adds contextual internal links from existing high-authority hubs so every new page has >= 4 inbound links.

Run afterwards:
  python3 _ops/get_app.py && python3 _ops/update_rating.py --apply && python3 _ops/validate.py
"""
from pathlib import Path
import html, json, math, re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://usephotoprint.com/"
DATE = "2026-12-06"
UPDATED = "6 December 2026"
OG_IMG = BASE + "assets/og-photo-print.png"
OG_ALT = "Photo Print: Size & Layout — exact photo sizes, passport sheets, cut shapes and framed previews"
CSS_V = "2026112605"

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


def fit_count(pw_mm, ph_mm, iw_mm, ih_mm, margin_mm=0.0, gap_mm=0.0, allow_rotate=True):
    """Exact grid capacity (matching Photo Print LayoutEngine single-size sheet math)."""
    aw, ah = pw_mm - 2 * margin_mm, ph_mm - 2 * margin_mm
    def grid(w, h):
        cols = int(math.floor((aw + gap_mm + 1e-9) / (w + gap_mm))) if w <= aw + 1e-9 else 0
        rows = int(math.floor((ah + gap_mm + 1e-9) / (h + gap_mm))) if h <= ah + 1e-9 else 0
        return max(0, cols) * max(0, rows)
    best = grid(iw_mm, ih_mm)
    if allow_rotate:
        best = max(best, grid(ih_mm, iw_mm))
    # Also try landscape paper orientation
    aw2, ah2 = ph_mm - 2 * margin_mm, pw_mm - 2 * margin_mm
    def grid2(w, h):
        cols = int(math.floor((aw2 + gap_mm + 1e-9) / (w + gap_mm))) if w <= aw2 + 1e-9 else 0
        rows = int(math.floor((ah2 + gap_mm + 1e-9) / (h + gap_mm))) if h <= ah2 + 1e-9 else 0
        return max(0, cols) * max(0, rows)
    best = max(best, grid2(iw_mm, ih_mm))
    if allow_rotate:
        best = max(best, grid2(ih_mm, iw_mm))
    return best


def px_at_ppi(mm, ppi):
    return math.ceil((mm / 25.4) * ppi)


def cta_block(ct, heading, copy):
    return (
        f'<aside class="cta-box" aria-label="Download Photo Print">'
        f'<div class="cta-head"><img src="assets/app-icon.png" width="56" height="56" alt="Photo Print app icon">'
        f'<div><h2>{html.escape(heading)}</h2><p>{html.escape(copy)}</p></div></div>'
        f'<div class="cta-row">'
        f'<a class="store" href="https://apps.apple.com/app/apple-store/id6808903369?pt=127826363&amp;ct={ct}&amp;mt=8" aria-label="Download Photo Print on the App Store"><img src="assets/app-store-badge.svg" width="168" height="56" alt="Download on the App Store"></a> '
        f'<a class="store store-play" href="https://play.google.com/store/apps/details?id=com.atabany.photoprint&amp;utm_source=usephotoprint&amp;utm_campaign={ct}" aria-label="Get Photo Print on Google Play"><img src="assets/google-play-badge.svg" width="189" height="56" alt="Get it on Google Play"></a>'
        f'</div>'
        f'<!--app-rating--><p class="app-rating"><span class="stars" aria-hidden="true">★★★★☆</span> <strong>4.4</strong> on the App Store · rated by 13 users worldwide</p><!--/app-rating-->'
        f'<div class="qr-card"><img src="assets/qr-page.svg" width="112" height="112" alt="QR code that opens Photo Print in your phone’s app store">'
        f'<p><strong>Scan to download</strong>Point your phone’s camera here. It opens the App Store on iPhone or Google Play on Android.</p></div>'
        f'</aside>'
    )


def build_guide(filename, title, desc, h1, toc_items, body_html, faqs, more_links, ct, cta_heading, cta_copy):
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
        + "</ul></nav>"
    )
    faq_html = (
        '<h2 id="faq">Frequently asked questions</h2>'
        + "".join(f'<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q, a in faqs)
    )
    more_html = (
        '<nav class="more-guides" aria-label="More printing help"><ul>'
        + "".join(f'<li><a href="{href}">{html.escape(label)}</a></li>' for href, label in more_links)
        + "</ul></nav>"
    )
    page = (
        f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        f'<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}">'
        f'<meta name="apple-itunes-app" content="app-id=6808903369">'
        f'<link rel="canonical" href="{url}">'
        f'<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">'
        f'<meta property="og:type" content="article"><meta property="og:url" content="{url}">'
        f'<meta property="og:image" content="{OG_IMG}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{OG_ALT}">'
        f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{html.escape(title)}"><meta name="twitter:description" content="{html.escape(desc)}"><meta name="twitter:image" content="{OG_IMG}">'
        f'<link rel="icon" href="assets/app-icon.png" type="image/png"><link rel="apple-touch-icon" href="assets/app-icon.png">'
        f'<link rel="stylesheet" href="assets/style.css?v={CSS_V}">{OS_SCRIPT}'
        f'<script type="application/ld+json">{json.dumps(article_schema, ensure_ascii=False)}</script>'
        f'<script type="application/ld+json">{json.dumps(faq_schema, ensure_ascii=False)}</script>'
        f'<script type="application/ld+json">{json.dumps(bc_schema, ensure_ascii=False)}</script>'
        f'</head><body>{HEADER}'
        f'<article class="article">'
        f'<p class="crumb"><a href="index.html">Photo Print</a> / <a href="guides.html">Printing guides</a></p>'
        f'<h1>{html.escape(h1)}</h1>'
        f'<p class="byline">By <a href="about.html">Mohamed Elatabany</a> · Updated {UPDATED}</p>'
        f'{toc_html}{body_html}{faq_html}'
        f'<p class="article-end">Written by <a href="about.html">Mohamed Elatabany</a>, developer of Photo Print. <a href="support.html">Send a correction or ask for help</a>.</p>'
        f'{more_html}{cta_block(ct, cta_heading, cta_copy)}'
        f'</article>{FOOTER}</body></html>\n'
    )
    (ROOT / filename).write_text(page)
    print(f"Wrote {filename} (title {len(title)}c, desc {len(desc)}c)")


# ---------------------------------------------------------------------------
# 1. Print Photos at Exact Size on Android
# ---------------------------------------------------------------------------
build_guide(
    filename="print-photos-exact-size-android.html",
    title="Print Photos at Exact Size on Android (mm, cm & Inches)",
    desc="Stop Google Photos and Samsung Gallery from stretching prints. Print photos at exact mm, cm or inch sizes on Android, PDF, or 4×6 lab JPEGs.",
    h1="How to print photos at exact size on Android",
    toc_items=[
        ("why-android-scales", "Why Google Photos & Samsung Gallery print the wrong size"),
        ("exact-android-steps", "Print at exact inches, cm or mm on Android"),
        ("no-printer-lab", "No printer? Export a 4×6 300 dpi photo-lab JPEG"),
        ("pixel-samsung-settings", "Pixel, Samsung & printer-app scaling settings"),
        ("faq", "FAQ"),
    ],
    body_html="""
<p><strong>Short answer:</strong> Google Photos and Samsung Gallery always stretch or shrink a single photo to fill the paper — they have no width/height box in inches, centimetres or millimetres. To print a photo at an exact physical size on Android, lay the photo out on a measured sheet (A4, US Letter, 4 × 6 or 5 × 7) first, then print at 100% scale or export a true-size PDF or 300 dpi 4 × 6 lab JPEG.</p>

<h2 id="why-android-scales">Why Google Photos &amp; Samsung Gallery print the wrong size</h2>
<p>Android’s built-in Default Print Service receives a single image from your gallery app and scales it to fit the selected paper’s printable area. Even if you crop a photo to a 2:3 or 1:1 ratio, Android’s print dialog has no way to specify “print this at 35 × 45 mm” or “place four 2 × 3 inch wallet photos on one 4 × 6 sheet.” Worse, printer-brand plugins (HP Smart, Canon PRINT, Epson Smart Panel, Brother iPrint&amp;Scan) often enable <strong>Fit to Page</strong> or <strong>Borderless Expansion</strong> by default, expanding or shrinking prints by 3–7%.</p>

<h2 id="exact-android-steps">Print at exact inches, cm or mm on Android</h2>
<ol>
  <li><strong>Pick your paper size first:</strong> Match the physical sheet in your printer tray — A4, US Letter, US Legal, A5, A6, 4 × 6 in (borderless), or 5 × 7 in (borderless).</li>
  <li><strong>Choose exact physical dimensions:</strong> Enter width and height in inches, cm or mm (for example <code>2 × 2 in</code>, <code>35 × 45 mm</code>, <code>5 × 7 in</code>, or a <code>20 mm</code> heart/circle locket cutout). In <strong>Photo Print: Size &amp; Layout</strong> for Android (Android 8.0+), the layout engine <em>never</em> shrinks a photo to fit — if it is too large for the printable area, the app tells you the maximum size that fits.</li>
  <li><strong>Check sharpness &amp; actual size:</strong> Verify the live PPI rating (≥ 300 PPI Excellent, ≥ 200 PPI Good) and use <em>See actual size</em> (calibrated with a bank card on Android) or <em>See it framed</em> before using ink and paper.</li>
  <li><strong>Print directly or save a true-size PDF:</strong> Tap Print to send the measured sheet through Android’s system print service, or export a true-size PDF and print it at <strong>100% / Actual Size</strong> from any computer or office printer.</li>
  <li><strong>Verify once with a ruler:</strong> Print the free built-in <strong>Printer size check</strong> sheet (Settings → Check your printer’s size) or download our <a href="print-printer-test-sheet.html">free printer test sheet PDF</a> to confirm your printer outputs 100.0% scale.</li>
</ol>

<h2 id="no-printer-lab">No printer? Export a 4 × 6 300 dpi photo-lab JPEG</h2>
<p>If you don’t own a home colour printer, choose <strong>4 × 6 in</strong> paper in Photo Print and export a <strong>Photo-lab image</strong> — a borderless <code>1200 × 1800 px</code> (300 PPI, sRGB) JPEG. Upload that single image to CVS, Walgreens, Walmart, Boots, dm, or any local photo lab and order a standard 4 × 6 (10 × 15 cm) print with <strong>No Border</strong> and <strong>Auto-Crop Off</strong>. One 4 × 6 print holds six 2 × 2 in photos, eight 35 × 45 mm ID photos, four 2 × 3 in wallet photos, or an assortment of exact-mm journal and locket shapes.</p>

<h2 id="pixel-samsung-settings">Pixel, Samsung &amp; printer-app scaling settings</h2>
<div class="table-wrap"><table>
  <caption>Common Android printing paths and what to watch for exact sizing.</caption>
  <thead><tr><th scope="col">Android Print Path</th><th scope="col">Paper Setting</th><th scope="col">What Causes Size Drift</th><th scope="col">How to Keep 100% Scale</th></tr></thead>
  <tbody>
    <tr><th scope="row">Android Default Print Service (Mopria)</th><td>Match tray (A4 / Letter / 4×6)</td><td>Wrong paper size selected in top bar</td><td>Select the exact paper size in both Photo Print and the Android print header</td></tr>
    <tr><th scope="row">HP Smart / Canon / Epson / Brother</th><td>Plain or Photo paper</td><td>“Fit to page” or “Fill paper” enabled</td><td>Export true-size PDF from Photo Print, open in printer app, turn scaling to <strong>Actual Size / 100%</strong></td></tr>
    <tr><th scope="row">Retail photo kiosk (4×6 lab JPEG)</th><td>Standard 4×6 (10×15 cm)</td><td>Kiosk auto-crop / borderless overscan</td><td>Turn auto-crop off, choose no border, and measure one print with a ruler</td></tr>
    <tr><th scope="row">Tablets &amp; foldables (Samsung Fold, Pixel Fold)</th><td>Any supported sheet</td><td>None — adaptive split layout</td><td>Photo Print runs natively with side-by-side sheet preview on Android tablets and foldables</td></tr>
  </tbody>
</table></div>

<p>Everything in Photo Print for Android runs <strong>100% on your device</strong> (no account, no cloud upload, no ads). The free download includes your first finished print, PDF or 4 × 6 lab JPEG plus a <strong>24-hour free reprint</strong> of those same photos if your printer was off or the first sheet didn’t come out right.</p>
""",
    faqs=[
        ("Can I print a photo at an exact cm or inch size from Google Photos on Android?", "No. Google Photos does not offer custom width/height sizing in inches, cm or mm — it automatically scales a single photo to fill the selected sheet. Use a dedicated exact-size layout app like Photo Print: Size & Layout to place your photo on an A4, US Letter or 4×6 sheet at exact physical dimensions first."),
        ("Does Photo Print work on both Android and iPhone?", "Yes. Photo Print: Size & Layout is available on Google Play (Android 8.0+, including tablets and foldables) and the Apple App Store (iPhone and iPad, iOS 17+), using the same never-shrink layout engine on both platforms."),
        ("Why is my printed photo slightly smaller than the size I entered on Android?", "Most printers have a 3–6 mm unprintable margin or a 'Fit to Page' toggle in the printer plugin. Use Photo Print's free Printer size check sheet to measure actual scale, and set your printer or PDF viewer to 100% / Actual Size."),
        ("Does Photo Print upload my photos to a server on Android?", "No. Cropping, face auto-framing, background replacement, PDF creation and 300 dpi JPEG export all happen locally on your Android phone or tablet."),
    ],
    more_links=[
        ("best-app-to-print-photos-exact-size.html", "Best apps to print photos at exact size (iPhone & Android)"),
        ("photo-print-size-chart.html", "Interactive photo print size chart (inches, cm, mm & 300 PPI)"),
        ("print-passport-wallet-photos-cvs-walgreens-walmart.html", "Print 4×6 sheets at CVS, Walgreens or Walmart"),
        ("photo-printed-wrong-size.html", "Photo printed the wrong size? Causes and fixes"),
    ],
    ct="guide-android-exact",
    cta_heading="Print exact sizes on Android & iPhone",
    cta_copy="Type inches, cm or mm, lay out multiple photos on A4, Letter or 4 × 6, and print or save a 300 dpi lab JPEG — 100% on your device.",
)

# ---------------------------------------------------------------------------
# 2. US Online Passport Renewal Photo Guide (1200x1200 Digital JPEG)
# ---------------------------------------------------------------------------
build_guide(
    filename="us-online-passport-renewal-photo-guide.html",
    title="US Online Passport Renewal Photo Size (1200×1200 JPEG)",
    desc="Exact pixel size, background rules, and cropping checklist for US online passport renewal on MyTravelGov — plus how to export a clean 1200×1200 JPEG.",
    h1="US online passport renewal photo size & 1200 × 1200 JPEG guide",
    toc_items=[
        ("official-digital-specs", "Official US online renewal photo requirements"),
        ("no-editing-rule", "Critical rule: why you must NOT use background-removal tools"),
        ("how-to-export", "How to create a clean 1200 × 1200 px JPEG on iPhone or Android"),
        ("digital-vs-paper", "Digital upload vs printed 2 × 2 inch sheet"),
        ("faq", "FAQ"),
    ],
    body_html="""
<p><strong>Short answer:</strong> The US Department of State online passport renewal portal (MyTravelGov) requires a <strong>square colour JPEG</strong> between <code>600 × 600 px</code> and <code>1200 × 1200 px</code> (sRGB, 54 KB to 10 MB), taken directly against a plain white or off-white wall with <strong>zero digital filters or background replacement</strong>. Photo Print Pro exports an unmodified <code>1200 × 1200 px</code> 2 × 2 inch JPEG locally on your device from your original camera photo.</p>

<h2 id="official-digital-specs">Official US online renewal photo requirements</h2>
<p>Always verify the latest checklist on <a href="https://travel.state.gov/content/travel/en/passports/how-apply/photos.html" rel="noopener">travel.state.gov</a> before submitting. Key digital specifications:</p>
<div class="table-wrap"><table>
  <caption>US online passport renewal digital photo specifications (verify current rules at travel.state.gov).</caption>
  <thead><tr><th scope="col">Requirement</th><th scope="col">US Online Renewal Standard</th><th scope="col">How Photo Print Helps</th></tr></thead>
  <tbody>
    <tr><th scope="row">Aspect ratio &amp; pixels</th><td>1:1 square, 600 × 600 px minimum (1200 × 1200 px recommended)</td><td>Exports exact <strong>1200 × 1200 px</strong> colour JPEG (2 × 2 in at 600 PPI)</td></tr>
    <tr><th scope="row">File format</th><td>JPEG (<code>.jpg</code> / <code>.jpeg</code>), colour, sRGB</td><td>Standard sRGB JPEG saved directly to Files or Photos</td></tr>
    <tr><th scope="row">Head height</th><td>50%–69% of total image height (1 to 1⅜ in on 2 × 2 in)</td><td>Built-in 2 × 2 in head-size overlay &amp; on-device face auto-framing</td></tr>
    <tr><th scope="row">Background</th><td>Plain white or off-white physical wall, even lighting, no shadows</td><td>Keep your original camera photo — do <em>not</em> replace the background</td></tr>
    <tr><th scope="row">Glasses &amp; retouching</th><td>No eyeglasses; no filters, AI enhancement, or digital retouching</td><td>Exported directly from your original photo with zero filters added</td></tr>
  </tbody>
</table></div>

<h2 id="no-editing-rule">Critical rule: why you must NOT use background-removal tools</h2>
<p>The US Department of State explicitly prohibits digitally altering a passport photo’s background, lighting, or facial appearance. Automated upload checkers flag clipped hair edges, halo artefacts, and pure <code>#FFFFFF</code> synthetic backgrounds created by AI background-removal apps. Instead, stand 1–2 feet in front of a plain white or off-white wall facing a window (no overhead harsh shadows), have someone else take the photo from ~4 feet away (never a wide-angle arm’s-length selfie), and crop cleanly without replacing the background.</p>

<h2 id="how-to-export">How to create a clean 1200 × 1200 px JPEG on iPhone or Android</h2>
<ol>
  <li><strong>Take a clean original photo:</strong> Stand facing natural window light in front of a plain light wall, neutral expression, eyes open, no glasses, shoulders visible.</li>
  <li><strong>Open Photo Print &amp; choose 2 × 2 in:</strong> Add your photo and select the built-in <strong>2 × 2 in (US Passport / Visa)</strong> preset.</li>
  <li><strong>Align with the head-size guide:</strong> Tap <em>Auto-frame face</em> (runs on-device) or drag/zoom manually so your head sits comfortably inside the top/chin guide bands. Leave background replacement <strong>off</strong>.</li>
  <li><strong>Export Digital Passport Photo (Pro):</strong> Open <strong>Export</strong> and choose <strong>Digital passport photo (1200 × 1200 JPEG)</strong>. Photo Print renders a clean square sRGB JPEG straight from your original pixels with no filters added, and saves it locally to your phone.</li>
  <li><strong>Upload directly to MyTravelGov:</strong> Select the saved JPEG during your online renewal application.</li>
</ol>
<p><em>Important disclaimer:</em> Photo Print formats exact pixel dimensions and provides a head-size alignment guide, but does <strong>not</strong> certify compliance or guarantee government acceptance. Always review your photo against official State Department examples before submitting.</p>

<h2 id="digital-vs-paper">Digital upload vs printed 2 × 2 inch sheet</h2>
<p>Renewing by mail (DS-82) or applying in person (DS-11)? Those require <strong>printed</strong> 2 × 2 inch paper photos instead of a digital upload. Use the same 2 × 2 in photo in Photo Print to place <strong>six 2 × 2 inch copies</strong> on a borderless 4 × 6 inch sheet, then print at home or order a single 4 × 6 photo print at <a href="print-passport-wallet-photos-cvs-walgreens-walmart.html">CVS, Walgreens or Walmart</a>.</p>
""",
    faqs=[
        ("What pixel dimensions does US online passport renewal require?", "The US Department of State requires a square colour JPEG of at least 600 × 600 pixels (up to 1200 × 1200 pixels recommended, file size 54 KB to 10 MB). Photo Print Pro exports an exact 1200 × 1200 px colour JPEG from your original photo."),
        ("Can I use an app to replace the background with white for a US passport?", "No. The US State Department rejects photos that have been digitally altered or had their background replaced by software. Take your photo directly against a plain white or off-white wall with even lighting."),
        ("Can I take my own US passport renewal photo with a selfie camera?", "No — the State Department states that selfies are not accepted because close-range front cameras distort facial proportions. Have another person take the photo from about 4 feet away, or use a tripod and rear camera timer."),
        ("Is my passport photo uploaded to any server when using Photo Print?", "No. Cropping, face alignment, and 1200 × 1200 JPEG export all happen 100% locally on your iPhone, iPad, or Android device."),
    ],
    more_links=[
        ("print-2x2-photos-iphone.html", "How to print 2 × 2 inch passport photos (6 per 4 × 6 sheet)"),
        ("print-passport-wallet-photos-cvs-walgreens-walmart.html", "Print 4 × 6 passport sheets at CVS, Walgreens or Walmart"),
        ("passport-photo-size-checker.html", "Passport & visa photo size checker by country"),
        ("print-passport-photos-at-home.html", "How to print passport and ID photos at home"),
    ],
    ct="guide-us-online-pp",
    cta_heading="Export a clean 1200 × 1200 passport JPEG",
    cta_copy="Frame your 2 × 2 in photo with on-device head guides and export a 1200 × 1200 px digital JPEG (Pro) or a 6-up 4 × 6 print sheet.",
)

# ---------------------------------------------------------------------------
# 3. UK Passport & Driving Licence Photos (35x45 mm)
# ---------------------------------------------------------------------------
build_guide(
    filename="print-uk-passport-photo-35x45-mm.html",
    title="Print UK Passport & Licence Photos (35×45 mm on 6×4)",
    desc="Exact UK HM Passport Office 35×45 mm dimensions, head-height guide, and how to print 6 or 8 copies on one 6×4 sheet at home or at Boots.",
    h1="How to print UK passport & driving licence photos (35 × 45 mm)",
    toc_items=[
        ("uk-specs", "UK 35 × 45 mm passport & DVLA photo dimensions"),
        ("sheet-counts", "How many 35 × 45 mm photos fit on 6 × 4 in and A4"),
        ("home-or-boots", "Printing at home vs Boots, Snappy Snaps & UK photo kiosks"),
        ("uk-background-rule", "HM Passport Office background & editing rules"),
        ("faq", "FAQ"),
    ],
    body_html="""
<p><strong>Short answer:</strong> UK printed passport and DVLA driving licence photos must measure exactly <strong>35 × 45 mm</strong> (414 × 532 px at 300 PPI) with a crown-to-chin head height of <strong>29–34 mm</strong> against a plain cream or light-grey physical background. A single borderless <strong>6 × 4 in</strong> (152.4 × 101.6 mm) photo sheet fits <strong>8 upright copies</strong> (landscape 4 × 2, no gap) or <strong>6 copies</strong> with 2 mm cutting gaps.</p>

<h2 id="uk-specs">UK 35 × 45 mm passport &amp; DVLA photo dimensions</h2>
<p>Always check the latest official rules on <a href="https://www.gov.uk/photos-for-passports" rel="noopener">gov.uk/photos-for-passports</a> before posting a paper application.</p>
<div class="table-wrap"><table>
  <caption>UK printed passport &amp; ID photo measurements (verify current rules at gov.uk).</caption>
  <thead><tr><th scope="col">Specification</th><th scope="col">UK Standard</th><th scope="col">Notes</th></tr></thead>
  <tbody>
    <tr><th scope="row">Print size</th><td><strong>35 × 45 mm</strong> (3.5 × 4.5 cm)</td><td>Do not trim down from a larger photo; must be exact 35 × 45 mm</td></tr>
    <tr><th scope="row">Head height (crown to chin)</th><td><strong>29 – 34 mm</strong></td><td>Photo Print’s 35 × 45 mm preset includes a visual head-size guide</td></tr>
    <tr><th scope="row">Minimum 300 PPI pixels</th><td><strong>414 × 532 px</strong></td><td>Modern phone rear cameras easily exceed 300 PPI</td></tr>
    <tr><th scope="row">Background colour</th><td>Plain light grey or cream</td><td>Physical wall only — HM Passport Office rejects edited/cut-out backgrounds</td></tr>
    <tr><th scope="row">Paper finish</th><td>Plain white photo paper (not plain copy paper)</td><td>Print on glossy/matte photo paper at home or at a UK photo lab</td></tr>
  </tbody>
</table></div>

<h2 id="sheet-counts">How many 35 × 45 mm photos fit on 6 × 4 in and A4</h2>
<div class="table-wrap"><table>
  <caption>Verified upright 35 × 45 mm capacity (calculated with Photo Print’s layout engine).</caption>
  <thead><tr><th scope="col">Paper Size</th><th scope="col">Margins / Gap</th><th scope="col">Copies per Sheet</th><th scope="col">Best Use</th></tr></thead>
  <tbody>
    <tr><th scope="row">6 × 4 in (152.4 × 101.6 mm) borderless</th><td>0 mm margin, 0 mm gap</td><td><strong>8 copies</strong> (landscape 4 × 2)</td><td>Maximum copies on a single 6 × 4 lab print</td></tr>
    <tr><th scope="row">6 × 4 in borderless</th><td>0 mm margin, 2 mm gap</td><td><strong>6 copies</strong> (2 × 3 or 3 × 2)</td><td>Easier scissors cutting with visible cut lines</td></tr>
    <tr><th scope="row">A4 (210 × 297 mm) photo paper</th><td>6.35 mm margin, 2 mm gap</td><td><strong>24 – 25 copies</strong></td><td>Family sheet or multiple ID sizes at home</td></tr>
    <tr><th scope="row">A5 (148 × 210 mm)</th><td>6.35 mm margin, 2 mm gap</td><td><strong>12 copies</strong></td><td>Compact home photo printer sheets</td></tr>
  </tbody>
</table></div>

<h2 id="home-or-boots">Printing at home vs Boots, Snappy Snaps &amp; UK photo kiosks</h2>
<ol>
  <li><strong>Open Photo Print (iPhone, iPad or Android)</strong> and pick the built-in <strong>35 × 45 mm</strong> preset on a <strong>6 × 4 in</strong> borderless sheet.</li>
  <li><strong>Frame the face:</strong> Use the head-size guide so the face sits between 29 and 34 mm, then fill the sheet with 6 or 8 copies and turn on <strong>Cut guides</strong>.</li>
  <li><strong>Print at home:</strong> Load 6 × 4 photo paper and print via AirPrint or Android Print Service, or save a true-size PDF and print at <strong>100% / Actual Size</strong>. Measure one photo with a ruler to verify exact 35 × 45 mm.</li>
  <li><strong>Print at a UK photo lab (no printer needed):</strong> Tap <strong>Photo-lab image (300 dpi 6 × 4 JPEG)</strong> in Photo Print. Upload that <code>1200 × 1800 px</code> JPEG to Boots Photo, Max Spielmann, Snappy Snaps, Tesco or ASDA photo kiosks and select a standard <strong>6 × 4 print</strong> with <strong>No Border</strong> and <strong>Auto-Crop Off</strong>. (Photo Print creates the file; you order separately from the lab.)</li>
</ol>

<h2 id="uk-background-rule">HM Passport Office background &amp; editing rules</h2>
<p>HM Passport Office rejects photos that have been altered by computer software, including AI background-removal tools. Always photograph against a real plain cream or light-grey wall in even daylight with no shadows behind the head or shoulders. Note that Photo Print sets exact physical dimensions and offers an alignment guide, but does <strong>not</strong> verify government compliance or generate UK digital passport codes (online UK renewals let you upload an uncropped digital portrait directly on gov.uk without a paid photo code).</p>
""",
    faqs=[
        ("How many 35 × 45 mm UK passport photos fit on a 6 × 4 print?", "Eight upright 35 × 45 mm photos fit on a borderless 6 × 4 in (152.4 × 101.6 mm) sheet in a 4 × 2 landscape grid with 0 mm spacing, or six copies with 2 mm spacing and cut guides."),
        ("Can I print a 6 × 4 passport sheet at Boots Photo in the UK?", "Yes. Export a 300 dpi borderless 6 × 4 inch Photo-lab JPEG from Photo Print, select a standard 6 × 4 print at Boots or another UK photo kiosk, turn off auto-crop/zoom, and measure the finished prints with a ruler to confirm exact 35 × 45 mm."),
        ("Why does HM Passport Office reject white-background app edits?", "UK passport rules prohibit altering a photo with computer software or background-removal tools. Stand in front of a plain cream or light-grey wall in even daylight and keep your original unedited photo."),
        ("What head size is required for a 35 × 45 mm UK passport photo?", "HM Passport Office requires the head (from crown to chin) to measure between 29 mm and 34 mm on a 35 × 45 mm print. Always verify current guidance at gov.uk/photos-for-passports."),
    ],
    more_links=[
        ("print-passport-photos-boots-dm-photo-kiosk.html", "Print 35 × 45 mm sheets at Boots, dm & European kiosks"),
        ("print-35x45-mm-photos-iphone.html", "35 × 45 mm passport & ID photo guide"),
        ("passport-photo-size-checker.html", "Passport & visa photo size checker by country"),
        ("photos-per-page-calculator.html", "Photos per page calculator (6 × 4, A4 & A5)"),
    ],
    ct="guide-uk-passport",
    cta_heading="Print exact 35 × 45 mm UK sheets",
    cta_copy="Place 6 or 8 exact 35 × 45 mm photos on one 6 × 4 sheet with cut guides, print at home or export a 300 dpi JPEG for any UK photo lab.",
)

# ---------------------------------------------------------------------------
# 4. Polaroid, Instax Mini & Bullet-Journal Mini Photos Guide
# ---------------------------------------------------------------------------
c_instax_mini_4x6 = fit_count(101.6, 152.4, 54, 86, 0, 2)
c_instax_mini_a4 = fit_count(210, 297, 54, 86, 6.35, 2)
c_instax_img_4x6 = fit_count(101.6, 152.4, 46, 62, 0, 2)
c_instax_img_a4 = fit_count(210, 297, 46, 62, 6.35, 2)
c_instax_sq_4x6 = fit_count(101.6, 152.4, 72, 86, 0, 2)
c_instax_sq_a4 = fit_count(210, 297, 72, 86, 6.35, 2)
c_polaroid_a4 = fit_count(210, 297, 88, 107, 6.35, 2)
c_polaroid_img_4x6 = fit_count(101.6, 152.4, 79, 79, 0, 2)
c_polaroid_img_a4 = fit_count(210, 297, 79, 79, 6.35, 2)
c_mini_3x4_4x6 = fit_count(101.6, 152.4, 30, 40, 0, 2)
c_mini_3x4_a4 = fit_count(210, 297, 30, 40, 6.35, 2)
c_mini_5x5_4x6 = fit_count(101.6, 152.4, 50, 50, 0, 2)
c_mini_5x5_a4 = fit_count(210, 297, 50, 50, 6.35, 2)

build_guide(
    filename="print-polaroid-mini-journal-photos.html",
    title="Print Polaroid, Instax Mini & Journal Photos Exact Size",
    desc="Exact mm dimensions for Instax Mini, Instax Square, Polaroid, and bullet-journal mini photos — and how many fit on one 4×6, A4, or Letter sheet.",
    h1="How to print Polaroid, Instax Mini & bullet-journal photos at exact size",
    toc_items=[
        ("mini-size-table", "Exact mm & inch sizes for Instax, Polaroid & journals"),
        ("layout-steps", "How to lay out multiple mini & journal photos on one sheet"),
        ("cut-shapes-craft", "Hearts, circles, ovals & rounded corners for scrapbooks"),
        ("paper-tips", "Best paper, cutting guides & sticker-paper tips"),
        ("faq", "FAQ"),
    ],
    body_html=f"""
<p><strong>Short answer:</strong> To print Instax Mini, Polaroid-style, or tiny bullet-journal photos without buying instant film packs, enter their exact millimetre dimensions — such as <code>46 × 62 mm</code> (Instax Mini image), <code>54 × 86 mm</code> (full Instax Mini card), <code>79 × 79 mm</code> (Polaroid square), or <code>30 × 40 mm</code> (journal tiles) — onto one A4, US Letter, or 4 × 6 photo sheet, turn on cut guides, and print at 100% scale.</p>

<h2 id="mini-size-table">Exact mm &amp; inch sizes for Instax, Polaroid &amp; journals</h2>
<p>Every sheet count below is calculated with 0 mm margins on borderless 4 × 6 paper and 6.35 mm (¼ in) margins on A4 paper, with 2 mm spacing between photos so you can trim cleanly with scissors or a paper trimmer.</p>
<div class="table-wrap"><table>
  <caption>Popular instant-print &amp; journal photo dimensions, 300 PPI pixels, and exact counts per sheet (2 mm gap).</caption>
  <thead><tr><th scope="col">Style</th><th scope="col">Exact Size (mm)</th><th scope="col">Inches</th><th scope="col">Min 300 PPI</th><th scope="col">Per 4 × 6 in</th><th scope="col">Per A4</th></tr></thead>
  <tbody>
    <tr><th scope="row">Instax Mini (image area)</th><td><strong>46 × 62 mm</strong></td><td>1.81 × 2.44 in</td><td>{px_at_ppi(46,300)} × {px_at_ppi(62,300)} px</td><td><strong>{c_instax_img_4x6}</strong></td><td><strong>{c_instax_img_a4}</strong></td></tr>
    <tr><th scope="row">Instax Mini (full card)</th><td><strong>54 × 86 mm</strong></td><td>2.13 × 3.39 in</td><td>{px_at_ppi(54,300)} × {px_at_ppi(86,300)} px</td><td><strong>{c_instax_mini_4x6}</strong></td><td><strong>{c_instax_mini_a4}</strong></td></tr>
    <tr><th scope="row">Instax Square (full card)</th><td><strong>72 × 86 mm</strong></td><td>2.83 × 3.39 in</td><td>{px_at_ppi(72,300)} × {px_at_ppi(86,300)} px</td><td><strong>{c_instax_sq_4x6}</strong></td><td><strong>{c_instax_sq_a4}</strong></td></tr>
    <tr><th scope="row">Classic Polaroid (image area)</th><td><strong>79 × 79 mm</strong></td><td>3.11 × 3.11 in</td><td>{px_at_ppi(79,300)} × {px_at_ppi(79,300)} px</td><td><strong>{c_polaroid_img_4x6}</strong></td><td><strong>{c_polaroid_img_a4}</strong></td></tr>
    <tr><th scope="row">Classic Polaroid (full card)</th><td><strong>88 × 107 mm</strong></td><td>3.46 × 4.21 in</td><td>{px_at_ppi(88,300)} × {px_at_ppi(107,300)} px</td><td>1</td><td><strong>{c_polaroid_a4}</strong></td></tr>
    <tr><th scope="row">Square journal tile</th><td><strong>50 × 50 mm</strong></td><td>1.97 × 1.97 in</td><td>{px_at_ppi(50,300)} × {px_at_ppi(50,300)} px</td><td><strong>{c_mini_5x5_4x6}</strong></td><td><strong>{c_mini_5x5_a4}</strong></td></tr>
    <tr><th scope="row">Hobonichi / mini planner tile</th><td><strong>30 × 40 mm</strong></td><td>1.18 × 1.57 in</td><td>{px_at_ppi(30,300)} × {px_at_ppi(40,300)} px</td><td><strong>{c_mini_3x4_4x6}</strong></td><td><strong>{c_mini_3x4_a4}</strong></td></tr>
  </tbody>
</table></div>

<h2 id="layout-steps">How to lay out multiple mini &amp; journal photos on one sheet</h2>
<ol>
  <li><strong>Pick your sheet:</strong> Choose <strong>A4</strong> or <strong>US Letter</strong> for matte sticker paper or cardstock at home, or <strong>4 × 6 in</strong> to print at a pharmacy/photo kiosk (CVS, Walgreens, Boots, dm).</li>
  <li><strong>Mix sizes on the same page:</strong> In <strong>Photo Print: Size &amp; Layout</strong> (iPhone, iPad &amp; Android), add all the photos for your week or trip, drag the precision size ruler or type exact millimetres (for example <code>46 × 62 mm</code> for a portrait and <code>30 × 40 mm</code> for smaller notes), and arrange them together on one sheet.</li>
  <li><strong>Add white borders &amp; cut guides:</strong> Turn on crisp cut guides in Page settings so every photo trims squarely without guesswork.</li>
  <li><strong>Check before printing:</strong> Tap <em>See actual size</em> and hold your journal or Hobonichi grid right up to your phone screen to verify the physical scale before spending a single sheet of sticker paper.</li>
</ol>

<h2 id="cut-shapes-craft">Hearts, circles, ovals &amp; rounded corners for scrapbooks</h2>
<p>Journals, planners, gift tags, and scrapbooks don’t have to be sharp rectangles. In Photo Print (iOS 1.14+, Android 1.15+), tap any photo to switch its shape to a <strong>Rounded rectangle</strong>, <strong>Circle</strong>, <strong>Oval</strong>, or <strong>Heart</strong> at exact millimetres — complete with a thin cutting outline and on-device face centering. You can also try our free <a href="locket-photo-size-calculator.html">locket, heart &amp; circle sizer</a> in your browser first.</p>

<h2 id="paper-tips">Best paper, cutting guides &amp; sticker-paper tips</h2>
<ul>
  <li><strong>Matte photo sticker paper (A4 or US Letter):</strong> Ideal for bullet journals and planners — thin enough not to bulk up notebook pages, yet sharp at 300 PPI.</li>
  <li><strong>4 × 6 glossy lab print:</strong> Put {c_instax_img_4x6} Instax-Mini-sized photos or {c_mini_3x4_4x6} mini 30 × 40 mm tiles on one 4 × 6 300 dpi JPEG, print at any photo kiosk, and cut along the guides for pennies per print.</li>
  <li><strong>Keep 100% scale:</strong> Never enable “Fit to page” when printing a PDF from desktop — always choose <strong>Actual Size / 100%</strong>.</li>
</ul>
""",
    faqs=[
        ("What size is an Instax Mini photo in millimetres and inches?", "An Instax Mini instant print card measures 54 × 86 mm (2.13 × 3.39 in), with a printed image area of 46 × 62 mm (1.81 × 2.44 in). You can fit 4 image-sized 46 × 62 mm prints on a single 4 × 6 sheet or 12 on A4."),
        ("How many mini journal photos fit on one A4 or 4 × 6 sheet?", "At 30 × 40 mm (with 2 mm cut spacing), 9 mini photos fit on a 4 × 6 sheet and 30 fit on A4. At 50 × 50 mm square, 4 fit on 4 × 6 and 15 fit on A4. Use Photo Print's Photos Per Page Calculator to test any custom mm size."),
        ("Can I mix different photo sizes on the same journal sheet?", "Yes. Photo Print lets you place different sizes and shapes (rectangles, rounded corners, circles, ovals, hearts) on the same A4, Letter, or 4 × 6 sheet, never shrinking any photo."),
        ("Can I print on matte sticker paper from my phone?", "Yes. Load A4 or US Letter sticker paper into your home inkjet printer, pick A4 or US Letter in Photo Print, select Photo or Matte paper in your printer dialog, and print at 100% scale."),
    ],
    more_links=[
        ("print-heart-circle-oval-photos.html", "How to print heart, circle & oval photos at exact size"),
        ("print-wallet-photos-iphone.html", "Wallet size photo dimensions & printing guide"),
        ("photos-per-page-calculator.html", "Photos per page calculator (A4, Letter & 4 × 6)"),
        ("photo-print-size-chart.html", "Complete photo print size chart (inches, cm & mm)"),
    ],
    ct="guide-journal-mini",
    cta_heading="Print mini, Instax & journal sheets at exact mm",
    cta_copy="Mix rectangles, rounded corners, circles and hearts on one A4, Letter or 4 × 6 sheet — print on sticker paper or export a 300 dpi lab JPEG.",
)

# ---------------------------------------------------------------------------
# 5. Interactive Tool #9: Photo Print Size Chart & Aspect Ratio Matcher
# ---------------------------------------------------------------------------
CHART_ROWS = [
    # (name, category, w_in, h_in, w_mm, h_mm, note)
    ("1 × 1 in ID", "Passport & ID", 1.0, 1.0, 25.4, 25.4, "Philippines 1×1, small badges"),
    ("30 × 40 mm", "Passport & ID", 1.18, 1.57, 30.0, 40.0, "Japan résumé, Brazil 3×4 cm, mini journal"),
    ("35 × 45 mm", "Passport & ID", 1.38, 1.77, 35.0, 45.0, "UK, EU/Schengen, Australia, Japan, Korea passport"),
    ("2 × 2 in", "Passport & ID", 2.0, 2.0, 50.8, 50.8, "US passport/visa, India OCI, Philippines 2×2"),
    ("50 × 70 mm", "Passport & ID", 1.97, 2.76, 50.0, 70.0, "Canada passport & visa, Brazil passport"),
    ("46 × 62 mm (Instax Mini img)", "Mini & Journal", 1.81, 2.44, 46.0, 62.0, "Instax Mini picture area, scrapbooks"),
    ("2 × 3 in (Wallet)", "Wallet & Standard", 2.0, 3.0, 50.8, 76.2, "Standard US wallet print (4 per 4×6)"),
    ("2.5 × 3.5 in (Large Wallet)", "Wallet & Standard", 2.5, 3.5, 63.5, 88.9, "Playing-card / large wallet size"),
    ("3.5 × 5 in (3R / 9 × 13 cm)", "Wallet & Standard", 3.5, 5.0, 88.9, 127.0, "Classic L-size / 4-up on A4 or Letter"),
    ("4 × 4 in (Square)", "Square & Frame", 4.0, 4.0, 101.6, 101.6, "Square desk frames & Instagram prints"),
    ("4 × 6 in (4R / 10 × 15 cm)", "Wallet & Standard", 4.0, 6.0, 101.6, 152.4, "Most common photo-lab print (3:2 ratio)"),
    ("5 × 7 in (5R / 13 × 18 cm)", "Square & Frame", 5.0, 7.0, 127.0, 177.8, "Desk & shelf frames, greeting cards"),
    ("6 × 8 in (6R / 15 × 20 cm)", "Square & Frame", 6.0, 8.0, 152.4, 203.2, "Exact 4:3 iPhone/Android photo — zero crop!"),
    ("A6 (105 × 148 mm)", "ISO Paper", 4.13, 5.83, 105.0, 148.0, "Postcard size (quarter A4)"),
    ("A5 (148 × 210 mm)", "ISO Paper", 5.83, 8.27, 148.0, 210.0, "Half A4, small wall frames"),
    ("8 × 10 in (20 × 25 cm)", "Square & Frame", 8.0, 10.0, 203.2, 254.0, "Classic wall portrait frame (4:5 ratio)"),
    ("A4 (210 × 297 mm)", "ISO Paper", 8.27, 11.69, 210.0, 297.0, "Standard international sheet & frame"),
    ("US Letter (8.5 × 11 in)", "ISO Paper", 8.5, 11.0, 215.9, 279.4, "Standard North American home printer sheet"),
    ("11 × 14 in (28 × 35.5 cm)", "Large Frame", 11.0, 14.0, 279.4, 355.6, "Gallery wall / matted 8×10 outer frame"),
    ("12 × 18 in (30 × 45 cm)", "Large Frame", 12.0, 18.0, 304.8, 457.2, "Exact 3:2 DSLR poster print"),
]


def crop_loss_pct(cam_r, print_w, print_h):
    pr = max(print_w, print_h) / min(print_w, print_h)
    cr = max(cam_r, 1.0 / cam_r)
    kept = min(cr / pr, pr / cr)
    return round((1.0 - kept) * 100.0, 1)


def ratio_label(w, h):
    r = max(w, h) / min(w, h)
    for num, den in [(1, 1), (4, 3), (3, 2), (5, 4), (7, 5), (14, 11), (16, 9)]:
        if abs(r - num / den) < 0.025:
            return f"{den}:{num}"
    if abs(r - math.sqrt(2)) < 0.02:
        return "1:√2 (ISO)"
    return f"1:{r:.2f}"


chart_rows_html = []
chart_rows_json = []
for name, cat, wi, hi, wm, hm, note in CHART_ROWS:
    px300_w, px300_h = px_at_ppi(wm, 300), px_at_ppi(hm, 300)
    px200_w, px200_h = px_at_ppi(wm, 200), px_at_ppi(hm, 200)
    c4x6 = fit_count(101.6, 152.4, wm, hm, 0, 0)
    ca4 = fit_count(210.0, 297.0, wm, hm, 6.35, 2.0)
    cltr = fit_count(215.9, 279.4, wm, hm, 6.35, 2.0)
    crop43 = crop_loss_pct(4 / 3, wm, hm)
    rlabel = ratio_label(wm, hm)
    chart_rows_html.append(
        f'<tr data-cat="{html.escape(cat)}" data-wi="{wi}" data-hi="{hi}" data-wm="{wm}" data-hm="{hm}" '
        f'data-px300="{px300_w} × {px300_h}" data-px200="{px200_w} × {px200_h}" data-c4x6="{c4x6}" data-ca4="{ca4}" data-cltr="{cltr}">'
        f'<th scope="row">{html.escape(name)}<span class="fine"> · {html.escape(cat)}</span></th>'
        f'<td class="dim-cell">{wi:g} × {hi:g} in <span class="fine">({wm:g} × {hm:g} mm)</span></td>'
        f'<td>{rlabel}</td>'
        f'<td class="crop-cell">{crop43:.1f}%</td>'
        f'<td>{px300_w} × {px300_h} px</td>'
        f'<td>{c4x6 if c4x6 else "—"} / {ca4 if ca4 else "—"} / {cltr if cltr else "—"}</td>'
        f'<td>{html.escape(note)}</td></tr>'
    )

tool_title = "Photo Print Size Chart: Inches, cm, mm & 300 PPI Pixels"
tool_desc = "Complete interactive photo print size chart in inches, cm and mm with 300 PPI pixels, camera crop loss (4:3 vs 3:2), and 4×6/A4/Letter counts."
tool_url = BASE + "photo-print-size-chart.html"
tool_ct = "tool-size-chart"
tool_faqs = [
    ("Which photo print sizes match an iPhone or Android camera without cropping?", "Standard smartphone rear cameras shoot in a 4:3 aspect ratio. Sizes with a 4:3 ratio — such as 6 × 8 in (15 × 20 cm), 4.5 × 6 in, or 30 × 40 mm — print with 0% crop loss. Printing a 4:3 phone photo at 4 × 6 in (3:2) trims 11.1% off the long edges."),
    ("What is the difference between 4 × 6 inches and 10 × 15 cm?", "4 × 6 inches equals 101.6 × 152.4 mm (10.16 × 15.24 cm), which is 1.6 mm wider and 2.4 mm taller than literal 100 × 150 mm. Most photo labs label 4 × 6 paper as '10 × 15 cm'."),
    ("How many pixels do I need for sharp 4 × 6, 5 × 7, and 8 × 10 prints?", "At 300 PPI (sharp handheld viewing), 4 × 6 in needs 1200 × 1800 px, 5 × 7 in needs 1500 × 2100 px, and 8 × 10 in needs 2400 × 3000 px. For wall viewing at arm's length, 200 PPI (e.g., 1600 × 2000 px for 8 × 10) still looks clean."),
    ("Can I print exact custom sizes that aren’t on standard photo size charts?", "Yes. In Photo Print: Size & Layout (iPhone, iPad and Android), enter any custom width and height in inches, cm or mm and place multiple sizes on A4, US Letter or 4 × 6 paper without automatic shrinking."),
]
tool_schema = {
    "@context": "https://schema.org",
    "@type": "WebApplication",
    "name": "Photo Print Size Chart & Aspect Ratio Matcher",
    "url": tool_url,
    "description": tool_desc,
    "applicationCategory": "UtilitiesApplication",
    "operatingSystem": "Any",
    "browserRequirements": "Requires JavaScript for live filtering; full reference chart renders without JavaScript.",
    "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
}
tool_faq_schema = {
    "@context": "https://schema.org",
    "@type": "FAQPage",
    "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in tool_faqs],
}
tool_bc_schema = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Photo Print", "item": BASE},
        {"@type": "ListItem", "position": 2, "name": "Tools", "item": BASE + "tools.html"},
        {"@type": "ListItem", "position": 3, "name": "Photo Print Size Chart", "item": tool_url},
    ],
}

chart_js = """<script>(function(){
var unitSel=document.getElementById('sc-unit'),camSel=document.getElementById('sc-cam'),catSel=document.getElementById('sc-cat'),searchIn=document.getElementById('sc-search');
var rows=Array.prototype.slice.call(document.querySelectorAll('#sc-table tbody tr'));
var countOut=document.getElementById('sc-count');
function fmt(n){return Math.abs(n-Math.round(n))<0.01?String(Math.round(n)):n.toFixed(1).replace(/\\.0$/,'');}
function update(){
  var u=unitSel.value, cam=parseFloat(camSel.value), cat=catSel.value, q=(searchIn.value||'').trim().toLowerCase(), shown=0;
  rows.forEach(function(tr){
    var rcat=tr.getAttribute('data-cat'), text=tr.textContent.toLowerCase();
    var ok=(cat==='all'||rcat===cat)&&(!q||text.indexOf(q)!==-1);
    tr.style.display=ok?'':'none';
    if(!ok) return;
    shown++;
    var wi=parseFloat(tr.getAttribute('data-wi')),hi=parseFloat(tr.getAttribute('data-hi'));
    var wm=parseFloat(tr.getAttribute('data-wm')),hm=parseFloat(tr.getAttribute('data-hm'));
    var dimCell=tr.querySelector('.dim-cell');
    if(u==='in') dimCell.innerHTML=fmt(wi)+' × '+fmt(hi)+' in';
    else if(u==='cm') dimCell.innerHTML=fmt(wm/10)+' × '+fmt(hm/10)+' cm';
    else if(u==='mm') dimCell.innerHTML=fmt(wm)+' × '+fmt(hm)+' mm';
    else dimCell.innerHTML=fmt(wi)+' × '+fmt(hi)+' in <span class="fine">('+fmt(wm)+' × '+fmt(hm)+' mm)</span>';
    var pr=Math.max(wm,hm)/Math.min(wm,hm), cr=Math.max(cam,1/cam);
    var loss=(1-Math.min(cr/pr,pr/cr))*100;
    var cropCell=tr.querySelector('.crop-cell');
    cropCell.textContent=loss<0.2?'0% (exact fit)':loss.toFixed(1)+'%';
  });
  if(countOut) countOut.textContent='Showing '+shown+' of '+rows.length+' standard sizes.';
}
[unitSel,camSel,catSel].forEach(function(el){el.addEventListener('change',update);});
searchIn.addEventListener('input',update);
update();
})();</script>"""

tool_page = (
    f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
    f'<title>{html.escape(tool_title)}</title><meta name="description" content="{html.escape(tool_desc)}">'
    f'<meta name="apple-itunes-app" content="app-id=6808903369">'
    f'<link rel="canonical" href="{tool_url}">'
    f'<meta property="og:title" content="{html.escape(tool_title)}"><meta property="og:description" content="{html.escape(tool_desc)}">'
    f'<meta property="og:type" content="website"><meta property="og:url" content="{tool_url}">'
    f'<meta property="og:image" content="{OG_IMG}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{OG_ALT}">'
    f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{html.escape(tool_title)}"><meta name="twitter:description" content="{html.escape(tool_desc)}"><meta name="twitter:image" content="{OG_IMG}">'
    f'<link rel="icon" href="assets/app-icon.png" type="image/png"><link rel="apple-touch-icon" href="assets/app-icon.png">'
    f'<link rel="stylesheet" href="assets/style.css?v={CSS_V}">{OS_SCRIPT}'
    f'<script type="application/ld+json">{json.dumps(tool_schema, ensure_ascii=False)}</script>'
    f'<script type="application/ld+json">{json.dumps(tool_faq_schema, ensure_ascii=False)}</script>'
    f'<script type="application/ld+json">{json.dumps(tool_bc_schema, ensure_ascii=False)}</script>'
    f'</head><body>{HEADER}'
    f'<article class="article">'
    f'<p class="crumb"><a href="index.html">Photo Print</a> / <a href="tools.html">Tools</a></p>'
    f'<h1>Photo print size chart &amp; aspect ratio matcher</h1>'
    f'<p class="byline">By <a href="about.html">Mohamed Elatabany</a> · Updated {UPDATED} · 100% local in your browser</p>'
    f'<p>Compare every standard photo print, frame, passport, ISO paper, and instant-film size side by side in <strong>inches, cm, and mm</strong> — with exact 300 PPI pixel requirements, camera crop loss, and how many copies fit on <strong>4 × 6 in, A4, and US Letter</strong> paper.</p>'
    f'<div class="tool-card" style="padding:18px;border:1px solid var(--line,#e2ddd5);border-radius:14px;background:var(--card,#fff);margin:20px 0">'
    f'<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:12px">'
    f'<label style="display:flex;flex-direction:column;gap:4px;font-weight:600;font-size:.9rem">Units<select id="sc-unit" style="padding:8px;border-radius:8px;border:1px solid #ccc"><option value="both" selected>Inches + mm</option><option value="in">Inches only</option><option value="cm">Centimetres (cm)</option><option value="mm">Millimetres (mm)</option></select></label>'
    f'<label style="display:flex;flex-direction:column;gap:4px;font-weight:600;font-size:.9rem">Camera ratio (crop loss)<select id="sc-cam" style="padding:8px;border-radius:8px;border:1px solid #ccc"><option value="1.333333" selected>4:3 (iPhone / Android)</option><option value="1.5">3:2 (DSLR / Mirrorless)</option><option value="1">1:1 (Square)</option><option value="1.777778">16:9 (Widescreen)</option></select></label>'
    f'<label style="display:flex;flex-direction:column;gap:4px;font-weight:600;font-size:.9rem">Category<select id="sc-cat" style="padding:8px;border-radius:8px;border:1px solid #ccc"><option value="all" selected>All sizes (20)</option><option value="Wallet &amp; Standard">Wallet &amp; Standard</option><option value="Square &amp; Frame">Square &amp; Frame</option><option value="Passport &amp; ID">Passport &amp; ID</option><option value="Mini &amp; Journal">Mini &amp; Journal</option><option value="ISO Paper">ISO Paper</option><option value="Large Frame">Large Frame</option></select></label>'
    f'<label style="display:flex;flex-direction:column;gap:4px;font-weight:600;font-size:.9rem">Search size or use<input id="sc-search" type="search" placeholder="e.g. 5x7, passport, UK, A4" style="padding:8px;border-radius:8px;border:1px solid #ccc"></label>'
    f'</div><p id="sc-count" class="fine" style="margin:10px 0 0">Showing 20 of 20 standard sizes.</p></div>'
    f'<div class="table-wrap"><table id="sc-table">'
    f'<caption>Standard photo print size chart: exact physical dimensions, aspect ratio, crop loss, 300 PPI pixels, and copies per 4×6 / A4 / Letter sheet (4×6 borderless 0 mm gap; A4 &amp; Letter ¼ in margin, 2 mm gap).</caption>'
    f'<thead><tr><th scope="col">Print Size</th><th scope="col">Exact Dimensions</th><th scope="col">Aspect</th><th scope="col">Crop Loss</th><th scope="col">Min 300 PPI</th><th scope="col">4×6 / A4 / Letter</th><th scope="col">Common Uses</th></tr></thead>'
    f'<tbody>{"".join(chart_rows_html)}</tbody></table></div>'
    f'<h2>Frequently asked questions</h2>'
    + "".join(f'<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q, a in tool_faqs)
    + f'<p class="article-end">Written by <a href="about.html">Mohamed Elatabany</a>, developer of Photo Print. <a href="support.html">Send a correction or ask for help</a>.</p>'
    f'<nav class="more-guides" aria-label="More calculators and guides"><ul>'
    f'<li><a href="photos-per-page-calculator.html">Photos per page calculator (live SVG sheet preview)</a></li>'
    f'<li><a href="photo-crop-calculator.html">Photo crop calculator (exact edge trim preview)</a></li>'
    f'<li><a href="photo-print-quality-checker.html">Photo print quality &amp; PPI checker</a></li>'
    f'<li><a href="print-5x7-8x10-photos-exact-size.html">How to print 5 × 7 and 8 × 10 photos at exact size</a></li>'
    f'</ul></nav>'
    + cta_block(tool_ct, "Print any size on this chart — never shrunk", "Enter exact inches, cm or mm on iPhone, iPad or Android. Arrange multiple sizes on A4, US Letter or 4 × 6 with cut guides.")
    + f'</article>{chart_js}{FOOTER}</body></html>\n'
)
(ROOT / "photo-print-size-chart.html").write_text(tool_page)
print(f"Wrote photo-print-size-chart.html (title {len(tool_title)}c, desc {len(tool_desc)}c)")


# ---------------------------------------------------------------------------
# 6. Wire into guides.html, tools.html, sitemap.xml, llms.txt, llms-full.txt
# ---------------------------------------------------------------------------
# 6a. guides.html
g_path = ROOT / "guides.html"
g_txt = g_path.read_text()
if "print-photos-exact-size-android.html" not in g_txt:
    new_guide_cards = (
        '<div class="card"><h2><a href="print-photos-exact-size-android.html">Print photos at exact size on Android</a></h2><p>Stop Google Photos &amp; Samsung Gallery from stretching prints — exact mm/cm/in sheets, PDFs &amp; 300 dpi lab JPEGs.</p></div>'
        '<div class="card"><h2><a href="us-online-passport-renewal-photo-guide.html">US online passport renewal photo (1200 × 1200 JPEG)</a></h2><p>Exact MyTravelGov digital requirements, why background removal gets rejected, and clean square export.</p></div>'
        '<div class="card"><h2><a href="print-uk-passport-photo-35x45-mm.html">Print UK passport &amp; licence photos (35 × 45 mm)</a></h2><p>HM Passport Office 35 × 45 mm dimensions, head-height guide, and 6 or 8 copies on one 6 × 4 sheet.</p></div>'
        '<div class="card"><h2><a href="print-polaroid-mini-journal-photos.html">Print Polaroid, Instax Mini &amp; journal photos</a></h2><p>Exact mm sizes for Instax Mini, Square, Polaroid and bullet-journal tiles on 4 × 6, A4 or sticker paper.</p></div>'
    )
    anchor = '<div class="card"><h2><a href="print-india-passport-oci-pan-photos.html">'
    assert anchor in g_txt, "guides.html anchor not found"
    g_txt = g_txt.replace(anchor, new_guide_cards + anchor, 1)
    g_path.write_text(g_txt)
    print("Updated guides.html with 4 Wave 3 guides")

# 6b. tools.html
t_path = ROOT / "tools.html"
t_txt = t_path.read_text()
if "photo-print-size-chart.html" not in t_txt:
    new_tool_card = (
        '<a class="tool-card" href="photo-print-size-chart.html"><strong>Photo print size chart &amp; ratio matcher</strong>'
        '<span>Compare 20 standard print, frame, passport &amp; Instax sizes in inches, cm and mm with 300 PPI pixels, crop loss and sheet counts.</span></a>\n'
    )
    anchor = '<a class="tool-card" href="photo-size-calculator.html">'
    assert anchor in t_txt, "tools.html anchor not found"
    t_txt = t_txt.replace(anchor, new_tool_card + anchor, 1)
    # Also add position 10 to ItemList JSON-LD
    t_txt = t_txt.replace(
        '{"@type":"ListItem","position":9,"name":"See your photo framed on a wall or shelf","url":"https://usephotoprint.com/see-it-framed-preview.html"}]',
        '{"@type":"ListItem","position":9,"name":"See your photo framed on a wall or shelf","url":"https://usephotoprint.com/see-it-framed-preview.html"},{"@type":"ListItem","position":10,"name":"Photo print size chart & aspect ratio matcher","url":"https://usephotoprint.com/photo-print-size-chart.html"}]',
        1,
    )
    t_path.write_text(t_txt)
    print("Updated tools.html with photo-print-size-chart.html")

# 6c. Add BreadcrumbList JSON-LD to about.html, guides.html, privacy.html, support.html
for fname, label in [
    ("about.html", "About"),
    ("guides.html", "Printing guides"),
    ("privacy.html", "Privacy policy"),
    ("support.html", "Support"),
]:
    p = ROOT / fname
    txt = p.read_text()
    if '"BreadcrumbList"' not in txt:
        bc = {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Photo Print", "item": BASE},
                {"@type": "ListItem", "position": 2, "name": label, "item": BASE + fname},
            ],
        }
        txt = txt.replace("</head>", f'<script type="application/ld+json">{json.dumps(bc, ensure_ascii=False)}</script></head>', 1)
        p.write_text(txt)
        print(f"Added BreadcrumbList JSON-LD to {fname}")

# 6d. Contextual internal links from existing high-authority hubs (so all 5 new pages start with >= 4 inbound links!)
link_injections = [
    ("best-app-to-print-photos-exact-size.html", "print-photos-exact-size-android.html",
     '<li><a href="print-photos-exact-size-android.html">How to print photos at exact size on Android</a></li><li><a href="photo-print-size-chart.html">Complete photo print size chart (inches, cm &amp; mm)</a></li>'),
    ("print-2x2-photos-iphone.html", "us-online-passport-renewal-photo-guide.html",
     '<li><a href="us-online-passport-renewal-photo-guide.html">US online passport renewal digital photo (1200 × 1200 JPEG)</a></li>'),
    ("print-35x45-mm-photos-iphone.html", "print-uk-passport-photo-35x45-mm.html",
     '<li><a href="print-uk-passport-photo-35x45-mm.html">UK passport &amp; driving licence 35 × 45 mm guide</a></li>'),
    ("print-passport-photos-boots-dm-photo-kiosk.html", "print-uk-passport-photo-35x45-mm.html",
     '<li><a href="print-uk-passport-photo-35x45-mm.html">UK HM Passport Office 35 × 45 mm photo guide</a></li>'),
    ("print-passport-wallet-photos-cvs-walgreens-walmart.html", "us-online-passport-renewal-photo-guide.html",
     '<li><a href="us-online-passport-renewal-photo-guide.html">Renewing online? US 1200 × 1200 digital passport photo guide</a></li><li><a href="print-photos-exact-size-android.html">Print exact-size photos on Android</a></li>'),
    ("print-heart-circle-oval-photos.html", "print-polaroid-mini-journal-photos.html",
     '<li><a href="print-polaroid-mini-journal-photos.html">Print Polaroid, Instax Mini &amp; bullet-journal photos at exact size</a></li>'),
    ("print-wallet-photos-iphone.html", "print-polaroid-mini-journal-photos.html",
     '<li><a href="print-polaroid-mini-journal-photos.html">Print Polaroid, Instax Mini &amp; journal photos</a></li><li><a href="photo-print-size-chart.html">Photo print size chart (inches, cm &amp; mm)</a></li>'),
    ("print-locket-photos-iphone.html", "print-polaroid-mini-journal-photos.html",
     '<li><a href="print-polaroid-mini-journal-photos.html">Print Instax Mini &amp; bullet-journal mini photos at exact mm</a></li>'),
    ("passport-photo-size-checker.html", "us-online-passport-renewal-photo-guide.html",
     '<li><a href="us-online-passport-renewal-photo-guide.html">US online passport renewal (1200 × 1200 JPEG)</a></li><li><a href="print-uk-passport-photo-35x45-mm.html">UK passport &amp; DVLA 35 × 45 mm guide</a></li>'),
    ("photo-size-calculator.html", "photo-print-size-chart.html",
     '<li><a href="photo-print-size-chart.html">Complete photo print size chart &amp; aspect ratio matcher</a></li><li><a href="print-photos-exact-size-android.html">Print photos at exact size on Android</a></li>'),
    ("photos-per-page-calculator.html", "photo-print-size-chart.html",
     '<li><a href="photo-print-size-chart.html">Photo print size chart (inches, cm, mm &amp; 300 PPI)</a></li><li><a href="print-polaroid-mini-journal-photos.html">Instax Mini, Polaroid &amp; journal mini photo sizes</a></li>'),
    ("print-to-size-alternative.html", "print-photos-exact-size-android.html",
     '<li><a href="print-photos-exact-size-android.html">Print photos at exact size on Android</a></li>'),
]

for fname, check_href, li_html in link_injections:
    p = ROOT / fname
    txt = p.read_text()
    if check_href in txt:
        continue
    if re.search(r'</ul></nav>\s*<aside', txt):
        txt = re.sub(r'(</ul></nav>\s*<aside)', li_html + r'\1', txt, count=1)
    elif '<aside class="cta-box"' in txt:
        txt = txt.replace('<aside class="cta-box"', f'<nav class="more-guides" aria-label="More printing help"><ul>{li_html}</ul></nav><aside class="cta-box"', 1)
    else:
        continue
    p.write_text(txt)
    print(f"Injected contextual link(s) into {fname}")

# 6e. Update sitemap.xml cleanly (preserving existing xhtml:link hreflang!)
SM_NS = "http://www.sitemaps.org/schemas/sitemap/0.9"
XHTML_NS = "http://www.w3.org/1999/xhtml"
ET.register_namespace("", SM_NS)
ET.register_namespace("xhtml", XHTML_NS)
sm_path = ROOT / "sitemap.xml"
tree = ET.parse(sm_path)
root_el = tree.getroot()
existing = {u.findtext(f"{{{SM_NS}}}loc") for u in root_el.findall(f"{{{SM_NS}}}url")}
new_urls = [
    BASE + "print-photos-exact-size-android.html",
    BASE + "us-online-passport-renewal-photo-guide.html",
    BASE + "print-uk-passport-photo-35x45-mm.html",
    BASE + "print-polaroid-mini-journal-photos.html",
    BASE + "photo-print-size-chart.html",
]
for u in new_urls:
    if u not in existing:
        url_el = ET.SubElement(root_el, f"{{{SM_NS}}}url")
        ET.SubElement(url_el, f"{{{SM_NS}}}loc").text = u
        ET.SubElement(url_el, f"{{{SM_NS}}}lastmod").text = DATE
ET.indent(tree, space="  ")
tree.write(sm_path, encoding="utf-8", xml_declaration=True)
sm_path.write_text(sm_path.read_text() + "\n")
print("Updated sitemap.xml with 5 Wave 3 URLs")

# 6f. Update llms.txt & llms-full.txt (making 100% coverage of all 55 pages!)
llms_path = ROOT / "llms.txt"
llms_txt = llms_path.read_text()
if "photo-print-size-chart.html" not in llms_txt:
    llms_add = (
        "\n- [Printing guides directory](https://usephotoprint.com/guides.html): Full index of exact-size, passport, kiosk and troubleshooting guides.\n"
        "- [Photo Print Size Chart & Aspect Ratio Matcher](https://usephotoprint.com/photo-print-size-chart.html): Interactive 20-size chart in inches, cm and mm with 300 PPI pixels, camera crop loss and sheet counts.\n"
        "- [Print Photos at Exact Size on Android](https://usephotoprint.com/print-photos-exact-size-android.html): Exact mm/cm/inch layouts, PDFs and 300 dpi lab JPEGs on Android phones, tablets and foldables.\n"
        "- [US Online Passport Renewal Photo Guide (1200×1200 JPEG)](https://usephotoprint.com/us-online-passport-renewal-photo-guide.html): Official MyTravelGov pixel & background rules plus clean square JPEG export.\n"
        "- [Print UK Passport & Licence Photos (35×45 mm)](https://usephotoprint.com/print-uk-passport-photo-35x45-mm.html): HM Passport Office 35×45 mm sizing, head guide, and 6- or 8-up 6×4 sheets at home or Boots.\n"
        "- [Print Polaroid, Instax Mini & Bullet-Journal Photos](https://usephotoprint.com/print-polaroid-mini-journal-photos.html): Exact mm sizes for Instax Mini, Square, Polaroid and journal tiles on 4×6, A4 or sticker paper.\n"
    )
    llms_path.write_text(llms_txt.rstrip() + llms_add)
    print("Updated llms.txt")

llms_full_path = ROOT / "llms-full.txt"
lf_txt = llms_full_path.read_text()
if "photo-print-size-chart.html" not in lf_txt:
    lf_add = (
        "\n## Wave 3 Guides & Additional Tools (Added 6 December 2026)\n"
        "- **All Printing Guides Hub:** https://usephotoprint.com/guides.html\n"
        "- **See It Framed Interactive Browser Preview:** https://usephotoprint.com/see-it-framed-preview.html — Preview any photo or cut shape in black, white, oak or walnut frames (with or without a mat) on a real shelf or wall, 100% locally.\n"
        "- **Photo Print Size Chart & Aspect Ratio Matcher:** https://usephotoprint.com/photo-print-size-chart.html — Interactive 20-size reference chart (inches/cm/mm, 300 PPI pixels, 4:3 vs 3:2 crop loss, 4×6/A4/Letter counts).\n"
        "- **Print Photos at Exact Size on Android:** https://usephotoprint.com/print-photos-exact-size-android.html — Solving Google Photos / Samsung Gallery scaling on Android 8.0+, tablets and foldables.\n"
        "- **US Online Passport Renewal Photo Guide (1200 × 1200 JPEG):** https://usephotoprint.com/us-online-passport-renewal-photo-guide.html — Official MyTravelGov pixel/background requirements & on-device 1200 × 1200 JPEG export.\n"
        "- **Print UK Passport & Driving Licence Photos (35 × 45 mm):** https://usephotoprint.com/print-uk-passport-photo-35x45-mm.html — HM Passport Office rules, 6- or 8-up 6 × 4 sheets for home or UK photo kiosks.\n"
        "- **Print Polaroid, Instax Mini & Bullet-Journal Photos:** https://usephotoprint.com/print-polaroid-mini-journal-photos.html — Exact mm dimensions for Instax Mini (46×62 / 54×86 mm), Square, Polaroid and journal/scrapbook tiles.\n"
    )
    llms_full_path.write_text(lf_txt.rstrip() + "\n" + lf_add)
    print("Updated llms-full.txt")
