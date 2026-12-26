/* 字潮 ZICHAO 2027 · 参考实现
 * 零依赖：只读取 window.ZICHAO_CONTENT（由 input/content.json 生成）。
 * 三个版式均由 HTML / CSS / SVG 绘制；MOSS 参考图只在 overlay 开关打开时显示。
 */
(function () {
  "use strict";

  const DATA = window.ZICHAO_CONTENT;
  if (!DATA || !Array.isArray(DATA.themes)) {
    throw new Error("content.js is missing or malformed; run reference/tools/sync_content.py");
  }
  const canvas = DATA.task?.canvas || { width: 1024, height: 1280 };
  const params = new URLSearchParams(location.search);
  const exportMode = params.get("export") === "1";
  const printMode = params.get("print") === "1";
  const initialTheme = DATA.themes.some((t) => t.id === params.get("theme")) ? params.get("theme") : "main";

  const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

  const gridPaths = {
    main: {
      major: [
        "M33 0V1280", "M511 0V1280", "M827 0V1280", "M991 0V1280",
        "M0 33H1024", "M0 86H1024", "M0 164H1024", "M0 304H1024", "M0 399H1024", "M0 528H1024",
        "M0 909H1024", "M0 1140H1024", "M0 1180H1024", "M0 1244H1024",
      ],
      minor: [
        "M128 0V1280", "M256 0V1280", "M384 0V1280", "M640 0V1280", "M768 0V1280", "M896 0V1280",
        "M0 128H1024", "M0 256H1024", "M0 384H1024", "M0 640H1024", "M0 768H1024", "M0 896H1024", "M0 1024H1024", "M0 1152H1024",
      ],
    },
    night: {
      major: [
        "M33 0V1280", "M255 0V1280", "M511 0V1280", "M768 0V1280", "M991 0V1280",
        "M0 56H1024", "M0 545H1024", "M0 650H1024", "M0 757H1024", "M0 833H1024", "M0 969H1024", "M0 1024H1024", "M0 1199H1024",
      ],
      minor: [
        "M128 0V1280", "M384 0V1280", "M640 0V1280", "M896 0V1280",
        "M0 304H1024", "M0 399H1024", "M0 640H1024", "M0 896H1024", "M0 1088H1024", "M0 1152H1024",
      ],
    },
    workshop: {
      major: [
        "M64 0V1280", "M192 0V1280", "M320 0V1280", "M448 0V1280", "M576 0V1280", "M704 0V1280", "M832 0V1280", "M960 0V1280",
        "M0 701H1024", "M0 773H1024", "M0 841H1024", "M0 921H1024", "M0 1088H1024", "M0 1162H1024", "M0 1253H1024",
      ],
      minor: [
        "M0 64H1024", "M0 192H1024", "M0 320H1024", "M0 448H1024", "M0 576H1024",
      ],
    },
    forum: {
      major: [
        "M33 0V1280", "M511 0V1280", "M827 0V1280", "M991 0V1280",
        "M0 33H1024", "M0 86H1024", "M0 164H1024", "M0 304H1024", "M0 399H1024", "M0 528H1024",
        "M0 909H1024", "M0 1140H1024", "M0 1180H1024", "M0 1244H1024",
      ],
      minor: [
        "M128 0V1280", "M256 0V1280", "M384 0V1280", "M640 0V1280", "M768 0V1280", "M896 0V1280",
        "M0 128H1024", "M0 256H1024", "M0 384H1024", "M0 640H1024", "M0 768H1024", "M0 896H1024", "M0 1024H1024", "M0 1152H1024",
      ],
    },
  };

  function grid(themeId) {
    const p = gridPaths[themeId] || gridPaths.main;
    return `<svg class="grid" viewBox="0 0 1024 1280" preserveAspectRatio="none" aria-hidden="true">
      <path class="g-major" d="${p.major.join(" ")}"/>
      <path class="g-minor" d="${p.minor.join(" ")}"/>
    </svg>`;
  }

  function overlayImg(themeId) {
    return `<img class="overlay-ref" data-role="overlay" src="../input/reference/poster-${themeId}.png" alt="" aria-hidden="true">`;
  }

  function mainLayout(t, withOverlay, themeId = "main") {
    return `${grid(themeId)}
      <div class="grain" aria-hidden="true"></div>
      <div class="main-title" data-role="title"><span class="m-zi">${esc(t.title[0] || "")}</span><span class="m-chao">${esc(t.title.slice(1) || "")}</span></div>
      <div class="main-dates" data-role="dates">${esc(t.dates)}</div>
      <div class="main-venue" data-role="venue">${esc(t.venue)}</div>
      <div class="main-footer main-footer--left" data-role="footer-left"><span>${esc(t.footerLeft[0])}</span><span>${esc(t.footerLeft[1])}</span></div>
      <div class="main-footer main-footer--right" data-role="footer-right"><span>${esc(t.footerRight[0])}</span><span>${esc(t.footerRight[1])}</span></div>
      ${withOverlay ? overlayImg(themeId) : ""}`;
  }

  function nightArt() {
    return `<svg class="night-art" viewBox="0 0 1024 1280" preserveAspectRatio="none" aria-hidden="true">
      <defs>
        <linearGradient id="nightGradCream" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0" stop-color="#F0E8C8"/><stop offset="1" stop-color="#CFE9D4"/>
        </linearGradient>
        <linearGradient id="nightGradGreen" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0" stop-color="#00F8B8"/><stop offset="1" stop-color="#9BE8D2"/>
        </linearGradient>
      </defs>
      <polygon class="grad-cream" points="520,760 820,758 838,826 540,828"/>
      <path class="grad-cream" d="M548 905 C570 850 630 825 660 836 C650 895 600 950 566 958 C558 945 550 925 548 905 Z"/>
      <path class="green" d="M566 958 C585 930 610 900 648 870 C640 905 612 940 574 960 Z" opacity=".85"/>
      <path class="grad-cream" d="M258 950 C300 925 360 900 430 892 C470 888 500 895 508 910 C460 935 380 952 300 958 Z"/>
      <polygon class="cream" points="84,1042 360,1038 366,1118 92,1122"/>
      <polygon class="grad-green" points="84,1042 180,1040 172,1121 92,1122" opacity=".8"/>
      <circle class="grad-cream" cx="632" cy="1032" r="58"/>
      <circle class="green" cx="632" cy="1032" r="58" opacity=".16"/>
      <path class="line" d="M90 1080 C240 970 430 920 600 865 C720 830 820 800 900 760"/>
      <path class="line-thin" d="M70 1160 C300 1050 480 1000 720 930 C820 900 900 880 960 870"/>
      <path class="line-thin" d="M430 960 C500 1010 560 1070 560 1170"/>
      <path class="line" d="M500 760 C600 790 680 840 760 900"/>
    </svg>`;
  }

  function nightLayout(t, withOverlay) {
    return `${grid("night")}
      ${nightArt()}
      <div class="grain" aria-hidden="true"></div>
      <div class="night-title" data-role="title"><span class="n-zi">${esc(t.title[0] || "")}</span><span class="n-chao">${esc(t.title.slice(1) || "")}</span></div>
      <div class="night-latin" data-role="latin">${esc(t.latin)}</div>
      <div class="night-dates" data-role="dates">${esc(t.dates)}</div>
      <div class="night-venue" data-role="venue">${esc(t.venue)}</div>
      ${withOverlay ? overlayImg("night") : ""}`;
  }

  function workshopIcon() {
    return `<svg viewBox="0 0 52 52" aria-hidden="true">
      <rect x="2" y="2" width="48" height="48" fill="none" stroke="currentColor" stroke-width="1.4"/>
      <path d="M14 2V50M26 2V50M38 2V50M2 14H50M2 26H50M2 38H50" fill="none" stroke="currentColor" stroke-width="1.1"/>
    </svg>`;
  }

  function workshopLayout(t, withOverlay) {
    return `${grid("workshop")}
      <div class="grain" aria-hidden="true"></div>
      <div class="workshop-title" data-role="title"><span class="w-zi">${esc(t.title[0] || "")}</span><span class="w-chao">${esc(t.title.slice(1) || "")}</span></div>
      <div class="workshop-band">
        <div class="workshop-latin" data-role="latin">${esc(t.latin)}</div>
        <div class="workshop-sub" data-role="subtitle">${esc(t.subtitle)}</div>
      </div>
      <div class="workshop-footer">
        <div class="w-fleft">
          <div class="w-label">${esc(t.scheduleLabel)}</div>
          <div class="w-schedule"><span data-role="schedule">${esc(t.schedule)}</span><span class="w-note">${esc(t.scheduleNote)}</span></div>
        </div>
        <div class="w-icon">${workshopIcon()}</div>
        <div class="w-fright">
          <div class="w-label">${esc(t.venueLabel)}</div>
          <div class="w-venue" data-role="venue">${esc(t.venue)}</div>
        </div>
      </div>
      ${withOverlay ? overlayImg("workshop") : ""}`;
  }

  function layoutFor(t, withOverlay = true) {
    if (t.layout === "night") return nightLayout(t, withOverlay);
    if (t.layout === "workshop") return workshopLayout(t, withOverlay);
    if (t.layout === "forum") return mainLayout(t, withOverlay, "forum");
    return mainLayout(t, withOverlay, "main");
  }

  const themeById = (id) => DATA.themes.find((t) => t.id === id) || DATA.themes[0];
  const $ = (sel) => document.querySelector(sel);
  const poster = $("#poster");
  const tabs = Array.from(document.querySelectorAll(".theme-tab"));
  const overlayToggle = $("#overlayToggle");
  const gridToggle = $("#gridToggle");
  let currentTheme = initialTheme;

  function updateTabs() {
    tabs.forEach((b) => {
      const active = b.dataset.theme === currentTheme;
      b.classList.toggle("is-active", active);
      b.setAttribute("aria-selected", active ? "true" : "false");
    });
  }

  function render() {
    const t = themeById(currentTheme);
    poster.dataset.theme = t.id;
    poster.innerHTML = layoutFor(t, true);
    updateTabs();
  }

  function setTheme(id, push = true) {
    if (!DATA.themes.some((t) => t.id === id)) return;
    currentTheme = id;
    render();
    if (push && !exportMode && !printMode) {
      const url = new URL(location.href);
      url.searchParams.set("theme", id);
      history.replaceState(null, "", url);
    }
  }

  function setOverlay(on) {
    poster.classList.toggle("show-overlay", !!on);
    if (overlayToggle) overlayToggle.setAttribute("aria-pressed", on ? "true" : "false");
  }
  function setGrid(on) {
    poster.classList.toggle("hide-grid", !on);
    if (gridToggle) gridToggle.setAttribute("aria-pressed", on ? "true" : "false");
  }

  function fitStage() {
    if (exportMode || printMode) return;
    const topbar = document.querySelector(".topbar");
    const hint = document.querySelector(".hint");
    const availW = Math.max(320, window.innerWidth - 48);
    const availH = Math.max(320, window.innerHeight - (topbar ? topbar.offsetHeight : 0) - (hint ? hint.offsetHeight : 0) - 42);
    const scale = Math.min(availW / canvas.width, availH / canvas.height, 1);
    const stage = $("#stage");
    const wrap = $("#stageWrap");
    stage.style.transform = `scale(${scale})`;
    wrap.style.width = `${canvas.width * scale}px`;
    wrap.style.height = `${canvas.height * scale}px`;
  }

  function cropMarks(ink) {
    return `<svg class="crop-marks" viewBox="0 0 246 306" aria-hidden="true">
      <g stroke="${ink}" stroke-width="0.25" fill="none">
        <path d="M0 3H3M3 0V3M246 3H243M243 0V3M0 303H3M3 306V303M246 303H243M243 306V303"/>
      </g>
      <g class="reg-mark" stroke="${ink}" stroke-width="0.22" fill="none">
        <path d="M123 0.3V2.1M122.1 1.2H123.9M123 303.9V305.7M122.1 304.8H123.9M0.3 153V154.8M1.2 153.9H2.1M243.9 153V154.8M243.9 153.9H244.8"/>
        <circle cx="123" cy="1.2" r="0.55"/><circle cx="123" cy="304.8" r="0.55"/>
        <circle cx="1.2" cy="153.9" r="0.55"/><circle cx="244.8" cy="153.9" r="0.55"/>
      </g>
    </svg>`;
  }

  function inkBar(t) {
    return `<div class="ink-bar" aria-hidden="true">
      <span class="swatch" style="background:${esc(t.paper)}" title="paper"></span>
      <span class="swatch" style="background:${esc(t.ink)}" title="ink"></span>
      <span class="swatch" style="background:${esc(t.accent)}" title="accent"></span>
      <span class="overprint" style="background:${esc(t.accent)};color:${esc(t.ink)}">OP</span>
    </div>`;
  }

  function renderPrint() {
    const root = $("#printRoot");
    root.innerHTML = DATA.themes.map((t) => {
      return `<section class="print-page" data-theme="${esc(t.id)}" style="--paper:${esc(t.paper)};--ink:${esc(t.ink)};background:${esc(t.paper)}">
        <div class="poster" data-theme="${esc(t.id)}">${layoutFor(t, false)}</div>
        ${cropMarks(t.ink)}
        ${inkBar(t)}
      </section>`;
    }).join("");
    root.setAttribute("aria-hidden", "false");
  }

  // Apply URL-driven state before the first paint.
  if (exportMode) document.body.classList.add("export-mode");
  if (printMode) document.body.classList.add("print-mode");
  document.documentElement.dataset.ready = "false";

  tabs.forEach((b) => b.addEventListener("click", () => setTheme(b.dataset.theme)));
  overlayToggle?.addEventListener("click", () => setOverlay(!poster.classList.contains("show-overlay")));
  gridToggle?.addEventListener("click", () => setGrid(poster.classList.contains("hide-grid")));
  window.addEventListener("resize", fitStage);
  window.addEventListener("keydown", (e) => {
    if (e.target && /INPUT|TEXTAREA|SELECT/.test(e.target.tagName)) return;
    if (e.key === "1") setTheme("main");
    if (e.key === "2") setTheme("night");
    if (e.key === "3") setTheme("workshop");
    if (e.key === "4") setTheme("forum");
    if (e.key === "g" || e.key === "G") setGrid(poster.classList.contains("hide-grid"));
    if (e.key === "o" || e.key === "O") setOverlay(!poster.classList.contains("show-overlay"));
  });

  if (printMode) {
    renderPrint();
    document.fonts.ready.then(() => { window.__printReady = true; document.documentElement.dataset.ready = "true"; });
  } else {
    render();
    if (params.get("overlay") === "1") setOverlay(true);
    if (params.get("grid") === "0") setGrid(false);
    fitStage();
    document.fonts.ready.then(() => {
      fitStage();
      window.__posterReady = true;
      document.documentElement.dataset.ready = "true";
    });
  }

  window.__poster = {
    themes: DATA.themes.map((t) => t.id),
    current: () => currentTheme,
    setTheme: (id) => setTheme(id, false),
    setOverlay,
    setGrid,
    renderPrint,
  };
})();
