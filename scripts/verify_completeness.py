#!/usr/bin/env python3
"""
Pre-Render Content Completeness & Anti-Placeholder Gate.
Checks that target unit sections exist and no TODO/TBD/Lorem placeholders remain.
"""
import argparse
import json
import re
import sys
from pathlib import Path

PLACEHOLDER_PATTERNS = [
    r"\bTODO\b",
    r"\bTBD\b",
    r"\bFIXME\b",
    r"Lorem ipsum",
    r"\[INSERT\b",
    r"placeholder content",
]


def check_completeness(html_path: Path, expected_sections: list[str]) -> int:
    text = html_path.read_text(encoding="utf-8", errors="replace")
    missing = [sec for sec in expected_sections if not re.search(rf"\b{re.escape(sec)}\b", text)]
    placeholders = []
    for pat in PLACEHOLDER_PATTERNS:
        if re.search(pat, text, flags=re.IGNORECASE):
            placeholders.append(pat)

    passed = len(missing) == 0 and len(placeholders) == 0
    result = {
        "html": str(html_path),
        "expected_sections": expected_sections,
        "missing_sections": missing,
        "placeholder_hits": placeholders,
        "passed": passed,
    }
    print(json.dumps(result, indent=2))
    return 0 if passed else 2


def main():
    parser = argparse.ArgumentParser(description="Verify HTML section completeness before Chromium render")
    parser.add_argument("html", type=Path)
    parser.add_argument("--sections", nargs="*", default=["1.0"], help="Expected section prefixes, e.g. 1.0 1.1 ... 1.12")
    args = parser.parse_args()
    sys.exit(check_completeness(args.html, args.sections))


if __name__ == "__main__":
    main()
