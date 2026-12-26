#!/usr/bin/env python3
"""Export the four-poster expert series to a print-ready PDF.

Uses the local Chromium/Edge that Playwright can launch. The page itself is
zero-dependency; this script only drives the browser and prints.

Page format (defined in reference/src/styles.css):
  - 246 x 306 mm sheet = 240 x 300 mm trim + 3 mm bleed on each side
  - crop marks at the four trim corners + registration marks
  - four pages: main / night / workshop / forum
"""
from __future__ import annotations

import argparse
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
INDEX = ROOT / "reference" / "index.html"
DEFAULT_OUT = ROOT / "reference" / "out" / "series.pdf"


def main() -> None:
    parser = argparse.ArgumentParser(description="Export the ZICHAO 2027 poster series PDF")
    parser.add_argument("--out", default=str(DEFAULT_OUT))
    parser.add_argument("--browser", default="msedge", help="Playwright Chromium channel (msedge / chrome)")
    args = parser.parse_args()
    out = Path(args.out).resolve()
    out.parent.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as p:
        browser = p.chromium.launch(channel=args.browser, headless=True)
        page = browser.new_page(viewport={"width": 1200, "height": 1400}, device_scale_factor=1)
        page.goto(INDEX.as_uri() + "?print=1", wait_until="load")
        page.wait_for_function("window.__printReady === true", timeout=60000)
        page.emulate_media(media="print")
        page.pdf(path=str(out), print_background=True, prefer_css_page_size=True)
        browser.close()
    print(f"wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
