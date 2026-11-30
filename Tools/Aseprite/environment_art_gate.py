#!/usr/bin/env python3
# ==============================================================================
# environment_art_gate.py: Art Gate Validator for Environment & Foliage Assets
# Package: M6 — Environment & Vegetation Production Foundation
# Project: Project Ascendant (2.5D Isometric Hardcore ARPG MMO on UE 5.8)
# Conforms to: SPEC-ART-2026-09-23-V2
# ==============================================================================

import os
import sys
import glob
import json
from pathlib import Path
from PIL import Image, ImageColor

sys.path.insert(0, os.path.dirname(__file__))
from aseprite_export_pipeline import parse_aseprite_file

MAX_PALETTE_COLORS = 32
MIN_PALETTE_COLORS = 2

def check_binary_alpha(img, name="asset"):
    w, h = img.size
    for y in range(h):
        for x in range(w):
            a = img.getpixel((x, y))[3]
            if 0 < a < 255:
                return False, f"{name}: semi-transparent pixel at ({x}, {y}) with alpha={a} (violates binary alpha)"
    return True, None

KEY_COLOURS = {(255, 0, 255)}  # chroma-key background used by the AI pipeline (#FF00FF)

def check_key_colour_residue(img, name="asset"):
    for count, (r, g, b, a) in (img.getcolors(maxcolors=100000) or []):
        if a > 0 and (r, g, b) in KEY_COLOURS:
            return False, f"{name}: {count} opaque pixel(s) of key colour #{r:02X}{g:02X}{b:02X} left from the background"
    return True, None

def check_palette_budget(img, name="asset"):
    colors = set()
    for c in (img.convert("RGBA").getcolors(maxcolors=100000) or []):
        colors.add(c[1])
    colors.discard((0, 0, 0, 0))
    if len(colors) > MAX_PALETTE_COLORS:
        return False, f"{name}: palette color count {len(colors)} exceeds limit of {MAX_PALETTE_COLORS}"
    if len(colors) < MIN_PALETTE_COLORS:
        return False, f"{name}: palette color count {len(colors)} is suspiciously empty (< {MIN_PALETTE_COLORS})"
    return True, len(colors)

def load_ashen_palette():
    path = Path(__file__).resolve().parents[2] / "design/art/approved-samples/ashen/palette-ash.json"
    palette = json.loads(path.read_text(encoding="utf-8"))
    accents = palette["biome_accents"]
    colours = [c for ramp in palette["core_subset"].values() for c in ramp]
    colours.extend(accents["lava_ramp"]["colours"])
    colours.append(accents["ember_yellow"]["hex"])
    return {ImageColor.getrgb(c) for c in colours}


def check_ashen_png(image, tile, palette):
    if image.format != "PNG":
        raise ValueError("expected a PNG")
    if tile and image.size != (64, 64):
        raise ValueError(f"expected a 64x64 tile, got {image.size}")
    if not tile and image.mode != "RGBA":
        raise ValueError(f"expected an RGBA standing sprite, got {image.mode}")
    colours = image.convert("RGBA").getcolors(maxcolors=image.width * image.height)
    alpha = {rgba[3] for _, rgba in colours}
    if alpha != ({255} if tile else {0, 255}):
        raise ValueError(f"unexpected alpha values {sorted(alpha)}")
    extra = {rgba[:3] for _, rgba in colours if rgba[3]} - palette
    if extra:
        raise ValueError(f"outside approved Ashen palette: {sorted(extra)}")


def check_ashen_inventory(metadata, pngs):
    expected = {asset["file"] for asset in metadata["assets"]}
    issues = [f"AshenWilderness: missing {p}" for p in sorted(expected - pngs)]
    issues.extend(f"AshenWilderness: unexpected {p}" for p in sorted(pngs - expected))
    frames = set()
    for animation in metadata["animated_tiles"]:
        base = animation["base_name"]
        ordered = [f"{base}_F{i:02d}" for i in range(1, 5)]
        if animation["frames"] != ordered or animation["frame_ms"] != 180:
            issues.append(f"{base}: expected F01 through F04 in order at 180 ms each")
        frames.update(ordered)
    lava = {Path(p).stem for p in pngs if p.startswith("Tiles/") and "LAVA" in Path(p).stem}
    if frames != lava:
        issues.append(f"AshenWilderness: lava frame inventory differs: {sorted(frames ^ lava)}")
    return issues


