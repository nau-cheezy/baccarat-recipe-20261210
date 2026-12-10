#!/usr/bin/env python3
"""Write the home recipe entry byte-for-byte to the output directory."""

import hashlib
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.txt"


def main() -> int:
    text = SRC.read_bytes()
    if not text:
        print("entry.txt is empty", file=sys.stderr)
        return 1
    if len(text) < 1 or len(text) > 1000:
        print(f"entry length {len(text)} outside 1-1000 characters", file=sys.stderr)
        return 1
    try:
        text.decode("ascii")
    except UnicodeDecodeError:
        print("entry.txt is not pure ASCII", file=sys.stderr)
        return 1
    if text.endswith(b"\n"):
        print("entry.txt must not end with a newline", file=sys.stderr)
        return 1
    if b"\n" in text:
        print("entry must be a single paragraph", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.txt"
    out.write_bytes(text)
    os.chmod(out, 0o644)

    # Read back and verify byte-for-byte.
    back = out.read_bytes()
    if back != text:
        print("output differs from entry.txt", file=sys.stderr)
        return 1
    print(
        f"wrote {out} ({len(back)} bytes, "
        f"sha256 {hashlib.sha256(back).hexdigest()})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
