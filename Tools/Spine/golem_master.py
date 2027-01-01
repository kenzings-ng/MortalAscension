"""Read the explicit master image used by the fixed Stone Golem masks."""

import argparse
from pathlib import Path

from PIL import Image


def read_master():
    parser = argparse.ArgumentParser(description="Stone Golem segmentation")
    parser.add_argument("--master", type=Path, required=True,
                        help="Approved 1024x1024 PNG aligned with the Stone Golem masks")
    path = parser.parse_args().master
    try:
        with Image.open(path) as image:
            if image.format != "PNG" or image.size != (1024, 1024):
                parser.error("--master requires a 1024x1024 PNG for the fixed masks")
            return image.convert("RGBA")
    except (OSError, ValueError) as error:
        parser.error(f"Cannot read --master {path}: {error}")
