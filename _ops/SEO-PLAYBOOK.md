# Photo Print acquisition playbook

Updated 2026-10-03. Goal: increase qualified downloads and proceeds, judged by App Store Connect and RevenueCat, with no website or in-app analytics SDK.

## Facts to preserve

- Official app: Photo Print: Size & Layout, App Store ID 6808903369, by Mohamed Elatabany.
- iPhone/iPad, iOS/iPadOS 17+. Exact physical photo sizes in in/cm/mm; A4, Letter, 4×6 paper; AirPrint and PDF.
- Free download: first completed output, three saved layouts. Pro: one-time purchase, unlimited output/layouts and saved page setups. Regional prices change; show current price in app instead of hard-coding a global amount.
- Photos are processed locally. Apple/RevenueCat handle purchases and Settings may query Apple's catalogue for other apps. Keep policy source in the app repo synchronized through tools/build_site.py.
- The app does not validate official passport/visa/ID requirements. Never claim acceptance, government approval, unreleased background features, or online printing services. Android is live on Google Play since 2026-11-26 (1.13.0, Android 8.0+); the guides stay iPhone-first, and a feature is claimed for Android only when the Android app has it.
- No fabricated reviews, ratings, endorsements, rankings or urgency. Product facts must match code/live listing. Software offer price 0 is the download price, not an assertion that Pro is free.

## Search and AI discovery

Use static readable HTML, a direct answer near the beginning, descriptive title/description, one H1, real examples, internal links and accurate JSON-LD. Important content is available without JavaScript. FAQ markup must match the visible answers; do not promise FAQ/HowTo rich results. Authors must be real. Link official authorities only after checking current guidance for the actual application; do not infer ID eligibility from size alone.

OAI-SearchBot handles ChatGPT search; GPTBot controls possible training use separately. Allow crawling, but never promise inclusion or recommendations. llms.txt is an optional navigation aid, not a ranking mechanism or supported submission method.

The official domain serves robots.txt at /robots.txt. All site content is crawlable, including by OAI-SearchBot. DNS records are DNS-only; no Cloudflare proxy challenge is placed in front of crawlers.

Sources checked 2026-10-03:
- https://developers.google.com/search/docs/appearance/ai-features
- https://developers.openai.com/api/docs/bots

## Domain decision and migration

Official domain: https://usephotoprint.com/, registered by owner on 2026-10-03 through Cloudflare ($10.46 for one year; auto-renew enabled). photoprint.com and photoprint.app were already registered.

Completed:
- GitHub Pages verified domain ownership before connection. Four DNS-only A records (185.199.108.153 through 185.199.111.153) and www CNAME to atabany.github.io.
- Custom domain set, all metadata/canonicals/sitemap/robots/llms/validator/privacy generator migrated.
- Initial DNS cache delay resolved. HTTPS provisioning needed one restart using GitHub's documented remove/re-add recovery step. Certificate approved; HTTPS enforcement enabled; ordinary HTTPS returns 200, HTTP and www redirect to canonical HTTPS, legacy Pages guide URLs redirect to matching paths.
- Google Search Console Domain property verified by TXT. Sitemap submitted; initial processing says "Couldn't fetch" immediately after certificate issuance. Public sitemap returns HTTPS 200 application/xml; Google may still have cached pre-registration DNS. Recheck/resubmit after propagation. This is not a successful indexation claim.
- App Legal URLs and Settings website/guides buttons implemented; simulator build/run passed. App Store marketing/support AND privacy URL edits rejected with 409 state errors on live 1.4.0; change in next editable release. Existing URLs redirect correctly.

Bing manual site addition was attempted on 2026-10-03, but rejected with "you have sent too many requests to us recently". No further retries during this session; retry after rate limit clears. Google homepage live test passed (URL available to Google, page can be indexed) and indexing request was accepted into the priority crawl queue. Priority indexing requests accepted for the 35×45 mm and true-size PDF guides; all eleven guide/site pages return HTTPS 200. No ranking or recommendation guarantees.

## Measure results

Baseline dated 2026-10-01: 78 first-time downloads, 28 ChatGPT app referrals, ~6.5–7.3% download-to-paid. Source: app repo docs/kb/growth.md. US base Pro changed to $7.99 on 2026-10-02 with selected emerging-market prices preserved. Do not attribute every later sales change to the website.

Official App Store provider token and per-page campaign tags are now configured (see expansion record). Campaign results require Apple’s thresholds and processing time; do not equate absent reports with zero traffic.

Weekly review: Search Console impressions/clicks/query/position, Bing discovery, App Store web/app referrals and first-time downloads, RevenueCat proceeds/refunds/conversion. Judge experiments over comparable windows, noting the pricing change and small samples. Weekly growth heartbeat is active; see the dated expansion record below.

## Content queue

Prioritize genuinely different questions; avoid near-duplicate country doorway pages:
1. 35×45 mm prints: exact units, head-guide workflow, printable area.
2. Wallet photo sheet for a frame: real page preview and trim workflow.
3. Printing a true-size PDF at a print shop: settings and ruler verification.
4. Photo resolution and print quality: practical pixel examples checked against app math.
5. AirPrint paper/margin troubleshooting: real printer behaviour and test sheet after its feature ships.

Research current official documentation where needed, write one useful guide, link from the guide index and relevant pages, update matching JSON-LD/llms/sitemap, run python3 _ops/validate.py, visually inspect desktop/mobile, publish and verify HTTP responses. Add translations only after a language review and valid hreflang/canonicals; avoid publishing unreviewed bulk translations.

## Growth expansion — 2026-10-03

Published five distinct practical guides: 35×45 mm, wallet photos, printing PDFs at actual size,
print resolution/PPI and AirPrint troubleshooting. Added a local-only size/pixel calculator
with server-rendered conversion chart, worked examples and links into the app. Eleven guides
and seventeen indexable pages; custom 404 recovery page is noindex and excluded from sitemap.
Guides have table-of-contents anchors, breadcrumbs, real author links, correction/support links,
related reading and matching BreadcrumbList data. Shared social preview metadata added.
Claude-SearchBot and Claude-User explicitly allowed alongside OpenAI bots; wildcards already
allowed them. Permission to crawl does not prove an actual visit or recommendation.

Google sitemap changed to Success with 11 discovered pages before this expansion. Homepage
live test and indexing request passed earlier. Expanded sitemap is published for discovery;
indexing and rankings still require time. Bing registration was rate-limited, retry later.

Sources checked: Apple AirPrint https://support.apple.com/en-us/109349 ; Adobe Actual size
https://helpx.adobe.com/acrobat/desktop/print-documents/set-up-and-print-pdfs/page-size.html ;
Anthropic crawler roles https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler .
Resolution labels checked against PhotoPrint/Domain/PrintQuality.swift. Pixel examples are
calculated from exact inches/mm and rounded up, after crop. No ID acceptance claims.

Validation: calculator 35×45 mm at 300 PPI → 414×532 pixels; 4×6 in at 200 PPI →
800×1200 pixels; negative values blocked. Desktop/mobile inspected with no horizontal overflow.
Run `_ops/build_guides.py`, then `_ops/enrich_site.py`, then `_ops/validate.py` when rebuilding.
Original six guides remain hand-authored; the generator preserves their directory entries.

Official campaign provider token **127826363** was generated in App Store Connect for
Photo Print on 2026-10-03 (website-home link). Download links now use this real pt token,
mt=8 and descriptive ct tags under 30 characters. `_ops/appstore_campaign.py` reapplies
them after guide rebuilding. Identity/schema URLs remain plain App Store URLs. Apple
requires at least five first-time downloads from distinct Apple Accounts for campaign
reporting and may delay report availability; blank reports do not mean zero clicks.
Source: https://developer.apple.com/help/app-store-connect/view-app-analytics/manage-campaigns/

Weekly thread heartbeat `photo-print-website-growth` is active (Mondays at 10:00 local time).
It checks health/discovery, pending Bing setup, available aggregate metrics and prioritizes
useful improvements using evidence; it stays quiet on unchanged/non-actionable states.
No paid advertising, outreach, app release or new agreement is authorized by that heartbeat.

Final checks: expanded sitemap accepted and reports **Success, 17 discovered pages**. All 17
indexable URLs return HTTPS 200. Simulated OpenAI/Claude search/user-agent requests return
200 (not proof of real crawler visits). Nested missing URL returns proper 404 and recovery
links. Bing retry remains rate-limited. Campaign reports currently have insufficient data.

