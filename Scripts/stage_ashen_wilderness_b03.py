#!/usr/bin/env python3
"""Stage ASH-B03 from its archived batch. Use --check for a read-only comparison."""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import sys
from tempfile import NamedTemporaryFile

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "Tools/Aseprite"))
from environment_art_gate import check_ashen_png, load_ashen_palette

BATCH = ROOT / "Art_Gallery/ai_batches/ashen_wilderness_env_b03"
ENV = ROOT / "Content/Art/Environment"
OUT = ENV / "Sprites/AshenWilderness"
META = ENV / "metadata/ashen_wilderness_b03.json"
MASKS = {f"{i:04b}" for i in range(16)}


def load(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def plan(batch):
    palette = load_ashen_palette()
    standing = load(batch / "export/standing/manifest.json")
    lava = load(batch / "lava_v3/manifest.json")
    lava_tiles = {r["name"]: r for r in lava["tiles"]}
    if len(lava_tiles) != 81 or lava["frame_ms"] != 180 or standing["ppu"] != 1:
        raise ValueError("unexpected B03 animation inventory, frame duration or standing PPU")
    assets, animations, wang, sources = {}, {}, {}, {}

    def add(row, source, digest, tile):
        path = batch / source
        name = path.stem
        group = row["group"] if tile else "Standing"
        if name in assets or not name.startswith("MA_"):
            raise ValueError(f"duplicate or invalid asset name: {name}")
        with Image.open(path) as image:
            try:
                check_ashen_png(image, tile, palette)
            except ValueError as exc:
                raise ValueError(f"{source}: {exc}") from exc
            if list(image.size) != row["size"]:
                raise ValueError(f"{source}: dimensions differ from the batch manifest")
        if sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError(f"{source}: differs from approved SHA-256")
        x, y = row["anchor_px"]
        w, h = row["size"]
        if not (0 <= x < w and 0 <= y < h) or (tile and (x, y) != (32, 32)):
            raise ValueError(f"{source}: invalid anchor {x}, {y}")
        rel = f"Tiles/{group}/{path.name}" if tile else f"Standing/{path.name}"
        sources[rel] = path
        assets[name] = dict(name=name, kind="tile" if tile else "standing", group=group,
                            file=rel, size=row["size"], anchor_px=[x, y],
                            pivot=row.get("pivot", "centre"), sha256=digest)
        return name

    for row in load(batch / "qa/tiles-audited.json"):
        base = row["name"]
        if row["group"] not in ("Base", "Variation", "Special", "Wang"):
            raise ValueError(f"{base}: unknown tile group")
        animated = base in lava_tiles
        if animated != ("frames" in row) or animated != ("lava" in row["material"]):
            raise ValueError(f"{base}: animation inventory differs from lava v3 manifest")
        files = row["frames"] if animated else [row["file"]]
        hashes = row["frame_sha256"] if animated else [row["sha256"]]
        names = [Path(f).stem for f in files]
        phases = ["F01", "F02", "F03", "F04"] if animated else ["static"]
        expected = [f"{base}_{phase}" for phase in phases] if animated else [base]
        if names != expected or len(hashes) != len(files):
            raise ValueError(f"{base}: invalid names, frame count or order")
        if animated:
            if files != lava_tiles[base]["frames"]:
                raise ValueError(f"{base}: frames differ from lava manifest")
            animations[base] = dict(base_name=base, frames=names, frame_ms=lava["frame_ms"])
        for phase, path, digest in zip(phases, files, hashes):
            name = add(row, path, digest, True)
            if row["group"] == "Wang":
                family = wang.setdefault(row["material"], dict(material_a=row["material_a"],
                                         material_b=row["material_b"], frames={}))
                masks = family["frames"].setdefault(phase, {})
                mask = row["mask"]
                if mask in masks or not base.endswith("_M" + mask):
                    raise ValueError(f"{name}: duplicate or incorrect mask {mask}")
                masks[mask] = name

    for row in standing["assets"]:
        if row["name"] != Path(row["file"]).stem:
            raise ValueError(f"standing name mismatch: {row['file']}")
        add(row, row["file"], row["sha256"], False)
    if set(animations) != set(lava_tiles) or len(standing["assets"]) != 29:
        raise ValueError("incomplete B03 inventory")
    if set(wang) != {"ash_scorched", "ash_lava", "basalt_ash", "basalt_scorched"}:
        raise ValueError("incomplete Wang set inventory")
    for family, data in wang.items():
        phases = {"F01", "F02", "F03", "F04"} if family == "ash_lava" else {"static"}
        if set(data["frames"]) != phases or any(set(m) != MASKS for m in data["frames"].values()):
            raise ValueError(f"{family}: missing Wang phase or mask")
    exported = {f for folder in ("export/standing", "export/tiles", "lava_v3/tiles")
                for f in (batch / folder).rglob("*.png")}
    if exported != set(sources.values()):
        raise ValueError(f"export inventory differs from manifests: {exported ^ set(sources.values())}")
    counts = dict(Counter(a["group"] for a in assets.values()), total_png=len(assets),
                  animated_tiles=len(animations), wang_sets=len(wang))
    meta = dict(batch="ashen_wilderness_env_b03", ue_root="/Game/Art/Environment/AshenWilderness",
                pixels_per_unit=1.0, tile_size=64, anchor_origin=standing["anchor_origin"],
                wang_convention="TL TR BL BR; 0 = material_a, 1 = material_b",
                counts=counts, assets=list(assets.values()), animated_tiles=list(animations.values()),
                wang_sets=wang)
    return sources, meta


def put(path, data, check, text=False):
    if path.is_file():
        current = path.read_bytes()
        # Git checks text files out with CRLF on Windows (core.autocrlf); compare text by content.
        if current == data or (text and current.replace(b"\r\n", b"\n") == data):
            return
    if check:
        raise ValueError(f"missing or outdated: {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=path.parent, delete=False) as fp:
        tmp = Path(fp.name)
        try:
            fp.write(data)
        finally:
            fp.close()
            if sys.exc_info()[0] is not None:
                tmp.unlink(missing_ok=True)
    try:
        tmp.replace(path)
    finally:
        tmp.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=BATCH)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    sources, meta = plan(args.source)
    extra = {p.relative_to(OUT).as_posix() for p in OUT.rglob("*.png")} - sources.keys()
    if extra:
        raise ValueError(f"unexpected staged files: {sorted(extra)}")
    for rel, path in sources.items():
        put(OUT / rel, path.read_bytes(), args.check)
    put(META, (json.dumps(meta, indent=2) + "\n").encode(), args.check, text=True)
    print(f"{'Verified' if args.check else 'Staged'} B03: {json.dumps(meta['counts'])}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError) as error:
        sys.exit(str(error))
