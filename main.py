"""Entry point for the snowman beach picture bounty.

The entry is one original square picture, picture.png (1024x1024):
a snowman on his first day selling ice cream at the beach, melting
in full summer sun while bravely pretending he is not. This script
hands the picture to the grader by copying it into the output
directory, readable by everyone.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUT, exist_ok=True)
    dest = os.path.join(OUT, "picture.png")
    shutil.copyfile(os.path.join(HERE, "picture.png"), dest)
    os.chmod(dest, 0o644)
    size = os.path.getsize(dest)
    print("picture.png (%d bytes) written to %s" % (size, OUT))


if __name__ == "__main__":
    main()
