#!/usr/bin/env python3
"""Build or check the Verdant Frontier B01 Wang corner sprite specification."""

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ART = ROOT / "Content/Art/Environment"
METADATA = ART / "metadata/verdant_frontier_b01.json"
PNG_ROOT = ART / "Sprites/VerdantFrontier"
OUTPUT = ROOT / "Content/Maps/PCG/Autotile_Terrain_64x64_Wang.json"


def sprite_path(ue_root, subdir, entry):
    """Use the package directory and SP_ object name from the B01 importer."""
    png = (PNG_ROOT / entry["file"]).resolve()
    if PNG_ROOT.resolve() not in png.parents or png.suffix != ".png" or not png.is_file():
        raise ValueError(f"Invalid source PNG: {entry['file']}")
    sprite = "SP_" + entry["name"]
    return f"{ue_root}/{subdir}/{sprite}.{sprite}"


def build_spec(meta):
    ue_root = meta["ue_root"]
    bases = {}
    for tile in sorted(meta["tiles"]["base"], key=lambda t: (t["material"], t["variant"])):
        bases.setdefault(tile["material"], []).append({
            "variant": tile["variant"],
            "sprite_path": sprite_path(ue_root, "Tiles/Base", tile),
        })

    transitions = {}
    for set_name, pair in meta["tiles"]["transitions"].items():
        masks = []
        for tile in pair["tiles"]:
            bits = "".join(map(str, tile["wang"]))
            if len(bits) != 4 or set(bits) - {"0", "1"}:
                raise ValueError(f"{tile['name']}: invalid corner bits {bits}")
            # The "M" + bits suffix of the name and file is the B01 convention; it must agree with "wang".
            if not tile["name"].endswith("_M" + bits) or Path(tile["file"]).stem != tile["name"]:
                raise ValueError(f"{tile['name']}: name/file suffix does not match wang bits {bits}")
            masks.append({
                "mask_bits": bits,
                "mask": int(bits, 2),
                "sprite_path": sprite_path(ue_root, f"Tiles/Transitions/{set_name}", tile),
            })
        masks.sort(key=lambda tile: tile["mask"])
        if [tile["mask"] for tile in masks] != list(range(16)):
            raise ValueError(f"{set_name}: expected exactly one tile for each mask 0..15")
        transitions[set_name] = {
            "material_a": pair["material_a"],
            "material_b": pair["material_b"],
            "masks": masks,
        }
    if len(transitions) != 4 or meta["tile_size"] != 64:
        raise ValueError("Expected four B01 transition sets of 64x64 tiles")
    return {
        "tileset_name": meta["batch"],
        "tile_size": meta["tile_size"],
        "pixels_per_unit": meta["pixels_per_unit"],
        "wang_convention": meta["wang_convention"],
        "mask_formula": "mask = 8*TL + 4*TR + 2*BL + BR",
        "ue_root": ue_root,
        "base_tiles": bases,
        "transition_sets": transitions,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify sources and generated file")
    args = parser.parse_args()
    try:
        spec = build_spec(json.loads(METADATA.read_text(encoding="utf-8")))
        output = json.dumps(spec, indent=2, sort_keys=True) + "\n"
        if args.check:
            if OUTPUT.read_text(encoding="utf-8") != output:
                raise ValueError(f"{OUTPUT.name} differs from the generated specification")
            print(f"Verified {OUTPUT.name} (4 sets x 16 masks)")
        else:
            OUTPUT.write_bytes(output.encode("utf-8"))
            print(f"Generated {OUTPUT.name}")
    except (OSError, ValueError, KeyError) as exc:
        print(exc, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
