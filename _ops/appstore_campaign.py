"""Apply the provider token generated in the owner's App Store Connect campaign tool."""
from pathlib import Path
from urllib.parse import urlsplit,parse_qs,urlencode
import html,re
ROOT=Path(__file__).resolve().parents[1]
PROVIDER='127826363'  # Generated for Photo Print in App Store Connect, 2026-10-03.
TAGS={'see-it-framed-preview':'tool-see-framed','print-india-passport-oci-pan-photos':'guide-india-id','print-canada-50x70-mm-passport-photo':'guide-ca-50x70','print-5x7-8x10-photos-exact-size':'guide-5x7-8x10','print-japan-resume-30x40-mm-l-size-photo':'guide-jp-30x40','locket-photo-size-calculator':'tool-locket','passport-photo-size-checker':'tool-passport-sizes','photo-frame-mat-calculator':'tool-frame-mat','best-app-to-print-photos-exact-size':'guide-best-exact','print-passport-wallet-photos-cvs-walgreens-walmart':'guide-us-kiosk','print-passport-photos-boots-dm-photo-kiosk':'guide-eu-kiosk','print-to-size-alternative':'guide-alt-pts','print-heart-circle-oval-photos':'guide-shapes','check-photo-size-iphone':'guide-photo-size','tools':'tool-index','photos-per-page-calculator':'tool-per-page','photo-print-quality-checker':'tool-quality','photo-crop-calculator':'tool-crop','print-photo-specific-size-iphone':'guide-specific-size','print-locket-photos-iphone':'guide-locket','photo-printing-apps-iphone':'compare-print-workflows','print-printer-test-sheet':'guide-printer-test','photo-size-calculator':'tool-size','photo-print-resolution-ppi':'guide-quality','airprint-photo-printing-troubleshooting':'guide-airprint','print-35x45-mm-photos-iphone':'guide-35x45','print-wallet-photos-iphone':'guide-wallet','print-photo-pdf-actual-size':'guide-pdf','print-passport-photos-at-home':'guide-passport','print-4x6-photo-exact-size-iphone':'guide-4x6','print-multiple-photos-on-one-page':'guide-layouts','photo-printed-wrong-size':'guide-scaling','print-1x1-id-photos-iphone':'guide-1x1','print-2x2-photos-iphone':'guide-2x2','guides':'guide-index','about':'page-about','support':'page-support','privacy':'page-privacy','index':'website-home','404':'page-404','print-35x50-mm-photos-malaysia':'guide-malaysia','print-50x60-mm-biometric-photos-turkiye':'guide-turkiye','print-4x6-cm-photos-vietnam-thailand':'guide-vietnam','print-passport-photos-photo-lab':'guide-photo-lab'}
TAGS['cards-and-gifts']='tool-cards-gifts'
TAGS['print-photos-without-cropping']='guide-no-crop'
for p in ROOT.glob('*.html'):
 def link(m):
  raw=html.unescape(m[1]);u=urlsplit(raw)
  if u.hostname!='apps.apple.com' or '6808903369' not in u.path:return m[0]
  old=parse_qs(u.query).get('ct',[''])[0]
  tag=old if old.startswith('website-') and len(old)<=30 else TAGS[p.stem]
  assert len(tag)<=30
  url='https://apps.apple.com/app/apple-store/id6808903369?'+urlencode({'pt':PROVIDER,'ct':tag,'mt':'8'})
  return 'href="'+html.escape(url,quote=True)+'"'
 s=re.sub(r'href="([^"]+)"',link,p.read_text());p.write_text(s)
