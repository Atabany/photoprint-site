(function () {
  "use strict";

  // Exact port of iOS PhotoPrint FramedScene.swift, FramedPreviewView.swift & PhotoShape.swift
  const SCENES = {
    shelf: {
      id: "shelf",
      title: "On a shelf",
      src: "assets/framed-shelf.webp",
      widthCM: 65.9,
      centerX: 0.5,
      baseY: 0.8156,
      stands: true,
      hangY: 0.43,
      clearMin: 0.27,
      clearMax: 0.75,
      overflowNote: "Too large for this shelf\u2019s free space. It has more room on the wall."
    },
    wall: {
      id: "wall",
      title: "On the wall",
      src: "assets/framed-wall.webp",
      widthCM: 172.8,
      centerX: 0.5,
      baseY: 0.685,
      stands: false,
      hangY: 0.43,
      clearMin: 0.22,
      clearMax: 0.78,
      overflowNote: "Larger than the wall in this picture, so part of it is hidden."
    }
  };

  const STYLES = {
    black:  { title: "Black",    mouldingCM: 1.8, allowsMat: true,  c0: "rgb(41,41,43)",    c1: "rgb(20,20,23)",    edgeLight: 0.22 },
    white:  { title: "White",    mouldingCM: 1.8, allowsMat: true,  c0: "rgb(252,251,247)", c1: "rgb(230,227,219)", edgeLight: 0.90 },
    oak:    { title: "Oak",      mouldingCM: 1.8, allowsMat: true,  c0: "rgb(214,176,122)", c1: "rgb(184,140,89)",  edgeLight: 0.40 },
    walnut: { title: "Walnut",   mouldingCM: 1.8, allowsMat: true,  c0: "rgb(112,74,48)",   c1: "rgb(77,48,31)",    edgeLight: 0.22 },
    none:   { title: "No frame", mouldingCM: 0.0, allowsMat: false, c0: "transparent",      c1: "transparent",      edgeLight: 0.00 }
  };

  const PRESETS = [
    { label: "4 \u00d7 6 in",     w: 4,    h: 6,    u: "in", shape: "rectangle" },
    { label: "5 \u00d7 7 in",     w: 5,    h: 7,    u: "in", shape: "rectangle" },
    { label: "8 \u00d7 10 in",    w: 8,    h: 10,   u: "in", shape: "rectangle" },
    { label: "11 \u00d7 14 in",   w: 11,   h: 14,   u: "in", shape: "rectangle" },
    { label: "A4 (21 \u00d7 29.7)", w: 21, h: 29.7, u: "cm", shape: "rectangle" },
    { label: "30 \u00d7 40 cm",   w: 30,   h: 40,   u: "cm", shape: "rectangle" },
    { label: "50 \u00d7 70 cm",   w: 50,   h: 70,   u: "cm", shape: "rectangle" },
    { label: "Heart 8 \u00d7 7.5 cm", w: 8, h: 7.5, u: "cm", shape: "heart" }
  ];

  const CANVAS_W = 1024;
  const CANVAS_H = 1280;
  const HANGING_GAP_CM = 14;
  const TOP_MARGIN_CM = 4;

  function toCM(val, unit) {
    if (unit === "in") return val * 2.54;
    if (unit === "mm") return val / 10;
    return val;
  }

  function fromCM(cm, unit) {
    if (unit === "in") return cm / 2.54;
    if (unit === "mm") return cm * 10;
    return cm;
  }

  function fmt(val, unit) {
    const d = unit === "mm" ? 0 : 1;
    const s = Number(val).toFixed(d).replace(/\.0$/, "");
    return s + " " + unit;
  }

  function matWidthCM(wCM, hCM) {
    return Math.min(6, Math.max(2.5, 0.2 * Math.min(wCM, hCM)));
  }

  function computeLayout(wCM, hCM, sceneKey, styleKey, hasMat) {
    const scene = SCENES[sceneKey];
    const style = STYLES[styleKey];
    const scale = CANVAS_W / scene.widthCM;
    const showsMat = hasMat && style.allowsMat;
    const mat = showsMat ? matWidthCM(wCM, hCM) : 0;
    const border = mat + style.mouldingCM;
    const outerW = (wCM + 2 * border) * scale;
    const outerH = (hCM + 2 * border) * scale;
    const base = scene.baseY * CANVAS_H;
    const top = TOP_MARGIN_CM * scale;

    let minY;
    if (scene.stands) {
      minY = base - outerH;
    } else {
      minY = scene.hangY * CANVAS_H - outerH / 2;
      minY = Math.min(minY, base - HANGING_GAP_CM * scale - outerH);
      minY = Math.max(minY, Math.min(top, base - outerH));
    }

    const frameX = scene.centerX * CANVAS_W - outerW / 2;
    const frame = { x: frameX, y: minY, w: outerW, h: outerH };
    const mPx = style.mouldingCM * scale;
    const bPx = border * scale;
    const opening = { x: frame.x + mPx, y: frame.y + mPx, w: frame.w - 2 * mPx, h: frame.h - 2 * mPx };
    const print = { x: frame.x + bPx, y: frame.y + bPx, w: frame.w - 2 * bPx, h: frame.h - 2 * bPx };

    const roomBelow = scene.stands || (frame.y + frame.h) <= base - HANGING_GAP_CM * scale + 0.5;
    const fits =
      frame.x >= scene.clearMin * CANVAS_W - 0.5 &&
      frame.x + frame.w <= scene.clearMax * CANVAS_W + 0.5 &&
      frame.y >= top - 0.5 &&
      roomBelow;

    return {
      scale,
      showsMat,
      matCM: mat,
      outerWCM: wCM + 2 * border,
      outerHCM: hCM + 2 * border,
      frame,
      opening,
      print,
      fits
    };
  }

  function traceShape(ctx, shape, r) {
    ctx.beginPath();
    if (shape === "circle" || shape === "oval") {
      ctx.ellipse(r.x + r.w / 2, r.y + r.h / 2, r.w / 2, r.h / 2, 0, 0, Math.PI * 2);
    } else if (shape === "rounded") {
      const rad = Math.max(0, Math.min(r.w, r.h) * 0.18);
      ctx.roundRect(r.x, r.y, r.w, r.h, rad);
    } else if (shape === "heart") {
      const pt = (x, y) => [r.x + x * r.w, r.y + y * r.h];
      const [nx, ny] = pt(0.5, 0.2);
      ctx.moveTo(nx, ny);
      ctx.bezierCurveTo(...pt(0.535, 0.085), ...pt(0.625, 0), ...pt(0.74, 0));
      ctx.bezierCurveTo(...pt(0.886, 0), ...pt(1, 0.13), ...pt(1, 0.3));
      ctx.bezierCurveTo(...pt(1, 0.54), ...pt(0.72, 0.74), ...pt(0.5, 1));
      ctx.bezierCurveTo(...pt(0.28, 0.74), ...pt(0, 0.54), ...pt(0, 0.3));
      ctx.bezierCurveTo(...pt(0, 0.13), ...pt(0.114, 0), ...pt(0.26, 0));
      ctx.bezierCurveTo(...pt(0.375, 0), ...pt(0.465, 0.085), nx, ny);
      ctx.closePath();
    } else {
      ctx.rect(r.x, r.y, r.w, r.h);
    }
  }

  // Paint a warm editorial coastal-mountain sample artwork onto an offscreen canvas (zero extra image fetch!)
  function createSampleArtwork() {
    const c = document.createElement("canvas");
    c.width = 900;
    c.height = 1200;
    const g = c.getContext("2d");

    const sky = g.createLinearGradient(0, 0, 0, 760);
    sky.addColorStop(0, "#d7e6f0");
    sky.addColorStop(0.55, "#f3e6d6");
    sky.addColorStop(1, "#f6cba8");
    g.fillStyle = sky;
    g.fillRect(0, 0, 900, 1200);

    // Soft sun
    const sun = g.createRadialGradient(620, 320, 20, 620, 320, 170);
    sun.addColorStop(0, "rgba(255,248,225,0.95)");
    sun.addColorStop(0.5, "rgba(255,222,170,0.45)");
    sun.addColorStop(1, "rgba(255,222,170,0)");
    g.fillStyle = sun;
    g.fillRect(420, 120, 400, 400);

    // Distant ridge
    g.fillStyle = "#8ca1b0";
    g.beginPath();
    g.moveTo(0, 680);
    g.quadraticCurveTo(220, 510, 470, 600);
    g.quadraticCurveTo(700, 670, 900, 540);
    g.lineTo(900, 1200);
    g.lineTo(0, 1200);
    g.closePath();
    g.fill();

    // Mid terracotta hills
    g.fillStyle = "#5f7476";
    g.beginPath();
    g.moveTo(0, 770);
    g.quadraticCurveTo(290, 630, 560, 740);
    g.quadraticCurveTo(760, 810, 900, 700);
    g.lineTo(900, 1200);
    g.lineTo(0, 1200);
    g.closePath();
    g.fill();

    // Foreground warm earth / olive slope
    const fg = g.createLinearGradient(0, 820, 0, 1200);
    fg.addColorStop(0, "#3d5549");
    fg.addColorStop(1, "#25362e");
    g.fillStyle = fg;
    g.beginPath();
    g.moveTo(0, 910);
    g.quadraticCurveTo(380, 800, 900, 890);
    g.lineTo(900, 1200);
    g.lineTo(0, 1200);
    g.closePath();
    g.fill();

    // Subtle cypress silhouettes
    g.fillStyle = "#1c2b24";
    const trees = [[165, 865, 22, 130], [215, 880, 16, 95], [730, 860, 20, 125], [775, 875, 15, 92]];
    for (const [tx, ty, tw, th] of trees) {
      g.beginPath();
      g.ellipse(tx, ty - th / 2, tw / 2, th / 2, 0, 0, Math.PI * 2);
      g.fill();
    }

    return c;
  }

  function drawImageFitted(ctx, img, r, fitMode) {
    const iw = img.naturalWidth || img.width;
    const ih = img.naturalHeight || img.height;
    if (!iw || !ih) return;
    if (fitMode === "fit") {
      ctx.fillStyle = "#ffffff";
      ctx.fillRect(r.x, r.y, r.w, r.h);
      const s = Math.min(r.w / iw, r.h / ih);
      const dw = iw * s;
      const dh = ih * s;
      ctx.drawImage(img, r.x + (r.w - dw) / 2, r.y + (r.h - dh) / 2, dw, dh);
    } else {
      const s = Math.max(r.w / iw, r.h / ih);
      const sw = r.w / s;
      const sh = r.h / s;
      const sx = (iw - sw) / 2;
      const sy = (ih - sh) / 2;
      ctx.drawImage(img, sx, sy, sw, sh, r.x, r.y, r.w, r.h);
    }
  }

  function init() {
    const root = document.getElementById("framed-tool");
    if (!root) return;

    const canvas = document.getElementById("ft-canvas");
    const ctx = canvas.getContext("2d");
    const roomNoteEl = document.getElementById("ft-room-note");
    const captionEl = document.getElementById("ft-caption");
    const headlineEl = document.getElementById("ft-headline");
    const ppiEl = document.getElementById("ft-ppi");
    const wInput = document.getElementById("ft-w");
    const hInput = document.getElementById("ft-h");
    const unitSel = document.getElementById("ft-unit");
    const matToggle = document.getElementById("ft-mat");
    const fileInput = document.getElementById("ft-file");
    const dropzone = document.getElementById("ft-drop");
    const fileStatus = document.getElementById("ft-file-status");
    const sampleBtn = document.getElementById("ft-sample-btn");
    const swapBtn = document.getElementById("ft-swap");
    const downloadBtn = document.getElementById("ft-download");
    const fitSel = document.getElementById("ft-fit");

    const sampleCanvas = createSampleArtwork();
    const roomImages = { shelf: new Image(), wall: new Image() };

    const state = {
      w: 5,
      h: 7,
      unit: "in",
      scene: "shelf",
      style: "black",
      shape: "rectangle",
      hasMat: true,
      fitMode: "fill",
      userImage: null,
      userName: "",
      userW: 0,
      userH: 0
    };

    function render() {
      let wCM = toCM(Math.max(1, Number(state.w) || 1), state.unit);
      let hCM = toCM(Math.max(1, Number(state.h) || 1), state.unit);
      if (state.shape === "circle") {
        const side = Math.min(wCM, hCM);
        wCM = side;
        hCM = side;
      }

      const layout = computeLayout(wCM, hCM, state.scene, state.style, state.hasMat);
      const scene = SCENES[state.scene];
      const style = STYLES[state.style];
      const cm = layout.scale;

      ctx.clearRect(0, 0, CANVAS_W, CANVAS_H);
      const bg = roomImages[state.scene];
      if (bg && bg.complete && bg.naturalWidth > 0) {
        ctx.drawImage(bg, 0, 0, CANVAS_W, CANVAS_H);
      } else {
        ctx.fillStyle = "#ece6dc";
        ctx.fillRect(0, 0, CANVAS_W, CANVAS_H);
      }

      // 1. Shelf contact shadow
      if (scene.stands) {
        ctx.save();
        ctx.fillStyle = "rgba(0,0,0,0.22)";
        ctx.filter = "blur(" + Math.max(1.5, 0.35 * cm).toFixed(1) + "px)";
        ctx.beginPath();
        ctx.ellipse(
          layout.frame.x + layout.frame.w / 2 + 0.3 * cm,
          layout.frame.y + layout.frame.h,
          layout.frame.w * 0.52,
          Math.max(2, 0.45 * cm),
          0, 0, Math.PI * 2
        );
        ctx.fill();
        ctx.restore();
      }

      const photoImg = state.userImage || sampleCanvas;

      if (state.style === "none") {
        // Bare print with realistic shadow
        ctx.save();
        ctx.shadowColor = "rgba(0,0,0,0.28)";
        ctx.shadowBlur = Math.max(2, 0.7 * cm);
        ctx.shadowOffsetX = 0.15 * cm;
        ctx.shadowOffsetY = 0.25 * cm;
        traceShape(ctx, state.shape, layout.print);
        ctx.fillStyle = "#ffffff";
        ctx.fill();
        ctx.restore();

        ctx.save();
        traceShape(ctx, state.shape, layout.print);
        ctx.clip();
        drawImageFitted(ctx, photoImg, layout.print, state.fitMode);
        ctx.restore();
      } else {
        // 2. Outer wood moulding with drop shadow
        ctx.save();
        ctx.shadowColor = "rgba(0,0,0,0.32)";
        ctx.shadowBlur = Math.max(3, 1.4 * cm);
        ctx.shadowOffsetX = 0.35 * cm;
        ctx.shadowOffsetY = 0.55 * cm;
        const woodGrad = ctx.createLinearGradient(
          layout.frame.x, layout.frame.y,
          layout.frame.x + layout.frame.w, layout.frame.y + layout.frame.h
        );
        woodGrad.addColorStop(0, style.c0);
        woodGrad.addColorStop(1, style.c1);
        ctx.fillStyle = woodGrad;
        ctx.fillRect(layout.frame.x, layout.frame.y, layout.frame.w, layout.frame.h);
        ctx.restore();

        // Lit top-left / shaded bottom-right outer bevel
        ctx.save();
        const bevelW = Math.max(1, 0.16 * cm);
        const edgeGrad = ctx.createLinearGradient(
          layout.frame.x, layout.frame.y,
          layout.frame.x + layout.frame.w, layout.frame.y + layout.frame.h
        );
        edgeGrad.addColorStop(0, "rgba(255,255,255," + style.edgeLight + ")");
        edgeGrad.addColorStop(1, "rgba(0,0,0,0.22)");
        ctx.strokeStyle = edgeGrad;
        ctx.lineWidth = bevelW;
        ctx.strokeRect(
          layout.frame.x + bevelW / 2,
          layout.frame.y + bevelW / 2,
          layout.frame.w - bevelW,
          layout.frame.h - bevelW
        );
        ctx.restore();

        // 3. Mat / inner card + inner wood shadow
        ctx.save();
        ctx.beginPath();
        ctx.rect(layout.opening.x, layout.opening.y, layout.opening.w, layout.opening.h);
        ctx.clip();
        ctx.fillStyle = layout.showsMat ? "rgb(249,247,242)" : "#ffffff";
        ctx.fillRect(layout.opening.x, layout.opening.y, layout.opening.w, layout.opening.h);

        // Inner wood shadow around opening
        ctx.strokeStyle = "rgba(0,0,0,0.28)";
        ctx.lineWidth = Math.max(1.5, 0.32 * cm);
        ctx.filter = "blur(" + Math.max(1, 0.18 * cm).toFixed(1) + "px)";
        ctx.strokeRect(layout.opening.x, layout.opening.y, layout.opening.w, layout.opening.h);
        ctx.restore();

        // 4. Print inside frame (or shaped cutout mounted on the card)
        if (state.shape !== "rectangle") {
          ctx.save();
          ctx.shadowColor = "rgba(0,0,0,0.22)";
          ctx.shadowBlur = Math.max(1, 0.12 * cm);
          ctx.shadowOffsetX = 0;
          ctx.shadowOffsetY = Math.max(1, 0.08 * cm);
          traceShape(ctx, state.shape, layout.print);
          ctx.fillStyle = "#ffffff";
          ctx.fill();
          ctx.restore();
        }

        ctx.save();
        traceShape(ctx, state.shape, layout.print);
        ctx.clip();
        drawImageFitted(ctx, photoImg, layout.print, state.fitMode);
        ctx.restore();

        // Rectangular mat bevel edge
        if (layout.showsMat && state.shape === "rectangle") {
          ctx.save();
          ctx.strokeStyle = "rgba(255,255,255,0.92)";
          ctx.lineWidth = Math.max(1, 0.1 * cm);
          ctx.strokeRect(layout.print.x, layout.print.y, layout.print.w, layout.print.h);
          ctx.strokeStyle = "rgba(0,0,0,0.14)";
          ctx.lineWidth = 1;
          ctx.strokeRect(layout.print.x, layout.print.y, layout.print.w, layout.print.h);
          ctx.restore();
        }

        // 5. Subtle daylight sheen across glass
        ctx.save();
        const sheen = ctx.createLinearGradient(
          layout.opening.x, layout.opening.y,
          layout.opening.x + layout.opening.w, layout.opening.y + layout.opening.h
        );
        sheen.addColorStop(0, "rgba(255,255,255,0.16)");
        sheen.addColorStop(0.5, "rgba(255,255,255,0.02)");
        sheen.addColorStop(1, "rgba(255,255,255,0)");
        ctx.fillStyle = sheen;
        ctx.fillRect(layout.opening.x, layout.opening.y, layout.opening.w, layout.opening.h);
        ctx.restore();
      }

      // Update UI text readouts
      const displayW = fromCM(wCM, state.unit);
      const displayH = fromCM(hCM, state.unit);
      const shapeNoun =
        state.shape === "rectangle"
          ? fmt(displayW, state.unit) + " \u00d7 " + fmt(displayH, state.unit) + " print"
          : state.shape === "circle"
            ? fmt(displayW, state.unit) + " circle"
            : fmt(displayW, state.unit) + " \u00d7 " + fmt(displayH, state.unit) + " " + state.shape;
      headlineEl.textContent = shapeNoun;

      if (state.style === "none") {
        captionEl.textContent =
          state.shape === "rectangle"
            ? "No frame: the print as it comes out of the printer."
            : "No frame: the photo as you cut it out.";
      } else {
        const ow = fmt(fromCM(layout.outerWCM, state.unit), state.unit);
        const oh = fmt(fromCM(layout.outerHCM, state.unit), state.unit);
        const otherUnit = state.unit === "in" ? "cm" : "in";
        const altW = fmt(fromCM(layout.outerWCM, otherUnit), otherUnit);
        const altH = fmt(fromCM(layout.outerHCM, otherUnit), otherUnit);
        const matStr = fmt(fromCM(layout.matCM, state.unit), state.unit);
        captionEl.textContent = layout.showsMat
          ? style.title + " frame with a " + matStr + " mat \u2014 about " + ow + " \u00d7 " + oh + " (" + altW + " \u00d7 " + altH + ") overall."
          : style.title + " frame \u2014 about " + ow + " \u00d7 " + oh + " (" + altW + " \u00d7 " + altH + ") overall.";
      }

      if (!layout.fits) {
        roomNoteEl.textContent = scene.overflowNote;
        roomNoteEl.hidden = false;
      } else {
        roomNoteEl.hidden = true;
      }

      matToggle.disabled = !style.allowsMat;
      matToggle.parentElement.style.opacity = style.allowsMat ? "1" : "0.5";

      // Print quality PPI readout when user uploads a photo
      if (state.userImage && state.userW > 0 && state.userH > 0) {
        const wIn = wCM / 2.54;
        const hIn = hCM / 2.54;
        let effW = state.userW, effH = state.userH;
        if (state.fitMode === "fill") {
          const targetAR = wIn / hIn;
          const imgAR = state.userW / state.userH;
          if (imgAR > targetAR) effW = state.userH * targetAR;
          else effH = state.userW / targetAR;
        }
        const ppi = Math.round(Math.min(effW / wIn, effH / hIn));
        const tier = ppi >= 300 ? "Excellent" : ppi >= 200 ? "Good" : ppi >= 150 ? "Fair" : "Low";
        ppiEl.innerHTML =
          "<strong>Your photo at this size:</strong> " +
          state.userW + " \u00d7 " + state.userH + " px \u2192 <strong>" + ppi + " PPI (" + tier + ")</strong>";
        ppiEl.hidden = false;
      } else {
        ppiEl.hidden = true;
      }
    }

    function autoSuggestRoom() {
      let wCM = toCM(Math.max(1, Number(state.w) || 1), state.unit);
      let hCM = toCM(Math.max(1, Number(state.h) || 1), state.unit);
      if (state.shape === "circle") { wCM = hCM = Math.min(wCM, hCM); }
      const shelfFit = computeLayout(wCM, hCM, "shelf", state.style, state.hasMat).fits;
      state.scene = shelfFit ? "shelf" : "wall";
      syncButtons();
    }

    function syncButtons() {
      root.querySelectorAll("[data-scene]").forEach((b) => {
        b.setAttribute("aria-pressed", String(b.dataset.scene === state.scene));
      });
      root.querySelectorAll("[data-style]").forEach((b) => {
        b.setAttribute("aria-pressed", String(b.dataset.style === state.style));
      });
      root.querySelectorAll("[data-shape]").forEach((b) => {
        b.setAttribute("aria-pressed", String(b.dataset.shape === state.shape));
      });
      wInput.value = state.w;
      hInput.value = state.h;
      unitSel.value = state.unit;
      matToggle.checked = state.hasMat;
      fitSel.value = state.fitMode;
    }

    // Wire preset chips
    const presetWrap = document.getElementById("ft-presets");
    PRESETS.forEach((p) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "ft-chip";
      btn.textContent = p.label;
      btn.addEventListener("click", () => {
        state.w = p.w;
        state.h = p.h;
        state.unit = p.u;
        state.shape = p.shape;
        autoSuggestRoom();
        syncButtons();
        render();
      });
      presetWrap.appendChild(btn);
    });

    root.querySelectorAll("[data-scene]").forEach((btn) => {
      btn.addEventListener("click", () => {
        state.scene = btn.dataset.scene;
        syncButtons();
        render();
      });
    });

    root.querySelectorAll("[data-style]").forEach((btn) => {
      btn.addEventListener("click", () => {
        state.style = btn.dataset.style;
        syncButtons();
        render();
      });
    });

    root.querySelectorAll("[data-shape]").forEach((btn) => {
      btn.addEventListener("click", () => {
        state.shape = btn.dataset.shape;
        if (state.shape === "circle") {
          const s = Math.min(Number(state.w) || 5, Number(state.h) || 5);
          state.w = s;
          state.h = s;
        }
        syncButtons();
        render();
      });
    });

    wInput.addEventListener("input", () => {
      state.w = parseFloat(wInput.value) || 0;
      if (state.shape === "circle") { state.h = state.w; hInput.value = state.h; }
      render();
    });

    hInput.addEventListener("input", () => {
      state.h = parseFloat(hInput.value) || 0;
      if (state.shape === "circle") { state.w = state.h; wInput.value = state.w; }
      render();
    });

    unitSel.addEventListener("change", () => {
      const prevW = toCM(Number(state.w) || 5, state.unit);
      const prevH = toCM(Number(state.h) || 7, state.unit);
      state.unit = unitSel.value;
      const d = state.unit === "mm" ? 0 : 1;
      state.w = Number(fromCM(prevW, state.unit).toFixed(d));
      state.h = Number(fromCM(prevH, state.unit).toFixed(d));
      syncButtons();
      render();
    });

    swapBtn.addEventListener("click", () => {
      const tmp = state.w;
      state.w = state.h;
      state.h = tmp;
      syncButtons();
      render();
    });

    matToggle.addEventListener("change", () => {
      state.hasMat = matToggle.checked;
      render();
    });

    fitSel.addEventListener("change", () => {
      state.fitMode = fitSel.value;
      render();
    });

    function loadFile(file) {
      if (!file || !file.type.startsWith("image/")) return;
      const reader = new FileReader();
      reader.onload = (ev) => {
        const img = new Image();
        img.onload = () => {
          state.userImage = img;
          state.userName = file.name;
          state.userW = img.naturalWidth;
          state.userH = img.naturalHeight;
          fileStatus.textContent = "Loaded locally: " + file.name + " (" + img.naturalWidth + " \u00d7 " + img.naturalHeight + " px \u2014 never uploaded)";
          sampleBtn.hidden = false;
          render();
        };
        img.src = ev.target.result;
      };
      reader.readAsDataURL(file);
    }

    fileInput.addEventListener("change", (e) => {
      if (e.target.files && e.target.files[0]) loadFile(e.target.files[0]);
    });

    dropzone.addEventListener("dragover", (e) => {
      e.preventDefault();
      dropzone.classList.add("is-drag");
    });
    dropzone.addEventListener("dragleave", () => dropzone.classList.remove("is-drag"));
    dropzone.addEventListener("drop", (e) => {
      e.preventDefault();
      dropzone.classList.remove("is-drag");
      if (e.dataTransfer.files && e.dataTransfer.files[0]) loadFile(e.dataTransfer.files[0]);
    });

    sampleBtn.addEventListener("click", () => {
      state.userImage = null;
      state.userName = "";
      state.userW = 0;
      state.userH = 0;
      fileInput.value = "";
      fileStatus.textContent = "Showing sample landscape \u2014 pick any photo from your device (stays 100% local).";
      sampleBtn.hidden = true;
      render();
    });

    downloadBtn.addEventListener("click", () => {
      const link = document.createElement("a");
      link.download = "photo-print-framed-" + state.scene + "-" + state.style + ".png";
      link.href = canvas.toDataURL("image/png");
      link.click();
    });

    // Load room images and draw immediately once loaded
    for (const key of ["shelf", "wall"]) {
      roomImages[key].onload = render;
      roomImages[key].src = SCENES[key].src;
    }

    syncButtons();
    render();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
