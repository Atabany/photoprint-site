// Run from the site root after changing print-math.js. These examples work without JavaScript.
// The three sample photos are the app's 1.1 marketing shots, compressed for small screens.
import {readFileSync, writeFileSync} from 'node:fs';
import assert from 'node:assert/strict';
import M from '../assets/print-math.js';

const guides = {
  'print-4x6-photo-exact-size-iphone': ['Choose paper for 4 × 6 prints', [
    ['US Letter', 'usLetter', 4, 6, 0, 3, 'Set the margin to ¼ in and spacing to zero. Two prints sit side by side and the third turns sideways.'],
    ['A4', 'a4', 4, 6, 3, 2, 'Use ¼ in margins and a 3 mm gap. Cut along the guides after printing at 100%.'],
    ['4 × 6 in', 'photo4x6', 4, 6, 0, 1, 'Choose borderless printing with zero margin, or save a 4 × 6 JPEG for a photo lab.']
  ]],
  'print-multiple-photos-on-one-page': ['Choose a photo size for A4', [
    ['3½ × 5 in', 'a4', 3.5, 5, 3, 4, 'Choose Custom and enter 3.5 × 5 in. Add four different photos or set Copies to 4.'],
    ['4 × 6 in', 'a4', 4, 6, 3, 2, 'Allow the photos to turn sideways. For three prints, switch to US Letter and set spacing to zero.'],
    ['2 × 3 in', 'a4', 2, 3, 3, 10, 'Select Wallet. Keep the 3 mm gap for trimming or set it to zero to fit 11 prints.']
  ]],
  'print-wallet-photos-iphone': ['Choose paper for 2 × 3 wallets', [
    ['4 × 6 in', 'photo4x6', 2, 3, 0, 4, 'Set margin and spacing to zero. Order one 4 × 6 print and cut it in half both ways.'],
    ['US Letter', 'usLetter', 2, 3, 0, 13, 'Turn the paper to landscape. Use ¼ in margins and no gap. Portrait fits 12.'],
    ['A4', 'a4', 2, 3, 3, 10, 'Use ¼ in margins and 3 mm gaps for trimming. Set spacing to zero to fit 11 prints.']
  ]]
};

function example([, key, width, height, gap, count, tip], i) {
  const paper = M.PAPERS[key];
  const page = key === 'usLetter' && width === 2 ? {w: paper.h, h: paper.w} : paper;
  const {cells} = M.fillSheet({page, w: width * M.PT_PER_IN, h: height * M.PT_PER_IN,
    margin: paper.borderless ? 0 : M.DEFAULT_MARGIN, spacing: gap * M.PT_PER_MM,
    rotates: true, centers: false});
  assert.equal(cells.length, count, 'Check the guide copy against the current layout');
  const photos = cells.map(({x,y,w,h}, n) => {
    const sample = ['flowers', 'cove', 'lake'][(n + i) % 3];
    return `<image x="${x}" y="${y}" width="${w}" height="${h}" href="assets/sample-${sample}.jpg" preserveAspectRatio="xMidYMid slice"/>`;
  }).join('');
  return `<div class="sheet-option option-${i}">
    <svg aria-hidden="true" viewBox="0 0 ${page.w} ${page.h}">${photos}</svg>
    <div><strong>${count} ${count === 1 ? 'print' : 'prints'} on ${paper.name}</strong>${tip}</div>
  </div>`;
}

for (const [slug, [label, options]] of Object.entries(guides)) {
  const choices = options.map(([text], i) =>
    `<input type="radio" name="sheet" id="sheet-${i}"${i === 0 ? ' checked' : ''}><label for="sheet-${i}">${text}</label>`);
  const section = `<!--sheet-example-->
<fieldset class="sheet-example" id="sheet-preview">
  <legend>${label}</legend>
  ${choices.join('\n  ')}
  ${options.map(example).join('\n  ')}
</fieldset>
<!--/sheet-example-->`;
  const file = slug + '.html';
  const page = readFileSync(file, 'utf8');
  const marker = /<!--sheet-example-->[\s\S]*?<!--\/sheet-example-->/;
  assert(marker.test(page), 'Missing sheet example marker in ' + file);
  writeFileSync(file, page.replace(marker, section));
}
