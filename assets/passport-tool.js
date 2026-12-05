/* Passport & visa photo size checker by country. Uses print-math.js for exact per-sheet counts. */
(() => {
  const M = window.PrintMath;
  const form = document.getElementById('passport-form');
  if (!M || !form) return;
  const $ = id => document.getElementById(id);
  const searchIn = $('passport-search'), selectEl = $('passport-country'), result = $('passport-result'), preview = $('passport-preview');
  const rows = Array.from(document.querySelectorAll('#passport-table tbody tr'));

  const COUNTRIES = [
    {id: 'us', name: 'United States — Passport & Visa', w: 50.8, h: 50.8, label: '2 × 2 in (50.8 × 50.8 mm)', head: '25–35 mm (1–1⅜ in)', preset: '2 × 2 in (built-in)', guide: 'print-2x2-photos-iphone.html'},
    {id: 'uk', name: 'United Kingdom — Passport & Driving Licence', w: 35, h: 45, label: '35 × 45 mm', head: '29–34 mm', preset: '35 × 45 mm (built-in)', guide: 'print-35x45-mm-photos-iphone.html'},
    {id: 'eu', name: 'European Union / Schengen — Passport & Visa', w: 35, h: 45, label: '35 × 45 mm', head: '32–36 mm', preset: '35 × 45 mm (built-in)', guide: 'print-35x45-mm-photos-iphone.html'},
    {id: 'ca', name: 'Canada — Passport & Citizenship', w: 50, h: 70, label: '50 × 70 mm', head: '31–36 mm', preset: '50 × 70 mm (built-in)', guide: 'print-passport-photos-at-home.html'},
    {id: 'in-oci', name: 'India — Visa & OCI', w: 50.8, h: 50.8, label: '2 × 2 in (50.8 × 50.8 mm)', head: '25–35 mm', preset: '2 × 2 in (built-in)', guide: 'print-2x2-photos-iphone.html'},
    {id: 'in-pp', name: 'India — Passport (35 × 45 mm)', w: 35, h: 45, label: '35 × 45 mm', head: '32–36 mm', preset: '35 × 45 mm (built-in)', guide: 'print-35x45-mm-photos-iphone.html'},
    {id: 'au', name: 'Australia — Passport', w: 35, h: 45, label: '35 × 45 mm', head: '32–36 mm', preset: '35 × 45 mm (built-in)', guide: 'print-35x45-mm-photos-iphone.html'},
    {id: 'ph-2x2', name: 'Philippines — 2 × 2 ID Photo', w: 50.8, h: 50.8, label: '2 × 2 in (50.8 × 50.8 mm)', head: 'Centred head & shoulders', preset: '2 × 2 in (built-in)', guide: 'print-2x2-photos-iphone.html'},
    {id: 'ph-1x1', name: 'Philippines — 1 × 1 ID Photo', w: 25.4, h: 25.4, label: '1 × 1 in (25.4 × 25.4 mm)', head: 'Centred head & shoulders', preset: '1 × 1 in (built-in)', guide: 'print-1x1-id-photos-iphone.html'},
    {id: 'ph-pp', name: 'Philippines — Passport & Visa', w: 35, h: 45, label: '35 × 45 mm', head: '32–36 mm', preset: '35 × 45 mm (built-in)', guide: 'print-35x45-mm-photos-iphone.html'},
    {id: 'cn', name: 'China — Passport & Visa', w: 33, h: 48, label: '33 × 48 mm', head: '28–33 mm', preset: '33 × 48 mm (built-in)', guide: 'print-passport-photos-at-home.html'},
    {id: 'my', name: 'Malaysia — Passport & Immigration', w: 35, h: 50, label: '35 × 50 mm', head: '30–35 mm', preset: '35 × 50 mm (built-in)', guide: 'print-35x50-mm-photos-malaysia.html'},
    {id: 'vn-th', name: 'Vietnam Passport & Thailand Visa', w: 40, h: 60, label: '40 × 60 mm (4 × 6 cm)', head: 'Approx. 70–80% frame', preset: '40 × 60 mm (built-in)', guide: 'print-4x6-cm-photos-vietnam-thailand.html'},
    {id: 'tr', name: 'Türkiye — Biometric Passport & ID', w: 50, h: 60, label: '50 × 60 mm', head: '32–36 mm', preset: '50 × 60 mm (built-in)', guide: 'print-50x60-mm-biometric-photos-turkiye.html'},
    {id: 'jp-res', name: 'Japan — Résumé (Rirekisho)', w: 30, h: 40, label: '30 × 40 mm', head: 'Centred portrait', preset: '30 × 40 mm (built-in)', guide: 'print-passport-photos-at-home.html'},
    {id: 'jp-pp', name: 'Japan & South Korea — Passport', w: 35, h: 45, label: '35 × 45 mm', head: '32–36 mm', preset: '35 × 45 mm (built-in)', guide: 'print-35x45-mm-photos-iphone.html'},
    {id: 'br-3x4', name: 'Brazil — RG / CNH / Documentos (3 × 4 cm)', w: 30, h: 40, label: '30 × 40 mm (3 × 4 cm)', head: 'Centred portrait', preset: '30 × 40 mm (built-in)', guide: 'print-photo-specific-size-iphone.html'},
    {id: 'br-pp', name: 'Brazil — Passport (5 × 7 cm)', w: 50, h: 70, label: '50 × 70 mm (5 × 7 cm)', head: '31–36 mm', preset: '50 × 70 mm (built-in)', guide: 'print-passport-photos-at-home.html'},
    {id: 'gulf', name: 'UAE & Saudi Arabia — Passport / ID', w: 35, h: 45, label: '35 × 45 mm (or 40 × 60 mm)', head: '32–36 mm', preset: '35 × 45 mm & 40 × 60 mm', guide: 'print-35x45-mm-photos-iphone.html'},
    {id: 'mx', name: 'Mexico — Infantil & Pasaporte', w: 35, h: 45, label: '35 × 45 mm (infantil 25 × 30 mm)', head: 'Check office spec', preset: '35 × 45 mm or Custom', guide: 'print-photo-specific-size-iphone.html'}
  ];

  function bestFor(wMM, hMM, paperKey) {
    const p = M.PAPERS[paperKey], m = p.borderless ? 0 : M.DEFAULT_MARGIN;
    const w = wMM * M.PT_PER_MM, h = hMM * M.PT_PER_MM;
    const a = M.fillSheet({w, h, page: {w: p.w, h: p.h}, margin: m, spacing: 0, rotates: false, centers: true});
    const b = M.fillSheet({w, h, page: {w: p.h, h: p.w}, margin: m, spacing: 0, rotates: false, centers: true});
    return b.cells.length > a.cells.length
      ? {count: b.cells.length, orient: 'landscape', page: {w: p.h, h: p.w}, cells: b.cells}
      : {count: a.cells.length, orient: 'portrait', page: {w: p.w, h: p.h}, cells: a.cells};
  }

  function renderSelected() {
    const c = COUNTRIES.find(x => x.id === selectEl.value) || COUNTRIES[0];
    const pxW = Math.ceil((c.w / 25.4) * 300), pxH = Math.ceil((c.h / 25.4) * 300);
    const s46 = bestFor(c.w, c.h, 'photo4x6');
    const sA4 = bestFor(c.w, c.h, 'a4');
    const sLet = bestFor(c.w, c.h, 'usLetter');

    result.innerHTML =
      `<span class="result-count">${c.label}</span>` +
      `<p><strong>${c.name}</strong> · Minimum 300 PPI pixels: <strong>${pxW} × ${pxH} px</strong> · Typical head height: ${c.head}.</p>` +
      `<p class="muted"><strong>Copies per sheet (upright, no gap):</strong> 4 × 6 photo paper: <strong>${s46.count}</strong> (${s46.orient}) · A4: <strong>${sA4.count}</strong> · US Letter: <strong>${sLet.count}</strong>.</p>` +
      `<p class="muted">In Photo Print: <strong>${c.preset}</strong> · <a href="${c.guide}">Read the step-by-step printing guide →</a></p>`;

    const {page, cells} = s46;
    const rects = cells.map(r => `<rect x="${r.x}" y="${r.y}" width="${r.w}" height="${r.h}" fill="#f3ddd2" stroke="#a34727" stroke-width="1" vector-effect="non-scaling-stroke"/>`).join('');
    preview.innerHTML =
      `<svg viewBox="-4 -4 ${page.w + 8} ${page.h + 8}" role="img" aria-label="${s46.count} copies of ${c.label} on a 4 by 6 sheet">` +
      `<rect x="0" y="0" width="${page.w}" height="${page.h}" fill="#fff" stroke="#b9b2a2" stroke-width="1.5" vector-effect="non-scaling-stroke"/>` +
      rects + `</svg><figcaption>4 × 6 in (${s46.orient}) sheet preview: ${s46.count} upright copies edge-to-edge.</figcaption>`;
  }

  function filterTable() {
    const q = (searchIn.value || '').trim().toLowerCase();
    rows.forEach(tr => {
      tr.hidden = q !== '' && !tr.textContent.toLowerCase().includes(q);
    });
  }

  searchIn.addEventListener('input', filterTable);
  selectEl.addEventListener('change', renderSelected);
  form.addEventListener('submit', e => { e.preventDefault(); renderSelected(); });
  renderSelected();
})();