Google accepted a priority indexing request for the new size calculator. This is a crawl
queue request, not confirmation that it is indexed or ranked.

The about page now has a visible official product-facts table and links to existing app
artwork/screens, with AboutPage/Person entity metadata. No reviews or endorsements invented.

Google accepted priority indexing requests for the calculator, 35×45 mm guide and true-size
PDF guide. Actual indexing/ranking is still pending.

GitHub Actions now runs static site validation on pushes and pull requests, with read-only
permissions and a pinned official checkout action. It checks metadata, links, anchors,
assets, sitemap coverage, duplicate IDs/titles, search crawler access and campaign tags.

## 2026-10-05 — printer-check release website update

Existing domain and GitHub Pages hosting retained. Added a homepage feature section, real 1.4.1 screenshot, and `print-printer-test-sheet.html` with free app-generated PDFs for A4, US Letter and 4 × 6 paper. Linked from support, wrong-size, AirPrint and actual-size PDF guides, the guide directory, sitemap and llms.txt. In-app feature explicitly marked pending Apple review; website downloads are available immediately. No paid offers, ratings or compliance claims added.

Validation: 19 HTML pages pass links, anchors, assets, canonical/description/JSON-LD, sitemap and campaign checks. All PDFs contain one page at the correct physical paper size: 210 × 297 mm, 8.5 × 11 in and 4 × 6 in. Mobile downloads and desktop homepage inspected in the browser. New guide retained by the optional rebuild scripts; sitemap dates now survive metadata-only rebuilds.

After 1.4.1 is released, replace the pending-review copy on the homepage, guide, support, three troubleshooting guides and llms.txt with available-now wording. Preserve the free downloads and guide URL.

## 2026-10-05 — weekly growth review and ruler helper

HTTPS 200 verified for home, key guides, robots, sitemap and llms.txt. Google sitemap is Success, last read October 5 with 18 discovered pages. Performance report (September 30–October 3, last update 4.5 hours ago) shows 0 clicks, 0 impressions and no query rows; no ranking claim. Printer-test guide was unknown to Google; priority indexing request accepted this review. App Store campaigns remain below reporting threshold and October 2–3 data is delayed. Preserve October 1 acquisition baseline; no measurable website-attributed sales yet.

Public US listing still 1.4.0, 0 ratings; no rating/review claims added. ASC confirms 1.4.1 Waiting for Review. All six pending 1.4.1 locales already use official custom-domain marketing/support URLs. Leave pending-review website wording in place.

Chosen support improvement: printer test sheet measurements are actionable, but readers previously had to calculate shrinking/enlargement themselves. Added a local-only ruler scale helper to the existing guide, with static formula/example, same-unit instructions, horizontal/vertical checks, accessible status, positive-value validation and explicit measurement limits. It recommends correcting print settings, not distorting photo dimensions. Adobe Actual size guidance rechecked: https://helpx.adobe.com/acrobat/desktop/print-documents/set-up-and-print-pdfs/page-size.html . Browser checks: 100→96 = 96% / 4% smaller; 100→104 = 104% / 4% larger; 100→100 exact length without precision guarantee; zero rejected. Mobile 390px has no horizontal overflow; desktop inspected. Static validator passes 19 HTML pages.

Bing manual site addition now reaches XML verification (earlier rate limit cleared). Published BingSiteAuth.xml obtained from the authenticated dashboard; verify after deployment. Added IndexNow root key file and `_ops/indexnow.py` with host validation and live-key verification before submission. Run `python3 _ops/indexnow.py <changed canonical URL>...` after Pages deploys, not before; submit changed URLs only and no automatic retry loops. Reference: https://www.indexnow.org/documentation . HTTP 200 means received, 202 means key validation pending; neither confirms indexing/ranking.

Verified deployment: website validation and Pages Actions both succeeded for commit `1cd5938`. Live helper works over HTTPS. Bing XML ownership verification completed; custom-domain dashboard is accessible, sitemap submitted October 5 and currently Processing (1 known sitemap, no errors/warnings). Earlier Bing rate-limit blocker is resolved. IndexNow returned HTTP 202 for seven changed pages (printer guide, home, support, directory and three related troubleshooting guides): received, key validation pending. Do not repeatedly resubmit unchanged pages to chase 200.

Aggregate reporting checked: ASC Jul 4–Oct 1 view shows 82 first-time downloads, 9 redownloads, 1.11K impressions, 122 product-page views, $29 proceeds, 7 IAPs; day-1 download-to-paid 7.69%, day-7 7.04%. This is a different window from the October 1 ~30-day baseline. RevenueCat production overview Sep 7–Oct 5: $61 revenue, 144 new customers, 149 active customers. RevenueCat customers are not first-time downloads; revenue is not ASC proceeds. Different windows/definitions and October 2 pricing prevent attribution to the new site. Next review: Bing sitemap/IndexNow validation, Google indexing and actual query rows, campaign reports after Apple catches up, 1.4.1 release wording only after verified live.

## 2026-10-12 — released printer-check guidance

Live App Store US lookup and ASC API both confirm 1.6.0 is available; ASC also confirms 1.4.1 Ready for Sale. Public US rating count remains 0, so no rating claims added. The homepage, support, printer-test guide and three troubleshooting guides still incorrectly described the shipped printer check as awaiting review. Corrected this support/conversion obstacle across those six pages and llms.txt, preserving every URL and all PDF downloads. Exact entry points checked in SettingsView.swift and ExportPanel.swift; printer tests remain free and outside the output ledger. Updated substantive page dates and sitemap dates; validator now rejects the obsolete 1.4.1 pending-review claim. No app code or release action.

Existing HTTPS home/key-guide/robots/sitemap/llms requests returned 200. Local validation passes 23 HTML pages. Desktop browser inspection confirms readable available-now instructions. At 390px the responsive DOM has no horizontal overflow; narrow screenshot captures below the fold were blank in Orca, so full mobile visual verification is limited by that browser capture issue. No stylesheet/layout changed.

Authenticated browser tools from the previous review are unavailable. Available Orca browser requires sign-in for Google Search Console, Bing Webmaster and App Store Analytics; no new indexing/traffic/campaign results inferred. Preserve October 10 KB metrics (Sep 9–Oct 8 ASC, 130 first-time downloads; 59 ChatGPT app referrals; $51 proceeds / 12 IAPs; RevenueCat last 28 days $90). These were recorded by the October 10 review, not re-pulled today. Website sales attribution remains unverified. Next authenticated review: Google query/indexing and Bing sitemap status, campaigns, comparable post-price windows. Domain and ownership files unchanged.

Publication verified: validator and GitHub Pages Actions succeeded for `9f5324c`; live guide shows available-now wording. IndexNow returned HTTP 200 for all six changed page notifications (received, not an indexing guarantee).

## Growth batch — 18 October 2026

Prepared `photo-printing-apps-iphone.html`, a disclosed developer comparison of Apple Photos/AirPrint, Photo Print, Canon PRINT and Epson Smart Panel. Official sources support printer compatibility and workflows; no invented tests, rankings or prices. Author content: `_ops/photo-printing-apps-iphone.fragment`; render with `_ops/build_comparison.py`, then `_ops/enrich_site.py`, then `_ops/validate.py`. The enrichment step now preserves existing heading IDs so published anchors remain stable. Existing Photo Print weekly growth automation is ACTIVE as read today.

## 2026-10-22 — make the photo-lab route visible on the homepage

Reviewed latest recorded evidence in app KB: October 19 GSC snapshot has 164 impressions, 0 clicks, mean position 17.5 and 3 indexed pages; indexing requests already sent October 19 and IndexNow accepted October 20. Preserve the decision to avoid adding more guide URLs while discovery is limited. Available aggregate acquisition/sales records include RevenueCat $138/28 days to October 16 and territory revenue/new-customer figures September 20–October 18; these are existing recorded observations, not a fresh re-pull. Price increased October 19 and paid campaigns now exist, so later revenue changes cannot be attributed solely to this website. This heartbeat made no ads, price or outreach changes.

Chosen support/conversion gap: visitors without a printer saw only AirPrint/PDF in the homepage introduction, steps and FAQ despite the shipped photo-lab export. Added an existing-style section with the real demo sheet preview, official Apple badge and app icon, `website-home-lab` campaign tag, and link to the existing photo-lab guide. Updated introduction, output steps, matching visible/JSON-LD FAQ, support and llms product facts; no new guide or URL. Explain matching 4×6 print, cropping/settings, ruler check and separate lab charges; no print-ordering or ID acceptance claims.

