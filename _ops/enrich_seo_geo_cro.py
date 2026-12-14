#!/usr/bin/env python3
"""Idempotently enrich usephotoprint.com for SEO, GEO and conversion:
1. Add <link rel="alternate" type="text/plain"> for llms.txt & llms-full.txt on every page.
2. Add tailored .inline-cta (App Store + Google Play badges) to all English guides missing one.
3. Add SpeakableSpecification to English Article JSON-LD blocks.
4. Enrich index.html MobileApplication/WebSite JSON-LD with softwareVersion, dateModified and inLanguage.
"""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[1]
LOCALE_DIRS = ("de", "es", "pt-br", "fr", "ja", "ar")

GUIDE_INLINE_CTAS = {
    "print-passport-photos-at-home.html": ("g-passport-home", "Make an exact passport sheet in seconds", "9 built-in passport presets with head guides, cut lines and 1st sheet + 24h free reprint."),
    "print-2x2-photos-iphone.html": ("g-2x2-top", "Fit six exact 2 × 2 in photos on one 4 × 6 sheet", "Print at home or export a 300 dpi lab JPEG for CVS/Walgreens/Walmart. 1st sheet free."),
    "print-35x45-mm-photos-iphone.html": ("g-35x45-top", "Fit eight 35 × 45 mm photos on one 4 × 6 sheet", "Built-in 35 × 45 mm preset with head-size guide, cut lines and 24h free reprint."),
    "print-1x1-id-photos-iphone.html": ("g-1x1-top", "Print exact 1 × 1 inch (25.4 mm) ID sheets", "Place up to 24 copies on 4 × 6 or 60+ on Letter with cut guides. 1st sheet free."),
    "print-uk-passport-photo-35x45-mm.html": ("g-uk-pass-top", "Print exact 35 × 45 mm UK sheets (6 or 8 per 6 × 4)", "Home AirPrint/Android, true-size PDF or 300 dpi Boots/kiosk JPEG. 1st sheet free."),
    "us-online-passport-renewal-photo-guide.html": ("g-us-online-top", "Export a clean 1200 × 1200 US digital passport JPEG", "Exact square framing with head-size guide on-device — zero uploads, zero background edits."),
    "print-passport-photos-boots-dm-photo-kiosk.html": ("g-boots-dm-top", "Export a true-size 300 dpi 6 × 4 / 10 × 15 cm kiosk JPEG", "Avoid literal 100 × 150 mm shrinking at Boots, dm or Rossmann. 1st sheet + 24h reprint free."),
    "print-passport-photos-photo-lab.html": ("g-photo-lab-top", "No printer? Export a 300 dpi 4 × 6 photo-lab sheet", "Order a standard 4 × 6 print at any lab or kiosk with cut guides. 1st sheet free."),
    "print-wallet-photos-iphone.html": ("g-wallet-top", "Print four exact 2 × 3 wallet photos on one 4 × 6", "Exact inches or mm with Fit/Fill crop control and cut guides. 1st sheet free."),
    "print-locket-photos-iphone.html": ("g-locket-top", "Print heart, circle &amp; oval locket photos in exact mm", "Add ±1 and ±2 mm nearby sizes on one sheet so you trim the perfect fit. 1st sheet free."),
    "print-heart-circle-oval-photos.html": ("g-shapes-top", "Cut exact-mm hearts, circles, ovals &amp; rounded photos", "Thin cut outlines and nearby sizes on iPhone, iPad &amp; Android. 1st sheet free."),
    "print-5x7-8x10-photos-exact-size.html": ("g-5x7-8x10-top", "Print exact 5 × 7 &amp; 8 × 10 photos without unwanted crops", "Check A4/Letter fit before printing and preview on your wall with See it framed."),
    "print-multiple-photos-on-one-page.html": ("g-multi-page-top", "Mix multiple photo sizes on one A4, Letter or 4 × 6 sheet", "Never shrinks photos to fit — reports overflow clearly with cut guides. 1st sheet free."),
    "print-photo-specific-size-iphone.html": ("g-spec-size-top", "Type any exact width &amp; height in in, cm or mm", "Print straight via AirPrint/Android, save true-size PDF or export 4 × 6 lab JPEG."),
    "print-polaroid-mini-journal-photos.html": ("g-polaroid-top", "Print Instax Mini, Polaroid &amp; journal tiles at exact mm", "Fill a 4 × 6, A4 or sticker sheet with crisp cut guides on iPhone &amp; Android."),
    "photo-printed-wrong-size.html": ("g-wrong-size-top", "Stop phone galleries from shrinking or stretching prints", "Photo Print locks exact mm/in dimensions and includes a free in-app printer check."),
    "photo-printing-apps-iphone.html": ("g-apps-cmp-top", "Try Photo Print: Size &amp; Layout free", "Exact mm/cm/in sheets, cut shapes, framed previews and 4 × 6 lab JPEGs on iOS &amp; Android."),
    "print-canada-50x70-mm-passport-photo.html": ("g-canada-top", "Make an exact 50 × 70 mm Canada passport sheet", "Fit 4 copies on borderless 4 × 6 with 31–36 mm head guide and cut lines. 1st sheet free."),
    "print-india-passport-oci-pan-photos.html": ("g-india-top", "Print exact 2 × 2 OCI, 35 × 45 mm &amp; 25 × 35 mm PAN sheets", "Built-in presets on 4 × 6 or A4 with cut guides and 300 dpi lab JPEG. 1st sheet free."),
    "print-japan-resume-30x40-mm-l-size-photo.html": ("g-japan-top", "Print exact 30 × 40 mm rirekisho &amp; 35 × 45 mm My Number sheets", "Exact mm layout on L-size, 4 × 6 or A4 with cut outlines. 1st sheet free."),
    "print-35x50-mm-photos-malaysia.html": ("g-malaysia-top", "Make an exact 35 × 50 mm Malaysia ID photo sheet", "Built-in 35 × 50 mm preset on 4 × 6 or A4 with head-size guide. 1st sheet free."),
    "print-4x6-cm-photos-vietnam-thailand.html": ("g-vn-th-top", "Print exact 40 × 60 mm (4 × 6 cm) Vietnam &amp; Thai visa photos", "Never confuse 4 × 6 cm with 4 × 6 inches — exact mm sheet layout. 1st sheet free."),
    "print-50x60-mm-biometric-photos-turkiye.html": ("g-turkiye-top", "Print exact 50 × 60 mm biometric Türkiye photo sheets", "Built-in 50 × 60 mm preset with head-size guide and cut lines. 1st sheet free."),
    "print-photo-pdf-actual-size.html": ("g-pdf-size-top", "Export a true-size photo PDF ready for 100% printing", "Locked physical dimensions on A4, Letter or 4 × 6 — print at home or any copy shop."),
    "print-printer-test-sheet.html": ("g-test-sheet-top", "Check your printer’s true scale for free inside Photo Print", "Open Settings → Check your printer’s size before using photo paper."),
    "airprint-photo-printing-troubleshooting.html": ("g-airprint-top", "AirPrint acting up? Export a true-size PDF or 4 × 6 lab JPEG", "Photo Print works with AirPrint, Android Print, PDF or any store photo kiosk."),
    "check-photo-size-iphone.html": ("g-check-size-top", "Check print quality &amp; exact print size automatically", "Photo Print rates every photo’s real PPI after cropping and warns before printing low-res."),
    "photo-print-resolution-ppi.html": ("g-ppi-top", "See real PPI after cropping before you print", "Photo Print checks resolution live (300/200/150 PPI) and exports crisp 300 dpi sheets."),
    "print-australia-passport-photo-35x45-mm.html": ("g-au-pass-top", "Print 6 or 8 exact 35 × 45 mm Australia photos on one 4 × 6", "Export a 300 dpi 4 × 6 JPEG for Officeworks/Kmart or print at home. 1st sheet free."),
    "print-schengen-visa-photo-35x45-mm.html": ("g-schengen-top", "Make an exact 35 × 45 mm Schengen visa photo sheet", "Built-in 35 × 45 mm preset with head guide, cut lines and 4 × 6/A4 sheets. 1st sheet free."),
    "print-photo-strip-bookmark-iphone.html": ("g-strip-top", "Print exact 2 × 6 in photo strips &amp; bookmarks", "Fit two 2 × 6 strips on one 4 × 6 sheet or four on Letter/A4 with cut guides."),
}


