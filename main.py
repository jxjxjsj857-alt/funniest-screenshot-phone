#!/usr/bin/env python3
"""Entry program for make.fun's "Funniest Screenshot On Your Phone".

What it does: it takes the finished phone screenshot that ships in this
repository as entry.png, proves the file is a complete and well-formed
PNG inside the competition's caps, and copies its bytes unchanged to the
output directory. Both grading runs therefore write byte-identical files.

The checks it performs, in order:
  1. the file is no larger than the 1 MiB cap in the rules;
  2. it starts with the eight-byte PNG signature;
  3. its IHDR chunk describes an image no larger than 1024 by 1024;
  4. every chunk in the file carries a correct CRC-32;
  5. the chunk chain ends with IEND and nothing follows it.

It uses only the Python 3 standard library, opens no network connection,
and reads no file other than entry.png. Run it locally with:
  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
import struct
import zlib

# --- Limits from the competition rules -------------------------------------

IMAGE_NAME = "entry.png"
MAX_WIDTH = 1024
MAX_HEIGHT = 1024
MAX_FILE_BYTES = 1024 * 1024

# A PNG file is an 8-byte signature followed by chunks shaped as
# [length:4][type:4][data:length][crc:4]. The CRC covers type plus data.
SIGNATURE = bytes.fromhex("89504e470d0a1a0a")
IHDR_LENGTH = 13
CHUNK_OVERHEAD = 12  # length, type and crc fields; data excluded.


def die(reason):
    """Fail the run with the reason entry.png broke a rule."""
    raise SystemExit("entry.png failed validation: " + reason)


def read_header(data):
    """Return (width, height) from the IHDR chunk, or fail."""
    if len(data) < len(SIGNATURE) + CHUNK_OVERHEAD + IHDR_LENGTH:
        die("file is too short to hold a PNG header")
    if data[: len(SIGNATURE)] != SIGNATURE:
        die("does not start with the PNG signature")
    length = struct.unpack(">I", data[8:12])[0]
    chunk_type = data[12:16]
    if chunk_type != b"IHDR" or length != IHDR_LENGTH:
        die("first chunk is not a 13-byte IHDR")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def check_dimensions(width, height):
    """The gate allows at most 1024 by 1024 pixels."""
    if width == 0 or height == 0:
        die("has a zero dimension")
    if width > MAX_WIDTH or height > MAX_HEIGHT:
        die("must be at most %dx%d, got %dx%d"
            % (MAX_WIDTH, MAX_HEIGHT, width, height))


def walk_chunks(data):
    """Check every chunk's CRC and that IEND ends the file exactly."""
    offset = len(SIGNATURE)
    saw_iend = False
    while offset + CHUNK_OVERHEAD <= len(data):
        data_length = struct.unpack(">I", data[offset:offset + 4])[0]
        chunk_type = data[offset + 4:offset + 8]
        chunk_end = offset + CHUNK_OVERHEAD + data_length
        if chunk_end > len(data):
            die("chunk %r runs past the end of the file"
                % chunk_type.decode("latin1"))
        stored_crc = struct.unpack(
            ">I", data[offset + 8 + data_length:chunk_end])[0]
        actual_crc = zlib.crc32(data[offset + 4:offset + 8 + data_length])
        if stored_crc != actual_crc & 0xFFFFFFFF:
            die("chunk %r has a bad CRC" % chunk_type.decode("latin1"))
        offset = chunk_end
        if chunk_type == b"IEND":
            saw_iend = True
            break
    if not saw_iend:
        die("no terminating IEND chunk")
    if offset != len(data):
        die("bytes follow the IEND chunk")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    image_path = os.path.join(here, IMAGE_NAME)
    with open(image_path, "rb") as handle:
        data = handle.read()
    if len(data) > MAX_FILE_BYTES:
        die("is %d bytes, over the 1 MiB cap" % len(data))
    width, height = read_header(data)
    check_dimensions(width, height)
    walk_chunks(data)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, IMAGE_NAME)
    shutil.copyfile(image_path, out_path)
    with open(out_path, "rb") as handle:
        written = handle.read()
    if written != data:
        raise SystemExit("output copy at %s differs from %s"
                         % (out_path, IMAGE_NAME))
    print("wrote %s (%dx%d, %d bytes)" % (out_path, width, height, len(data)))


if __name__ == "__main__":
    main()
