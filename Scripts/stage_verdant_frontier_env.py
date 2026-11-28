#!/usr/bin/env python3
# Copyright Project Ascendant. All Rights Reserved.
"""
Stage the approved AI environment batch B01 (Verdant Frontier, 64x64 tiles)
from Art_Gallery/ai_batches/verdant_frontier_env_b01/ into
Content/Art/Environment/Sprites/VerdantFrontier/ with project naming, and write
Content/Art/Environment/metadata/verdant_frontier_b01.json (Wang masks, anchors,
footprints, sha256, provenance).

Plain Python (no Unreal). The Unreal import is Scripts/import_verdant_frontier_env.py.

Usage:  python Scripts/stage_verdant_frontier_env.py [--check]
  --check  verify Content/ matches the batch (sha256 + metadata) without writing.
"""

import argparse
import hashlib
import json
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BATCH = os.path.join(ROOT, "Art_Gallery", "ai_batches", "verdant_frontier_env_b01")
OUT = os.path.join(ROOT, "Content", "Art", "Environment", "Sprites", "VerdantFrontier")
META = os.path.join(ROOT, "Content", "Art", "Environment", "metadata", "verdant_frontier_b01.json")
UE_ROOT = "/Game/Art/Environment/VerdantFrontier"

TILE_SIZE = 64
# Transition sets: batch folder -> (UE set name, material for wang bit 0, material for wang bit 1)
TRANSITIONS = {
    "grass_dirt": ("GrassDirt", "grass", "dirt"),
    "grass_water_v2": ("GrassWater", "grass", "water"),
    "cobble_grass": ("CobbleGrass", "cobble", "grass"),
    "cobble_dirt": ("CobbleDirt", "cobble", "dirt"),
}
BASE_MATERIALS = ["grass", "dirt", "water", "cobble"]


def camel(label):
    return "".join(part.capitalize() for part in label.replace("_", "-").split("-"))


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fp:
        h.update(fp.read())
    return h.hexdigest()


def load(path):
    with open(path, "r", encoding="utf-8") as fp:
        return json.load(fp)


