/* Photo frame & mat size calculator. Mat rule matches Photo Print's FramedLayout (1/5 shorter side, clamped 2.5-6 cm). */
(() => {
  const form = document.getElementById('frame-form');
  if (!form) return;
  const $ = id => document.getElementById(id);
  const presetSel = $('frame-preset'), customWrap = $('frame-custom'), wIn = $('frame-w'), hIn = $('frame-h'), unitSel = $('frame-unit');
  const matMode = $('frame-mat-mode'), matCustomWrap = $('frame-mat-custom-wrap'), matCustom = $('frame-mat-custom');
  const mouldingIn = $('frame-moulding'), result = $('frame-result'), preview = $('frame-preview');

  const fmt = (v, d = 1) => new Intl.NumberFormat('en', {maximumFractionDigits: d}).format(v);
  const toCM = (v, u) => u === 'in' ? v * 2.54 : u === 'mm' ? v / 10 : v;

  function chosenPrint() {
    const opt = presetSel.selectedOptions[0];
    if (opt.value === 'custom') {
      const u = unitSel.value, w = Number(wIn.value), h = Number(hIn.value);
      if (!(w > 0 && h > 0)) return null;
      return {wCM: toCM(w, u), hCM: toCM(h, u), label: `${fmt(w, 2)} × ${fmt(h, 2)} ${u}`};
    }
    const u = opt.dataset.unit, w = Number(opt.dataset.w), h = Number(opt.dataset.h);
    return {wCM: toCM(w, u), hCM: toCM(h, u), label: opt.dataset.label};
  }

  function update() {
    customWrap.hidden = presetSel.value !== 'custom';
    matCustomWrap.hidden = matMode.value !== 'custom';
    const p = chosenPrint();
    if (!p) { result.innerHTML = '<p>Enter a positive print width and height.</p>'; preview.hidden = true; return; }

    // FramedLayout rule: mat = 1/5 shorter side, clamped between 2.5 cm and 6.0 cm
    const shorter = Math.min(p.wCM, p.hCM);
    let matCM = 0;
    if (matMode.value === 'recommended') matCM = Math.min(6.0, Math.max(2.5, shorter / 5));
    else if (matMode.value === 'custom') matCM = Math.max(0, Number(matCustom.value) || 0);
    const mouldCM = Math.max(0.5, Number(mouldingIn.value) || 2.0);

    // Mat window opening overlaps the photo by 3 mm (0.3 cm) per edge so the photo stays behind the bevel
    const openW = matCM > 0 ? Math.max(0.5, p.wCM - 0.6) : p.wCM;
    const openH = matCM > 0 ? Math.max(0.5, p.hCM - 0.6) : p.hCM;
    const insideW = p.wCM + matCM * 2, insideH = p.hCM + matCM * 2;
    const outerW = insideW + mouldCM * 2, outerH = insideH + mouldCM * 2;

    const px300W = Math.ceil((p.wCM / 2.54) * 300), px300H = Math.ceil((p.hCM / 2.54) * 300);
    const px200W = Math.ceil((p.wCM / 2.54) * 200), px200H = Math.ceil((p.hCM / 2.54) * 200);

    result.innerHTML =
      `<span class="result-count">${fmt(insideW)} × ${fmt(insideH)} cm</span>` +
      `<p><strong>Frame size to buy (inside rabbet):</strong> ${fmt(insideW)} × ${fmt(insideH)} cm (${fmt(insideW / 2.54, 2)} × ${fmt(insideH / 2.54, 2)} in) for a <strong>${p.label}</strong> print.</p>` +
      `<p class="muted"><strong>Mat border:</strong> ${matCM > 0 ? `${fmt(matCM)} cm (${fmt(matCM / 2.54, 2)} in) · Cut window opening: ${fmt(openW)} × ${fmt(openH)} cm (3 mm overlap per edge)` : 'No mat (photo fills frame)'}.</p>` +
      `<p class="muted"><strong>Outer wall footprint (with ${fmt(mouldCM)} cm moulding):</strong> ${fmt(outerW)} × ${fmt(outerH)} cm (${fmt(outerW / 2.54, 1)} × ${fmt(outerH / 2.54, 1)} in).</p>` +
      `<p class="muted"><strong>Print resolution needed:</strong> ${px300W} × ${px300H} px (Excellent, 300 PPI) · ${px200W} × ${px200H} px (Good, 200 PPI).</p>`;

    const scale = Math.min(260 / outerW, 300 / outerH);
    const ow = outerW * scale, oh = outerH * scale;
    const mw = mouldCM * scale, matPx = matCM * scale;
    const pw = p.wCM * scale, ph = p.hCM * scale;
    const pad = 16;
    preview.hidden = false;
    preview.innerHTML =
      `<svg viewBox="0 0 ${(ow + pad * 2).toFixed(1)} ${(oh + pad * 2).toFixed(1)}" role="img" aria-label="Framed ${p.label} print with ${fmt(matCM)} cm mat">` +
      `<rect x="${pad}" y="${pad}" width="${ow}" height="${oh}" fill="#25251f" rx="2"/>` +
      `<rect x="${pad + mw}" y="${pad + mw}" width="${ow - mw * 2}" height="${oh - mw * 2}" fill="#faf8f3"/>` +
      `<rect x="${pad + mw + matPx}" y="${pad + mw + matPx}" width="${pw}" height="${ph}" fill="#f3ddd2" stroke="#a34727" stroke-width="1"/>` +
      `</svg><figcaption>Proportional diagram: dark moulding (${fmt(mouldCM)} cm), cream mat (${fmt(matCM)} cm) and ${p.label} print.</figcaption>`;
  }

  form.addEventListener('input', update);
  form.addEventListener('change', update);
  form.addEventListener('submit', e => { e.preventDefault(); update(); });
  update();
})();
