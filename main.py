#!/usr/bin/env python3
"""Entry program for make.fun bounty news-image-20261206.

"The World in One Day" — Sunday 6 December 2026: a 1024x1024
newspaper front page with 32 sourced stories across 6 regions,
a gold date-check strip, a world map with numbered markers, and
a closing-numbers strip. The poster is bundled as entry.png;
this program only verifies that file thoroughly and copies it
to the output directory as entry.png. Standard library only,
no network, no randomness, deterministic: two runs write the
same bytes.
"""
import hashlib
import os
import struct
import sys
import zlib

POSTER = "entry.png"
LIMIT = 1_048_576
# Filled in once the final poster is sealed (second pass below).
WANT_SHA256 = "69ecb62c272287a27323a1a58f265a769d6dc585364c863642ccaf2dd99b3e38"
WANT_W, WANT_H = 1024, 1024
MAGIC = b"\x89PNG\r\n\x1a\n"


def fail(msg):
    raise SystemExit("entry.py: " + msg)


def read_chunks(blob):
    """Yield (name, payload) for each PNG chunk, checking CRCs."""
    if blob[:8] != MAGIC:
        fail("not a PNG file")
    pos = 8
    seen = []
    while pos < len(blob):
        if pos + 8 > len(blob):
            fail("truncated chunk header")
        size = struct.unpack(">I", blob[pos:pos + 4])[0]
        name = blob[pos + 4:pos + 8]
        start = pos + 8
        end = start + size
        if end + 4 > len(blob):
            fail("chunk %r runs past end of file" % name)
        payload = blob[start:end]
        stored = struct.unpack(">I", blob[end:end + 4])[0]
        if zlib.crc32(name + payload) & 0xFFFFFFFF != stored:
            fail("bad CRC in chunk %r" % name)
        seen.append((name.decode("latin-1"), payload))
        pos = end + 4
    if not seen or seen[-1][0] != "IEND":
        fail("missing IEND chunk")
    return seen


def check_poster(blob):
    if len(blob) > LIMIT:
        fail("poster is %d bytes, over the 1 MiB limit" % len(blob))
    if len(blob) < 50_000:
        fail("poster is suspiciously small (%d bytes)" % len(blob))
    chunks = read_chunks(blob)
    ihdr = next((p for n, p in chunks if n == "IHDR"), None)
    if ihdr is None or len(ihdr) != 13:
        fail("missing or malformed IHDR")
    w, h, depth, colour, comp, filt, interlace = struct.unpack(">IIBBBBB", ihdr)
    if (w, h) != (WANT_W, WANT_H):
        fail("poster is %dx%d, want %dx%d" % (w, h, WANT_W, WANT_H))
    if depth != 8 or colour != 2 or interlace != 0:
        fail("unexpected IHDR: depth %d colour %d interlace %d" % (depth, colour, interlace))
    if not any(n == "IDAT" for n, _ in chunks):
        fail("no IDAT chunk")
    # The decompressed pixel data must match a 1024x1024 RGB image:
    # one filter byte per row plus three bytes per pixel.
    raw = b"".join(p for n, p in chunks if n == "IDAT")
    pixels = zlib.decompress(raw)
    want = WANT_H * (1 + WANT_W * 3)
    if len(pixels) != want:
        fail("pixel data is %d bytes, want %d" % (len(pixels), want))
    got = hashlib.sha256(blob).hexdigest()
    if got != WANT_SHA256:
        fail("sha256 mismatch: got %s" % got)
    return got


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, POSTER), "rb") as fh:
        blob = fh.read()
    digest = check_poster(blob)
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.png"), "wb") as fh:
        fh.write(blob)
    print("entry.png OK: %d bytes, sha256 %s" % (len(blob), digest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