def plan():
    """Return (entries, metadata). Each entry: dict(src, dst_rel, ...)."""
    entries = []
    meta = {
        "schema": "projectascendant.environment_batch.v1",
        "batch": "verdant_frontier_env_b01",
        "approved_by": "Project Lead, 2026-11-28: answered 'Duyệt cả 4 nhóm' in a Claude Code session after viewing Art_Gallery/verdant_frontier_env_b01_review.html",
        "legal_status": "Accepted by Project Lead 2026-11-28 for development use; legal review of model-output terms required before a commercial release (THIRD_PARTY_ASSETS.md §5.3)",
        "decision": "DECISIONS.md §13 (2026-11-28): environment tiles 64x64",
        "tile_size": TILE_SIZE,
        "pixels_per_unit": 1.0,
        "texture_filter": "Nearest",
        "mipmaps": "none",
        "ue_root": UE_ROOT,
        "provenance": {
            "art_source": "AI-generated (Codex CLI image_gen, ChatGPT sign-in)",
            "pipeline": "agent-sprite-forge generate2dmap/generate2dmedia; extract_terrain_tiles.py / extract_prop_pack.py",
            "review_page": "Art_Gallery/verdant_frontier_env_b01_review.html",
            "batch_dir": "Art_Gallery/ai_batches/verdant_frontier_env_b01",
        },
        "wang_convention": "wang = [TL, TR, BL, BR]; 0 = material_a, 1 = material_b; file suffix is 'M' + the 4 bits in that order (the 'M' keeps names out of Unreal's UDIM pattern _1001.._1999)",
        "tiles": {"base": [], "transitions": {}},
        "props": [],
    }

    # 1. Base fills (sha256 from the terrain bundle manifest)
    base_bundle = load(os.path.join(BATCH, "terrain_base", "tiles", "terrain-bundle.json"))
    base_sha = {
        var["path"]: var.get("sha256")
        for terrain in base_bundle["terrains"].values()
        for var in terrain["variants"]
    }
    for mat in BASE_MATERIALS:
        for v in (1, 2, 3):
            fname = f"{mat}-{v}.png"
            if not base_sha.get(fname):
                raise SystemExit(f"terrain_base manifest has no sha256 for {fname}")
            src = os.path.join(BATCH, "terrain_base", "tiles", fname)
            name = f"TILE_VF_{camel(mat)}_{v:02d}"
            rel = f"Tiles/Base/{name}.png"
            entries.append({"src": src, "dst_rel": rel, "expect_sha": base_sha[fname]})
            meta["tiles"]["base"].append({"name": name, "file": rel, "material": mat, "variant": v})

    # 2. Wang transitions
    for folder, (set_name, mat_a, mat_b) in TRANSITIONS.items():
        bundle = load(os.path.join(BATCH, "terrain_transitions", folder, "tiles", "terrain-bundle.json"))
        terrains = bundle["terrains"]
        if len(terrains) != 1:
            raise SystemExit(f"{folder}: expected one wang terrain, found {list(terrains)}")
        variants = list(terrains.values())[0]["variants"]
        if len(variants) != 16:
            raise SystemExit(f"{folder}: expected 16 wang tiles, found {len(variants)}")
        tiles = []
        seen = set()
        for var in variants:
            wang = var["wang"]
            bits = "".join(str(b) for b in wang)
            if bits in seen:
                raise SystemExit(f"{folder}: duplicate wang mask {bits}")
            seen.add(bits)
            src = os.path.join(BATCH, "terrain_transitions", folder, "tiles", var["path"])
            # "M" prefix: a name ending in _1001.._1999 is a UDIM tile to Unreal's importer, which
            # would merge those files into one virtual texture (seen on B01 masks 1001..1111).
            name = f"TILE_VF_{set_name}_M{bits}"
            rel = f"Tiles/Transitions/{set_name}/{name}.png"
            entries.append({"src": src, "dst_rel": rel, "expect_sha": var.get("sha256")})
            tiles.append({"name": name, "file": rel, "wang": wang})
        meta["tiles"]["transitions"][set_name] = {
            "material_a": mat_a,
            "material_b": mat_b,
            "source": f"terrain_transitions/{folder}",
            "tiles": tiles,
        }

    # 3. Forest props (prop-pack manifests)
    for size in ("large", "small"):
        pack_dir = os.path.join(BATCH, "props_forest", size, "pack")
        pack = load(os.path.join(pack_dir, "prop-pack.json"))
        for item in pack["accepted"]:
            label = item["label"]
            src = os.path.join(pack_dir, item["image"])
            name = f"PROP_VF_{camel(label)}"
            rel = f"Props/Forest/{name}.png"
            entries.append({"src": src, "dst_rel": rel, "expect_sha": item.get("sha256")})
            meta["props"].append({
                "name": name, "file": rel, "group": "forest", "label": label,
                "size": item["output_size"], "anchor_px": item["anchor_px"],
                "footprint": item.get("footprint"),
            })

    # 4. Bridges and roadside props
    assets = load(os.path.join(BATCH, "bridge_road", "assets.json"))
    for label, item in assets["items"].items():
        group = "bridge" if item["image"].startswith("bridges/") else "roadside"
        sub = "Bridges" if group == "bridge" else "Roadside"
        src = os.path.join(BATCH, "bridge_road", item["image"])
        name = f"PROP_VF_{camel(label)}"
        rel = f"Props/{sub}/{name}.png"
        entries.append({"src": src, "dst_rel": rel})
        rec = {
            "name": name, "file": rel, "group": group, "label": label,
            "size": item["size"], "anchor_px": item["anchor_px"],
            "footprint": item.get("footprint"),
        }
        if "seam_edges" in item:
            seams = {}
            for side, refs in item["seam_edges"].items():
                out_refs = []
                for ref in refs:
                    target, sep, edge = ref.partition(".")
                    if not sep or target not in assets["items"]:
                        raise SystemExit(f"{label}: bad seam_edges reference {ref!r} (expected '<item>.<edge>')")
                    out_refs.append(f"PROP_VF_{camel(target)}.{edge}")
                seams[side] = out_refs
            rec["seam_edges"] = seams
        meta["props"].append(rec)

    names = [e["dst_rel"] for e in entries]
    if len(names) != len(set(names)):
        raise SystemExit("duplicate destination names")
    return entries, meta


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    entries, meta = plan()
    problems = []
    for e in entries:
        if not os.path.isfile(e["src"]):
            problems.append(f"missing source: {os.path.relpath(e['src'], ROOT)}")
            continue
        src_sha = sha256(e["src"])
        if e.get("expect_sha") and e["expect_sha"] != src_sha:
            problems.append(f"source sha256 differs from its manifest: {os.path.relpath(e['src'], ROOT)}")
        e["sha256"] = src_sha

    if problems:
        print("\n".join(problems))
        return 1

    sha_by_file = {e["dst_rel"]: e["sha256"] for e in entries}
    for rec in meta["tiles"]["base"]:
        rec["sha256"] = sha_by_file[rec["file"]]
    for ts in meta["tiles"]["transitions"].values():
        for rec in ts["tiles"]:
            rec["sha256"] = sha_by_file[rec["file"]]
    for rec in meta["props"]:
        rec["sha256"] = sha_by_file[rec["file"]]
    meta["counts"] = {
        "base_tiles": len(meta["tiles"]["base"]),
        "transition_tiles": sum(len(t["tiles"]) for t in meta["tiles"]["transitions"].values()),
        "props": len(meta["props"]),
        "total_png": len(entries),
    }

    if args.check:
        for e in entries:
            dst = os.path.join(OUT, e["dst_rel"])
            if not os.path.isfile(dst):
                problems.append(f"not staged: {e['dst_rel']}")
            elif sha256(dst) != e["sha256"]:
                problems.append(f"staged file differs from batch: {e['dst_rel']}")
        on_disk = set()
        for d, _, files in os.walk(OUT):
            for f in files:
                on_disk.add(os.path.relpath(os.path.join(d, f), OUT).replace(os.sep, "/"))
        extra = on_disk - set(sha_by_file)
        problems += [f"unexpected file: {x}" for x in sorted(extra)]
        if not os.path.isfile(META) or load(META) != meta:
            problems.append(f"metadata out of date: {os.path.relpath(META, ROOT)}")
        if problems:
            print("\n".join(problems))
            return 1
        print(f"OK: {len(entries)} PNG staged and metadata current")
        return 0

    # Remove files under OUT that are no longer part of the batch (e.g. after a rename).
    if os.path.isdir(OUT):
        for d, _, files in os.walk(OUT):
            for f in files:
                rel = os.path.relpath(os.path.join(d, f), OUT).replace(os.sep, "/")
                if rel not in sha_by_file:
                    os.remove(os.path.join(d, f))
                    print(f"removed stale file: {rel}")
    for e in entries:
        dst = os.path.join(OUT, e["dst_rel"])
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copyfile(e["src"], dst)
    os.makedirs(os.path.dirname(META), exist_ok=True)
    with open(META, "w", encoding="utf-8", newline="\n") as fp:
        json.dump(meta, fp, indent=2, ensure_ascii=False)
        fp.write("\n")
    print(json.dumps(meta["counts"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
