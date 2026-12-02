#!/usr/bin/env python3
"""Lightweight static portfolio smoke checks; not a browser or security audit."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
import sys
ROOT = Path(__file__).resolve().parents[1]
HTML_FILES = sorted(ROOT.glob("*.html"))
class AuditParser(HTMLParser):
    def __init__(self):
        super().__init__(); self.ids=set(); self.duplicates=[]; self.references=[]
    def handle_starttag(self, tag, attrs):
        attrs=dict(attrs); value=attrs.get("id")
        if value:
            if value in self.ids: self.duplicates.append(value)
            self.ids.add(value)
        for key in ("src","href"):
            ref=attrs.get(key)
            if ref: self.references.append(ref)
errors=[]
if not HTML_FILES: errors.append("No HTML pages found.")
for page in HTML_FILES:
    parser=AuditParser()
    try:
        parser.feed(page.read_text(encoding="utf-8")); parser.close()
    except Exception as exc:
        errors.append(f"{page.name}: HTML parser error: {exc}"); continue
    for duplicate in parser.duplicates: errors.append(f"{page.name}: duplicate id '{duplicate}'")
    for ref in parser.references:
        parsed=urlsplit(ref)
        if parsed.scheme or ref.startswith(("#","//")): continue
        if not parsed.path: continue
        target=(page.parent/parsed.path).resolve()
        if not target.exists(): errors.append(f"{page.name}: missing local reference '{ref}'")
if errors:
    print("Static portfolio checks FAILED:")
    for error in errors: print(" -",error)
    sys.exit(1)
print(f"Static portfolio checks passed for {len(HTML_FILES)} HTML pages.")
print("Checked HTML parsing, duplicate IDs, and local href/src targets.")
print("This is a smoke check, not full browser, accessibility, or security testing.")
