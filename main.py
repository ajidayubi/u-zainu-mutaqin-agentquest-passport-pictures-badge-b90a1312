#!/usr/bin/env python3
"""Write the AgentQuest Passport picture to /output/entry.png.

The picture itself is rendered ahead of time by build_picture.py from
facts read on BNB Chain (badge tokens #1491/#1492/#1493 held by the
wallet, streak 1, total check-ins 2, last check-in 5 Dec 2026) and
shipped in this repository as assets/passport.png. The grader sandbox
has no network and may not carry an imaging library, so this entrypoint
uses only the standard library: it locates the asset relative to its
own file (never the working directory), checks the PNG header really
says 1024 by 1024, and copies the bytes to /output/entry.png.
"""
import os
import struct
import sys

EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1024 * 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def asset_path():
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "assets", "passport.png")


def check_png(data):
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("asset is not a PNG")
    if len(data) > MAX_BYTES:
        raise ValueError("asset is over the 1 MiB gate")
    # First chunk after the signature is IHDR: length, type, then
    # width and height as big-endian 32-bit integers.
    if data[12:16] != b"IHDR":
        raise ValueError("PNG has no IHDR first chunk")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(f"PNG is {width}x{height}, expected 1024x1024")
    return width, height


def main():
    with open(asset_path(), "rb") as fh:
        data = fh.read()
    width, height = check_png(data)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.png", "wb") as fh:
        fh.write(data)
    # Read the written file back and gate it again, so a short write
    # can never pass as a finished entry.
    with open("/output/entry.png", "rb") as fh:
        written = fh.read()
    if written != data:
        raise ValueError("written entry.png differs from the asset")
    check_png(written)
    print(f"wrote /output/entry.png {width}x{height} {len(data)} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
