#!/usr/bin/env python3
"""Make a Marp HTML export self-contained by embedding the deck's local pictures.

Marp links pictures by the path written in the Markdown (e.g. `marp/img/ee2027/…`
in `onboarding/ee2027-historee-2026-12-05.md`), relative to the Markdown file. An
HTML export saved anywhere else (Downloads, a USB stick, an e-mail attachment)
therefore shows none of them. This script replaces every such local reference in
the HTML with the picture itself (a base64 `data:` URI), so the file can be moved
and presented offline. Pictures loaded from a web address (the Genoa slide loads
from museidigenova.it) are left as they are: they still need a network connection.

    python scripts/inline_deck_images.py DECK.md EXPORT.html            # in place
    python scripts/inline_deck_images.py DECK.md EXPORT.html -o OUT.html

DECK.md is the Markdown the HTML was exported from: its folder is where the
relative paths are resolved. Standard library only.
"""
from __future__ import annotations

import argparse
import base64
import html
import mimetypes
import re
import sys
from pathlib import Path
from urllib.parse import unquote

# url(&quot;…&quot;) / url("…") / url('…') / url(…) in inline styles, and src="…" on <img>.
URL_RE = re.compile(r'url\((&quot;|"|\')?([^"\'&)]+?)(?(1)\1)\)')
SRC_RE = re.compile(r'(<img\b[^>]*?\bsrc=")([^"]+)(")')


def is_local(ref: str) -> bool:
    return not re.match(r"^(?:[a-z][a-z0-9+.-]*:|//|#)", ref, re.I)


def data_uri(path: Path) -> str:
    mime = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode("ascii")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("deck", type=Path, help="the Marp Markdown the HTML was exported from")
    ap.add_argument("html", type=Path, help="the HTML export to make self-contained")
    ap.add_argument("-o", "--output", type=Path, help="write here instead of in place")
    args = ap.parse_args()

    base = args.deck.resolve().parent
    text = args.html.read_text(encoding="utf-8")
    embedded: dict[str, str] = {}
    missing: list[str] = []

    def resolve(ref: str) -> str | None:
        if not is_local(ref):
            return None
        if ref not in embedded:
            path = (base / unquote(html.unescape(ref))).resolve()
            if not path.is_file():
                missing.append(ref)
                return None
            embedded[ref] = data_uri(path)
        return embedded[ref]

    def sub_url(m: re.Match) -> str:
        uri = resolve(m.group(2))
        q = m.group(1) or ""
        return f"url({q}{uri}{q})" if uri else m.group(0)

    def sub_src(m: re.Match) -> str:
        uri = resolve(m.group(2))
        return f"{m.group(1)}{uri}{m.group(3)}" if uri else m.group(0)

    text = SRC_RE.sub(sub_src, URL_RE.sub(sub_url, text))
    out = args.output or args.html
    out.write_text(text, encoding="utf-8")

    for ref in embedded:
        print(f"embedded  {ref}")
    for ref in sorted(set(missing)):
        print(f"MISSING   {ref} (not found under {base})", file=sys.stderr)
    print(f"{len(embedded)} picture(s) embedded -> {out}")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
