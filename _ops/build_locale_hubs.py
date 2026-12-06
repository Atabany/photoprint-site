#!/usr/bin/env python3
"""Generate 6 high-craft Localized Landing Hubs + wire bidirectional hreflang across index.html and all hubs.

Hubs generated:
  1. de/index.html     (German   — ct=locale-de)
  2. es/index.html     (Spanish  — ct=locale-es)
  3. pt-br/index.html  (PT-BR    — ct=locale-pt-br)
  4. fr/index.html     (French   — ct=locale-fr)
  5. ja/index.html     (Japanese — ct=locale-ja)
  6. ar/index.html     (Arabic   — ct=locale-ar, dir="rtl")
"""
from pathlib import Path
import html, json, re

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://usephotoprint.com/"
OG_IMG = BASE + "assets/og-photo-print.png"
CSS_V = "2026112605"
JS_V = "2026112604"

OS_SCRIPT = (
    "<script>(function(d,n){var u=n.userAgent,o=/iPhone|iPad|iPod/.test(u)||(/Macintosh/.test(u)&&n.maxTouchPoints>1)"
    "?'ios':/Android/.test(u)?'android':'desktop';d.documentElement.setAttribute('data-os',o)})(document,navigator)</script>"
)

HREFLANGS = [
    ("en", BASE),
    ("de", BASE + "de/"),
    ("es", BASE + "es/"),
    ("pt-BR", BASE + "pt-br/"),
    ("fr", BASE + "fr/"),
    ("ja", BASE + "ja/"),
    ("ar", BASE + "ar/"),
    ("x-default", BASE),
]

HREFLANG_HTML = "".join(
    f'<link rel="alternate" hreflang="{code}" href="{url}">' for code, url in HREFLANGS
)

LANG_NAV_HTML = (
    '<nav class="lang-nav" aria-label="Languages" style="display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin-top:12px;font-size:0.9rem">'
    '<a href="/">English</a> · '
    '<a href="/de/">Deutsch</a> · '
    '<a href="/es/">Español</a> · '
    '<a href="/pt-br/">Português (BR)</a> · '
    '<a href="/fr/">Français</a> · '
    '<a href="/ja/">日本語</a> · '
    '<a href="/ar/" dir="rtl">العربية</a>'
    '</nav>'
)

