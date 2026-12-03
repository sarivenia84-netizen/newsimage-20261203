"""Write the bundled PNG to the output directory."""

import base64
import os
from pathlib import Path

_PNG_B64 = (Path(__file__).resolve().parent / "payload.b64").read_text().strip()


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.png", "wb") as output:
        output.write(base64.b64decode(_PNG_B64))


if __name__ == "__main__":
    main()