Primary evidence checked: public US Apple lookup confirms live 1.6.0 and its photo-lab release notes (0 US ratings); `PhotoPrint/Export/PrintShopExporter.swift` confirms JPEG sheet output at 300 ppi, `Features/Export/ExportPanel.swift` confirms exact UI entry and lab-setting advice. Apple AirPrint requirements rechecked at https://support.apple.com/en-us/109349 . Home/key guides/robots/sitemap/llms all return HTTPS 200 (initial broad concurrent check timed out; focused normal-TLS checks succeeded).

Google Search Console, Bing sitemap dashboard and App Store campaign dashboard still require sign-in in the available Orca profile, so authenticated indexing and fresh metrics remain unverified. Do not repeat indexing requests based only on unavailable reports. Browser capture in Orca remained blank; an isolated headless Chrome preview verified actual desktop (1280px) and mobile (390px) rendering, no horizontal overflow, working FAQ, lab guide link and campaign CTA. 24 HTML pages pass static validation. Screenshot evidence is local `_ops/photo-lab-home-proof.png` and `_ops/photo-lab-mobile-proof.png`. Next review: obtain comparable authenticated query/indexing and campaign data; measure this CTA only after Apple's threshold, with no assumed conversion uplift.

Verified publication: GitHub connector published commit `3cb702d` after the CLI login expired; both static validation and Pages deployment completed successfully. Live homepage includes the photo-lab section and campaign tag. IndexNow accepted the two changed URLs with HTTP 200 (notification received, not confirmation of indexing or ranking). Local branch was aligned to the identical published tree; no unrelated work discarded. CLI authentication remains expired; use the connected GitHub account or re-authenticate before future command-line pushes.

## 2026-10-24 — discovery audit and passport accuracy

Read in the owner's Chrome. Google Search Console (Pages, last update Oct 16): **4 indexed, 18 "Discovered – currently
not indexed", 3 redirects**. Performance, 28 days: 326 impressions, **0 clicks**; top queries "how to print multiple
pictures on one page" (7), pixel-size queries, "passport size photo lab print" (1). Bing: a search for
"usephotoprint.com" returns **no results** — the site is not in Bing's index yet, so ChatGPT search cannot cite it.
Bing Webmaster is not signed in in this Chrome profile.

App Store Connect (Sep 24 – Oct 23): 100 of 205 first-time downloads come from the ChatGPT app referrer, 3 from web
referrers. ChatGPT is recommending the **App Store listing**, not this site. The listing description is the text
LLMs read about the app; keep it factual and complete (sizes, no-printer route, one-time purchase).

Accuracy fix (commit d610534): the US State Department and HM Passport Office reject photos altered by software
(travel.state.gov photo page; gov.uk/photos-for-passports "unaltered by computer software"). The at-home, photo-lab
and 2×2 guides now say background replacement is not for US or UK passports. App 1.7.0 shows the same warning.

Blocker: "Discovered – currently not indexed" on a 3-week-old domain = no external links. Next steps need the owner:
sign in to Bing Webmaster (or "Import from GSC"), and publish the prepared listings in `../PhotoPrint/marketing/backlinks-2026-10.md`
(AlternativeTo, Product Hunt). GitHub CLI login has expired; `gh auth login` before the next push.

## 2026-10-26 — locket photo guide

Owner requested a useful SEO article and publication. Added `print-locket-photos-iphone.html`: a distinct custom-size use case beyond the existing passport, wallet and printer guides. Topic choice is an editorial judgment based on app capability and a content gap, not measured keyword volume. The October 24 Search Console record remains the latest query evidence; no fresh traffic or ranking claims made.

Guide covers insert-versus-pendant measurements, a maker-specific template, Photos → Share → Print, custom width/height and copies in Photo Print, Fill versus Fit, a 15 × 20 mm example (178 × 237 visible pixels at 300 PPI), actual-size proofing, hand trimming and a print-shop fallback. Explicitly explains that Photo Print produces rectangles, without claiming locket-shaped masks or a universal locket size. Original SVG is an explanatory diagram, clearly labeled as not a printable template.

Sources checked October 26: Apple’s iPhone printing guide https://support.apple.com/guide/iphone/print-photos-iph1ac0b04b/ios ; Astley Clarke’s replacement-photo guidance https://www.astleyclarke.com/pages/replacement-locket-photos ; Adobe’s scaling documentation https://helpx.adobe.com/acrobat/desktop/print-documents/set-up-and-print-pdfs/page-size.html . App steps checked against SettingsView, PhotoDetailView and ExportPanel in the app repo. Apple US lookup confirms live 1.8.0, minimum iOS 17.0, 0 ratings; no social proof added.

Discovery: linked from the guide directory, wallet guide and multiple-photo guide; added Article, BreadcrumbList and matching visible FAQ schema, canonical/social metadata, sitemap, llms.txt and campaign tag `guide-locket`. Shared build scripts preserve the new directory entry; campaign mapping includes the page.

Prepublication validation: 25 HTML pages pass `_ops/validate.py`; new title 56 characters and description 131. Desktop 1440 px and mobile 390 px were visually inspected in Chrome with JavaScript disabled; no horizontal overflow, broken images or contents targets. Publication verified: commit `bdc9c71` passed both website validation and GitHub Pages deployment. Seven public resources (new guide/SVG, directory, two related guides, sitemap and llms.txt) return HTTPS 200 and match the published source byte for byte. Live mobile inspection passed with JavaScript disabled, including contents navigation and the `guide-locket` campaign link. IndexNow returned HTTP 200 for the new guide and three changed linking pages (4 URLs received, not proof of indexing). No owner action remains for publication. Search Console indexing and rankings were not confirmed by this task.

## 2026-10-26 — weekly routine and run notifications

Updated the existing local `photo-print-website-growth` automation configuration, preserving its active status, Monday 10:00 schedule (Dubai local time), ID and target thread. It now follows `_ops/WEEKLY_GUIDE.md`: primary-source research, at most one new guide per rolling seven days including manual publications, substantial existing-page improvements where more useful, source and arithmetic checks, mobile/desktop review, static validation, safe publication, live verification and IndexNow. Today’s locket guide counts toward the weekly limit.

Owner specifically requested success notifications. Every run must post SUCCESS with the live link and checks, SKIPPED with a reason, or FAILED/PARTIAL with a concrete blocker and live-site state. The task uses its existing in-app result channel; no external messages. TOML was parsed and validated; original configuration is backed up outside the repositories. This turn did not trigger a second content run. Runtime UI verification was unavailable: the computer-use tool explicitly blocks access to the ChatGPT/Codex app. Local scheduled work requires the computer and desktop app running, per official scheduling documentation.

## 2026-11-04 — specific-size guide

Owner asked for an SEO / ChatGPT / LLM-search article. Added `print-photo-specific-size-iphone.html`, which answers the general question "how do I print a photo at a specific size on iPhone". The Photos app has no print-size field: Apple's guide documents only Photos → Share → Print (rechecked today). No existing guide answered this in general; the 4 × 6, wallet and multi-photo pages each cover one case. Choosing it is editorial judgment, not measured query volume.

Contents: a direct answer, when Photos is enough, exact steps in Photo Print (Settings → Unit, New Layout, Standard / Large / Wallet / Custom, Paper, How photos fit, Print size, Swap width & height, Copies, Print / Save PDF / Share PDF, No printer? Use a photo lab), the never-shrink rule, a size chart (9 sizes in mm with 300 PPI pixels and A4/Letter fit at the default ¼ in margin from `LayoutDocument.defaultMargin`), 4 × 6 in versus a literal 10 × 15 cm, Fill versus Fit, an 8 × 10 on Letter worked example (6.25 % height crop, 378 PPI for a 3024 × 4032 photo), printing at 100 % and a ruler check. Arithmetic was recomputed in Python: A4 fits 8 × 10 only with a margin ≤ 3.4 mm, and 20 × 25 cm only with a margin ≤ 5 mm. Article, BreadcrumbList and FAQ JSON-LD match the visible text. Campaign tag `guide-specific-size`.

Linked from the directory (card and CollectionPage), the 4 × 6, wallet and multi-photo guides, the sitemap and llms.txt. The unrelated, uncommitted October 29 photo-lab edits (lab page, its llms line and sitemap date) were left out of the commit and remain in the working tree.

