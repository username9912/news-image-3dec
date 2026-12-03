"""Copy the drawn news image to the output directory.

The image (entry.png) was drawn by deterministic code during the build
session; this program ships it unchanged, as the kit rules allow.
"""
import os
import shutil

def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(os.path.join(here, "entry.png"), os.path.join(out_dir, "entry.png"))

if __name__ == "__main__":
    main()