HUBS = [
    {
        "dir": "de",
        "lang": "de",
        "rtl": False,
        "ct": "locale-de",
        "title": "Photo Print — Passfoto 35×45 & Fotos exakt drucken",
        "desc": "Fotos in exakten cm- und mm-Maßen auf iPhone, iPad & Android drucken: Passfotos 35×45 mm, 10×15-Bögen, Herzformen, Rahmen-Vorschau & PDF.",
        "eyebrow": "Dein Fotodruck-Studio · iPhone, iPad & Android",
        "h1": "Fotos exakt drucken.<br><em>Auf den Millimeter.</em>",
        "intro": "Drucke Fotos genau in der Größe, die du eingibst — ohne automatisches Verkleinern. Erstelle biometrische 35 × 45 mm Passbildbögen, 10 × 15 cm Fotoabzüge, Herz- oder Kreisformen für Medaillons und sieh jedes Foto vorab im Rahmen.",
        "trust": ["✦ Exakte Maße in cm, mm & Zoll", "✦ AirPrint, Android, PDF & 300-dpi-Labor-JPEG", "✦ 100 % lokal auf deinem Gerät", "✦ Erster Druckbogen kostenlos"],
        "nav_guides": "Anleitungen",
        "nav_tools": "Rechner",
        "nav_support": "Support",
        "get_app": "App laden",
        "scan_title": "Mit der Kamera scannen",
        "scan_desc": "Öffnet den App Store auf dem iPhone oder Google Play auf Android.",
        "sec1_eyebrow": "Für Zuhause, dm, Rossmann & Fotolabor",
        "sec1_h2": "Ein Bogen. Exakte Maße.",
        "cards": [
            ("Passfoto 35 × 45 mm & Bewerbungsfoto", "Wähle 35 × 45 mm (oder 2 × 2 Zoll), richte das Gesicht lokal aus, nutze einen hellen Hintergrund und drucke bis zu 8 Kopien auf 10 × 15 cm oder 30 auf A4 mit Schnittmarken."),
            ("Herz-, Kreis- & Oval-Formen", "Schneide Fotos millimetergenau als Herz, Kreis, Oval oder abgerundetes Rechteck für Medaillons, Anhänger und Geschenke — inklusive feiner Schnittlinie und Nachbargrößen (±1 / ±2 mm)."),
            ("Im Rahmen ansehen vor dem Druck", "Sieh dein Foto oder deine ausgeschnittene Form in einem schwarzen, weißen, Eichen- oder Walnussrahmen mit oder ohne Passepartout an Wand oder Regal."),
        ],
        "table_caption": "Häufige Fotoformate in Deutschland, Österreich & der Schweiz auf A4 und 10 × 15 cm (mit 2 mm Abstand).",
        "table_headers": ["Format", "Maße (mm)", "300 PPI (Pixel)", "10 × 15 cm (randlos)", "A4 (5 mm Rand)"],
        "table_rows": [
            ("Passfoto / Personalausweis", "35 × 45 mm", "413 × 531 px", "8 Fotos", "30 Fotos"),
            ("Bewerbungsfoto", "45 × 60 mm", "531 × 709 px", "4 Fotos", "16 Fotos"),
            ("Standardabzug 10 × 15", "101,6 × 152,4 mm", "1200 × 1800 px", "1 Foto", "2 Fotos"),
            ("Rahmen 13 × 18 (5 × 7 Zoll)", "127 × 177,8 mm", "1500 × 2100 px", "—", "2 Fotos"),
            ("Medaillon-Herz (Beispiel)", "20 × 20 mm", "236 × 236 px", "28 Fotos", "117 Fotos"),
        ],
        "guides_h2": "Hilfreiche Rechner & Ratgeber (Englisch)",
        "guides_links": [
            ("/print-passport-photos-boots-dm-photo-kiosk.html", "Passfotos bei dm, Rossmann, CEWE & Boots drucken"),
            ("/print-35x45-mm-photos-iphone.html", "35 × 45 mm Passfotos exakt drucken"),
            ("/locket-photo-size-calculator.html", "Medaillon-, Herz- & Kreis-Größenrechner"),
            ("/photos-per-page-calculator.html", "Fotos pro A4- oder 10×15-Blatt berechnen"),
        ],
        "faqs": [
            ("Kann ich 35 × 45 mm Passfotos auf A4 oder bei dm drucken?", "Ja. Wähle in Photo Print das 35 × 45 mm-Format, erstelle einen A4-Bogen (30 Kopien) oder ein randloses 10 × 15 cm (4 × 6 Zoll) 300-dpi-Labor-JPEG und drucke es bei dm, Rossmann oder zu Hause bei 100 % Skalierung. Photo Print prüft keine behördlichen Vorschriften — bitte beachte die aktuellen Vorgaben deines Bürgeramts."),
            ("Werden meine Fotos auf einen Server hochgeladen?", "Nein. Zuschnitt, Gesichtszentrierung, weißer Hintergrund, PDF-Erstellung und JPEG-Export laufen vollständig lokal auf deinem iPhone, iPad oder Android-Gerät."),
            ("Ist Photo Print kostenlos?", "Der Download ist kostenlos und enthält deinen ersten fertigen Druck oder PDF/Labor-Export sowie 3 gespeicherte Layouts (inkl. 24-Stunden-Nachdruck derselben Fotos bei Druckfehlern). Pro schaltet unbegrenzte Drucke frei."),
        ],
        "cta_h2": "Jetzt millimetergenau drucken",
        "cta_p": "Erster fertiger Druck, PDF- oder 10×15-Labor-Export inklusive. Optionales Pro im Wochen-, Jahres- oder Einmalkauf — aktuelle Preise in der App.",
        "footer_by": "Entwickelt von Mohamed Elatabany für iPhone, iPad & Android.",
        "footer_priv": "Keine Cookies, keine Analyse-Tracker. Deine Fotos bleiben auf deinem Gerät.",
    },
    {
        "dir": "es",
        "lang": "es",
        "rtl": False,
        "ct": "locale-es",
        "title": "Photo Print — Imprimir Fotos Tamaño Exacto y Pasaporte",
        "desc": "Imprime fotos al tamaño exacto en cm, mm o pulgadas en iPhone, iPad y Android: pasaporte, infantil, carnet 35×45, 4×6, corazones, marcos y PDF.",
        "eyebrow": "Tu estudio de impresión · iPhone, iPad y Android",
        "h1": "Imprime fotos.<br><em>Al tamaño exacto.</em>",
        "intro": "Elige las medidas exactas en centímetros, milímetros o pulgadas y Photo Print jamás encoge tus fotos. Crea planillas de pasaporte, infantil o DNI/carnet, recorta formas de corazón o círculo para relicarios y mira tu foto enmarcada antes de imprimir.",
        "trust": ["✦ Medidas exactas en cm, mm y pulgadas", "✦ Impresión directa, PDF real y JPEG 300 dpi", "✦ 100 % privado en tu dispositivo", "✦ Primera hoja impresa gratis"],
        "nav_guides": "Guías",
        "nav_tools": "Calculadoras",
        "nav_support": "Soporte",
        "get_app": "Descargar",
        "scan_title": "Escanea con tu cámara",
        "scan_desc": "Abre el App Store en iPhone o Google Play en Android.",
        "sec1_eyebrow": "En casa o en cualquier kiosco fotográfico",
        "sec1_h2": "Una hoja. Medidas exactas.",
        "cards": [
            ("Pasaporte, Visa, DNI e Infantil", "Incluye 2 × 2 pulgadas, 35 × 45 mm, 50 × 70 mm y tamaños personalizados (como foto infantil 2,5 × 3 cm). Llena una hoja 4 × 6 o Carta/A4 con guías de corte y fondo blanco local."),
            ("Formas de corazón, círculo y óvalo", "Recorta fotos en milímetros exactos para relicarios, dijes, adornos y álbumes — con línea fina de corte y tamaños cercanos (±1 y ±2 mm)."),
            ("Mírala enmarcada antes de imprimir", "Previsualiza cualquier foto o forma dentro de un marco negro, blanco, roble o nogal — con o sin paspartú — en una pared o repisa."),
        ],
        "table_caption": "Tamaños frecuentes de foto en España y Latinoamérica sobre papel 4 × 6 (10 × 15 cm), A4 y Carta.",
        "table_headers": ["Formato", "Medida exacta", "300 PPI (px)", "4 × 6 (sin bordes)", "A4 (margen 5 mm)"],
        "table_rows": [
            ("Pasaporte / Visa EE. UU. (2 × 2 in)", "50,8 × 50,8 mm", "600 × 600 px", "6 fotos (0 mm)", "15 fotos"),
            ("Pasaporte / Carnet UE (35 × 45 mm)", "35 × 45 mm", "413 × 531 px", "8 fotos (2 mm)", "30 fotos"),
            ("Infantil México (2,5 × 3 cm)", "25 × 30 mm", "295 × 354 px", "15 fotos (2 mm)", "63 fotos"),
            ("Cartera / Wallet (2 × 3 in)", "50,8 × 76,2 mm", "600 × 900 px", "4 fotos (0 mm)", "10 fotos"),
            ("Marco 5 × 7 in (13 × 18 cm)", "127 × 177,8 mm", "1500 × 2100 px", "—", "2 fotos"),
        ],
        "guides_h2": "Calculadoras y guías prácticas (en inglés)",
        "guides_links": [
            ("/passport-photo-size-checker.html", "Buscador de tamaños de pasaporte por país"),
            ("/locket-photo-size-calculator.html", "Calculadora de fotos para relicarios y corazones"),
            ("/photos-per-page-calculator.html", "Calculadora de fotos por hoja (A4, Carta, 4×6)"),
            ("/print-passport-wallet-photos-cvs-walgreens-walmart.html", "Cómo imprimir hojas 4 × 6 en kioscos y farmacias"),
        ],
        "faqs": [
            ("¿Puedo imprimir fotos tamaño infantil o pasaporte en una hoja 4 × 6?", "Sí. Selecciona 2 × 2 pulgadas, 35 × 45 mm o escribe 25 × 30 mm (infantil), llena la hoja con guías de corte y exporta un JPEG 4 × 6 a 300 dpi para cualquier laboratorio o imprime un PDF al 100 % en casa."),
            ("¿Se suben mis fotos a internet?", "No. Todo el recorte, fondo blanco, diseño y generación de PDF o JPEG ocurre localmente en tu iPhone, iPad o Android sin crear cuenta."),
            ("¿La aplicación verifica las normas oficiales del pasaporte?", "No. Photo Print garantiza las dimensiones físicas exactas y ofrece una guía de cabeza, pero debes comprobar los requisitos oficiales vigentes de tu país antes de entregar tus fotos."),
        ],
        "cta_h2": "Imprime a medida hoy mismo",
        "cta_p": "Tu primera hoja impresa, PDF o JPEG de laboratorio es gratis (con 24 horas para reimprimir las mismas fotos si algo sale mal). Pro opcional en la app.",
        "footer_by": "Hecho por Mohamed Elatabany para iPhone, iPad y Android.",
        "footer_priv": "Sin cookies ni analítica. Tus fotos nunca salen de tu dispositivo.",
    },
    {
        "dir": "pt-br",
        "lang": "pt-BR",
        "rtl": False,
        "ct": "locale-pt-br",
        "title": "Photo Print — Imprimir Foto 3×4, Passaporte e 10×15",
        "desc": "Imprima fotos no tamanho exato em cm ou mm no iPhone, iPad e Android: foto 3×4, passaporte 5×7, 10×15, coração para relicário, moldura e PDF.",
        "eyebrow": "Seu estúdio de impressão · iPhone, iPad e Android",
        "h1": "Imprima fotos.<br><em>No tamanho exato.</em>",
        "intro": "Digite o tamanho exato em centímetros ou milímetros e imprima sem encolher nada. Monte folhas de foto 3 × 4 cm, passaporte 5 × 7 cm, fotos 10 × 15, corações e círculos para relicários e veja sua foto emoldurada antes de gastar papel.",
        "trust": ["✦ Medidas exatas em cm, mm e polegadas", "✦ Impressão direta, PDF real e JPEG 300 dpi", "✦ 100 % offline no seu celular", "✦ Primeira folha impressa grátis"],
        "nav_guides": "Guias",
        "nav_tools": "Calculadoras",
        "nav_support": "Suporte",
        "get_app": "Baixar app",
        "scan_title": "Escaneie com a câmera",
        "scan_desc": "Abre a App Store no iPhone ou o Google Play no Android.",
        "sec1_eyebrow": "Em casa ou na loja de revelação",
        "sec1_h2": "Uma folha. Tamanho exato.",
        "cards": [
            ("Foto 3 × 4 cm e Passaporte 5 × 7 cm", "Coloque até 9 fotos 3 × 4 cm em uma única revelação 10 × 15 cm ou 42 fotos em uma folha A4 — com guias de corte, fundo branco no aparelho e opção de PDF ou JPEG 300 dpi."),
            ("Coração, círculo e oval para relicário", "Corte fotos em milímetros exatos para pingentes, relicários e lembranças, com linha de corte discreta e tamanhos próximos (±1 e ±2 mm)."),
            ("Veja emoldurada antes de imprimir", "Visualize qualquer foto ou recorte em moldura preta, branca, carvalho ou nogueira — com ou sem paspatur — na parede ou estante."),
        ],
        "table_caption": "Tamanhos mais usados no Brasil em papel 10 × 15 cm (4 × 6 pol.) e A4 (espaçamento de 2 mm).",
        "table_headers": ["Formato", "Tamanho (mm)", "300 PPI (px)", "10 × 15 cm (sem borda)", "A4 (margem 5 mm)"],
        "table_rows": [
            ("Foto 3 × 4 cm (RG / Documentos)", "30 × 40 mm", "354 × 472 px", "9 fotos", "42 fotos"),
            ("Passaporte / Visto EUA (5 × 5 cm)", "50,8 × 50,8 mm", "600 × 600 px", "6 fotos (0 mm)", "15 fotos"),
            ("Passaporte Brasil / Canadá (5 × 7 cm)", "50 × 70 mm", "591 × 827 px", "4 fotos (0 mm)", "14 fotos"),
            ("Passaporte Europeu (35 × 45 mm)", "35 × 45 mm", "413 × 531 px", "8 fotos", "30 fotos"),
            ("Retrato 13 × 18 cm (5 × 7 pol.)", "127 × 177,8 mm", "1500 × 2100 px", "—", "2 fotos"),
        ],
        "guides_h2": "Calculadoras e guias úteis (em inglês)",
        "guides_links": [
            ("/photos-per-page-calculator.html", "Quantas fotos cabem em A4 ou 10 × 15"),
            ("/passport-photo-size-checker.html", "Tamanhos de foto de passaporte por país"),
            ("/locket-photo-size-calculator.html", "Calculadora de foto para relicário e coração"),
            ("/photo-frame-mat-calculator.html", "Calculadora de moldura e paspatur"),
        ],
        "faqs": [
            ("Quantas fotos 3 × 4 cabem em uma folha 10 × 15 ou A4?", "Em uma revelação 10 × 15 cm sem borda (2 mm de espaço), cabem 9 fotos 3 × 4 cm exatas. Em uma folha A4 com margem de 5 mm, cabem 42 fotos 3 × 4 cm."),
            ("Posso levar o arquivo para revelar em uma loja de fotos?", "Sim. Exporte um JPEG 10 × 15 cm (4 × 6 pol.) a 300 dpi direto no Photo Print, peça revelação 10 × 15 sem borda nem corte automático e meça com régua."),
            ("Minhas fotos são enviadas para a nuvem?", "Não. Todo o corte, fundo branco e montagem da folha acontece 100 % no seu iPhone, iPad ou Android, sem conta e sem anúncios."),
        ],
        "cta_h2": "Monte sua folha no tamanho exato",
        "cta_p": "Sua primeira impressão, PDF ou JPEG 10 × 15 é grátis — e você tem 24 horas para reimprimir as mesmas fotos sem custo se a primeira tentativa falhar.",
        "footer_by": "Criado por Mohamed Elatabany para iPhone, iPad e Android.",
        "footer_priv": "Sem cookies nem rastreamento. Suas fotos permanecem no seu dispositivo.",
    },
    {
        "dir": "fr",
        "lang": "fr",
        "rtl": False,
        "ct": "locale-fr",
        "title": "Photo Print — Photo d’Identité 35×45 & Tirage Exact",
        "desc": "Imprimez vos photos au format exact en cm ou mm sur iPhone, iPad et Android : planche identité 35×45 mm, 10×15, formes cœur/cercle, cadre et PDF.",
        "eyebrow": "Votre studio d’impression · iPhone, iPad et Android",
        "h1": "Tirages photo.<br><em>Au millimètre près.</em>",
        "intro": "Imprimez vos photos exactement aux dimensions choisies, sans réduction automatique. Créez des planches 35 × 45 mm ou 10 × 15 cm, découpez des formes cœur ou cercle pour médaillons et visualisez votre photo encadrée avant d’imprimer.",
        "trust": ["✦ Dimensions exactes en cm, mm et pouces", "✦ AirPrint, Android, PDF réel & JPEG labo 300 dpi", "✦ 100 % sur votre appareil", "✦ Première planche offerte"],
        "nav_guides": "Guides",
        "nav_tools": "Outils",
        "nav_support": "Assistance",
        "get_app": "Télécharger",
        "scan_title": "Scannez avec votre caméra",
        "scan_desc": "Ouvre l’App Store sur iPhone ou Google Play sur Android.",
        "sec1_eyebrow": "À la maison ou sur borne photo",
        "sec1_h2": "Une planche. Le format exact.",
        "cards": [
            ("Planches d’identité 35 × 45 mm", "Composez jusqu’à 8 photos 35 × 45 mm sur un tirage 10 × 15 cm sans marge ou 30 sur une feuille A4, avec repères de découpe et fond clair sur appareil."),
            ("Formes cœur, cercle et ovale", "Découpez vos photos au millimètre près pour médaillons, porte-clés et albums avec un fin trait de coupe et des tailles voisines (±1 et ±2 mm)."),
            ("Aperçu encadré avant tirage", "Visualisez votre photo ou forme dans un cadre noir, blanc, chêne ou noyer — avec ou sans passe-partout — sur une étagère ou un mur."),
        ],
        "table_caption": "Formats photo courants en France, Belgique et Suisse sur 10 × 15 cm et A4 (espacement 2 mm).",
        "table_headers": ["Format", "Dimensions (mm)", "300 PPI (px)", "10 × 15 (sans marge)", "A4 (marge 5 mm)"],
        "table_rows": [
            ("Photo d’identité / passeport", "35 × 45 mm", "413 × 531 px", "8 photos", "30 photos"),
            ("Visa États-Unis (2 × 2 po)", "50,8 × 50,8 mm", "600 × 600 px", "6 photos (0 mm)", "15 photos"),
            ("Passeport Canada", "50 × 70 mm", "591 × 827 px", "4 photos (0 mm)", "14 photos"),
            ("Tirage 10 × 15 cm", "101,6 × 152,4 mm", "1200 × 1800 px", "1 photo", "2 photos"),
            ("Cadre 13 × 18 cm (5 × 7 po)", "127 × 177,8 mm", "1500 × 2100 px", "—", "2 photos"),
        ],
        "guides_h2": "Calculateurs et guides pratiques (en anglais)",
        "guides_links": [
            ("/print-35x45-mm-photos-iphone.html", "Imprimer des photos 35 × 45 mm au format exact"),
            ("/print-passport-photos-boots-dm-photo-kiosk.html", "Guide bornes photo 10 × 15 en Europe"),
            ("/locket-photo-size-calculator.html", "Calculateur de photo pour médaillon et cœur"),
            ("/photos-per-page-calculator.html", "Calculateur de photos par feuille A4 / 10 × 15"),
        ],
        "faqs": [
            ("Photo Print vérifie-t-il les normes officielles ANTS / passeport ?", "Non. Photo Print règle précisément les dimensions physiques (par exemple 35 × 45 mm) et propose un guide de tête, mais ne valide pas la conformité officielle (ni code e-photo ANTS). Vérifiez toujours les règles de votre administration."),
            ("Mes photos sont-elles envoyées sur un serveur ?", "Non. Le recadrage, le fond clair, la mise en page, l’export PDF et le JPEG 300 dpi s’exécutent entièrement sur votre iPhone, iPad ou Android."),
            ("Combien coûte l’application ?", "Le téléchargement est gratuit et inclut votre première impression, export PDF ou JPEG labo (avec réimpression gratuite pendant 24 h des mêmes photos en cas d’erreur). Photo Print Pro débloque les impressions illimitées."),
        ],
        "cta_h2": "Préparez votre première planche",
        "cta_p": "Premier tirage, PDF ou JPEG 10 × 15 labo inclus. Abonnement ou achat unique Pro disponible dans l’application.",
        "footer_by": "Créé par Mohamed Elatabany pour iPhone, iPad et Android.",
        "footer_priv": "Aucun cookie ni traceur. Vos photos restent sur votre appareil.",
    },
    {
        "dir": "ja",
        "lang": "ja",
        "rtl": False,
        "ct": "locale-ja",
        "title": "Photo Print — 履歴書30×40・証明写真35×45・実寸印刷",
        "desc": "iPhone・iPad・Androidで写真をミリ単位の実寸印刷。履歴書30×40mm、パスポート35×45mm、L判・A4レイアウト、ハート切り抜き、額縁プレビュー対応。",
        "eyebrow": "手のひら写真スタジオ · iPhone / iPad / Android",
        "h1": "写真を、そのまま。<br><em>正確なミリ単位で印刷。</em>",
        "intro": "指定したミリ・センチ・インチ寸法のまま、勝手に縮小せずに印刷できます。履歴書（30 × 40 mm）やパスポート・マイナンバー（35 × 45 mm）の証明写真シート、ロケット用ハート切り抜き、額縁プレビューまで端末内だけで完結します。",
        "trust": ["✦ mm / cm / インチで実寸指定", "✦ AirPrint・Android印刷・実寸PDF・300dpi JPEG", "✦ 端末内処理・アカウント不要", "✦ 最初の1シートは無料"],
        "nav_guides": "ガイド",
        "nav_tools": "計算ツール",
        "nav_support": "サポート",
        "get_app": "アプリを入手",
        "scan_title": "カメラで読み取る",
        "scan_desc": "iPhoneはApp Store、AndroidはGoogle Playが開きます。",
        "sec1_eyebrow": "自宅プリンター・コンビニ印刷に",
        "sec1_h2": "1枚にまとめて、実寸そのまま。",
        "cards": [
            ("履歴書 30×40・パスポート 35×45", "30 × 40 mm、35 × 45 mm、2 × 2インチなど9種類の証明写真プリセットを収録。カットガイド付きでA4や4 × 6シートに自動配置し、白背景変換も端末内で処理します。"),
            ("ハート・丸・楕円の型抜きプリント", "ロケットペンダントやキーホルダー、手作りアルバム向けに正確なミリ単位でカット線付き印刷。±1 / ±2 mmの微調整サイズも一括追加できます。"),
            ("印刷前に「額縁プレビュー」", "黒・白・オーク・ウォールナットの額縁とマット付き表示を壁や棚の上で確認してから印刷できます。"),
        ],
        "table_caption": "日本でよく使われる証明写真サイズと用紙別枚数（余白・間隔2 mm設定時の目安）。",
        "table_headers": ["用途", "実寸 (mm)", "300 PPI画素数", "L判 (89×127)", "4×6 (101.6×152.4)", "A4 (余白5mm)"],
        "table_rows": [
            ("履歴書", "30 × 40 mm", "354 × 472 px", "8枚", "9枚", "42枚"),
            ("パスポート・マイナンバー", "35 × 45 mm", "413 × 531 px", "5枚", "8枚", "30枚"),
            ("運転免許証", "24 × 30 mm", "283 × 354 px", "12枚", "16枚", "63枚"),
            ("米国ビザ (2 × 2 in)", "50.8 × 50.8 mm", "600 × 600 px", "2枚", "6枚 (間隔0)", "15枚"),
        ],
        "guides_h2": "便利な計算ツール＆詳細ガイド（英語）",
        "guides_links": [
            ("/print-japan-resume-30x40-mm-l-size-photo.html", "履歴書 30 × 40 mm・L判印刷ガイド"),
            ("/passport-photo-size-checker.html", "各国パスポート・ビザ写真サイズ検索"),
            ("/locket-photo-size-calculator.html", "ロケット・ハート写真サイズ計算機"),
            ("/photos-per-page-calculator.html", "A4 / 4×6 用紙の配置枚数計算ツール"),
        ],
        "faqs": [
            ("コンビニのマルチコピー機で実寸印刷できますか？", "はい。A4サイズの実寸PDFを書き出し、印刷設定で「原寸（100% / 等倍）」を選択すると指定ミリ数どおりに印刷されます。印刷後は定規で1枚実測してください。"),
            ("写真はサーバーにアップロードされますか？", "いいえ。トリミング、顔位置ガイド、白背景変換、PDF・300 dpi JPEG作成まですべてお使いのスマートフォン内で完結します。"),
            ("公的機関の証明写真規格を自動審査しますか？", "いいえ。Photo Printは正確な物理サイズと配置を行うツールです。提出先の最新規格（背景色・顔の大きさなど）は申請者ご自身でご確認ください。"),
        ],
        "cta_h2": "ミリ単位で正確にプリント",
        "cta_p": "最初の1シート（印刷・PDF・ラボ用JPEG）は無料。失敗しても同じ写真なら24時間以内に無料で再出力できます。無制限のProプランも用意しています。",
        "footer_by": "Mohamed Elatabany 制作（iPhone・iPad・Android対応）。",
        "footer_priv": "Cookie・解析トラッカー不使用。写真は端末の外に出ません。",
    },
    {
        "dir": "ar",
        "lang": "ar",
        "rtl": True,
        "ct": "locale-ar",
        "title": "Photo Print — طباعة صور بالمقاس الدقيق وجواز السفر",
        "desc": "اطبع الصور بالمقاس الدقيق بالسنتيمتر والمليمتر على آيفون وآيباد وأندرويد: صور جواز 4×6 و35×45 مم، قص قلب ودائرة، معاينة داخل إطار وPDF.",
        "eyebrow": "استوديو الطباعة في جيبك · آيفون وآيباد وأندرويد",
        "h1": "اطبع صورك.<br><em>بالمقاس الدقيق تماماً.</em>",
        "intro": "اكتب العرض والارتفاع بالمليمتر أو السنتيمتر أو البوصة ولن يقوم التطبيق بتصغير صورتك أبداً. اصنع أوراق صور جواز السفر والهوية، وقص أشكال القلب والدائرة للميداليات، وشاهد صورتك داخل إطار قبل الطباعة — بخصوصية كاملة على جهازك.",
        "trust": ["✦ مقاسات دقيقة بـ سم / مم / بوصة", "✦ طباعة مباشرة، PDF حقيقي وJPEG للمعامل 300 dpi", "✦ خصوصية كاملة على جهازك بدون رفع", "✦ أول ورقة مطبوعة مجاناً"],
        "nav_guides": "الأدلة",
        "nav_tools": "الأدوات",
        "nav_support": "الدعم",
        "get_app": "تحميل التطبيق",
        "scan_title": "امسح الرمز بالكاميرا",
        "scan_desc": "يفتح App Store على آيفون أو Google Play على أندرويد.",
        "sec1_eyebrow": "في المنزل أو في أي استوديو تصوير",
        "sec1_h2": "ورقة واحدة. مقاس مضبوط بالمليمتر.",
        "cards": [
            ("صور جواز السفر والهوية (4×6 و 35×45 مم)", "مقاسات جاهزة تشمل 35 × 45 مم، 40 × 60 مم (4 × 6 سم)، 2 × 2 بوصة (تأشيرة أمريكا)، و50 × 70 مم — مع ترتيب تلقائي لعدة نسخ على ورقة 4 × 6 بوصة أو A4 وخطوط قص وخلفية بيضاء محلياً."),
            ("قص أشكال القلب والدائرة والبيضاوي", "اطبع صوراً بمقاسات دقيقة بالمليمتر للميداليات والهدايا مع خط قص رفيع وإمكانية إضافة مقاسات قريبة (±1 و ±2 مم)."),
            ("معاينة الصورة داخل إطار قبل الطباعة", "شاهد صورتك أو شكل القلب داخل إطار أسود أو أبيض أو خشبي على رف أو حائط قبل استخدام ورق الصور."),
        ],
        "table_caption": "أشهر مقاسات صور الجواز والهوية وعدد النسخ في ورقة 4 × 6 بوصة و A4.",
        "table_headers": ["النوع", "المقاس الدقيق", "الدقة عند 300 PPI", "ورقة 4 × 6 بوصة", "ورقة A4 (هامش 5 مم)"],
        "table_rows": [
            ("جواز سفر / شنغن / السعودية (35×45)", "35 × 45 مم", "413 × 531 بكسل", "8 صور (فراغ 2 مم)", "30 صورة"),
            ("صور شخصية 4 × 6 سم (مصر والخليج)", "40 × 60 مم", "472 × 709 بكسل", "4 صور", "16 صورة"),
            ("تأشيرة أمريكا / 2 × 2 بوصة", "50.8 × 50.8 مم", "600 × 600 بكسل", "6 صور (فراغ 0 مم)", "15 صورة"),
            ("صورة محفظة 2 × 3 بوصة", "50.8 × 76.2 مم", "600 × 900 بكسل", "4 صور (فراغ 0 مم)", "10 صور"),
        ],
        "guides_h2": "أدوات وحاسبات مجانية (بالإنجليزية)",
        "guides_links": [
            ("/passport-photo-size-checker.html", "دليل مقاسات صور الجواز والتأشيرة حسب الدولة"),
            ("/photos-per-page-calculator.html", "حاسبة عدد الصور في ورقة A4 أو 4 × 6"),
            ("/locket-photo-size-calculator.html", "حاسبة مقاس صور الميدالية والقلب"),
            ("/photo-frame-mat-calculator.html", "حاسبة مقاس الإطار والبرواز"),
        ],
        "faqs": [
            ("كيف أطبع صور جواز السفر 4 × 6 سم أو 35 × 45 مم في الاستوديو؟", "رتب صورك على ورقة 4 × 6 بوصة داخل Photo Print، ثم اختر تصدير ملف JPEG بدقة 300 dpi واطلب طباعة صورة 4 × 6 بوصة بدون هوامش أو قص تلقائي."),
            ("هل يتم رفع صوري إلى الإنترنت؟", "لا أبداً. جميع عمليات القص، الخلفية البيضاء، التصميم، وإنشاء ملفات PDF و JPEG تتم بالكامل على جهازك بدون حساب وبدون إعلانات."),
            ("هل التطبيق مجاني؟", "التحميل مجاني ويشمل أول طباعة أو تصدير PDF / JPEG كامل مع إمكانية إعادة طباعة نفس الصور مجاناً خلال 24 ساعة. تتوفر ترقية Pro للطباعة غير المحدودة داخل التطبيق."),
        ],
        "cta_h2": "ابدأ الطباعة بالمقاس الدقيق الآن",
        "cta_p": "أول ورقة مطبوعة أو ملف PDF أو JPEG للمعمل مجاناً. خيارات Pro أسبوعية أو سنوية أو دفعة واحدة مدى الحياة داخل التطبيق.",
        "footer_by": "تطوير محمد العتباني لأجهزة iPhone و iPad و Android.",
        "footer_priv": "بدون ملفات تتبع أو إعلانات. صورك تبقى على جهازك فقط.",
    },
]