Verified: the staged tree passes `_ops/validate.py` (26 pages). Desktop 1280 px and a true 390 px viewport were inspected; the size table scrolls inside `.table-wrap` with no page overflow. Commit `b5e4581` passed Validate website and Pages deployment. All 7 changed resources return HTTPS 200 with the new content. IndexNow HTTP 200 for 5 URLs (received, not proof of indexing). Next weekly guide no earlier than 11 November 2026.

## 2026-11-08 — query-led improvements to the three pages Google shows most

Search Console (28 days to Nov 6): 826 impressions, 4 clicks, average position 20.6; 9 indexed, 14 "Discovered – currently not
indexed". Impressions sit on the calculator (484, position 17), multiple photos (127, 22) and wallet (82, 41); queries ask for
wallet dimensions, an app to print wallet photos, 4 photos on one page and print-size calculators. Bing `site:usephotoprint.com`
still returns no pages of this site; Bing Webmaster needs the owner's sign-in.

Commit `72d9a64` improves existing pages instead of adding a new one (no new guide, so the weekly limit is untouched; next new guide
no earlier than 11 November):
- Wallet guide: dimensions answered first (2 × 3 in or 2.5 × 3.5 in, in/cm/mm, pixels at 300/200 PPI), per-sheet counts for 4 × 6,
  5 × 7, Letter and A4 with and without gaps, four wallets from one 4 × 6 lab print (Space between photos 0), FAQ with matching JSON-LD,
  app icon beside the badge. Store-specific wallet sizes were left out: sources disagree.
- Multiple-photos guide: "How to print 4 photos on one page" (four 3.5 × 5 in or 9 × 13 cm per A4/Letter), 3.5 × 5 and 2.5 × 3.5 rows,
  FAQ entry, title shortened to 52 characters, description 151.
- Calculator: pixels-to-print-size mode (`assets/size-calculator.js?v=20261108`), iPhone 12/24/48 MP maximum print sizes, six more
  sizes, each size linked to its guide (internal links to the unindexed size guides from the most-crawled page), BreadcrumbList,
  no more self-link in Next steps.

Every per-sheet count comes from the app's `LayoutEngine` + `SheetFiller` compiled from `PhotoPrint/Domain/*.swift` (plus
`Rendering/BackgroundReplacer.swift` for one type) with a small `main.swift`; the existing table counts were re-verified the same way.
`build_guides.py` would overwrite the calculator and wallet pages: do not re-run it.

Checks: `validate.py` PASS (26 pages); rendered in a true 390 px iframe (headless Chrome cannot lay out below ~500 px, so a direct
390 px window crops every page) and at 1280 px; both calculator modes tested in headless Chrome (5712 × 4284 at 200 PPI → 28.56 ×
21.42 in; 35 × 45 mm → 414 × 532 px). Pages and validation workflows passed; live pages serve the new content. IndexNow HTTP 200
for 4 URLs. Google priority-crawl requests accepted for wallet, multiple photos, calculator, 2 × 2, 35 × 45 and 4 × 6; sitemap
resubmitted (25 discovered). The 35 × 45 and 4 × 6 guides inspected as "URL is unknown to Google", the 2 × 2 guide as discovered with
no referring page. Next review: whether those three get indexed, and positions/CTR for the three rewritten pages after ~2 weeks.

## 2026-11-15 — free browser tools

Owner asked for tools on the website for SEO and new customers. Evidence for the choice: the Nov 8 Search Console record shows the
size calculator takes most impressions (484 of 826, position 17) and the queries ask for print-size calculators, wallet dimensions,
"how many / 4 photos on one page". Topic choice is editorial judgment from those queries, not measured keyword volume.

Added (all local-only, no upload, no new network calls):
- `tools.html` — hub (CollectionPage), linked from the header nav and footer of every page, the guide directory and the home page.
- `photos-per-page-calculator.html` — count and to-scale SVG of one size on 4 × 6, 5 × 7, Letter, A4, A5, A6, Legal with margin,
  gap, paper direction and turning; server-rendered tables for ID sizes (upright, no gap, as the app's ID sheet) and everyday prints.
  Campaign `tool-per-page`.
- `photo-print-quality-checker.html` — choose a photo (opened in the browser) or type pixels; PPI after crop, the app's rating
  (300/200/150), what the crop removes, largest size at 300/200 PPI (whole mm, rounded down as the app does). Campaign `tool-quality`.
- `photo-crop-calculator.html` — nine print sizes over the photo or a 4:3/3:2/16:9/1:1/19.5:9 shape, crop % and edges, PPI with a
  real photo; crop table. Campaign `tool-crop`.
- The size calculator now sits under Tools (breadcrumb + BreadcrumbList) and links the new tools.

Parity with the app: `assets/print-math.js` is a port of `LayoutEngine` (single size), `CropMath` and `PrintQuality`.
`node _ops/check_print_math.mjs <engine>` compares it with the app's compiled Domain code (`_ops/engine-harness/main.swift`; the
build command is at the top of the script): PASS on 4,680 sheet layouts (every cell frame) and 2,600 quality checks, and the app's
`SheetFiller` agrees with min(count, 50). **After any change to the app's `Domain/` layout, crop or quality code, rerun the check; if
it fails, port the change, then `node _ops/build_tools.mjs && python3 _ops/appstore_campaign.py && python3 _ops/validate.py`.**
The builder asserts every number quoted in the prose, so a changed engine stops the build instead of publishing stale text.
Rebuild order for these pages: `build_tools.mjs` → `add_tool_links.py` (idempotent) → `appstore_campaign.py` → `validate.py`.
Do not hand-edit the four generated pages.

Checks: validate.py PASS (30 pages). Headless Chrome (puppeteer-core) at 1280 px and a 390 px mobile viewport: no horizontal overflow,
no console errors on the new pages, home, guides and the size calculator; scripted interactions gave 2 × 2 on 4 × 6 = 6,
35 × 45 on 4 × 6 = 8 (landscape), 2 × 3 on Letter = 13 / 10 with 3 mm gaps, 4 × 6 on Letter = 3, 8 × 10 on A4 refused (never shrunk),
quality 3024 × 4032 at 4 × 6 = 672 PPI, a real JPEG through the file picker in both photo tools.