def make_inline_cta(ct, title, sub):
    return (
        f'\n<div class="inline-cta" role="region" aria-label="Download Photo Print">'
        f'<div class="inline-cta-copy"><img src="assets/app-icon.png" width="44" height="44" alt="">'
        f'<p><strong>{title}</strong><span>{sub}</span></p></div>'
        f'<div class="inline-cta-badges">'
        f'<a class="store-ios" href="https://apps.apple.com/app/apple-store/id6808903369?pt=127826363&amp;ct={ct}&amp;mt=8" aria-label="Download Photo Print on the App Store">'
        f'<img src="assets/app-store-badge.svg" width="120" height="40" alt="Download on the App Store"></a>'
        f'<a class="store-play" href="https://play.google.com/store/apps/details?id=com.atabany.photoprint&amp;utm_source=usephotoprint&amp;utm_campaign={ct}" aria-label="Get Photo Print on Google Play">'
        f'<img src="assets/google-play-badge.svg" width="135" height="40" alt="Get it on Google Play"></a>'
        f'</div></div>\n'
    )


def main():
    all_html = sorted(ROOT.glob("*.html")) + [
        ROOT / d / "index.html" for d in LOCALE_DIRS if (ROOT / d / "index.html").exists()
    ]
    llms_added = 0
    cta_added = 0
    schema_updated = 0

    for p in all_html:
        rel = p.relative_to(ROOT).as_posix()
        txt = p.read_text(encoding="utf-8")
        orig = txt
        prefix = "../" if "/" in rel else ""

        # 1. Add llms.txt & llms-full.txt alternate links in <head>
        if 'href="' + prefix + 'llms.txt"' not in txt and "</head>" in txt:
            links = (
                f'<link rel="alternate" type="text/plain" href="{prefix}llms.txt" title="Photo Print LLM summary">'
                f'<link rel="alternate" type="text/plain" href="{prefix}llms-full.txt" title="Photo Print full documentation">'
            )
            txt = txt.replace("</head>", links + "</head>", 1)
            llms_added += 1

        # 2. Add .inline-cta on guides missing one
        if rel in GUIDE_INLINE_CTAS and 'class="inline-cta"' not in txt:
            ct, title, sub = GUIDE_INLINE_CTAS[rel]
            block = make_inline_cta(ct, title, sub)
            m_toc = re.search(r'<nav class="article-toc"[^>]*>.*?</nav>', txt, re.S)
            m_ans = re.search(r'<p class="answer">.*?</p>', txt, re.S)
            m_h2 = re.search(r'<h2\b', txt)
            if m_toc:
                idx = m_toc.end()
                txt = txt[:idx] + block + txt[idx:]
                cta_added += 1
            elif m_ans:
                idx = m_ans.end()
                txt = txt[:idx] + block + txt[idx:]
                cta_added += 1
            elif m_h2:
                idx = m_h2.start()
                txt = txt[:idx] + block + txt[idx:]
                cta_added += 1

        # 3. Enrich Article JSON-LD with SpeakableSpecification & index.html MobileApplication/WebSite
        def fix_ld(m):
            nonlocal schema_updated
            raw = m.group(2)
            try:
                data = json.loads(raw)
            except Exception:
                return m.group(0)
            changed = False
            items = data.get("@graph", [data]) if isinstance(data, dict) else data
            for item in items:
                if not isinstance(item, dict):
                    continue
                if item.get("@type") == "Article" and "speakable" not in item:
                    item["speakable"] = {
                        "@type": "SpeakableSpecification",
                        "cssSelector": ["h1", ".answer"],
                    }
                    changed = True
                if rel == "index.html" and item.get("@type") == "WebSite":
                    if "alternateName" not in item:
                        item["alternateName"] = "Photo Print: Size & Layout"
                        item["inLanguage"] = ["en", "de", "es", "pt-BR", "fr", "ja", "ar"]
                        changed = True
                if rel == "index.html" and item.get("@type") == "MobileApplication":
                    if item.get("softwareVersion") != "1.15.0" or item.get("dateModified") != "2026-12-14":
                        item["softwareVersion"] = "1.15.0"
                        item["dateModified"] = "2026-12-14"
                        item["inLanguage"] = ["en"]
                        changed = True
            if not changed:
                return m.group(0)
            schema_updated += 1
            return m.group(1) + json.dumps(data, ensure_ascii=False) + m.group(3)

        txt = re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)', fix_ld, txt, flags=re.S)

        if txt != orig:
            p.write_text(txt, encoding="utf-8")

    print(f"llms links added: {llms_added}, inline CTAs added: {cta_added}, JSON-LD enriched: {schema_updated}")


if __name__ == "__main__":
    main()
