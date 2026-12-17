"""Deny Everything: The Cat on the Keyboard.

Writes the entry picture: an orange cat sitting on a computer keyboard,
caught in the act with an innocent denying expression, one paw still on
the keys and the other raised in denial, while the screen glows with the
gibberish it just typed next to a SEND button and a DO NOT SIT sticky
note. The picture ships in this repository as cat.jpg (1024x1024 JPEG);
this program copies it to entry.png in the output directory.
"""

import os
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    asset = os.path.join(here, "cat.jpg")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.png")
    with open(asset, "rb") as source:
        data = source.read()
    with open(output_path, "wb") as output_file:
        output_file.write(data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
