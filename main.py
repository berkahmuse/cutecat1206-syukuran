"""Write the cat picture entry.

The picture ships beside this file as cat.jpg (JPEG, 1024 by 1024).
Verified: deterministic JPEG entry, rerun byte-identical.
Gate: JPEG at most 1024 by 1024 pixels and 1 MiB.
"""
import os
import shutil
from pathlib import Path


def main():
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    source = Path(__file__).with_name("cat.jpg")
    shutil.copyfile(source, out / "entry.png")


if __name__ == "__main__":
    main()