def validate_environment_package(env_dir="Content/Art/Environment"):
    issues = []
    warnings = []
    inspected_count = 0
    passed_count = 0

    print("================================================================================")
    print("Environment Art Gate Validation — Package M6")
    print(f"Target Directory: {env_dir}")
    print("================================================================================")

    # 1. Inspect Individual Sprites
    png_files = sorted(glob.glob(f"{env_dir}/Sprites/**/*.png", recursive=True))
    if not png_files:
        return False, ["No PNG files found in Sprites directory!"]

    meta_file = f"{env_dir}/metadata/environment_metadata.json"
    metadata = {}
    if os.path.exists(meta_file):
        with open(meta_file, "r") as fp:
            metadata = json.load(fp)

    ashen_root = Path(env_dir) / "Sprites/AshenWilderness"
    ashen_meta = Path(env_dir) / "metadata/ashen_wilderness_b03.json"
    if ashen_root.exists() or ashen_meta.exists():
        palette = load_ashen_palette()
        try:
            issues.extend(check_ashen_inventory(
                json.loads(ashen_meta.read_text(encoding="utf-8")),
                {p.relative_to(ashen_root).as_posix() for p in ashen_root.rglob("*.png")}))
        except (OSError, ValueError, KeyError, TypeError) as exc:
            issues.append(f"AshenWilderness: invalid batch metadata ({exc})")

    for p in png_files:
        inspected_count += 1
        rel_name = os.path.relpath(p, env_dir)
        try:
            with Image.open(p) as source:
                if ashen_root in Path(p).parents:
                    check_ashen_png(source, "Tiles" in Path(p).relative_to(ashen_root).parts, palette)
                img = source.convert("RGBA")
        except Exception as e:
            issues.append(f"{rel_name}: {e}")
            continue

        # Alpha check
        ok, err = check_binary_alpha(img, rel_name)
        if not ok:
            issues.append(err)
            continue

        # Key-colour residue check
        ok, err = check_key_colour_residue(img, rel_name)
        if not ok:
            issues.append(err)
            continue

        # Palette check
        ok, p_info = check_palette_budget(img, rel_name)
        if not ok:
            issues.append(p_info)
            continue

        # Bounding box check (non-empty)
        bbox = img.getbbox()
        if not bbox:
            issues.append(f"{rel_name}: fully transparent image (no art content)")
            continue

        # Dimensions check
        # Legacy M6 tiles are 32x32; the Verdant Frontier set (DECISIONS §13, 2026-11-28) is 64x64.
        w, h = img.size
        norm = "/" + rel_name.replace("\\", "/")  # relative to env_dir, so env_dir itself never matches
        if "/Tiles/" in norm:
            expected = (64, 64) if "/VerdantFrontier/" in norm or ashen_root in Path(p).parents else (32, 32)
            if (w, h) != expected:
                issues.append(f"{rel_name}: tile dimensions {w}x{h} != expected {expected[0]}x{expected[1]}")
                continue
        elif "environment_terrain_tileset.png" in p:
            if (w, h) != (128, 128):
                issues.append(f"{rel_name}: atlas dimensions {w}x{h} != expected 128x128")
                continue

        passed_count += 1

    # 2. Inspect Aseprite Master Sources
    ase_files = sorted(glob.glob(f"{env_dir}/Source/*.aseprite"))
    for af in ase_files:
        inspected_count += 1
        rel_name = os.path.relpath(af, env_dir)
        try:
            parsed = parse_aseprite_file(af)
            if not parsed or parsed["num_frames"] < 1:
                issues.append(f"{rel_name}: parsed 0 frames from .aseprite file")
                continue
            passed_count += 1
        except Exception as e:
            issues.append(f"{rel_name}: parse error ({e})")

    # 3. Report
    print(f"\nInspection Summary:")
    print(f"  Total Assets Inspected: {inspected_count}")
    print(f"  Passed:                 {passed_count}")
    print(f"  Failed:                 {len(issues)}")

    if issues:
        print("\nArt Gate: FAIL")
        for i in issues:
            print(f"  [ISSUE] {i}")
        return False, issues
    else:
        print("\nArt Gate: PASS")
        print("  All environment assets satisfy binary alpha, palette budget, and grid constraints!")
        return True, []

if __name__ == "__main__":
    passed, issues = validate_environment_package()
    sys.exit(0 if passed else 1)
