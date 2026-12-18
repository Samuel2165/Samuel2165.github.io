#!/usr/bin/env python3
"""Regenerate the site's icon set from the SVG master.

Requires Inkscape (macOS app bundle, or `inkscape` on PATH) and Python 3
standard library. Usage: python3 tools/make_icons.py

`favicon.svg` is the single detailed origami butterfly master. Every PNG and
every ICO page is exported from it at its native size with a circular-safe
margin for profile-photo frames (Google/Gravatar); the origami folds are never
removed or simplified. favicon.ico is assembled directly from the native-size
PNGs.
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
# Safari adds a light contrast plate behind transparent favicons when the
# glyph's brightness is too close to the tab bar. #FF3C4A sits on that edge
# (safe on dark tabs, flagged on light ones); #EE2B3B clears both themes and is
# visually almost identical at favicon sizes. The SVG master keeps #FF3C4A.
MASTER_RED = "#FF3C4A"
ICON_RED = "#EE2B3B"
# Google and Gravatar crop profile photos to the circle inscribed in the
# square. The artwork's farthest wing tip reaches 1.033x the half-canvas
# radius, so at 100% the upper corners fall outside that circle. Scaling the
# mark to 88% leaves ~4.5% of the width between the tips and the circle edge.
AVATAR_SAFE_SCALE = 0.88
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


def padded_svg() -> str:
    """Wrap the master in a 128-unit page with the avatar-safe margin."""
    match = re.search(r"<svg\b[^>]*>(.*?)</svg>", DETAIL.read_text(), re.S)
    assert match is not None
    body = match.group(1).replace(MASTER_RED, ICON_RED)
    offset = 64 * (1 - AVATAR_SAFE_SCALE)
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="128" height="128" '
        'viewBox="0 0 128 128" fill="none">\n'
        f'<g transform="translate({offset:.2f} {offset:.2f}) '
        f'scale({AVATAR_SAFE_SCALE})">{body}</g>\n'
        "</svg>\n"
    )


def maskable_svg() -> str:
    match = re.search(r"<svg\b[^>]*>(.*?)</svg>", DETAIL.read_text(), re.S)
    assert match is not None
    body = match.group(1).replace(MASTER_RED, ICON_RED)
    # 72.5% scale, centred, on full-bleed navy: the butterfly's farthest tip
    # stays inside the 80% safe circle that launchers use for maskable icons.
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" '
        'viewBox="0 0 512 512" fill="none">\n'
        f'<rect width="512" height="512" fill="{NAVY}"/>\n'
        f'<g transform="translate(70.4 70.4) scale(2.9)">{body}</g>\n'
        "</svg>\n"
    )


def main() -> None:
    with tempfile.TemporaryDirectory(prefix=".icons-", dir=ROOT) as tmp:
        tmpdir = Path(tmp)
        padded = tmpdir / "padded.svg"
        padded.write_text(padded_svg())

        export(padded, IMG / "apple-touch-icon.png", 180, NAVY)
        export(padded, IMG / "favicon-192.png", 192)
        export(padded, IMG / "favicon-512.png", 512)
        # 1024x1024 opaque poster master (iPhone App Store icon size); not
        # linked from the site because no browser or manifest needs it.
        export(padded, IMG / "favicon-1024.png", 1024, NAVY)
        export(padded, IMG / "favicon-16.png", 16)
        export(padded, IMG / "favicon-32.png", 32)
        export(padded, IMG / "favicon-48.png", 48)

        pages = []
        for size in ICO_SIZES:
            path = tmpdir / f"{size}.png"
            export(padded, path, size)
            pages.append((size, path.read_bytes()))
        write_ico(pages, ROOT / "favicon.ico")

        wrapper = tmpdir / "maskable.svg"
        wrapper.write_text(maskable_svg())
        export(wrapper, IMG / "favicon-512-maskable.png", 512)

    print("Regenerated icon set in", IMG)


if __name__ == "__main__":
    main()
