"""Dog Pretending It Never Touched the Sofa Cushion.

Copies the bundled cartoon (dog.png, sitting next to this file)
to /output/entry.png for the make.fun one-image gate.
"""

import os
import shutil


MAX_BYTES = 1048576  # 1 MiB gate limit
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def check_bundled_image(source):
    """Fail loudly if the bundled cartoon is missing or off-spec."""
    if not os.path.isfile(source):
        raise FileNotFoundError("bundled image not found: " + source)
    size = os.path.getsize(source)
    if size == 0 or size > MAX_BYTES:
        raise ValueError("bundled image size out of gate range: %d" % size)
    with open(source, "rb") as handle:
        if handle.read(len(PNG_SIGNATURE)) != PNG_SIGNATURE:
            raise ValueError("bundled image is not a PNG")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "dog.png")
    check_bundled_image(source)
    os.makedirs("/output", exist_ok=True)
    # Overwrite only entry.png by name; leave anything else in /output alone.
    shutil.copyfile(source, "/output/entry.png")


if __name__ == "__main__":
    main()
