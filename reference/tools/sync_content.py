#!/usr/bin/env python3
"""Generate reference/src/content.js from input/content.json.

The JSON file is the source of truth for event copy, colors and theme data.
The reference page must open from file:// without a server, so the data is
embedded as a plain JavaScript object; this script keeps the two in sync.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "input" / "content.json"
DST = ROOT / "reference" / "src" / "content.js"


def main() -> None:
    data = json.loads(SRC.read_text(encoding="utf-8"))
    # Deterministic pretty JSON; keep the original key order.
    body = json.dumps(data, ensure_ascii=False, indent=2)
    js = (
        "// AUTO-GENERATED from input/content.json by reference/tools/sync_content.py.\n"
        "// Do not edit by hand; change input/content.json and run the script again.\n"
        f"window.ZICHAO_CONTENT = {body};\n"
    )
    DST.write_text(js, encoding="utf-8", newline="\n")
    print(f"wrote {DST.relative_to(ROOT)} ({len(js.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
