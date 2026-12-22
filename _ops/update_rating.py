#!/usr/bin/env python3
"""Refresh the website's count-weighted App Store and Google Play rating.

Run without flags for a full refresh or --apply to reuse the last complete snapshot.
Apple counts are per storefront. Use one explicit Play listing, never sum regional
listings or mistake a missing score for zero. Leave the site alone on a failed read.
"""
from decimal import Decimal, ROUND_HALF_UP
from html.parser import HTMLParser
from urllib.parse import parse_qs, urlsplit
from pathlib import Path
from datetime import date
import json, re, sys, time, urllib.request

ROOT = Path(__file__).resolve().parents[1]
APP_ID = '6808903369'
PLAY_ID = 'com.atabany.photoprint'
PLAY_URL = f'https://play.google.com/store/apps/details?id={PLAY_ID}&hl=en&gl=IN'
DATA = ROOT / '_ops/rating.json'
STOREFRONTS = ('ae af ag ai al am ao ar at au az ba bb be bf bg bh bj bm bn bo br bs bt bw by bz ca cd cg ch ci cl cm cn co cr '
               'cv cy cz de dk dm do dz ec ee eg es fi fj fm fr ga gb gd ge gh gm gr gt gw gy hk hn hr hu id ie il in iq is '
               'it jm jo jp ke kg kh kn kr kw ky kz la lb lc lk lr lt lu lv ly ma md me mg mk ml mm mn mo mr ms mt mu mv mw '
               'mx my mz na ne ng ni nl no np nr nz om pa pe pg ph pk pl pt pw py qa ro rs ru rw sa sb sc se sg si sk sl sn '
               'sr st sv sz tc td th tj tm tn to tr tt tw tz ua ug us uy uz vc ve vg vn vu xk ye za zm zw').split()
MONTHS = 'January February March April May June July August September October November December'.split()


def fetch():
    found, failed = {}, []
    for code in STOREFRONTS:
        for _ in range(3):
            try:
                with urllib.request.urlopen(f'https://itunes.apple.com/lookup?id={APP_ID}&country={code}', timeout=10) as r:
                    result = (json.load(r).get('results') or [{}])[0]
                if result.get('trackId') != int(APP_ID):
                    raise ValueError('Unexpected App Store listing')
                if result.get('userRatingCount'):
                    found[code] = {'count': result['userRatingCount'], 'average': result['averageUserRating']}
                break
            except Exception:
                time.sleep(3)
        else:
            failed.append(code)
        time.sleep(0.4)
    if failed:
        raise SystemExit(f'lookup failed for {failed}; nothing changed (a partial count would understate the rating)')
    return combine(found, fetch_play(), date.today().isoformat())


class Listing(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_json = False
        self.ratings = []

    def handle_starttag(self, tag, attrs):
        if tag == 'script':
            self.in_json = dict(attrs).get('type') == 'application/ld+json'

    def handle_endtag(self, tag):
        if tag == 'script':
            self.in_json = False

    def handle_data(self, text):
        if self.in_json:
            app = json.loads(text)
            if not isinstance(app, dict):
                return
            url = urlsplit(app.get('url', ''))
            if url.hostname == 'play.google.com' and parse_qs(url.query).get('id') == [PLAY_ID]:
                self.ratings.append(app.get('aggregateRating'))


def fetch_play():
    with urllib.request.urlopen(PLAY_URL, timeout=25) as response:
        listing = Listing()
        listing.feed(response.read().decode())
    if len(listing.ratings) != 1 or not listing.ratings[0]:
        raise SystemExit('Google Play India rating unavailable. Keeping the previous snapshot.')
    rating = listing.ratings[0]
    return {'url': PLAY_URL, 'count': int(rating['ratingCount']), 'average': float(rating['ratingValue'])}


def combine(storefronts, play, checked):
    if not storefronts or play['url'] != PLAY_URL:
        raise ValueError('Missing App Store ratings or unexpected Play listing')
    for item in [*storefronts.values(), play]:
        if not (isinstance(item['count'], int) and item['count'] > 0 and 1 <= item['average'] <= 5):
            raise ValueError('Invalid rating snapshot')
    apple_count = sum(v['count'] for v in storefronts.values())
    # Apple reports rounded means. Recover integer star totals before rounding the final score.
    apple_stars = sum(round(v['count'] * v['average']) for v in storefronts.values())
    total = apple_count + play['count']
    score = (apple_stars + Decimal(str(play['average'])) * play['count']) / total
    return {'count': total, 'average': float(score.quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)),
            'checked': checked, 'apple': {'count': apple_count, 'average': round(apple_stars/apple_count, 2)},
            'storefronts': storefronts, 'play': play}


