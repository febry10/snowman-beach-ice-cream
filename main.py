"""Snowman on His First Beach Job: The Melting Ice Cream Seller.

An original children's-book illustration of a cheerful snowman selling
ice cream on a sunny beach, bravely pretending he is not melting.

The entry image ships alongside this script as ``entry.jpg`` (1024x1024
JPEG, 284,380 bytes). This program validates it and copies it byte-for-byte
to ``$MAKEFUN_OUTPUT_DIR/entry.png`` (fallback ``/output/entry.png``).

Deterministic, Python 3 standard library only.
"""

import os

ENTRY_FILENAME = "entry.jpg"
OUTPUT_FILENAME = "entry.png"
JPEG_MAGIC = b"\xff\xd8\xff"
MAX_BYTES = 1_048_576  # 1 MiB scorer gate


def entry_path():
    """Absolute path of the image shipped next to this script."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, ENTRY_FILENAME)


def output_path():
    """Output directory from the environment, falling back to /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, OUTPUT_FILENAME)


def read_and_validate(path):
    """Read the entry image and refuse anything the scorer would reject."""
    with open(path, "rb") as f:
        data = f.read()
    if not data.startswith(JPEG_MAGIC):
        raise ValueError("entry image is not a valid JPEG (bad magic bytes)")
    if len(data) > MAX_BYTES:
        raise ValueError(
            "entry image is %d bytes, over the 1 MiB gate" % len(data)
        )
    if len(data) == 0:
        raise ValueError("entry image is empty")
    return data


def main():
    data = read_and_validate(entry_path())
    out = output_path()
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "wb") as f:
        f.write(data)
    print("wrote %s (%d bytes)" % (out, len(data)))


if __name__ == "__main__":
    main()