for hub in HUBS:
    assert len(hub["title"]) <= 60, (hub["dir"], len(hub["title"]), hub["title"])
    assert len(hub["desc"]) <= 160, (hub["dir"], len(hub["desc"]), hub["desc"])
    out_dir = ROOT / hub["dir"]
    out_dir.mkdir(parents=True, exist_ok=True)
    url = BASE + hub["dir"] + "/"
    ct = hub["ct"]
    dir_attr = ' dir="rtl"' if hub["rtl"] else ""

    app_schema = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "MobileApplication",
                "name": "Photo Print: Size & Layout",
                "url": url,
                "inLanguage": hub["lang"],
                "operatingSystem": "iOS 17+, iPadOS 17+, Android 8.0+",
                "applicationCategory": "MultimediaApplication",
                "description": hub["desc"],
                "downloadUrl": [
                    "https://apps.apple.com/app/id6808903369",
                    "https://play.google.com/store/apps/details?id=com.atabany.photoprint",
                ],
                "author": {"@type": "Person", "name": "Mohamed Elatabany", "url": BASE + "about.html"},
                "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                    for q, a in hub["faqs"]
                ],
            },
        ],
    }

    cards_html = "".join(
        f'<article class="tile"><span class="number">0{i}</span><h3>{html.escape(t)}</h3><p>{html.escape(b)}</p></article>'
        for i, (t, b) in enumerate(hub["cards"], 1)
    )
    th_html = "".join(f'<th scope="col">{html.escape(c)}</th>' for c in hub["table_headers"])
    tr_html = "".join(
        "<tr>" + f'<th scope="row">{html.escape(r[0])}</th>' + "".join(f"<td>{html.escape(v)}</td>" for v in r[1:]) + "</tr>"
        for r in hub["table_rows"]
    )
    guides_li = "".join(f'<li><a href="{href}">{html.escape(label)}</a></li>' for href, label in hub["guides_links"])
    faq_html = "".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in hub["faqs"])
    trust_html = "".join(f"<span>{html.escape(t)}</span>" for t in hub["trust"])

    hub_css = (
        "<style>"
        ".shell,.hero,.hero>*,.hero-pair,.hero-pair>*{min-width:0;max-width:100%}"
        ".hero-pair{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:12px;align-items:start;width:100%;margin:0}"
        ".hero-pair figure{margin:0;min-width:0}.hero-pair img{width:100%;height:auto;display:block;border-radius:18px;border:4px solid var(--ink)}"
        "@media(max-width:800px){.hero{grid-template-columns:minmax(0,1fr)}.hero .hero-pair{order:3;margin:0 auto 20px;width:100%;max-width:340px}.hero-pair img{border-width:3px;border-radius:14px}.hero h1{font-size:clamp(1.85rem,7.8vw,3.1rem);overflow-wrap:anywhere}.hero .cta-row>img{display:none}}"
        "html[lang=ja] .hero h1{font-size:clamp(1.75rem,7vw,3.4rem);line-height:1.22}"
        "html[dir=rtl] body{font-family:-apple-system,BlinkMacSystemFont,'SF Arabic','Segoe UI',Tahoma,sans-serif}"
        "html[dir=rtl] table th,html[dir=rtl] table td{text-align:right}"
        "html[dir=rtl] .app-rating{direction:ltr;unicode-bidi:isolate;text-align:right}"
        "</style>"
    )

    page_html = (
        f'<!doctype html><html lang="{hub["lang"]}"{dir_attr}><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">{OS_SCRIPT}'
        f'<title>{html.escape(hub["title"])}</title>'
        f'<meta name="description" content="{html.escape(hub["desc"])}">'
        f'<link rel="canonical" href="{url}">{HREFLANG_HTML}'
        f'<meta name="robots" content="index,follow,max-image-preview:large">'
        f'<meta property="og:type" content="website"><meta property="og:title" content="{html.escape(hub["title"])}">'
        f'<meta property="og:description" content="{html.escape(hub["desc"])}"><meta property="og:url" content="{url}">'
        f'<meta property="og:image" content="{OG_IMG}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
        f'<meta name="twitter:card" content="summary_large_image"><meta name="apple-itunes-app" content="app-id=6808903369">'
        f'<link rel="icon" type="image/svg+xml" href="/assets/favicon.svg"><link rel="apple-touch-icon" href="/assets/app-icon.png">'
        f'<link rel="stylesheet" href="/assets/style.css?v={CSS_V}">{hub_css}'
        f'<script type="application/ld+json">{json.dumps(app_schema, ensure_ascii=False)}</script>'
        f'<script src="/assets/get-app.js?v={JS_V}" defer></script></head><body>'
        f'<div class="shell"><header class="site-header"><a class="brand" href="/{hub["dir"]}/"><img src="/assets/app-icon.png" width="40" height="40" alt="">Photo Print<span>.</span></a>'
        f'<nav aria-label="Main"><a href="/guides.html">{html.escape(hub["nav_guides"])}</a><a href="/tools.html">{html.escape(hub["nav_tools"])}</a><a href="/support.html">{html.escape(hub["nav_support"])}</a></nav>'
        f'<div class="get-app">'
        f'<a class="nav-store" href="https://apps.apple.com/app/apple-store/id6808903369?pt=127826363&amp;ct={ct}-nav&amp;mt=8" aria-label="Download Photo Print on the App Store"><img src="/assets/app-store-badge.svg" width="120" height="40" alt="Download on the App Store"></a>'
        f'<a class="nav-store store-play" href="https://play.google.com/store/apps/details?id=com.atabany.photoprint&amp;utm_source=usephotoprint&amp;utm_campaign={ct}-nav" aria-label="Get Photo Print on Google Play"><img src="/assets/google-play-badge.svg" width="135" height="40" alt="Get it on Google Play"></a>'
        f'<details class="qr-pop"><summary>{html.escape(hub["get_app"])}</summary><div class="qr-pop-panel">'
        f'<img src="/assets/qr-nav.svg" width="160" height="160" alt="QR code">'
        f'<p><strong>{html.escape(hub["scan_title"])}</strong>{html.escape(hub["scan_desc"])}</p>'
        f'<div class="qr-pop-badges">'
        f'<a href="https://apps.apple.com/app/apple-store/id6808903369?pt=127826363&amp;ct={ct}-pop&amp;mt=8" aria-label="Download Photo Print on the App Store"><img src="/assets/app-store-badge.svg" width="120" height="40" alt="Download on the App Store"></a>'
        f'<a href="https://play.google.com/store/apps/details?id=com.atabany.photoprint&amp;utm_source=usephotoprint&amp;utm_campaign={ct}-pop" aria-label="Get Photo Print on Google Play"><img src="/assets/google-play-badge.svg" width="135" height="40" alt="Get it on Google Play"></a>'
        f'</div></div></details></div></header><main id="main">'
        f'<section class="hero"><div><p class="eyebrow">{html.escape(hub["eyebrow"])}</p><h1>{hub["h1"]}</h1>'
        f'<p class="intro">{html.escape(hub["intro"])}</p>'
        f'<div class="cta-row"><img src="/assets/app-icon.png" width="56" height="56" alt="Photo Print app icon">'
        f'<a class="store" href="https://apps.apple.com/app/apple-store/id6808903369?pt=127826363&amp;ct={ct}&amp;mt=8" aria-label="Download Photo Print on the App Store"><img src="/assets/app-store-badge.svg" width="168" height="56" alt="Download on the App Store"></a> '
        f'<a class="store store-play" href="https://play.google.com/store/apps/details?id=com.atabany.photoprint&amp;utm_source=usephotoprint&amp;utm_campaign={ct}" aria-label="Get Photo Print on Google Play"><img src="/assets/google-play-badge.svg" width="189" height="56" alt="Get it on Google Play"></a></div>'
        f'<!--app-rating--><!--/app-rating-->'
        f'<div class="qr-card"><img src="/assets/qr-home.svg" width="112" height="112" alt="QR code"><p><strong>{html.escape(hub["scan_title"])}</strong>{html.escape(hub["scan_desc"])}</p></div>'
        f'</div><aside class="hero-pair" aria-label="App screenshots">'
        f'<figure><img src="/assets/passport-sheet.webp" width="660" height="1434" alt="Passport photo sheet preview"></figure>'
        f'<figure><img src="/assets/cut-shapes.webp" width="660" height="1434" alt="Cut shapes heart preview"></figure>'
        f'</aside></section>'
        f'<div class="trust">{trust_html}</div>'
        f'<section class="section"><div class="section-head"><p class="eyebrow">{html.escape(hub["sec1_eyebrow"])}</p><h2>{html.escape(hub["sec1_h2"])}</h2></div>'
        f'<div class="grid">{cards_html}</div></section>'
        f'<section class="section"><div class="screen-grid">'
        f'<figure><img src="/assets/photo-layout.webp" width="660" height="1434" loading="lazy" alt="Multi-photo layout"></figure>'
        f'<figure><img src="/assets/see-it-framed.webp" width="660" height="1434" loading="lazy" alt="See it framed preview"></figure>'
        f'<figure><img src="/assets/free-reprint.webp" width="660" height="1434" loading="lazy" alt="24-hour free reprint"></figure>'
        f'</div></section>'
        f'<section class="section"><div class="table-wrap"><table><caption>{html.escape(hub["table_caption"])}</caption><thead><tr>{th_html}</tr></thead><tbody>{tr_html}</tbody></table></div></section>'
        f'<section class="section"><h2>{html.escape(hub["guides_h2"])}</h2><ul>{guides_li}</ul></section>'
        f'<section class="section faq"><h2>FAQ</h2>{faq_html}</section>'
        f'<section class="final-cta"><img src="/assets/app-icon.png" width="64" height="64" alt="Photo Print app icon">'
        f'<h2>{html.escape(hub["cta_h2"])}</h2><p>{html.escape(hub["cta_p"])}</p>'
        f'<div class="cta-row"><a class="store" href="https://apps.apple.com/app/apple-store/id6808903369?pt=127826363&amp;ct={ct}-end&amp;mt=8" aria-label="Download Photo Print on the App Store"><img src="/assets/app-store-badge.svg" width="168" height="56" alt="Download on the App Store"></a> '
        f'<a class="store store-play" href="https://play.google.com/store/apps/details?id=com.atabany.photoprint&amp;utm_source=usephotoprint&amp;utm_campaign={ct}-end" aria-label="Get Photo Print on Google Play"><img src="/assets/google-play-badge.svg" width="189" height="56" alt="Get it on Google Play"></a></div>'
        f'<!--app-rating--><!--/app-rating-->'
        f'<div class="qr-card"><img src="/assets/qr-home.svg" width="112" height="112" alt="QR code"><p><strong>{html.escape(hub["scan_title"])}</strong>{html.escape(hub["scan_desc"])}</p></div></section>'
        f'</main><footer class="site-footer"><a class="brand" href="/">Photo Print<span>.</span></a>'
        f'<p>{html.escape(hub["footer_by"])}</p>'
        f'<nav aria-label="Footer"><a href="/guides.html">{html.escape(hub["nav_guides"])}</a><a href="/tools.html">{html.escape(hub["nav_tools"])}</a><a href="/privacy.html">Privacy</a><a href="/support.html">{html.escape(hub["nav_support"])}</a><a href="/about.html">About</a></nav>'
        f'{LANG_NAV_HTML}'
        f'<small>{html.escape(hub["footer_priv"])}</small></footer></div></body></html>'
    )
    (out_dir / "index.html").write_text(page_html, encoding="utf-8")
    print(f"Built {hub['dir']}/index.html | lang={hub['lang']:5s} | T:{len(hub['title']):2d}/60 | D:{len(hub['desc']):3d}/160")

# Wire bidirectional hreflang + language switcher into root index.html (idempotent)
idx_path = ROOT / "index.html"
idx = idx_path.read_text(encoding="utf-8")
idx = re.sub(r'<link rel="alternate" hreflang="[^"]+" href="[^"]+">', "", idx)
idx = idx.replace(
    '<link rel="canonical" href="https://usephotoprint.com/">',
    '<link rel="canonical" href="https://usephotoprint.com/">' + HREFLANG_HTML,
    1,
)
idx = re.sub(r'<nav class="lang-nav".*?</nav>', "", idx)
idx = idx.replace(
    '<small>No cookies or analytics. Your photos stay on your device.</small>',
    LANG_NAV_HTML + '<small>No cookies or analytics. Your photos stay on your device.</small>',
    1,
)
idx_path.write_text(idx, encoding="utf-8")
print("Updated root index.html with bidirectional hreflang & language switcher.")
