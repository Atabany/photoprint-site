/* Locket, heart, circle & oval photo sizer. Uses print-math.js (Photo Print's layout engine). */
(() => {
  const M = window.PrintMath;
  const form = document.getElementById('locket-form');
  if (!M || !form) return;
  const $ = id => document.getElementById(id);
  const shapeSel = $('locket-shape'), unitSel = $('locket-unit'), wIn = $('locket-w'), hIn = $('locket-h');
  const hWrap = $('locket-h-wrap'), paperSel = $('locket-paper'), result = $('locket-result'), preview = $('locket-preview');

  const fmt = (v, d = 1) => new Intl.NumberFormat('en', {maximumFractionDigits: d}).format(v);
  const mmToPt = mm => mm * M.PT_PER_MM;

  function toMM(val, unit) { return unit === 'in' ? val * 25.4 : val; }
  function fromMM(mm, unit) { return unit === 'in' ? mm / 25.4 : mm; }

  function syncCircle() {
    const isCircle = shapeSel.value === 'circle';
    hWrap.hidden = isCircle;
    if (isCircle) hIn.value = wIn.value;
  }

  function shapeSVG(shape, wMM, hMM) {
    const pad = 28;
    const scale = Math.min(200 / Math.max(wMM, 1), 200 / Math.max(hMM, 1));
    const sw = Math.max(24, wMM * scale), sh = Math.max(24, hMM * scale);
    const vw = sw + pad * 2, vh = sh + pad * 2;
    const x = pad, y = pad;
    let path = '';
    if (shape === 'circle') {
      const r = Math.min(sw, sh) / 2;
      path = `<circle cx="${x + sw / 2}" cy="${y + sh / 2}" r="${r}" fill="#f3ddd2" stroke="#a34727" stroke-width="2" stroke-dasharray="5 3"/>`;
    } else if (shape === 'oval') {
      path = `<ellipse cx="${x + sw / 2}" cy="${y + sh / 2}" rx="${sw / 2}" ry="${sh / 2}" fill="#f3ddd2" stroke="#a34727" stroke-width="2" stroke-dasharray="5 3"/>`;
    } else if (shape === 'rounded') {
      const r = Math.min(sw, sh) * 0.2;
      path = `<rect x="${x}" y="${y}" width="${sw}" height="${sh}" rx="${r}" ry="${r}" fill="#f3ddd2" stroke="#a34727" stroke-width="2" stroke-dasharray="5 3"/>`;
    } else {
      // Heart touching all four sides of (x, y, sw, sh)
      const cx = x + sw / 2;
      const d = `M ${cx} ${y + sh} ` +
        `C ${x + sw * 0.12} ${y + sh * 0.72}, ${x} ${y + sh * 0.45}, ${x} ${y + sh * 0.28} ` +
        `C ${x} ${y + sh * 0.08}, ${x + sw * 0.16} ${y}, ${x + sw * 0.30} ${y} ` +
        `C ${x + sw * 0.41} ${y}, ${cx} ${y + sh * 0.10}, ${cx} ${y + sh * 0.20} ` +
        `C ${cx} ${y + sh * 0.10}, ${x + sw * 0.59} ${y}, ${x + sw * 0.70} ${y} ` +
        `C ${x + sw * 0.84} ${y}, ${x + sw} ${y + sh * 0.08}, ${x + sw} ${y + sh * 0.28} ` +
        `C ${x + sw} ${y + sh * 0.45}, ${x + sw * 0.88} ${y + sh * 0.72}, ${cx} ${y + sh} Z`;
      path = `<path d="${d}" fill="#f3ddd2" stroke="#a34727" stroke-width="2" stroke-dasharray="5 3"/>`;
    }
    return `<svg viewBox="0 0 ${vw.toFixed(1)} ${vh.toFixed(1)}" role="img" aria-label="${shape} cut outline ${fmt(wMM)} by ${fmt(hMM)} mm">` +
      `<rect x="${x}" y="${y}" width="${sw}" height="${sh}" fill="none" stroke="#b9b2a2" stroke-width="1"/>` +
      path +
      `<text x="${x + sw / 2}" y="${y - 8}" text-anchor="middle" font-size="12" fill="#25251f">${fmt(wMM)} mm (${fmt(wMM / 25.4, 2)} in)</text>` +
      `<text x="${x + sw / 2}" y="${y + sh + 18}" text-anchor="middle" font-size="11" fill="#66645a">Dashed cut line touches all four sides of the typed size</text>` +
      `</svg>`;
  }

  function update() {
    syncCircle();
    const shape = shapeSel.value, unit = unitSel.value;
    const rawW = Number(wIn.value), rawH = shape === 'circle' ? rawW : Number(hIn.value);
    if (!(rawW > 0 && rawH > 0)) {
      result.innerHTML = '<p>Enter a positive width and height (at least 5 mm).</p>';
      preview.hidden = true;
      return;
    }
    const wMM = Math.max(5, toMM(rawW, unit)), hMM = Math.max(5, toMM(rawH, unit));
    const wInVal = wMM / 25.4, hInVal = hMM / 25.4;
    const px300W = Math.ceil(wInVal * 300), px300H = Math.ceil(hInVal * 300);

    // Nearby sizes: ±1 mm and ±2 mm on longer side, keeping proportions (matches Photo Print SizeNudge)
    const longer = Math.max(wMM, hMM);
    const nearby = [-2, -1, 0, 1, 2].map(d => {
      const targetLong = Math.max(5, longer + d);
      const scale = targetLong / longer;
      const nw = wMM * scale, nh = hMM * scale;
      return d === 0 ? `<strong>${fmt(nw)} × ${fmt(nh)} mm</strong>` : `${fmt(nw)} × ${fmt(nh)} mm`;
    });

    const paperKey = paperSel.value, paper = M.PAPERS[paperKey];
    const margin = paper.borderless ? 0 : M.DEFAULT_MARGIN;
    const gap = M.DEFAULT_SPACING;
    const pLay = M.fillSheet({w: mmToPt(wMM), h: mmToPt(hMM), page: {w: paper.w, h: paper.h}, margin, spacing: gap, rotates: false, centers: false});
    const lLay = M.fillSheet({w: mmToPt(wMM), h: mmToPt(hMM), page: {w: paper.h, h: paper.w}, margin, spacing: gap, rotates: false, centers: false});
    const bestCount = Math.max(pLay.cells.length, lLay.cells.length);
    const sizeLabel = shape === 'circle' ? `${fmt(wMM)} mm diameter (${fmt(wInVal, 2)} in)` : `${fmt(wMM)} × ${fmt(hMM)} mm (${fmt(wInVal, 2)} × ${fmt(hInVal, 2)} in)`;

    result.innerHTML =
      `<span class="result-count">${fmt(wMM)} × ${fmt(hMM)} mm</span>` +
      `<p><strong>${shape[0].toUpperCase() + shape.slice(1)} cut size:</strong> ${sizeLabel}. Minimum sharp resolution at 300 PPI: <strong>${px300W} × ${px300H} px</strong>.</p>` +
      `<p class="muted"><strong>Fits on one ${paper.name} sheet:</strong> ${bestCount > 0 ? `${bestCount} copies (with 3 mm cutting gap)` : 'Does not fit on this paper — choose larger paper'}.</p>` +
      `<p class="muted"><strong>Nearby test sizes (±1 / ±2 mm):</strong> ${nearby.join(' · ')}.</p>`;
    preview.hidden = false;
    preview.innerHTML = shapeSVG(shape, wMM, hMM) + `<figcaption>Explanatory outline (not printed to screen scale). In Photo Print, use <strong>See actual size</strong> on your phone to hold the locket right against the glass.</figcaption>`;
  }

  shapeSel.addEventListener('change', () => {
    if (shapeSel.value === 'oval' && Number(wIn.value) === Number(hIn.value)) {
      wIn.value = fmt(Number(hIn.value) * 0.8, 1);
    }
    update();
  });
  unitSel.addEventListener('change', () => {
    const prev = unitSel.dataset.prev || 'mm';
    const next = unitSel.value;
    if (prev !== next) {
      wIn.value = Number(fromMM(toMM(Number(wIn.value) || 20, prev), next).toFixed(next === 'in' ? 2 : 1));
      hIn.value = Number(fromMM(toMM(Number(hIn.value) || 20, prev), next).toFixed(next === 'in' ? 2 : 1));
      unitSel.dataset.prev = next;
    }
    update();
  });
  form.addEventListener('input', update);
  form.addEventListener('change', update);
  form.addEventListener('submit', e => { e.preventDefault(); update(); });
  unitSel.dataset.prev = unitSel.value;
  update();
})();
