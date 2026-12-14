#!/usr/bin/env python3
"""Zero-dependency health & privacy linter for LifeOS Markdown vaults."""

from __future__ import annotations

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
INDEX_MAX_LINES = 200

SECRET_PATTERNS = [
    ("OpenAI/API Secret Key", re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b")),
    ("GitHub Personal Token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b")),
    ("Slack Token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{16,}\b")),
    ("Private Key Block", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")),
]

MD_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)#]+)(?:#[^)]+)?\)")


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []

    index_file = ROOT / "wiki" / "index.md"
    if index_file.exists():
        line_count = len(index_file.read_text(encoding="utf-8").splitlines())
        if line_count > INDEX_MAX_LINES:
            warnings.append(
                f"wiki/index.md has {line_count} lines (budget <= {INDEX_MAX_LINES}). Fold details into wiki/areas/."
            )
    else:
        errors.append("Missing required L1 router: wiki/index.md")

    md_files = [p for p in ROOT.rglob("*.md") if "_artifacts" not in p.parts and ".git" not in p.parts]

    for md in sorted(md_files):
        rel = md.relative_to(ROOT)
        text = md.read_text(encoding="utf-8")

        for label, pat in SECRET_PATTERNS:
            if pat.search(text):
                errors.append(f"[PRIVACY REDLINE] Potential {label} detected in {rel}")

        for match in MD_LINK_RE.finditer(text):
            target = match.group(1).strip()
            if not target or target.startswith(("http://", "https://", "mailto:", "t3-thread://")):
                continue
            resolved = (md.parent / target).resolve()
            if not resolved.exists():
                warnings.append(f"[BROKEN LINK] {rel} -> {target}")

    print(f"Scanned {len(md_files)} Markdown files in {ROOT.name}.")
    for w in warnings:
        print(f"  WARN: {w}")
    for e in errors:
        print(f"  ERROR: {e}")

    if errors:
        print(f"\nFAILED with {len(errors)} error(s) and {len(warnings)} warning(s).")
        return 1

    print(f"OK ({len(warnings)} warning(s), 0 errors).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
