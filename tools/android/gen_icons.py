#!/usr/bin/env python3
"""Generate Apolo Studio icons from the master logo.

Master source: assets/icons/apolo-studio-master.png (the sun logo provided
by the project owner). If the PNG is absent (text-only checkout), the
base64 copy apolo-studio-master.png.b64 next to it is decoded instead, so
CI and local builds always produce the same icons.
"""
import base64
import os
import sys

from PIL import Image

SIZES = [16, 24, 32, 48, 64, 72, 96, 128, 144, 192, 256, 512, 1024]
LEGACY_SIZES = [16, 24, 32, 48, 64, 128, 256, 512, 1024]


def load_master(icons_dir):
    png = os.path.join(icons_dir, "apolo-studio-master.png")
    if os.path.exists(png):
        return Image.open(png).convert("RGBA")
    b64_path = png + ".b64"
    if os.path.exists(b64_path):
        import io
        data = base64.b64decode(open(b64_path).read())
        return Image.open(io.BytesIO(data)).convert("RGBA")
    raise SystemExit(f"master logo not found: {png} (or .b64 fallback)")


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    icons_dir = sys.argv[2] if len(sys.argv) > 2 else out
    os.makedirs(out, exist_ok=True)
    master = load_master(icons_dir)
    if master.size != (1024, 1024):
        master = master.resize((1024, 1024), Image.LANCZOS)
    for s in SIZES:
        master.resize((s, s), Image.LANCZOS).save(
            os.path.join(out, f"apolo-studio-{s}.png"))
    # Legacy filenames used by tests and older references.
    for s in LEGACY_SIZES:
        master.resize((s, s), Image.LANCZOS).save(
            os.path.join(out, f"rustudio-{s}.png"))
    # Windows .ico (build.rs prefers apolo-studio.ico when present).
    ico_sizes = [(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)]
    master.resize((256, 256), Image.LANCZOS).save(
        os.path.join(out, "apolo-studio.ico"), sizes=ico_sizes)
    master.resize((256, 256), Image.LANCZOS).save(
        os.path.join(out, "rustudio.ico"), sizes=ico_sizes)
    print("icons written to", out)


if __name__ == "__main__":
    main()
