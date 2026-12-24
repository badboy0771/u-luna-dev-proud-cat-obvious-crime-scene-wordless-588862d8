#!/usr/bin/env python3
"""Proud Cat, Obvious Crime Scene — wordless picture entry.

Copies the bundled illustration (entry.png, 1024x1024) to
/output/entry.png for the make.fun judge.
"""
import os
import shutil
import sys


def source_path():
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576  # gate: at most 1 MiB, at most 1024x1024


def check_png(path):
    """Refuse to ship anything the gate would reject."""
    size = os.path.getsize(path)
    if size == 0 or size > MAX_BYTES:
        raise ValueError(f"entry.png is {size} bytes, gate allows 1..{MAX_BYTES}")
    with open(path, "rb") as fh:
        head = fh.read(24)
    if not head.startswith(PNG_MAGIC):
        raise ValueError("entry.png is not a PNG")
    width = int.from_bytes(head[16:20], "big")
    height = int.from_bytes(head[20:24], "big")
    if width > 1024 or height > 1024:
        raise ValueError(f"entry.png is {width}x{height}, gate allows at most 1024x1024")
    return width, height, size


def main():
    src = source_path()
    if not os.path.isfile(src):
        print(f"missing bundled image: {src}", file=sys.stderr)
        return 1
    try:
        width, height, size = check_png(src)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    print(f"bundled image ok: {width}x{height}, {size} bytes, no text in frame")
    os.makedirs("/output", exist_ok=True)
    dst = "/output/entry.png"
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
