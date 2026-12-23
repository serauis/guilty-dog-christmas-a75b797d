#!/usr/bin/env python3
"""Caught Red-Pawed: The Guilty Dog Christmas.

Validates the bundled entry.png (PNG signature, IHDR dimensions,
size limit, IEND trailer) and copies it byte-for-byte to
/output/entry.png, or to the path given as argv[1] for local tests.
Pure standard library; no network, no third-party packages.
"""

import hashlib
import os
import struct
import sys

MAX_BYTES = 1024 * 1024  # 1 MiB
MAX_DIM = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
IEND_TRAILER = b"\x00\x00\x00\x00IEND\xaeB`\x82"


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    return 1


def validate(data):
    """Return (width, height) if data is an acceptable PNG, else raise."""
    if len(data) == 0:
        raise ValueError("entry.png is empty")
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.png is {len(data)} bytes, over the 1 MiB limit")
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("entry.png does not start with the PNG signature")
    # First chunk after the signature must be IHDR: length(4) type(4) data(13)
    if len(data) < 8 + 8 + 13:
        raise ValueError("entry.png is too short to contain an IHDR chunk")
    ihdr_len = struct.unpack(">I", data[8:12])[0]
    ihdr_type = data[12:16]
    if ihdr_type != b"IHDR" or ihdr_len != 13:
        raise ValueError("first PNG chunk is not a 13-byte IHDR")
    width, height = struct.unpack(">II", data[16:24])
    if width == 0 or height == 0:
        raise ValueError(f"invalid PNG dimensions {width}x{height}")
    if width > MAX_DIM or height > MAX_DIM:
        raise ValueError(f"PNG dimensions {width}x{height} exceed {MAX_DIM}x{MAX_DIM}")
    if not data.endswith(IEND_TRAILER):
        raise ValueError("entry.png does not end with the IEND trailer")
    return width, height


def main(argv):
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    dest = argv[1] if len(argv) > 1 else "/output/entry.png"

    try:
        with open(source, "rb") as fh:
            data = fh.read()
    except OSError as exc:
        return fail(f"cannot read bundled entry.png: {exc}")

    try:
        width, height = validate(data)
    except ValueError as exc:
        return fail(str(exc))

    dest_dir = os.path.dirname(os.path.abspath(dest))
    try:
        os.makedirs(dest_dir, exist_ok=True)
        with open(dest, "wb") as fh:
            fh.write(data)
        with open(dest, "rb") as fh:
            written = fh.read()
    except OSError as exc:
        return fail(f"cannot write {dest}: {exc}")

    if written != data:
        return fail("read-back verification failed: output differs from entry.png")

    digest = hashlib.sha256(data).hexdigest()
    print(f"wrote {dest}: {width}x{height} PNG, {len(data)} bytes, "
          f"sha256 {digest}, verified byte-for-byte")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
