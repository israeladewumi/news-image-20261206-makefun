"""Entry program for the make.fun news-image-20261206 bounty.

The repository holds the finished front-page picture (entry.png,
composed by compose.py from the illustrations in art/). This program
copies that picture to the output directory under the required name.
It uses only the Python standard library and writes identical bytes
on every run.
"""

import os
import shutil
import sys

MAX_BYTES = 1048576
MAX_EDGE = 1024


def destination_dir():
    """The grader collects from /output; a local override helps testing."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def warn_if_over_limits(path):
    """Report gate-limit problems on stderr without stopping the copy."""
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        print("entry.png is %d bytes, over the %d cap" % (size, MAX_BYTES),
              file=sys.stderr)
    with open(path, "rb") as handle:
        head = handle.read(32)
    is_png = head[:8] == b"\x89PNG\r\n\x1a\n" and head[12:16] == b"IHDR"
    if is_png:
        width = int.from_bytes(head[16:20], "big")
        height = int.from_bytes(head[20:24], "big")
        if width > MAX_EDGE or height > MAX_EDGE:
            print("entry.png is %dx%d, over %dx%d"
                  % (width, height, MAX_EDGE, MAX_EDGE), file=sys.stderr)
    elif head[:3] != b"\xff\xd8\xff":
        print("entry.png is neither PNG nor JPEG by its first bytes",
              file=sys.stderr)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    target = os.path.join(destination_dir(), "entry.png")
    os.makedirs(destination_dir(), exist_ok=True)
    shutil.copyfile(source, target)
    warn_if_over_limits(source)
    return 0


if __name__ == "__main__":
    sys.exit(main())
