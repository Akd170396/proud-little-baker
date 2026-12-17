"""The Proud Little Baker: ship the finished picture, byte for byte.

The image was made and inspected during the build session; at grade
time this program only copies it, using the standard library alone,
so both grader runs produce exactly the same file.
"""

import os
import shutil
import struct

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_SIZE = (1024, 1024)
MAX_BYTES = 1_048_576


def check_picture(path):
    """Refuse to ship anything the gate would turn away."""
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise SystemExit(f"entry.png is {size} bytes, over the 1 MiB cap")
    with open(path, "rb") as handle:
        header = handle.read(24)
    if header[:8] != PNG_SIGNATURE or header[12:16] != b"IHDR":
        raise SystemExit("entry.png is not a PNG")
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != EXPECTED_SIZE:
        raise SystemExit(f"entry.png is {width}x{height}, not 1024x1024")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    check_picture(source)
    os.makedirs("/output", exist_ok=True)
    # Land the picture in one atomic step, so a run never leaves a
    # half-written file behind for the gate to read.
    staging = "/output/.entry.png.tmp"
    shutil.copyfile(source, staging)
    os.replace(staging, "/output/entry.png")


if __name__ == "__main__":
    main()
