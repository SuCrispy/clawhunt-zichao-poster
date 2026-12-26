#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verification suite for the ZICHAO 2027 poster-replica task package.

Run from anywhere:
    python tests/check.py

It launches the local Edge/Chromium through Playwright, captures the four
reference implementations at 1024x1280, compares them with the MOSS reference
designs, exports and inspects the print PDF, and writes evidence/.
"""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw
from pypdf import PdfReader
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
REFERENCE = ROOT / "input" / "reference"
SCREENSHOTS = ROOT / "evidence" / "screenshots"
EVIDENCE = ROOT / "evidence"
PDF_PATH = ROOT / "reference" / "out" / "series.pdf"
THEMES = ["main", "night", "workshop", "forum"]
BROWSER_CHANNELS = ["msedge", "chrome"]
RESULTS = []


def check(name: str, ok: bool, detail: str = "") -> None:
    RESULTS.append({"name": name, "ok": bool(ok), "detail": str(detail)})
    print(("PASS " if ok else "FAIL ") + name + ((" | " + str(detail)) if detail else ""))


def load_content() -> dict:
    return json.loads((ROOT / "input" / "content.json").read_text(encoding="utf-8"))


def load_js_content() -> dict:
    text = (ROOT / "reference" / "src" / "content.js").read_text(encoding="utf-8")
    m = re.search(r"window\.ZICHAO_CONTENT\s*=\s*(\{.*\});\s*$", text, re.S)
    if not m:
        raise ValueError("content.js does not contain window.ZICHAO_CONTENT")
    return json.loads(m.group(1))


def theme_by_id(data: dict, tid: str) -> dict:
    return next(t for t in data["themes"] if t["id"] == tid)


def launch_browser(p):
    last = None
    for channel in BROWSER_CHANNELS:
        try:
            return p.chromium.launch(channel=channel, headless=True)
        except Exception as exc:  # try the next installed browser
            last = exc
    raise RuntimeError(f"no usable browser channel {BROWSER_CHANNELS}: {last}")


def mask_for(a: np.ndarray) -> dict:
    R, G, B = a[:, :, 0].astype(int), a[:, :, 1].astype(int), a[:, :, 2].astype(int)
    return {
        "black": (R + G + B) < 160,
        "red": (R > 100) & (G < 75) & (B < 75),
        "blue": (B > 100) & (R < 95) & (G < 125),
        "green": (G > 150) & (R < 110),
        "cream": (R > 190) & (G > 180) & (B > 140),
        "orange": (R > 200) & (G > 80) & (G < 180) & (B < 110),
    }


def visual_bbox(a: np.ndarray, colors: list[str], x0: int, y0: int, x1: int, y1: int):
    masks = mask_for(a)
    mask = np.zeros(a.shape[:2], dtype=bool)
    for c in colors:
        mask |= masks[c]
    sub = mask[y0:y1, x0:x1]
    ys, xs = np.where(sub)
    if len(xs) == 0:
        return None
    return [int(xs.min() + x0), int(ys.min() + y0), int(xs.max() + x0), int(ys.max() + y0)]


BBOX_SPECS = {
    "main": {
        "title": (["black", "red"], 0, 0, 1024, 600),
        "date": (["black"], 0, 605, 1024, 710),
        "venue": (["black"], 0, 710, 1024, 800),
    },
    "night": {
        "title": (["green", "cream"], 0, 60, 1024, 540),
        "latin": (["cream"], 40, 540, 1024, 650),
        "date": (["cream"], 40, 655, 700, 705),
        "venue": (["cream"], 40, 705, 700, 750),
    },
    "workshop": {
        "title": (["blue"], 0, 0, 1024, 700),
        "latin": (["blue"], 0, 425, 520, 505),
        "subtitle": (["blue"], 0, 505, 520, 575),
        "schedule": (["blue"], 0, 1195, 520, 1260),
    },
    "forum": {
        "title": (["cream", "orange"], 0, 0, 1024, 740),
        "date": (["cream"], 0, 1095, 400, 1133),
        "venue": (["cream"], 0, 1135, 520, 1175),
    },
}
# Targets are the visual bounds of the MOSS reference / design brief; tolerances
# allow for the open-source Noto fonts and for sub-pixel antialiasing.
BBOX_TARGETS = {
    "main": {
        "title": ([34, 41, 992, 529], 12),
        "date": ([57, 643, 654, 694], 12),
        "venue": ([56, 722, 496, 770], 12),
    },
    "night": {
        "title": ([0, 85, 989, 520], 22),
        "latin": ([62, 545, 760, 634], 20),
        "date": ([64, 666, 385, 694], 18),
        "venue": ([63, 716, 500, 739], 22),
    },
    "workshop": {
        "title": ([22, 13, 1000, 688], 22),
        "latin": ([20, 438, 500, 505], 25),
        "subtitle": ([20, 505, 500, 560], 25),
        "schedule": ([25, 1204, 424, 1230], 18),
    },
    "forum": {
        "title": ([54, 151, 967, 726], 20),
        "date": ([47, 1105, 390, 1128], 30),
        "venue": ([47, 1145, 456, 1169], 30),
    },
}
BBOX_TOLERANCE = {
    "main": 12, "night": 22, "workshop": 22,
}


def in_tolerance(actual, target, tol: int) -> bool:
    if actual is None:
        return False
    return all(abs(int(a) - int(t)) <= tol for a, t in zip(actual, target))


def gray_for_ssim(p: Path, size=(256, 320)) -> np.ndarray:
    im = Image.open(p).convert("L").resize(size, Image.Resampling.LANCZOS)
    return np.asarray(im, dtype=np.float64)


def ssim(a: np.ndarray, b: np.ndarray, win: int = 7) -> float:
    """Mean SSIM with a uniform window, computed on 256x320 grayscale images."""
    from numpy.lib.stride_tricks import sliding_window_view

    p = win // 2
    ap = np.pad(a, p, mode="reflect")
    bp = np.pad(b, p, mode="reflect")
    wa = sliding_window_view(ap, (win, win)).mean(axis=(-1, -2))
    wb = sliding_window_view(bp, (win, win)).mean(axis=(-1, -2))
    wa2 = sliding_window_view(ap * ap, (win, win)).mean(axis=(-1, -2))
    wb2 = sliding_window_view(bp * bp, (win, win)).mean(axis=(-1, -2))
    wab = sliding_window_view(ap * bp, (win, win)).mean(axis=(-1, -2))
    va = wa2 - wa * wa
    vb = wb2 - wb * wb
    cov = wab - wa * wb
    c1 = (0.01 * 255) ** 2
    c2 = (0.03 * 255) ** 2
    s = ((2 * wa * wb + c1) * (2 * cov + c2)) / ((wa * wa + wb * wb + c1) * (va + vb + c2))
    return float(s.mean())


def grid_mae(ref_path: Path, impl_path: Path, size=(16, 20)) -> float:
    a = np.asarray(Image.open(ref_path).convert("RGB").resize(size, Image.Resampling.BOX), dtype=float)
    b = np.asarray(Image.open(impl_path).convert("RGB").resize(size, Image.Resampling.BOX), dtype=float)
    return float(np.abs(a - b).mean())


def color_close(im: Image.Image, box: tuple, expected: str, tol: int = 32) -> bool:
    x0, y0, x1, y1 = box
    rgb = np.asarray(im.crop((x0, y0, x1, y1)).convert("RGB"), dtype=float)
    med = np.median(rgb.reshape(-1, 3), axis=0)
    er = np.array([int(expected[i:i + 2], 16) for i in (1, 3, 5)], dtype=float)
    return bool(np.abs(med - er).max() <= tol)


def make_contact_sheet(paths: list[Path], out: Path, labels: list[str]) -> None:
    thumbs = [Image.open(p).convert("RGB").resize((512, 640), Image.Resampling.LANCZOS) for p in paths]
    gap = 24
    w = 512 * len(thumbs) + gap * (len(thumbs) - 1) + 48
    h = 640 + 48 + 40
    sheet = Image.new("RGB", (w, h), "#111318")
    draw = ImageDraw.Draw(sheet)
    for i, (im, label) in enumerate(zip(thumbs, labels)):
        x = 24 + i * (512 + gap)
        sheet.paste(im, (x, 24))
        draw.text((x, 640 + 34), label, fill="#e9e6de")
    out.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out)


def make_diff(ref_path: Path, impl_path: Path, out: Path) -> None:
    ref = Image.open(ref_path).convert("RGB")
    imp = Image.open(impl_path).convert("RGB")
    diff = ImageChops.difference(ref, imp)
    w, h = 512, 640
    panels = [im.resize((w, h), Image.Resampling.LANCZOS) for im in (ref, imp, diff)]
    sheet = Image.new("RGB", (w * 3 + 32, h + 32), "#111318")
    for i, im in enumerate(panels):
        sheet.paste(im, (8 + i * (w + 8), 8))
    out.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out)


def main() -> int:
    EVIDENCE.mkdir(parents=True, exist_ok=True)
    SCREENSHOTS.mkdir(parents=True, exist_ok=True)
    data = load_content()

    # ---- static checks -------------------------------------------------
    required = [
        "TASK.md", "rubric.md", "SOURCES.md", "LICENSE", "identify.py", "README.md",
        "input/content.json", "input/design-brief.md", "input/README.md",
        "input/reference/poster-main.png", "input/reference/poster-night.png", "input/reference/poster-workshop.png",
        "input/reference/poster-forum.png",
        "reference/index.html", "reference/src/styles.css", "reference/src/app.js",
        "reference/src/content.js", "reference/tools/sync_content.py", "reference/tools/export_pdf.py",
        "tests/check.py",
    ]
    missing = [p for p in required if not (ROOT / p).exists()]
    check("static.required_files", not missing, f"missing={missing}")

    try:
        js_content = load_js_content()
        check("static.content_json_sync", js_content == data, "reference/src/content.js matches input/content.json")
    except Exception as exc:
        check("static.content_json_sync", False, str(exc))

    for tid in THEMES:
        p = REFERENCE / f"poster-{tid}.png"
        ok = p.exists() and Image.open(p).size == (1024, 1280)
        check(f"static.reference_{tid}", ok, str(p.name))

    # ---- browser rendering ---------------------------------------------
    with sync_playwright() as p:
        browser = launch_browser(p)
        ctx = browser.new_context(viewport={"width": 1024, "height": 1280}, device_scale_factor=1)
        page = ctx.new_page()
        external_requests = []
        console_errors = []
        page.on("request", lambda r: external_requests.append(r.url) if not r.url.startswith(("file:", "data:")) else None)
        page.on("pageerror", lambda e: console_errors.append(str(e)))
        page.on("console", lambda m: console_errors.append(m.text) if m.type == "error" else None)

        metrics = {}
        for tid in THEMES:
            url = (ROOT / "reference" / "index.html").as_uri() + f"?export=1&theme={tid}"
            page.goto(url, wait_until="load")
            page.wait_for_function("window.__posterReady === true", timeout=60000)
            shot = SCREENSHOTS / f"{tid}.png"
            page.screenshot(path=str(shot))
            check(f"render.{tid}.viewport", Image.open(shot).size == (1024, 1280), str(Image.open(shot).size))
            overflow = page.evaluate("() => ({w: document.documentElement.scrollWidth, h: document.documentElement.scrollHeight, iw: innerWidth, ih: innerHeight})")
            check(f"render.{tid}.no_overflow", overflow["w"] <= overflow["iw"] and overflow["h"] <= overflow["ih"], str(overflow))

            # text + attributes
            role_texts = page.evaluate("""() => Object.fromEntries([...document.querySelectorAll('[data-role]')].filter(e => e.dataset.role !== 'overlay').map(e => [e.dataset.role, e.textContent.replace(/\\s+/g,' ').trim()]))""")
            t = theme_by_id(data, tid)
            print(f"  [{tid}] roles={role_texts}")
            title_ok = "".join(role_texts.get("title", "").split()) == "字潮"
            check(f"text.{tid}.title", title_ok, role_texts.get("title", ""))
            if tid == "main":
                expected = {
                    "date": t["dates"], "venue": t["venue"],
                    "footer-left": " ".join(t["footerLeft"]).replace(" · ", " · "),
                }
                check("text.main.date", role_texts.get("dates") == t["dates"], role_texts.get("dates", ""))
                check("text.main.venue", role_texts.get("venue") == t["venue"], role_texts.get("venue", ""))
            elif tid == "night":
                check("text.night.latin", role_texts.get("latin") == t["latin"], role_texts.get("latin", ""))
                check("text.night.date", role_texts.get("dates") == t["dates"], role_texts.get("dates", ""))
                check("text.night.venue", role_texts.get("venue") == t["venue"], role_texts.get("venue", ""))
            elif tid == "workshop":
                check("text.workshop.latin", role_texts.get("latin") == t["latin"], role_texts.get("latin", ""))
                check("text.workshop.subtitle", role_texts.get("subtitle") == t["subtitle"], role_texts.get("subtitle", ""))
                check("text.workshop.schedule", role_texts.get("schedule") == t["schedule"], role_texts.get("schedule", ""))
                check("text.workshop.venue", role_texts.get("venue") == t["venue"], role_texts.get("venue", ""))
            else:
                check("text.forum.date", role_texts.get("dates") == t["dates"], role_texts.get("dates", ""))
                check("text.forum.venue", role_texts.get("venue") == t["venue"], role_texts.get("venue", ""))

            # theme variables and title colors
            style = page.evaluate("""() => {
              const p = document.querySelector('.poster'); const cs = getComputedStyle(p);
              const t = document.querySelector('[data-role="title"]'); const first = t?.querySelector('span');
              return {paper: cs.getPropertyValue('--paper').trim(), ink: cs.getPropertyValue('--ink').trim(), accent: cs.getPropertyValue('--accent').trim(), firstColor: first ? getComputedStyle(first).color : null};
            }""")
            check(f"color.{tid}.paper_var", style["paper"].upper() == t["paper"].upper(), style["paper"])
            check(f"color.{tid}.ink_var", style["ink"].upper() == t["ink"].upper(), style["ink"])
            check(f"color.{tid}.accent_var", style["accent"].upper() == t["accent"].upper(), style["accent"])
            print(f"  [{tid}] style={style}")

            # visual bboxes
            shot_arr = np.asarray(Image.open(shot).convert("RGB"))
            boxes = {}
            for name, (colors, x0, y0, x1, y1) in BBOX_SPECS[tid].items():
                boxes[name] = visual_bbox(shot_arr, colors, x0, y0, x1, y1)
                target, tol = BBOX_TARGETS[tid][name]
                check(f"layout.{tid}.{name}", in_tolerance(boxes[name], target, tol), f"actual={boxes[name]} target={target} tol={tol}")

            # reference comparison metrics
            ref_path = REFERENCE / f"poster-{tid}.png"
            ref_arr = np.asarray(Image.open(ref_path).convert("RGB"), dtype=float)
            mae = float(np.abs(ref_arr - shot_arr.astype(float)).mean())
            s = ssim(gray_for_ssim(ref_path), gray_for_ssim(shot))
            g = grid_mae(ref_path, shot)
            metrics[tid] = {"mae": round(mae, 2), "ssim_256x320": round(s, 4), "grid_mae_16x20": round(g, 2), "bboxes": boxes}
            thresholds = {"main": (42, 0.60, 28), "night": (36, 0.44, 24), "workshop": (52, 0.42, 38), "forum": (55, 0.45, 36)}[tid]
            check(f"metric.{tid}.mae", mae <= thresholds[0], f"{mae:.2f} <= {thresholds[0]}")
            check(f"metric.{tid}.ssim", s >= thresholds[1], f"{s:.4f} >= {thresholds[1]}")
            check(f"metric.{tid}.grid_mae", g <= thresholds[2], f"{g:.2f} <= {thresholds[2]}")

            # background color at an empty area
            bg_box = {"main": (10, 1000, 70, 1060), "night": (10, 1000, 70, 1060), "workshop": (10, 900, 70, 960), "forum": (10, 900, 70, 960)}[tid]
            check(f"color.{tid}.paper_pixels", color_close(Image.open(shot), bg_box, t["paper"], 36), t["paper"])

        # overlay + theme switching + grid toggle on the interactive page
        page.goto((ROOT / "reference" / "index.html").as_uri(), wait_until="load")
        page.wait_for_function("window.__posterReady === true", timeout=60000)
        overlay_opacity = page.evaluate("() => getComputedStyle(document.querySelector('.overlay-ref')).opacity")
        check("overlay.default_hidden", float(overlay_opacity) < 0.01, overlay_opacity)
        page.click("#overlayToggle")
        page.wait_for_timeout(250)
        overlay_opacity = page.evaluate("() => getComputedStyle(document.querySelector('.overlay-ref')).opacity")
        check("overlay.visible_after_toggle", float(overlay_opacity) > 0.4, overlay_opacity)
        page.click("#overlayToggle")
        page.click('button[data-theme="night"]')
        check("theme_switch.night", page.get_attribute("#poster", "data-theme") == "night" and page.locator(".night-title").count() == 1)
        page.click('button[data-theme="workshop"]')
        check("theme_switch.workshop", page.get_attribute("#poster", "data-theme") == "workshop" and page.locator(".workshop-title").count() == 1)
        page.click('button[data-theme="forum"]')
        check("theme_switch.forum", page.get_attribute("#poster", "data-theme") == "forum" and page.locator(".main-title").count() == 1)
        page.click('button[data-theme="main"]')
        page.keyboard.press("4")
        check("theme_switch.keyboard_4", page.get_attribute("#poster", "data-theme") == "forum")
        page.click('button[data-theme="main"]')
        page.click("#gridToggle")
        grid_opacity = page.evaluate("() => getComputedStyle(document.querySelector('.grid')).opacity")
        check("grid.toggle_hides", float(grid_opacity) < 0.01, grid_opacity)
        page.click("#gridToggle")

        # print DOM: three sheets and three crop-mark overlays
        page.goto((ROOT / "reference" / "index.html").as_uri() + "?print=1", wait_until="load")
        page.wait_for_function("window.__printReady === true", timeout=60000)
        print_counts = page.evaluate("() => ({pages: document.querySelectorAll('.print-page').length, marks: document.querySelectorAll('.print-page .crop-marks').length, posters: document.querySelectorAll('.print-page .poster').length, inkbars: document.querySelectorAll('.print-page .ink-bar').length, regs: document.querySelectorAll('.print-page .reg-mark').length, overprints: document.querySelectorAll('.print-page .ink-bar .overprint').length, themes: [...document.querySelectorAll('.print-page')].map(e => e.dataset.theme)})")
        check("print.dom_four_sheets", print_counts["pages"] == 4 and print_counts["marks"] == 4 and print_counts["posters"] == 4 and print_counts["themes"] == ["main", "night", "workshop", "forum"], str(print_counts))
        check("print.registration_marks", print_counts["regs"] == 4, str(print_counts["regs"]))
        check("print.ink_bar", print_counts["inkbars"] == 4 and print_counts["overprints"] == 4, f"inkbars={print_counts['inkbars']} overprints={print_counts['overprints']}")

        check("console.no_errors", len(console_errors) == 0, str(console_errors[:3]))
        check("network.no_external_requests", len(external_requests) == 0, str(external_requests[:3]))
        browser.close()

    # ---- PDF ------------------------------------------------------------
    try:
        subprocess.run([sys.executable, str(ROOT / "reference" / "tools" / "export_pdf.py")], check=True, cwd=str(ROOT), capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=180)
        check("pdf.export", PDF_PATH.exists(), str(PDF_PATH))
        reader = PdfReader(str(PDF_PATH))
        check("pdf.pages", len(reader.pages) == 4, str(len(reader.pages)))
        mm = [(round(float(p.mediabox.width) / 72 * 25.4, 1), round(float(p.mediabox.height) / 72 * 25.4, 1)) for p in reader.pages]
        check("pdf.page_size", all(245 <= w <= 247 and 305 <= h <= 307 for w, h in mm), str(mm))
        texts = [(p.extract_text() or "") for p in reader.pages]
        check("pdf.text_page1", "2027.03.12" in texts[0] and "ZICHAO 2027" in texts[0], "main dates + footer")
        check("pdf.text_page2", "2027.03.19" in texts[1] and "ZICHAO 2027" in texts[1], "night dates")
        check("pdf.text_page3", "2027.03.15" in texts[2] and "B1" in texts[2], "workshop dates")
        check("pdf.text_page4", "2027.03.20" in texts[3] and "14:00" in texts[3], "forum dates")
    except Exception as exc:
        check("pdf.export", False, str(exc))

    # ---- content / license / provenance --------------------------------
    sources = (ROOT / "SOURCES.md").read_text(encoding="utf-8") if (ROOT / "SOURCES.md").exists() else ""
    license_text = (ROOT / "LICENSE").read_text(encoding="utf-8") if (ROOT / "LICENSE").exists() else ""
    rubric = (ROOT / "rubric.md").read_text(encoding="utf-8") if (ROOT / "rubric.md").exists() else ""
    check("sources.training_eval_modify", all(w in sources.lower() for w in ["training", "evaluation", "modify"]), "SOURCES.md")
    check("license.file", bool(license_text.strip()), "LICENSE exists")
    check("rubric.sections", all(k in rubric for k in ["V1", "F1", "Q1", "S1"]), "rubric has V/F/Q/S items")
    check("provenance.prompts", (ROOT / "input" / "reference" / "prompts.json").exists(), "prompts.json")

    # ---- expert-level accessibility / print checks ----------------------
    styles = (ROOT / "reference" / "src" / "styles.css").read_text(encoding="utf-8")
    index_html = (ROOT / "reference" / "index.html").read_text(encoding="utf-8")
    check("a11y.reduced_motion_css", "prefers-reduced-motion" in styles, "reduced-motion media query")
    check("a11y.focus_visible_css", ":focus-visible" in styles, "focus-visible styles")
    check("a11y.tab_roles", 'role="tablist"' in index_html and index_html.count('role="tab"') == 4, "4 tabs with tab roles")
    check("expert.forum_reference", (REFERENCE / "poster-forum.png").exists(), "4th MOSS reference")
    check("expert.ink_bar_css", ".ink-bar" in styles and ".overprint" in styles, "spot/overprint ink bar CSS")
    check("expert.registration_css", "reg-mark" in (ROOT / "reference" / "src" / "app.js").read_text(encoding="utf-8"), "registration marks in print DOM")

    # ---- package fingerprint -------------------------------------------
    try:
        proc = subprocess.run([sys.executable, str(ROOT / "identify.py"), "--json"], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=60)
        ident = json.loads(proc.stdout)
        check("identify.fingerprint", proc.returncode == 0 and len(ident.get("fingerprint", "")) == 64, ident.get("fingerprint", "")[:16] + "…")
    except Exception as exc:
        check("identify.fingerprint", False, str(exc))

    # ---- evidence artifacts --------------------------------------------
    make_contact_sheet([SCREENSHOTS / f"{t}.png" for t in THEMES], EVIDENCE / "contact-sheet.png", THEMES)
    for tid in THEMES:
        make_diff(REFERENCE / f"poster-{tid}.png", SCREENSHOTS / f"{tid}.png", EVIDENCE / f"diff-{tid}.png")
    (EVIDENCE / "metrics.json").write_text(json.dumps(metrics, ensure_ascii=False, indent=2), encoding="utf-8")
    (EVIDENCE / "checks.txt").write_text("\n".join(f"{'PASS' if r['ok'] else 'FAIL'}\t{r['name']}\t{r['detail']}" for r in RESULTS) + "\n", encoding="utf-8")

    failed = [r for r in RESULTS if not r["ok"]]
    print(f"\n{len(RESULTS) - len(failed)}/{len(RESULTS)} checks passed")
    if failed:
        print("FAILED:")
        for r in failed:
            print(" -", r["name"], r["detail"])
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
