#!/usr/bin/env python3
# Copyright Project Ascendant. All Rights Reserved.
"""
Unreal Engine automation: import the approved Verdant Frontier environment batch B01
(64x64 tiles, Wang transitions, forest / bridge / roadside props) into Paper2D.

Reads Content/Art/Environment/metadata/verdant_frontier_b01.json (written by
Scripts/stage_verdant_frontier_env.py) and creates, under /Game/Art/Environment/VerdantFrontier/:
  - T_<name>   UTexture2D  (Nearest filter, no mipmaps, no virtual texture streaming,
                            Pixels2D LOD group, UserInterface2D (RGBA) compression)
  - SP_<name>  UPaperSprite (PPU 1.0; tiles pivot centre, props pivot = anchor_px)
Then re-loads every asset, verifies those settings and the texture size against the
metadata, and writes Saved/VerdantFrontier/import_report.json.

Run headless (exit status 0 when every asset verifies, 1 otherwise):
  UnrealEditor-Cmd ProjectAscendant.uproject -run=pythonscript -script=Scripts/import_verdant_frontier_env.py -unattended -nosplash -nullrhi
Run in an open editor (the editor stays open; result in Output Log lines tagged [VF]):
  UnrealEditor ProjectAscendant.uproject -ExecCmds="py Scripts/import_verdant_frontier_env.py"
Do not use -ExecutePythonScript for this: the editor closes when that script ends.
"""

import json
import os
import sys

TILE_SIZE_FALLBACK = 64


