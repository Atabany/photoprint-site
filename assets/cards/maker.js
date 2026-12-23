// All measurements are in inches. The canvas is the artwork embedded in the PDF.
(() => {
  'use strict';
  const $ = id => document.getElementById(id);
  const designs = {
    birthday: [4, 6, 'bear', 'Happy birthday!', 'Save me a slice.', '#ffc4d1', '#85162a', 2],
    thanks: [4, 6, 'poppies', 'Thank you', 'You made my day.', '#fff9ed', '#572d22', 2],
    tag: [2, 3, 'friends', 'For you', 'With love', '#fff9ed', '#572d22', 9],
    voucher: [7, 3, 'pasta', 'Dinner for two', 'Pick a night. I’ll book a table.', '#182821', '#ffe3a5', 3],
    bookmark: [2, 6, 'coast', 'One more page', 'My happy place', '#142e5c', '#fff0ce', 3]
  };
  const canvas = $('art'), ctx = canvas.getContext('2d');
  const choices = document.querySelectorAll('[data-design]');
  const ppi = 300;
  let key, sample, photo, request = 0, busy = false, loading = false;
  const message = text => { $('error').textContent = text; };

  function drawImage(image, x, y, w, h) {
    const scale = Math.max(w / image.naturalWidth, h / image.naturalHeight) * (photo ? +$('zoom').value : 1);
    const sw = w / scale, sh = h / scale;
    const sx = (image.naturalWidth - sw) * (+$('x').value / 100);
    const sy = (image.naturalHeight - sh) * (+$('y').value / 100);
    ctx.drawImage(image, sx, sy, sw, sh, x, y, w, h);
  }

  // Wrap by words and reject overflow instead of trimming a message.
  function text(field, x, y, w, h, size, style) {
    const input = $(field).value.trim();
    if (!input) return true;
    ctx.direction = getComputedStyle($(field)).direction;
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    for (let font = Math.round(size); font >= 30; font -= 2) {
      ctx.font = style + ' ' + font + 'px Georgia, serif';
      const lines = [];
      for (const paragraph of input.split('\n')) {
        let line = '';
        for (const word of paragraph.split(/\s+/u)) {
          const next = line ? line + ' ' + word : word;
          if (line && ctx.measureText(next).width > w) {
            lines.push(line);
            line = word;
          } else line = next;
        }
        lines.push(line);
      }
      const step = font * 1.28;
      if (step * lines.length > h || lines.some(l => ctx.measureText(l).width > w)) continue;
      lines.forEach((line, i) => ctx.fillText(line, x + w / 2, y + h / 2 + (i - (lines.length - 1) / 2) * step));
      return true;
    }
    return false;
  }

  function render() {
    const [width, height, , , , paper, ink] = designs[key];
    const w = canvas.width = width * ppi, h = canvas.height = height * ppi;
    $('pdf').disabled = true;
    canvas.setAttribute('aria-label', [$('heading').value, $('note').value].filter(Boolean).join(', ') || 'Photo design');
    const image = photo || sample;
    if (!image) return;
    ctx.fillStyle = paper;
    ctx.fillRect(0, 0, w, h);
    ctx.strokeStyle = ink;
    ctx.lineWidth = 3;
    let title, note;
    if (key === 'birthday') {
      drawImage(image, 48, 340, 1104, 1104);
      title = [55, 30, 1090, 280, 150, 'bold'];
      note = [70, 1480, 1060, 260, 76, 'normal'];
    } else if (key === 'thanks') {
      if (photo) drawImage(image, 0, 0, w, 1220);
      else drawImage(image, 0, 0, w, h);
      const top = photo ? 1080 : 495;
      ctx.fillRect(90, top, 1020, 660);
      ctx.strokeRect(112, top + 22, 976, 616);
      title = [145, top + 50, 910, 320, 156, 'italic'];
      note = [150, top + 375, 900, 220, 66, 'normal'];
    } else if (key === 'voucher') {
      ctx.strokeRect(28, 28, w - 56, h - 56);
      ctx.strokeRect(42, 42, w - 84, h - 84);
      ctx.save();
      ctx.beginPath();
      ctx.arc(450, 450, 345, 0, 2 * Math.PI);
      ctx.clip();
      drawImage(image, 105, 105, 690, 690);
      ctx.restore();
      title = [850, 95, 1140, 360, 148, 'normal'];
      note = [900, 475, 1040, 295, 70, 'italic'];
    } else {
      const split = h * 0.61;
      drawImage(image, 0, 0, w, split);
      title = [38, split + 12, 524, h * 0.205, 85, key === 'tag' ? 'italic' : 'bold'];
      note = [42, h * 0.84, 516, h * 0.13, 48, 'normal'];
    }
    ctx.fillStyle = ink;
    const ok = text('heading', ...title) && text('note', ...note);
    message(ok ? '' : 'Please shorten the title or message to fit this design.');
    $('pdf').disabled = !ok || busy || loading;
  }

  async function loadPhoto(file) {
    const version = ++request;
    loading = true;
    if (file) choices.forEach(button => button.disabled = true);
    const src = file ? URL.createObjectURL(file) : 'assets/cards/' + designs[key][2] + '.webp';
    const image = new Image();
    image.src = src;
    $('pdf').disabled = true;
    message('Loading picture…');
    try {
      await image.decode();
      if (version !== request) return;
      loading = false;
      if (file) photo = image;
      else sample = image;
      $('zoom').value = 1;
      $('x').value = $('y').value = 50;
      $('crop').hidden = $('clear').hidden = !photo;
      render();
    } catch {
      if (version !== request) return;
      loading = false;
      render();
      message(file ? 'This picture could not be opened. Try a JPEG or PNG.' : 'Artwork unavailable. Choose your own photo or reload.');
    } finally {
      if (file) URL.revokeObjectURL(src);
      if (version === request) choices.forEach(button => button.disabled = false);
    }
  }

  function choose(next) {
    if (key === next && (photo || sample || loading)) return;
    const previous = designs[key];
    key = next;
    const [w, h, , title, note, , , count] = designs[key];
    if (!previous || $('heading').value === previous[3]) $('heading').value = title;
    if (!previous || $('note').value === previous[4]) $('note').value = note;
    choices.forEach(el => el.setAttribute('aria-pressed', el.dataset.design === key));
    $('measure').textContent = w + ' × ' + h + ' in  ·  ' + (w * 25.4).toFixed(1) + ' × ' + (h * 25.4).toFixed(1) + ' mm';
    $('copies').replaceChildren(...Array.from({length: count}, (_, i) => new Option(String(i + 1), String(i + 1))));
    if (key === 'tag') $('copies').value = '9';
    sample = null;
    if (!photo) loadPhoto();
    render();
  }

  // A single PDF page references one JPEG for all copies. Only numeric drawing
  // commands enter the content stream. The user's text is already in the pixels.
  function sheet(jpeg, width, height, paper, count) {
    const [pw, ph] = paper === 'letter' ? [612, 792] : [210 * 72 / 25.4, 297 * 72 / 25.4];
    const rotated = width === 1200 && count === 2;
    const w = (rotated ? height : width) * 72 / ppi;
    const h = (rotated ? width : height) * 72 / ppi;
    const gap = 12;
    const cols = Math.min(count, Math.floor((pw - 36 + gap) / (w + gap)));
    const rows = Math.ceil(count / cols);
    const left = (pw - cols * (w + gap) + gap) / 2;
    const bottom = (ph - rows * (h + gap) + gap) / 2;
    if (!cols || left < 18 || bottom < 18) throw new Error('Paper too small');
    let commands = '0.4 G 0.45 w\n';
    for (let i = 0; i < count; i++) {
      const x = left + (i % cols) * (w + gap), y = bottom + Math.floor(i / cols) * (h + gap);
      const matrix = rotated ? [0,h,-w,0,x+w,y] : [w,0,0,h,x,y];
      commands += 'q ' + matrix.join(' ') + ' cm /Photo Do Q\n';
      for (const dx of [-1,1]) for (const dy of [-1,1]) {
        const a = dx < 0 ? x : x+w, b = dy < 0 ? y : y+h;
        commands += [a+dx,b,'m',a+5*dx,b,'l',a,b+dy,'m',a,b+5*dy,'l S\n'].join(' ');
      }
    }
    const chunks = [], offsets = [];
    let length = 0;
    function write(value) {
      const bytes = typeof value === 'string' ? new TextEncoder().encode(value) : value;
      chunks.push(bytes);
      length += bytes.length;
    }
    function object(body, stream) {
      offsets.push(length);
      write(offsets.length + ' 0 obj\n<< ' + body);
      if (stream) {
        write(' /Length ' + (stream.size || stream.length) + ' >>\nstream\n');
        if (stream instanceof Blob) { chunks.push(stream); length += stream.size; }
        else write(stream);
        write('\nendstream');
      } else write(' >>');
      write('\nendobj\n');
    }
    write('%PDF-1.4\n');
    object('/Type /Catalog /Pages 2 0 R');
    object('/Type /Pages /Kids [3 0 R] /Count 1');
    object('/Type /Page /Parent 2 0 R /MediaBox [0 0 ' + pw + ' ' + ph + '] /Resources << /XObject << /Photo 4 0 R >> >> /Contents 5 0 R');
    object('/Type /XObject /Subtype /Image /Width ' + width + ' /Height ' + height + ' /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode', jpeg);
    object('', commands);
    const xref = length;
    write('xref\n0 6\n0000000000 65535 f \n');
    offsets.forEach(offset => write(String(offset).padStart(10,'0') + ' 00000 n \n'));
    write('trailer\n<< /Size 6 /Root 1 0 R >>\nstartxref\n' + xref + '\n%%EOF\n');
    return new Blob(chunks, {type:'application/pdf'});
  }

  $('pdf').onclick = () => {
    busy = true;
    $('pdf').disabled = true;
    const {width, height} = canvas;
    const paper = $('paper').value, count = +$('copies').value;
    const filename = 'photo-print-' + key + '-' + paper + '.pdf';
    canvas.toBlob(jpeg => {
      busy = false;
      render();
      try {
        if (!jpeg || jpeg.type !== 'image/jpeg') throw new Error('Encoding failed');
        const link = document.createElement('a');
        link.href = URL.createObjectURL(sheet(jpeg, width, height, paper, count));
        link.download = filename;
        link.click();
        setTimeout(() => URL.revokeObjectURL(link.href), 60000);
      } catch { message('Could not create this PDF. Try one copy or reload the page.'); }
    }, 'image/jpeg', 0.96);
  };
  choices.forEach(el => { el.onclick = () => choose(el.dataset.design); });
  $('pick').onclick = () => $('photo').click();
  $('photo').onchange = event => {
    const file = event.target.files[0];
    if (file) loadPhoto(file);
    event.target.value = '';
  };
  $('clear').onclick = () => {
    photo = null;
    $('crop').hidden = $('clear').hidden = true;
    render();
    loadPhoto();
  };
  for (const id of ['heading','note','zoom','x','y']) $(id).oninput = render;
  $('maker').hidden = false;
  const linkedDesign = location.hash.slice(1);
  choose(Object.prototype.hasOwnProperty.call(designs, linkedDesign) ? linkedDesign : 'birthday');
})();
