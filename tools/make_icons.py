#!/usr/bin/env python3
"""Regenerate the site's icon set from the SVG master.

Requires Inkscape (macOS app bundle, or `inkscape` on PATH) and Python 3
standard library. Usage: python3 tools/make_icons.py

`favicon.svg` is the single detailed origami butterfly master. Every PNG and
every ICO page is exported from it directly at its native size; the origami
folds are never removed or simplified. favicon.ico is assembled directly from
the native-size PNGs.
"""

import os
import re
import shutil
import struct
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "assets" / "img"
DETAIL = IMG / "favicon.svg"
NAVY = "#06080D"
# 128 and 256 let feed readers and Windows pick a high-resolution frame;
# 256 is the largest size the ICO format supports.
ICO_SIZES = (16, 24, 32, 48, 64, 128, 256)


def find_inkscape() -> str:
    candidates = [
        os.environ.get("INKSCAPE"),
        "/Applications/Inkscape.app/Contents/MacOS/inkscape",
        shutil.which("inkscape"),
    ]
    for path in candidates:
        if path and Path(path).exists():
            return path
    raise SystemExit("Inkscape not found. Set INKSCAPE to the executable path.")


INK = find_inkscape()


def export(svg: Path, out: Path, size: int, background: str | None = None) -> None:
    args = [
        INK,
        str(svg),
        "--export-area-page",
        "--export-type=png",
        f"--export-filename={out}",
        f"--export-width={size}",
        f"--export-height={size}",
    ]
    if background:
        args += [f"--export-background={background}", "--export-background-opacity=1"]
    subprocess.run(args, check=True, capture_output=True)


def write_ico(pages: list[tuple[int, bytes]], out: Path) -> None:
    """Write a PNG-compressed ICO container from native-size PNG pages."""
    pages = sorted(pages)
    offset = 6 + 16 * len(pages)
    header = struct.pack("<HHH", 0, 1, len(pages))
    entries = b""
    blobs = b""
    for size, data in pages:
        dim = 0 if size >= 256 else size
        entries += struct.pack("<BBBBHHII", dim, dim, 0, 0, 1, 32, len(data), offset)
        blobs += data
        offset += len(data)
    out.write_bytes(header + entries + blobs)


def maskable_svg() -> str:
    match = re.search(r"<svg\b[^>]*>(.*?)</svg>", DETAIL.read_text(), re.S)
    assert match is not None
    body = match.group(1)
    # 80% scale, centred, on full-bleed navy: the butterfly stays inside the
    # 80% safe circle that launchers use for maskable icons.
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" '
        'viewBox="0 0 512 512" fill="none">\n'
        f'<rect width="512" height="512" fill="{NAVY}"/>\n'
        f'<g transform="translate(51.2 51.2) scale(3.2)">{body}</g>\n'
        "</svg>\n"
    )


def main() -> None:
    export(DETAIL, IMG / "apple-touch-icon.png", 180, NAVY)
    export(DETAIL, IMG / "favicon-192.png", 192)
    export(DETAIL, IMG / "favicon-512.png", 512)
    export(DETAIL, IMG / "favicon-32.png", 32)
    export(DETAIL, IMG / "favicon-48.png", 48)

    with tempfile.TemporaryDirectory(prefix=".icons-", dir=ROOT) as tmp:
        tmpdir = Path(tmp)
        pages = []
        for size in ICO_SIZES:
            path = tmpdir / f"{size}.png"
            export(DETAIL, path, size)
            pages.append((size, path.read_bytes()))
        write_ico(pages, ROOT / "favicon.ico")

        wrapper = tmpdir / "maskable.svg"
        wrapper.write_text(maskable_svg())
        export(wrapper, IMG / "favicon-512-maskable.png", 512)

    print("Regenerated icon set in", IMG)


if __name__ == "__main__":
    main()