def run():
    try:
        import unreal
    except ImportError:
        print("[ERROR] This script must be run inside Unreal Editor (-run=pythonscript or the py console command)")
        return 1

    project_dir = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir())
    meta_path = os.path.join(project_dir, "Content", "Art", "Environment", "metadata", "verdant_frontier_b01.json")
    disk_root = os.path.join(project_dir, "Content", "Art", "Environment", "Sprites", "VerdantFrontier")
    report_path = os.path.join(project_dir, "Saved", "VerdantFrontier", "import_report.json")

    with open(meta_path, "r", encoding="utf-8") as fp:
        meta = json.load(fp)
    ue_root = meta["ue_root"]
    ppu = float(meta["pixels_per_unit"])
    tile = int(meta.get("tile_size", TILE_SIZE_FALLBACK))

    # Every asset: (name, rel_file, ue_subdir, pivot, expected_size); pivot None = centre
    items = []
    for t in meta["tiles"]["base"]:
        items.append((t["name"], t["file"], "Tiles/Base", None, [tile, tile]))
    for set_name, ts in meta["tiles"]["transitions"].items():
        for t in ts["tiles"]:
            items.append((t["name"], t["file"], f"Tiles/Transitions/{set_name}", None, [tile, tile]))
    for p in meta["props"]:
        sub = os.path.dirname(p["file"])  # Props/Forest | Props/Bridges | Props/Roadside
        items.append((p["name"], p["file"], sub, tuple(p["anchor_px"]), list(p["size"])))

    unreal.log(f"[VF] Importing {len(items)} textures into {ue_root}")
    asset_tools = unreal.AssetToolsHelpers.get_asset_tools()
    eal = unreal.EditorAssetLibrary

    # 1. Import textures
    tasks = []
    for name, rel, sub, _, _ in items:
        t = unreal.AssetImportTask()
        t.set_editor_property("filename", os.path.join(disk_root, rel.replace("/", os.sep)))
        t.set_editor_property("destination_path", f"{ue_root}/{sub}")
        t.set_editor_property("destination_name", f"T_{name}")
        t.set_editor_property("replace_existing", True)
        t.set_editor_property("automated", True)
        t.set_editor_property("save", False)
        tasks.append(t)
    asset_tools.import_asset_tasks(tasks)

    pivot_centre = unreal.SpritePivotMode.CENTER_CENTER
    pivot_custom = unreal.SpritePivotMode.CUSTOM

    # 2a. Texture settings, applied in this order and re-checked after saving.
    # virtual_texture_streaming must be turned off before mip_gen_settings: while it is on, the
    # engine silently turns TMGS_NO_MIPMAPS back into TMGS_SIMPLE_AVERAGE (a virtual texture needs
    # mips). The B01 import left it on for 28 transition textures; why only those is not known.
    wanted = {
        "virtual_texture_streaming": False,
        "lod_group": unreal.TextureGroup.TEXTUREGROUP_PIXELS2D,
        "compression_settings": unreal.TextureCompressionSettings.TC_EDITOR_ICON,
        "filter": unreal.TextureFilter.TF_NEAREST,
        "mip_gen_settings": unreal.TextureMipGenSettings.TMGS_NO_MIPMAPS,
    }
    pending = [f"{ue_root}/{sub}/T_{name}" for name, _, sub, _, _ in items]
    for attempt in range(1, 4):
        still_wrong = []
        for tex_pkg in pending:
            tex = eal.load_asset(tex_pkg)
            if tex is None:
                still_wrong.append(tex_pkg)
                continue
            if all(tex.get_editor_property(k) == v for k, v in wanted.items()):
                continue
            for k, v in wanted.items():  # dict order: virtual_texture_streaming first
                tex.set_editor_property(k, v)
            eal.save_asset(tex_pkg, only_if_is_dirty=False)
            still_wrong.append(tex_pkg)
        unreal.log(f"[VF] texture settings pass {attempt}: {len(still_wrong)} texture(s) needed changes")
        if not still_wrong:
            break
        pending = still_wrong
    # Anything still wrong after the last pass is reported by step 3.

    # 2b. Sprites. Deleting and recreating a sprite guarantees its source region matches the
    # texture, but delete_asset force-deletes and nulls references. So:
    #  - in an interactive editor, never delete: unsaved in-memory references (e.g. a sprite
    #    placed in an open, unsaved level) are invisible to the asset registry; update in place;
    #  - under the commandlet, wait for the asset registry, then delete only sprites that no other
    #    package references; referenced ones are updated in place.
    # Step 3 reports any sprite whose source region no longer matches its texture.
    allow_delete = _is_pythonscript_commandlet()
    if allow_delete:
        unreal.AssetRegistryHelpers.get_asset_registry().wait_for_completion()
    for name, rel, sub, anchor, _ in items:
        tex_pkg = f"{ue_root}/{sub}/T_{name}"
        tex = eal.load_asset(tex_pkg)
        if tex is None:
            unreal.log_error(f"[VF] texture missing after import: {tex_pkg}")
            continue

        sp_pkg = f"{ue_root}/{sub}/SP_{name}"
        sp = None
        if eal.does_asset_exist(sp_pkg):
            referencers = []
            if allow_delete:
                referencers = [r for r in eal.find_package_referencers_for_asset(sp_pkg, False) if r != sp_pkg]
            if not allow_delete or referencers:
                if referencers:
                    unreal.log_warning(f"[VF] {sp_pkg} is referenced by {len(referencers)} package(s); updating in place")
                sp = eal.load_asset(sp_pkg)
            elif not eal.delete_asset(sp_pkg):
                unreal.log_error(f"[VF] could not delete old sprite {sp_pkg}")
                continue
        if sp is None:
            factory = unreal.PaperSpriteFactory()
            try:
                factory.set_editor_property("initial_texture", tex)
            except Exception:
                pass
            sp = asset_tools.create_asset(f"SP_{name}", f"{ue_root}/{sub}", unreal.PaperSprite, factory)
        if sp is None:
            unreal.log_error(f"[VF] could not create sprite {sp_pkg}")
            continue
        sp.set_editor_property("source_texture", tex)
        sp.set_editor_property("pixels_per_unreal_unit", ppu)
        if anchor is None:
            sp.set_editor_property("pivot_mode", pivot_centre)
        else:
            sp.set_editor_property("pivot_mode", pivot_custom)
            sp.set_editor_property("custom_pivot_point", unreal.Vector2D(float(anchor[0]), float(anchor[1])))
        eal.save_asset(sp_pkg, only_if_is_dirty=False)

    # 3. Verify by re-loading
    problems = []
    records = []
    for name, rel, sub, anchor, size in items:
        tex_pkg = f"{ue_root}/{sub}/T_{name}"
        sp_pkg = f"{ue_root}/{sub}/SP_{name}"
        tex = eal.load_asset(tex_pkg)
        sp = eal.load_asset(sp_pkg)
        rec = {"name": name, "texture": tex_pkg, "sprite": sp_pkg}
        if tex is None or sp is None:
            problems.append(f"{name}: missing texture or sprite")
            records.append(rec)
            continue
        rec["size"] = [tex.blueprint_get_size_x(), tex.blueprint_get_size_y()]
        if rec["size"] != size:
            problems.append(f"{name}: texture size {rec['size']} != metadata {size}")
        for key, want in wanted.items():
            got = tex.get_editor_property(key)
            rec[key] = str(got)
            if got != want:
                problems.append(f"{name}: {key} is {got} (expected {want})")
        try:
            dim = sp.get_editor_property("source_dimension")
            rec["sprite_source_dimension"] = [dim.x, dim.y]
            if [dim.x, dim.y] != [float(size[0]), float(size[1])]:
                problems.append(f"{name}: sprite source dimension {rec['sprite_source_dimension']} != {size}")
        except Exception as exc:
            rec["sprite_source_dimension"] = None
            problems.append(f"{name}: sprite source dimension not readable from Python ({exc})")
        rec["ppu"] = sp.get_editor_property("pixels_per_unreal_unit")
        rec["pivot_mode"] = str(sp.get_editor_property("pivot_mode"))
        src = sp.get_editor_property("source_texture")
        rec["sprite_texture"] = src.get_path_name() if src else None
        if abs(rec["ppu"] - ppu) > 1e-6:
            problems.append(f"{name}: ppu {rec['ppu']}")
        if src is None or src.get_path_name() != tex.get_path_name():
            problems.append(f"{name}: sprite source texture {rec['sprite_texture']}")
        if anchor is None:
            if sp.get_editor_property("pivot_mode") != pivot_centre:
                problems.append(f"{name}: pivot {rec['pivot_mode']} (expected centre)")
        else:
            cp = sp.get_editor_property("custom_pivot_point")
            rec["custom_pivot"] = [cp.x, cp.y]
            if sp.get_editor_property("pivot_mode") != pivot_custom or [cp.x, cp.y] != [float(anchor[0]), float(anchor[1])]:
                problems.append(f"{name}: pivot {rec['pivot_mode']} {rec['custom_pivot']} (expected custom {list(anchor)})")
        records.append(rec)

    os.makedirs(os.path.dirname(report_path), exist_ok=True)
    with open(report_path, "w", encoding="utf-8") as fp:
        json.dump({"count": len(items), "problems": problems, "assets": records}, fp, indent=2)

    if problems:
        for p in problems:
            unreal.log_error(f"[VF] {p}")
        unreal.log_error(f"[VF] FAILED: {len(problems)} problem(s), report {report_path}")
        return 1
    unreal.log(f"[VF] PASSED: {len(items)} textures + {len(items)} sprites verified, report {report_path}")
    return 0


def _is_pythonscript_commandlet():
    try:
        import unreal
        return "-run=pythonscript" in unreal.SystemLibrary.get_command_line().lower()
    except Exception:
        # Unknown: assume an interactive editor, where SystemExit would close the editor.
        return False


if __name__ == "__main__":
    code = run()
    # Exit status only under the pythonscript commandlet; in an interactive editor SystemExit
    # would close the editor, so failures are reported through the [VF] log lines instead.
    if code and _is_pythonscript_commandlet():
        sys.exit(code)