def render(data, locale='en'):
    n = data['count']
    avg = f"{data['average']:.1f}"
    apple, play = data['apple'], data['play']
    labels = {
        'en': f'{n} ratings · App Store + Google Play (India)',
        'de': f'{n} Bewertungen · App Store + Google Play (Indien)',
        'fr': f'{n} notes · App Store + Google Play (Inde)',
        'es': f'{n} valoraciones · App Store + Google Play (India)',
        'pt-br': f'{n} avaliações · App Store + Google Play (Índia)',
        'ja': f'評価{n}件 · App Store と Google Play（インド）',
        'ar': f'{n} تقييمًا · <bdi>App Store</bdi> و<bdi>Google Play</bdi> (الهند)',
    }
    number = avg.replace('.', ',') if locale in ('de', 'fr', 'es', 'pt-br') else avg
    votes, stores = labels[locale].split(' · ')
    stores = stores.replace('App Store', 'App Store').replace('Google Play ', 'Google Play ').replace('Google Play', 'Google Play')
    direction = ' style="direction:rtl"' if locale == 'ar' else ''
    line = (f'<p class="app-rating"{direction}><span class="stars" aria-hidden="true">★</span> '
            f'<strong dir="ltr">{number}/5</strong> · {votes} <span style="display:inline-block;font-size:.94em">{stores}</span></p>')
    y, m, d = data['checked'].split('-')
    checked = f'{int(d)} {MONTHS[int(m) - 1]} {y}'
    fact = (f"{avg}/5 from {n} ratings, weighted by count. "
            f"App Store worldwide ({apple['count']} ratings, {apple['average']:.1f}/5) and "
            f"Google Play India ({play['count']} ratings, {play['average']:.1f}/5). Checked {checked}.")
    return line, fact


PLAY_BADGE = re.compile(r'\s*<a class="store store-play" [^>]*>.*?</a>', re.S)


def after_badges(s, pos):
    """Where the rating line belongs after an App Store badge: past the Google Play badge beside it."""
    m = PLAY_BADGE.match(s, pos)
    return m.end() if m else pos


def apply(data):
    _, fact = render(data)
    locale_pages = [ROOT / d / 'index.html' for d in ('de', 'es', 'pt-br', 'fr', 'ja', 'ar') if (ROOT / d / 'index.html').exists()]
    for page in sorted(ROOT.glob('*.html')) + locale_pages:
        line, _ = render(data, page.parent.name if page.parent != ROOT else 'en')
        block = f'<!--app-rating-->{line}<!--/app-rating-->'
        s = original = page.read_text()
        # First run: a marker after every CTA row that holds an App Store badge.
        def mark(m):
            tail = s[m.end():m.end() + 20]
            return m.group(0) if tail.startswith('<!--app-rating-->') else m.group(0) + block
        s = re.sub(r'<div class="cta-row">.*?</div>', mark, s, flags=re.S)
        is_root_index = (page == ROOT / 'index.html')
        if not is_root_index:
            # Guides whose call to action is a bare badge link, outside a CTA row.
            def mark_link(m):
                before = s[:m.start()]
                in_row = before.rfind('<div class="cta-row">') > before.rfind('</div>')
                if in_row or s.startswith('<!--app-rating-->', m.end()):
                    return m.group(0)
                return m.group(0) + block
            # The App Store badge together with the Google Play badge beside it.
            s = re.sub(r'<a class="store" [^>]*>.*?</a>(?:\s*<a class="store store-play" [^>]*>.*?</a>)?', mark_link, s, flags=re.S)
        if is_root_index:
            # The final call to action: right after its badge link, once.
            m = re.search(r'<section class="final-cta">.*?<a class="store" [^>]*>.*?</a>', s, flags=re.S)
            end = after_badges(s, m.end()) if m else 0
            if m and not s.startswith('<!--app-rating-->', end):
                s = s[:end] + block + s[end:]
        s = re.sub(r'<!--app-rating-->.*?<!--/app-rating-->', lambda m: block, s, flags=re.S)
        if page.name == 'about.html':
            row = f'<tr><th scope="row">Combined rating</th><td><!--app-rating-fact-->{fact}<!--/app-rating-fact--></td></tr>'
            s, count = re.subn(r'<tr><th scope="row">[^<]+</th><td><!--app-rating-fact-->.*?<!--/app-rating-fact--></td></tr>', row, s)
            if count != 1:
                raise ValueError('Expected one rating row on About')
        if is_root_index:
            def patch(m):
                graph = json.loads(m.group(1))
                for node in graph.get('@graph', [graph]):
                    if node.get('@type') == 'MobileApplication':
                        # Store ratings come from other sites, not reviews collected here.
                        node.pop('aggregateRating', None)
                return '<script type="application/ld+json">' + json.dumps(graph, ensure_ascii=False) + '</script>'
            s = re.sub(r'<script type="application/ld\+json">(\{"@context": "https://schema.org", "@graph".*?)</script>', patch, s, count=1, flags=re.S)
        if s != original:
            page.write_text(s)
            print('updated', page.name)
    for name, label in [('llms.txt', 'Combined rating:'), ('llms-full.txt', '**Combined rating:**')]:
        page = ROOT / name
        text, count = re.subn(r'^- (?:\*\*)?(?:App Store|Combined) rating:.*$', f'- {label} {fact}', page.read_text(), flags=re.M)
        if count != 1:
            raise ValueError(f'Expected one rating line in {name}')
        page.write_text(text)


if __name__ == '__main__':
    if '--apply' in sys.argv:
        saved = json.loads(DATA.read_text())
        data = combine(saved['storefronts'], saved['play'], saved['checked'])
        if data != saved:
            raise ValueError('Saved totals disagree with store breakdown')
    else:
        data = fetch()
        DATA.write_text(json.dumps(data, indent=1) + '\n')
        print(f"{data['count']} ratings, average {data['average']}, across Apple and Google Play India")
    apply(data)