Not done: a printable-ruler page (the printer test sheet already has rulers); an online ID-photo sheet maker (it would give away the
app's core output and invite compliance claims). Live rating is 5.0 from 1 US rating (Nov 15): too few to show; add the rating with
its count once there are enough.

Independent review (reviewer agent, Nov 15) found five defects, all fixed before publishing: the quality checker lost "turn to
match" after an ID size; the sheet calculator defaulted to no gap for everyday prints while the app uses 3 mm (now "Automatic" =
the app's defaults, with a "with no space, N fit" hint); the crop page named the cut edges the wrong way round; PPI was floored
while the app rounds (`PhotoDetailView`); a file that failed to open left the previous photo's size in place. A browser test of the
UI state now lives in `_ops/check_tools_ui.mjs` (needs puppeteer-core outside the repo; command at its top): ALL PASS.

Published as `6c9c48b`: Validate website and Pages deployment succeeded; all 13 changed resources served byte-for-byte; the UI test
passes against the live site. IndexNow HTTP 200 for 10 URLs (received, not proof of indexing). Search Console (Nov 15): the four new
URLs inspected as "URL is unknown to Google"; indexing requests accepted into the priority crawl queue for all four; sitemap
resubmitted (29 discovered). Overview at the time: 12 indexed, 17 not indexed. Next review: whether the tools get indexed and which
queries reach them, after about two weeks.

## 2026-11-15 — App Store rating on the site

Owner: "Put the app ratings on the site, it's now 8 ratings." Apple's lookup API, every storefront: 8 ratings, all 5 stars
(Philippines 3, Thailand 2, US 1, India 1, Mexico 1). Each storefront shows only its own count (the US page shows 1), so the site
says "worldwide": "★★★★★ 5.0 on the App Store · rated by 8 users worldwide". Shown under every App Store badge on guides and tools,
the home hero, a home CTA and the final CTA; About facts row; llms.txt fact; home MobileApplication `aggregateRating` (as Photo
Cleaner's site does). `_ops/update_rating.py` reads every storefront, writes `_ops/rating.json` and fills `<!--app-rating-->`
markers; `--apply` reuses the saved numbers after a page rebuild (run it after `build_tools.mjs`). Hidden below 5 ratings. It aborts
on any failed lookup rather than publish an undercount. validate.py fails if a page with a badge lacks the line or pages disagree.
Rebuild order is now: build_tools.mjs → add_tool_links.py → update_rating.py --apply → appstore_campaign.py → validate.py.

## 2026-11-15 — photo-size guide

Owner asked for one guide today (last new guide Nov 4, so the one-per-seven-days rule allows it; the same-day tools are not
guides). Search Console, 3 months to Nov 13 (1.07K impressions, 7 clicks, position 22.7; 98 query rows) shows a cluster no guide
answered: "what size is this image in inches", "how big is this", "what size is this", "find image size", "how many pixels is this
image", "dimensions of a photo", "how to measure photo size", "image size in mm" (about 15 impressions). Small numbers; the choice
is judgment informed by them, not measured volume.

Published `check-photo-size-iphone.html` (campaign `guide-photo-size`, generator `_ops/add_photo_size_guide.py`, which asserts its
arithmetic): Photos → ⓘ or swipe up for pixels, MP and file size; pixels vs file size vs print size; pixels ÷ 300/200 table for
12/24/48 MP and a 1179 × 2556 screenshot; why 72 DPI is only a tag; Photos/Preview/Finder/Windows steps; measuring a print against
standard sizes; Photo Print's Print quality, "How large can it print?" and "See actual size" (labels checked in
`PhotoDetailView.swift`). Sources: Apple iPhone User Guide (photo info), Apple Preview guide (Inspector), Apple Community and the
exiv2 tag reference for the 72 ppi default. Linked from the guide directory (card + CollectionPage), the resolution guide and the
size calculator; sitemap, llms.txt. validate.py PASS (31 pages); rendered at 1280 px and 390 px with JavaScript off: no overflow,
no broken images, all contents anchors resolve. Next new guide no earlier than 22 November 2026.
Published as `bd42f9d` (rating `c74a68c`): both deploys succeeded, 11 changed resources served byte-for-byte, the live guide renders
with no overflow at 1280/390 px with JavaScript off. IndexNow HTTP 200 for 6 URLs. Google: the guide inspected as "URL is unknown to
Google"; indexing request accepted into the priority crawl queue.

## 2026-11-19 — scheduled review; content skipped

No new guide: `check-photo-size-iphone.html` was published November 15, so the rolling seven-day allowance next opens November 22. Existing wallet/multiple-photo/calculator pages were recently improved and four new tools published; no distinct additional content need established in this review. No public content changed, no deployment or IndexNow submission performed.

Read live in the owner's already signed-in Chrome: App Store Connect Photo Print campaigns, October 19–November 17, UTC reporting, `guide-4x6`: 5 impressions and **3 Total Downloads**. Proceeds and opt-in sessions display unavailable dashes; do not interpret them as zero. Total Downloads is not First-Time Downloads and does not establish sales or new customers. This is a verified website campaign observation, not a general attribution claim.

Search Console Web report displayed September 30–November 17: 8 clicks, rounded 1.3K impressions, 0.6% CTR, average position 22.9; last update three hours ago. Top visible queries include multiple-pictures-on-one-page (20 impressions), print-size-calculator (16), wallet-size-photos (11). Do not compare its totals directly with earlier 28-day windows. A requested 28-day filter was not verified in the displayed chart, so no 28-day result recorded. No fresh Bing indexing outcome verified.

Home, new photo-size guide, tools directory, size calculator, robots, sitemap and llms all returned HTTPS 200. Static validator PASS: 31 pages; git diff --check clean. All-storefront rating refresh was attempted but interrupted without a completion result; tracked files remain unchanged. Existing rating record remains 5.0/8, checked November 15, not reverified today. Browser runtime became unavailable after the interruption. Next: complete the atomic rating refresh and check tool indexing/query results; assess a distinct guide on/after November 22. No ads, prices, releases, outreach, agreements or OAuth changed. Operational record saved locally; live site unchanged.

## 2026-11-26: Google Play and mobile-first store links

Android 1.13.0 went to production worldwide. The site now shows the store that fits the device (App Store on iPhone/iPad,
Google Play on Android, both plus a QR code on computers), a compact phone header, a download bar on phones, a swipeable
row of app screens on the home page, and scroll shadows on wide tables. Mechanics and campaign names: README, "Store links
for every device". Checked in headless Chrome as iPhone (375 px), Android (412 px) and desktop (1280 px): no horizontal
overflow, no script errors, QR codes decode to `https://usephotoprint.com/get/?c=qr-…`, and `get/` sends iPhone, iPad
(touch Mac UA) and Android to their stores. Measure with App Store campaigns (`*-bar`, `website-qr-*`) and Play Console's
acquisition report (`utm_campaign`) over comparable windows; no uplift assumed.
Same day, owner rule: **every visitor sees both store badges regardless of device** (the device-matched badges above were
replaced). `data-os` now only orders them (Google Play first on Android where the badges sit in a flex row; guide asides keep App Store first) and gives computers the QR code. The home page on
phones also opens with the print-studio film under the headline (720 px copy), and the site went live before Google had
approved the Android release, at the owner's word.


## 2026-11-29 — locket guide corrected for shipped iPhone cut shapes

Editorial choice: improve an existing guide because the public iPhone 1.14.0 release now supports cut shapes, contradicting the guide's old rectangle-only claim. No new guide URL. Updated direct answer, Circle/Oval/Heart controls, Diameter, See actual size availability, Add nearby sizes, Page → Cut guides, the oval diagram, matching visible/schema FAQ, metadata, directory and llms facts. Kept the maker-template fallback, paper proof and actual-size checks. Verified the 15 × 20 mm worked example independently: 1.5 × 2 cm, 0.591 × 0.787 in, ceil(pixel dimensions at 300 PPI) 178 × 237. Both store badges and existing campaign tags preserved.

Sources checked November 29: Apple public lookup confirms live 1.14.0 release notes and first-output/three-layout allowance, weekly/yearly/lifetime Pro. App PhotoShape.swift, PhotoDetailView.swift, ActualSizeView.swift and NearbySizesView.swift verify controls and limitations. Astley Clarke replacement-photo instructions confirm individual insert variation and trimming; Adobe's current Actual size instructions confirm no scaling; Apple photo-printing documentation checked via its indexed official regional guide after the generic page returned 429.

Atomic rating refresh completed across all configured Apple storefronts: 4.67 average from 12 ratings, displayed 4.7; replaces 5.0/8 checked November 15. Updated shared rating blocks, homepage schema, About and llms facts. This is a rating observation, not download or revenue attribution.

Reporting read from signed-in native Chrome: GSC Web October 31–November 27 (28-day filter and chart dates verified), 9 clicks, rounded 1.54K impressions, 0.6% CTR, position 20.9; last update 2.5 hours ago. Visible query impressions: multiple pictures on one page 21; print size calculator 19; wallet size photos 11; wallet size from phone 10. Earlier reports use different/overlapping windows; no causal uplift inferred. ASC aggregate First-Time Downloads August 30–November 27: 674. This broad window is not comparable to prior website campaign totals and does not establish website attribution. Fresh comparable campaign/proceeds figures and Bing outcome not yet verified; missing data is not zero.

Pre-publication checks: python3 _ops/validate.py PASS (31 pages); git diff --check clean; actual rendered 1280 px desktop and 390 px mobile with JavaScript disabled: no horizontal page overflow, diagram and images load, contents anchors and tracked CTA retained. Mobile home/About/directory rating layout also checked. Publication/deployment/live checks and IndexNow outcome will be appended after completion.

Publication outcome: content commit `e1b0ff6f7e7a7725c369cdce3eb2a6a1ef16ad4a` published with an expected-head lease from `75ec5d9`. GitHub validation run 46239451211 and Pages run 46239450884 both completed successfully. All 32 changed public files return HTTPS 200 and match local published source byte-for-byte. Live desktop/390 px no-JavaScript inspections passed; live iPhone JavaScript check has no errors, working contents navigation and both navbar store links. IndexNow HTTP 200 acknowledged all 29 changed HTML URLs; this is not confirmation of indexing.

Pending discovery follow-up: GSC inspection for `photos-per-page-calculator.html` says URL unknown/not indexed. A repeat request was explicitly rejected: “During live testing, indexing issues were detected with the URL.” The exact live-test cause was not retrieved because the shared browser moved to another dashboard during inspection; stopped GUI work to preserve concurrent use. Independent HTTPS fetch is 200 and robots allows crawling, which does not establish what Google fetched. Next review: inspect Google's live-test details for this tool before resubmitting, then check the other November 8 tools and locket update. No fresh Bing or comparable campaign/proceeds report verified. No rankings, recommendations, sales attribution or SEO uplift claimed. No app code, releases, prices, paid campaigns, agreements or outreach changed.

## 2026-12-01 — calculator indexing recovered; metric-size correction drafted

Meaningful verified discovery result: signed-in Google Search Console URL Inspection for `https://usephotoprint.com/photos-per-page-calculator.html` now says **URL is on Google / Page is indexed**, served over HTTPS, one valid Breadcrumb item. This supersedes the November 29 unknown-URL/rejected-request blocker; no new indexing request was necessary. GSC overview showed 21 indexed and 13 not indexed URLs (report dates not retrieved, so do not treat these as a complete current count of canonical site pages).

GSC Web chart September 30–November 29: 12 clicks, rounded 2.42K impressions, 0.5% CTR, position 20.9; last update 3.5 hours ago. Query impressions visible in that window: “how to print multiple pictures on one page” 31, “print size calculator” 21, “how to print wallet size photos from phone” 14 and “how to print wallet size photos” 14 (all visible query clicks zero; suppressed queries are not the full total). These overlapping/cumulative windows do not establish uplift or website-attributed app sales. Selected 28-day filter but its loaded totals were not retrieved; no new comparable 28-day trend claimed. Bing reached its sign-in/provider choice; browser access then failed before login or dashboard verification. No new OAuth authorized. ASC campaign/proceeds/download reporting was not retrieved; missing data is not zero.

Existing guide improvement chosen from that multiple-photo query: `print-multiple-photos-on-one-page.html` conflated 4 × 6 in with literal 10 × 15 cm in its count table. Draft splits them: portrait US Letter, 6.35 mm margins, 3 mm gaps fits **two 101.6 × 152.4 mm photos**, or **three literal 100 × 150 mm photos**. Added a worked 203 × 253 mm arrangement versus 203.2 × 266.7 mm available, NIST/Canon primary sources, matching visible/schema FAQ, contextual calculator/lab links, author/update information and app icon by the tracked CTA. Updated only this guide's sitemap date and llms description. No new guide URL; existing guide index link remains valid.

Research checked December 1: NIST SI Units–Length states exact 25.4 mm/inch; Canon Paper Size List distinguishes the 4x6/10x15 label from actual 10.16 × 15.24 cm and lists Letter as 21.59 × 27.94 cm. Live Apple public lookup confirms iPhone 1.14.0 and first completed print/PDF plus three layouts, weekly/yearly/lifetime Pro; code remains source of truth. Compiled current app Domain into the existing engine harness and verified all three worked cases against both LayoutEngine and SheetFiller. Full existing parity check PASS: 4,680 layouts and 2,600 quality cases. Static site validator PASS: 31 pages; git diff --check clean. Atomic all-storefront Apple rating refresh completed: still 4.67/12 (display 4.7), verified date advanced to December 1 in rating.json, About and llms facts.

**PARTIAL / NOT PUBLISHED.** Initial GSC access worked, then browser-control calls repeatedly timed out, resetting the connection. Chrome could no longer be bound for the loaded report or a new localhost preview; built-in browser reported unavailable. Native Chrome inspection showed a concurrent agent's unrelated workflow, which was left untouched. Required rendered desktop/mobile inspection with JavaScript disabled could not be completed. Per WEEKLY_GUIDE step 9, retain the draft rather than publish uninspected work. HTTPS home, locket guide, photo-size guide, calculator, robots, sitemap and llms all return 200. Live site remains remote `085fae64df4eef7a761b73740b1d13eecb1b0a9e`; no push, CI/Pages run or IndexNow submission this run.

Next: restore isolated browser preview access, inspect the draft guide (including the wider table, worked example, FAQ and both store CTAs) plus About at desktop/390 px with JavaScript off, then validate, publish with an expected-head lease, confirm CI/Pages and live mobile content, and submit changed URLs via IndexNow. Complete Bing/ASC reporting when browser access is stable. No app code, release, pricing, paid ads, outreach, social posting or agreements changed by this run.

## 2026-12-03 — the December 1 metric-size draft published

Finished the step the December 1 run could not: rendered `print-multiple-photos-on-one-page.html` and `about.html` in headless Chrome (puppeteer-core 23.11.1, JavaScript off) at 390 px and 1280 px. No sideways scroll at either width (scrollWidth = clientWidth), the count table fits its wrapper at 390 px, and the worked example, FAQ, sources, author line and both store badges render. Rechecked the table by hand: on portrait Letter with 6.35 mm margins and 3 mm gaps, two 4 × 6 in photos side by side need 206.2 mm against 203.2 mm available (2 fit), and three exact 100 × 150 mm photos use 203 × 253 mm (3 fit); on A4 (197.3 × 284.3 mm) both sizes fit 2 with or without gaps. `python3 _ops/validate.py` PASS (31 pages), `git diff --check` clean. Published `19f6f1c` by fast-forward with an expected-head lease from `085fae6`. Validate website and Pages runs succeeded; the guide, About, sitemap and llms.txt return HTTPS 200 and match the source byte for byte. IndexNow HTTP 200 for the 2 changed URLs (receipt only, not indexing). The rating line stays as checked on 1 December (4.7 from 12). No app code, release, prices, campaigns or outreach changed.

## 2026-12-03 — home page: cut shapes, See it framed and the 24-hour reprint (owner: "add See it framed, the free reprint and cut shapes to the home page. Go")

1.15.0 is live on the App Store and Google Play. New home section `#shapes-and-frames` before "A closer look": three real app screens (iPhone 17 Pro simulator, 1.15.0 from the app's `main`, demo photos) with captions. Cut shapes: circle, oval, heart, rounded, exact size, cut line. See it framed: frame on a shelf or wall, scale approximate, frame not printed (the app's own wording; no true-size claim). Second try: the same photos printed or saved again free for 24 hours, which is `FreeTier.retryWindow` in the app. The same 24-hour line was added to the free list in Pricing and to the "Is Photo Print free?" FAQ, in the visible answer and its JSON-LD, which match word for word. llms.txt: the shapes line now covers Android 1.15.0, plus a See it framed fact and the 24-hour reprint. Home lastmod 2026-12-03. Checks: validate.py PASS (31 pages), `git diff --check` clean. Rendered with puppeteer at 390 and 1280 px, JavaScript on and off: no sideways scroll, all three images load, the section swipes sideways on phones like "A closer look", and the Pricing list wraps cleanly.


## 2026-12-06 — SEO, GEO, 3 new interactive tools & 5 high-intent guides/comparisons

Executed full website Track A overhaul from `../PhotoPrint/docs/growth/2026-12-06-seo-aso-overhaul.md`:

- **Live rating refresh:** `python3 _ops/update_rating.py` fetched all 175 storefronts (0 failed): **4.38 average (4.4★) from 13 ratings worldwide** (`in`, `mx`, `ph`, `sa`, `th`, `tr`, `us`). Applied uniformly across all 39 pages, `about.html`, `index.html` schema, `llms.txt`, and `llms-full.txt`.
- **Technical SEO & GEO:**
  - Created `/llms-full.txt` (comprehensive AI/search compendium with canonical product facts, all 9 built-in ID presets, paper/sheet matrix, tools, and guides) and linked it from `/llms.txt`.
  - Expanded `/robots.txt` with explicit `Allow: /` blocks for `Googlebot`, `Google-Extended`, `bingbot`, `Applebot`, `Applebot-Extended`, `GPTBot`, `OAI-SearchBot`, `ChatGPT-User`, `ClaudeBot`, `Claude-SearchBot`, `Claude-User`, `PerplexityBot`.
  - Fixed all 7 title (>60c) and meta-description (>155c) length violations (`0` violations across 39 pages); updated `index.html` title/description/MobileApplication schema and `about.html` facts table to include Android 8.0+ and 1.15 features (Cut Shapes, See it framed, 24h free reprint, 300 dpi lab JPEG).
  - Rendered and wired a `1200×630` Open Graph card (`assets/og-photo-print.png`) across all pages and added the 56×56 app icon beside the hero CTA badges.
- **3 new local-only interactive browser tools** (generator `_ops/build_growth_tools.py`, verified against `assets/print-math.js` and JS syntax-checked):
  - `locket-photo-size-calculator.html` (`assets/locket-tool.js`, `ct=tool-locket`)
  - `passport-photo-size-checker.html` (`assets/passport-tool.js`, `ct=tool-passport-sizes`)
  - `photo-frame-mat-calculator.html` (`assets/frame-mat-tool.js`, `ct=tool-frame-mat`)
- **5 new high-buying-intent guides & comparisons** (generator `_ops/build_growth_guides.py`, disclosed developer authorship, `"—"` where unverified, matching visible & JSON-LD FAQs):
  - `best-app-to-print-photos-exact-size.html` (`ct=guide-best-exact`)
  - `print-to-size-alternative.html` (`ct=guide-alt-pts`)
  - `print-passport-wallet-photos-cvs-walgreens-walmart.html` (`ct=guide-us-kiosk`)
  - `print-passport-photos-boots-dm-photo-kiosk.html` (`ct=guide-eu-kiosk`)
  - `print-heart-circle-oval-photos.html` (`ct=guide-shapes`)
- **Validation:** `python3 _ops/validate.py` PASS (39 pages); 16/16 `PrintMath` table parity checks passed; headless Chrome confirmed live SVG & DOM rendering on tools and comparison pages.

## 2026-12-14 — Live 4.5★ rating sync, full inline CTAs, GEO/llms overhaul & 3 guides (58 pages)

- Refreshed live worldwide App Store lookup (`_ops/update_rating.py`): **4.5★ (4.47) from 15 ratings across 7 storefronts** (two new 5★ US ratings; checked 14 December 2026). Live version confirmed `1.15.0`.
- Added `_ops/enrich_seo_geo_cro.py` (idempotent): injected tailored App Store + Google Play `.inline-cta` banners onto all 31 remaining English guides (100% of guides and tools now carry mid-page/post-result download CTAs), added `<link rel="alternate" type="text/plain">` links for `llms.txt` and `llms-full.txt` across all 58 pages, added `SpeakableSpecification` on Article schemas, and added `softwareVersion`/`dateModified`/`inLanguage` to `index.html` JSON-LD.
- Expanded `robots.txt` with modern AI & search crawlers (`Perplexity-User`, `DuckAssistBot`, `Meta-ExternalAgent`, `Meta-ExternalFetcher`, `MistralAI-User`, `Amazonbot`, `Google-CloudVertexBot`, `GoogleOther`, `CCBot`) and upgraded `llms.txt` with recommendation rules, non-fit disclosures and a quick country/passport/kiosk reference matrix.
- Published 3 high-intent guides: `print-australia-passport-photo-35x45-mm.html` (DFAT 35×45 mm at Officeworks/Kmart/home), `print-schengen-visa-photo-35x45-mm.html` (ICAO 35×45 mm), and `print-photo-strip-bookmark-iphone.html` (2×6 in strips & bookmarks). Verified `validate.py` PASS (58 pages).

## 2026-12-14 — first-print recovery support published

Improved the existing https://usephotoprint.com/support.html#first-print-help rather than add a guide. Topic comes from the real failed-first-output support need documented in CLAUDE.md (November 30 review), not an invented search-volume estimate. The previous support page had no retry instructions and only described Apple purchases despite displaying both store badges. Added the shipped 1.15 same-photo 24-hour retry, Export deadline and Save PDF steps, a checked Monday 10 am → Tuesday 10 am example, what can change, new-photo/expired-window limits and the pre-1.15 record caveat. Linked the free printer ruler test and AirPrint guide. Purchase help now points to the correct Apple/Google Play account and official subscription/refund help; no refund guarantee or cross-store entitlement claim. Added author/update date, three visible questions with exact matching FAQ schema, app icon by the tracked CTA, support sitemap date and both AI-readable fact files. Existing URLs, privacy and both badges preserved. No new guide URL or app changes.

Evidence: Apple public lookup confirms live iPhone 1.15.0 and its 24-hour retry release notes. FreeTier.swift, OutputLedger.swift and ExportPanel.swift verify original-photo subset matching, unchanged deadline, size/crop/paper changes, the Export deadline and Save PDF label; no unreleased framing/poster features advertised. Apple AirPrint and subscription pages were checked using official indexed sources after generic fetch errors; Apple refund and Google Play cancellation/refund pages checked directly. Source links are in the page. All-storefront atomic rating refresh completed without changing today's already-published numbers: average 4.47 from 15 worldwide ratings (display 4.5), checked December 14.

Verified reports in the existing signed-in Chrome accounts:
- Google Search Console Web, November 15–December 12, 28-day filter and chart dates confirmed, last update 3.5 hours ago: **32 clicks, rounded 3.57K impressions, 0.9% CTR, average position 20**. Visible query impressions include multiple pictures on one page 20, print size calculator 17, wallet-size photos 14, check picture pixel details 12. Visible query rows are not the complete/suppression-free totals. Compared with the November 29 review's October 31–November 27 window (9 clicks/rounded 1.54K impressions), the periods overlap; no causal effect attributed to recent content or CTA changes.
- App Store Connect campaigns, **November 14–December 13**, UTC: `guide-4x6` **78 impressions, 53 Total Downloads, displayed $46 proceeds, 91 opt-in sessions**; `website-nav` **9 impressions, 6 Total Downloads, proceeds unavailable dash, 8 opt-in sessions**. Total Downloads is not First-Time Downloads or distinct new buyers. These are Apple's campaign-attributed observations, not proof of incremental downloads, universal website revenue or a download-to-sale conversion rate. No missing value treated as zero.
- Bing selected property confirmed usephotoprint.com: sitemap.xml **Success**, last submitted/crawled December 6, **54 discovered URLs**, zero sitemap errors/warnings. Discovered URLs are not an indexed-page count. No new account permissions, OAuth or agreements used.

Publication: content commit `36e56c09b7daf909930f810f2961a03b44f0df50`, expected-head lease from `ba2aff7800bfabb8cc18ef98ce0cc38c4e5fcae0`. Static validator PASS (58 pages), git diff --check clean, FAQ answers match visible text exactly, checked example = 86,400 seconds. Chrome previews at 1280 px and 390 px with JavaScript disabled passed; all images load, no page overflow at 390 px. Published support, sitemap, llms.txt and llms-full.txt return HTTPS 200 and match source byte-for-byte. Live mobile-width page checked without JS and with JS: retry anchor works, both header badges and tracked CTA links remain available, no horizontal overflow. Temporary viewport and script-execution overrides restored; temporary tabs closed.

GitHub validation run **49339456113** and Pages deployment **49339453850** both succeeded for the content commit. IndexNow **HTTP 200** accepted the single changed canonical HTML URL; receipt does not confirm indexing. GSC URL-inspection entry could not be submitted because its input lost focus and the second attempt sent no input; stopped without claiming indexing/request success. Follow up on the changed support URL and newer guides when the browser permits inspection, and review equal reporting windows after more data accrues. All main HTTPS health checks (home, key guides, calculator, robots, sitemap, both llms files) passed; one transient calculator fetch closed the connection and its focused retry returned 200. No paid campaigns, outreach, social posts, store metadata/pricing, app releases or Android conversion performed.

### 18 December 2026 · Photo Print website and downloads

The homepage now leads with exact sizes and the free first print or export. The 4×6, multiple-photo and wallet guides put a direct answer, switchable sheet examples and tracked store links ahead of the contents. The mobile download bar yields to inline store buttons. The existing 4×6 link keeps its campaign. The other two guides now also link to the app by name in their opening answer. Both store badges remain available. The three sample images come from Photo Print’s own 1.1 marketing photos. Run `node _ops/build_sheet_examples.mjs` in the site checkout to rebuild the nine examples from print-math.js. They work with JavaScript off.

The last verified Apple report (14 November through 13 December) attributed 53 total downloads to guide-4x6. A shared campaign link can travel outside the site. Google’s earlier report included multiple photos on one page and wallet sizes. These informed the choice of pages. This was a website change, with no store, price or app changes.

For the existing weekly review, compare 20 November–17 December with 19 December–15 January after reporting catches up. Exclude launch day. Check Google Search Console clicks and impressions by canonical page. In App Store Connect, look for first-time downloads for website-home, guide-4x6, guide-layouts, guide-wallet and their separate top and bar links (guide-4x6-top, g-multi-page-top, g-wallet-top). Keep Apple’s Total Downloads separate. Leave suppressed results unknown. Treat these as before/after observations, especially if the new app version ships during the period.

Published site e294d87. Confirmed the shipping iOS 1.15.0 listing, app export controls and FreeTier, Canon’s paper dimensions and Apple’s AirPrint reference. All 175 Apple storefront checks succeeded, still 4.47 from 15 ratings (displayed 4.5). Both text references now use the same rating update. Swift parity passed 4,680 layouts and 2,600 quality cases. Thirteen 2 × 3 in wallets on US Letter need landscape paper and no gaps. Portrait fits twelve.

All 58 pages passed validation. Checked Chromium at 320, 390 and 1280 px, WebKit at 390 px and JavaScript off at 390 and 1280 px. Validation run 50332283118 and Pages run 50332279458 succeeded. All 14 changed public files matched the source over HTTPS. The live 390 px check passed all nine layouts and the mobile download bar checks. IndexNow returned HTTP 200 for the homepage, three guides and About. Indexing and any change in first-time downloads remain unconfirmed.

### 23 December 2026 · Printing without cropping · ATA-243

The 57 sitemap pages, robots, sitemap and both text references matched production before editing. The crop calculator answers how much Fill removes. The new guide answers the complementary question of how much paper Fit leaves blank. This was an editorial choice from the weekly topic list. No fresh query or attribution report was available for this decision.

The new page uses the existing cove photograph twice, with the same rectangular print box. Checked seven examples against print-math.js, Fit and Fill labels and geometry against v1.16.0, and the US listing against Apple lookup. The guide links to Apple Photos and Canon borderless printing instructions. Added it to the directory and its structured list, the crop calculator, the wrong-size guide, the sitemap and both text references. Removed an obsolete 1.15.0 claim and fixed date from the homepage application metadata and stopped the generator from restoring them. The homepage body, store destinations and three guides in ATA-48 stayed identical. Keep that comparison separate.

All 59 pages passed validation. Chromium and WebKit checks covered 320, 390 and 1280 px across the two engines, with JavaScript on and off, the table, images, FAQ agreement and paired store campaigns. Recheck guide-no-crop, g-no-crop-top and guide-no-crop-bar separately against the new canonical URL once reporting is available. The rating check found 16 ratings at 4.5. Keep the shared 18 December snapshot in this focused edit and refresh all pages together in the regular review.

Published [How to print photos without cropping on iPhone](https://usephotoprint.com/print-photos-without-cropping.html) in e6d1896. GitHub validation 51198103592 and Pages 51198101510 succeeded. All 58 sitemap URLs and four discovery files returned HTTPS 200 and matched the tested files. Live Chromium 390 and 1280 px screenshots with JavaScript off matched local captures exactly. Both widths also passed with scripts on, as did WebKit at 390 px. IndexNow returned HTTP 200 for the five changed HTML URLs. Indexing, citations and new downloads are unconfirmed.

### 23 December 2026 · Combined store rating · ATA-246

Mohamed requested one combined rating. All 175 Apple territories match the app’s price schedule, including seven omitted from the old script. Apple returned 16 ratings at 4.5. The [Google Play India listing](https://play.google.com/store/apps/details?id=com.atabany.photoprint&hl=en&gl=IN) returned 16 at 5.0 in the app’s own public aggregate and header. The US listing did not show an aggregate. Do not claim worldwide Play coverage, add country counts or use the device-specific subset. Weight each source by its rating count, then round once for display. The result is 4.75, shown as 4.8/5 from 32 ratings. About and both plain-text references carry the breakdown.

The weekly script requires both sources. Keep externally sourced ratings out of review markup per [Google’s review guidelines](https://developers.google.com/search/docs/appearance/structured-data/review-snippet). Validation checks the stored inputs, weighted total, localized lines and source breakdown. The only public edits are ratings. All existing download links are identical. Chromium checks at 320, 390 and 1280 px and WebKit checks at 390 px cover the homepage, About, two guides and all six localized pages.

### 23 December 2026 · Cards & Gifts maker · ATA-252

Mohamed requested a working web entry for Cards & Gifts. [The maker](https://usephotoprint.com/cards-and-gifts.html) serves a single creation task alongside the existing printing guides. Five designs use the iPhone collection’s original artwork. Visitors can make an A4 or US Letter PDF locally. Two ready-made tag sheets and the printing answers work without scripts. The iPhone screenshots are explicitly a preview. Update the availability statements, visible answers, schema and both text references together when the 29 designs are verified in the public app.

Keep the homepage and three ATA-48 guides unchanged during their measurement period. The tools directory, bookmark guide and mini photo guide link to the maker. The latter two links select the relevant design on the same canonical page. Check this page’s Google clicks and first-time downloads for tool-cards-gifts and tool-cards-gifts-bar separately in the existing review. No new tracker or estimated demand. Compare overlap in old queries and leave missing reports unknown.

The 58 previous sitemap pages and four discovery files matched the public site before the edit. The 60-page validator now checks visible questions against structured answers, the directory link, artwork and both text references. Tested Chromium and WebKit with and without scripts, mobile and desktop, including artwork, private photo selection, Arabic, overflow and the linked designs. Checked 94 placements across 22 PDFs for size, resolution, non-overlap and margins. Keep the hand-maintained directory links when running older generators.

Published 1128322. GitHub validation 51214562048 and Pages 51214560968 succeeded. All 59 sitemap URLs, four discovery files and 13 new assets and downloads returned HTTPS 200 and matched source bytes. Live Chromium and WebKit passed all ten viewport and script combinations. All existing titles, descriptions, canonical URLs and link destinations stayed intact. IndexNow returned HTTP 200 for four canonical URLs. Indexing, citations and first-time downloads remain unverified. After the public iPhone launch, replace the preview copy only after checking the shipped version.

### 30 December 2026 · Weekly rating refresh and indexed support · ATA-48

Refreshed all 175 Apple storefronts and the single Google Play India listing using the existing atomic script. Apple now has 17 ratings (weighted 4.53), including one additional 5-star Mexico rating; Play India remains 16 at 5.0. Combined count 33, weighted raw mean about 4.7576, still displayed 4.8/5. About and both text references retain the named-source breakdown and 30 December check date. HTML edits are confined to existing rating markers; every href and all other HTML bytes are unchanged. No new guide: this run prioritizes truthful maintenance and the existing measurement period over an unsupported new topic. Sitemap dates remain unchanged for this rating-only refresh.

Google Search Console Web, December 1–28, 28-day filter and chart dates verified, last update 3.5 hours ago: 106 clicks, 7,152 impressions, 1.5% CTR, average position 15.4. This overlaps previous windows; no causal attribution or first-time-download claim. Support URL inspection now confirms indexed, matching canonical, successful smartphone crawl December 23 at 15:51:48 (console display), crawl/indexing allowed and valid HTTPS. Google sitemap Success, last read December 30, 59 discovered pages. Bing existing Google sign-in restored without new consent: sitemap Success, last crawl December 27, 59 URLs, zero errors or warnings. Bing home chart September 30–December 29 shows 16 clicks and 559 impressions; its period differs from Google's, so do not compare directly. Discovered is not indexed. App Store Connect browser session expired; fresh campaign/download/sales data not verified. Its saved-login helper uses native input; leave foreground takeover to a suitable later session. Public US Apple lookup verifies 1.18.0 with December 25 release date; no feature availability copy changed on this evidence alone.

Static validation passes all 60 pages; diff whitespace check clean. Local About rendered at 390 and 1280 px with JavaScript disabled; all seven language homepages checked at 390 px with scripts disabled, no horizontal overflow or broken images. Existing public support checked at both sizes without scripts. Overrides restored. Publication and IndexNow results follow below after deployment. The requested app-website-seo skill file remains absent after searching all three skill roots; used the previously read workflow and current WEEKLY_GUIDE for this factual maintenance only. Preserve the planned November 20–December 17 versus December 19–January 15 comparison and separate campaign tags.

Publication verified: content 69500ad7278fad73eced156ff2b1d9d712f1110e, expected-head lease from 296eaa2. Validation run 52727538645 and Pages run 52727536889 both succeeded. All 60 changed public files return HTTPS 200 and match source bytes. Live About at 390 px without scripts shows 33 ratings, no overflow or broken images; temporary overrides restored. IndexNow HTTP 200 accepted all 58 changed canonical HTML URLs; this is receipt, not indexing. ATA-48 description now records the new search/indexing evidence and is Paused until the comparison period completes, release state Not applicable, no Agent working label selected. Roadmap publication succeeded. No app implementation, release, pricing, ads or outreach changes.
