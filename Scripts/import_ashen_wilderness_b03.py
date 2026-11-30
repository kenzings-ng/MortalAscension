#!/usr/bin/env python3
"""Import the staged ASH-B03 batch (Content/Art/Environment/Sprites/AshenWilderness) into Paper2D.

Reads Content/Art/Environment/metadata/ashen_wilderness_b03.json (written by
Scripts/stage_ashen_wilderness_b03.py), creates T_/SP_ assets and FB_ lava flipbooks under
/Game/Art/Environment/AshenWilderness/, verifies them and writes Saved/AshenWilderness/import_report.json.

Run headless (exit status 0 when every asset verifies, 1 otherwise; verification reloads from disk):
  UnrealEditor-Cmd ProjectAscendant.uproject -run=pythonscript -script=Scripts/import_ashen_wilderness_b03.py -unattended -nosplash -nullrhi
In an open editor (verifies the in-memory objects; result in Output Log lines tagged [ASH-B03]):
  UnrealEditor ProjectAscendant.uproject -ExecCmds="py Scripts/import_ashen_wilderness_b03.py"
"""
from hashlib import sha256
import json
from math import isclose
from pathlib import Path
import sys

import unreal


LIB = unreal.EditorAssetLibrary
UE_ROOT = "/Game/Art/Environment/AshenWilderness"


def package(row, prefix, name=None):
    folder = row["file"].rsplit("/", 1)[0]
    return f"{UE_ROOT}/{folder}/{prefix}_{name or row['name']}"


def required(path, cls):
    asset = LIB.load_asset(path)
    if not isinstance(asset, cls):
        raise ValueError(f"could not load {cls.__name__} at {path}")
    return asset


def open_or_create(path, cls, factory):
    # The registry has finished scanning. Preserve package identity on every rerun,
    # including sprites referenced by flipbooks, maps or an unsaved editor object.
    if LIB.does_asset_exist(path):
        return required(path, cls)
    folder, name = path.rsplit("/", 1)
    asset = unreal.AssetToolsHelpers.get_asset_tools().create_asset(name, folder, cls, factory)
    if asset is None:
        raise ValueError(f"could not create {path}")
    return asset


def save(asset):
    if not LIB.save_loaded_asset(asset, only_if_is_dirty=False):
        raise ValueError(f"could not save {asset.get_path_name()}")


def texture_settings():
    # VT must be off before the editor will retain NoMipmaps.
    return {
        "virtual_texture_streaming": False,
        "lod_group": unreal.TextureGroup.TEXTUREGROUP_PIXELS2D,
        "compression_settings": unreal.TextureCompressionSettings.TC_EDITOR_ICON,
        "filter": unreal.TextureFilter.TF_NEAREST,
        "mip_gen_settings": unreal.TextureMipGenSettings.TMGS_NO_MIPMAPS,
    }


def import_textures(rows, disk):
    tasks = []
    for row in rows:
        path = disk / row["file"]
        if sha256(path.read_bytes()).hexdigest() != row["sha256"]:
            raise ValueError(f"staged PNG differs from approved SHA-256: {path}")
        folder, name = package(row, "T").rsplit("/", 1)
        task = unreal.AssetImportTask()
        task.set_editor_property("filename", str(path))
        task.set_editor_property("destination_path", folder)
        task.set_editor_property("destination_name", name)
        # Interchange may ignore destination_name. The texture factory honours it.
        task.set_editor_property("factory", unreal.TextureFactory())
        task.set_editor_property("replace_existing", True)
        task.set_editor_property("automated", True)
        task.set_editor_property("save", False)
        tasks.append(task)
    unreal.AssetToolsHelpers.get_asset_tools().import_asset_tasks(tasks)
    for row, task in zip(rows, tasks):
        objects = task.get_objects()
        path = package(row, "T")
        if len(objects) != 1 or objects[0].get_path_name() != f"{path}.T_{row['name']}":
            raise ValueError(f"{path}: import produced {[o.get_path_name() for o in objects]}")


def configure_sprite(row, wanted):
    tex = required(package(row, "T"), unreal.Texture2D)
    for key, value in wanted.items():
        if tex.get_editor_property(key) != value:
            tex.set_editor_property(key, value)
    save(tex)
    sp = open_or_create(package(row, "SP"), unreal.PaperSprite, unreal.PaperSpriteFactory())
    sp.set_editor_property("source_texture", tex)
    sp.set_editor_property("source_uv", unreal.Vector2D(0, 0))
    sp.set_editor_property("source_dimension", unreal.Vector2D(*row["size"]))
    sp.set_editor_property("pixels_per_unreal_unit", 1.0)
    if row["kind"] == "standing":
        sp.set_editor_property("pivot_mode", unreal.SpritePivotMode.CUSTOM)
        sp.set_editor_property("custom_pivot_point", unreal.Vector2D(*row["anchor_px"]))
    else:
        sp.set_editor_property("pivot_mode", unreal.SpritePivotMode.CENTER_CENTER)
    save(sp)


def animation_paths(clip, by_name):
    base = clip["base_name"]
    ordered = [f"{base}_F{i:02d}" for i in range(1, 5)]
    if clip["frames"] != ordered or clip["frame_ms"] != 180:
        raise ValueError(f"{base}: expected four ordered frames at 180 ms each")
    return package(by_name[ordered[0]], "FB", base), [package(by_name[n], "SP") for n in ordered]


def configure_flipbook(path, sprites):
    keys = []
    for sprite_path in sprites:
        key = unreal.PaperFlipbookKeyFrame()
        key.set_editor_property("sprite", required(sprite_path, unreal.PaperSprite))
        key.set_editor_property("frame_run", 1)
        keys.append(key)
    fb = open_or_create(path, unreal.PaperFlipbook, unreal.PaperFlipbookFactory())
    fb.set_editor_property("key_frames", keys)
    fb.set_editor_property("frames_per_second", 1000.0 / 180)
    save(fb)


def xy(vector):
    return [vector.x, vector.y]


def verify_sprite(row, wanted, problems):
    tp, spath = package(row, "T"), package(row, "SP")
    tex, sp = required(tp, unreal.Texture2D), required(spath, unreal.PaperSprite)
    rec = dict(name=row["name"], texture=tp, sprite=spath)
    for key, expected in wanted.items():
        actual = tex.get_editor_property(key)
        rec[key] = str(actual)
        if actual != expected:
            problems.append(f"{tp}: {key} = {actual}, expected {expected}")
    src = sp.get_editor_property("source_texture")
    mode = sp.get_editor_property("pivot_mode")
    rec.update(size=[tex.blueprint_get_size_x(), tex.blueprint_get_size_y()],
               sprite_size=xy(sp.get_editor_property("source_dimension")),
               source_uv=xy(sp.get_editor_property("source_uv")),
               source_texture=src.get_path_name() if src else None,
               ppu=sp.get_editor_property("pixels_per_unreal_unit"), pivot_mode=str(mode))
    if rec["size"] != row["size"] or rec["sprite_size"] != row["size"] or rec["source_uv"] != [0, 0]:
        problems.append(f"{spath}: texture or sprite rectangle differs from {row['size']}")
    if src != tex or rec["ppu"] != 1:
        problems.append(f"{spath}: source texture or PPU mismatch")
    if row["kind"] == "standing":
        rec["anchor_px"] = xy(sp.get_editor_property("custom_pivot_point"))
        if mode != unreal.SpritePivotMode.CUSTOM or rec["anchor_px"] != row["anchor_px"]:
            problems.append(f"{spath}: ground pivot differs from {row['anchor_px']}")
    elif mode != unreal.SpritePivotMode.CENTER_CENTER:
        problems.append(f"{spath}: expected centre pivot")
    return rec


def verify_flipbook(path, sprites, problems):
    fb = required(path, unreal.PaperFlipbook)
    fps = fb.get_editor_property("frames_per_second")
    actual, runs = [], []
    for key in fb.get_editor_property("key_frames"):
        sp = key.get_editor_property("sprite")
        actual.append(sp.get_path_name() if sp else None)
        runs.append(key.get_editor_property("frame_run"))
    expected = [f"{s}.{s.rsplit('/', 1)[1]}" for s in sprites]
    if actual != expected or runs != [1, 1, 1, 1] or not isclose(fps, 1000 / 180, abs_tol=1e-5):
        problems.append(f"{path}: incorrect frame count, order, duration or rate")
    return dict(flipbook=path, frames=actual, frame_runs=runs, fps=fps)


def import_batch(project, report, commandlet):
    env = project / "Content/Art/Environment"
    meta = json.loads((env / "metadata/ashen_wilderness_b03.json").read_text(encoding="utf-8"))
    rows = meta["assets"]
    by_name = {row["name"]: row for row in rows}
    clips = [animation_paths(clip, by_name) for clip in meta["animated_tiles"]]
    if len(by_name) != len(rows) or len(rows) != 467 or len(clips) != 81:
        raise ValueError("expected 467 distinct assets and 81 lava animations")
    registry = unreal.AssetRegistryHelpers.get_asset_registry()
    registry.wait_for_completion()
    import_textures(rows, env / "Sprites/AshenWilderness")
    wanted = texture_settings()
    packages = []
    for row in rows:
        configure_sprite(row, wanted)
        packages.extend([package(row, "T"), package(row, "SP")])
    for path, sprites in clips:
        configure_flipbook(path, sprites)
        packages.append(path)

    if commandlet:
        # Drop saved packages together so flipbook -> sprite -> texture references
        # within the batch can be released before the verification load.
        loaded = [LIB.load_asset(p).get_outermost() for p in packages]
        unloaded, error = unreal.EditorLoadingAndSavingUtils.unload_packages(loaded)
        if not unloaded or str(error):
            raise ValueError(f"could not unload saved packages for verification: {error}")
    for row in rows:
        try:
            report["assets"].append(verify_sprite(row, wanted, report["problems"]))
        except Exception as exc:
            report["problems"].append(f"{row['name']}: {exc}")
    for path, sprites in clips:
        try:
            report["flipbooks"].append(verify_flipbook(path, sprites, report["problems"]))
        except Exception as exc:
            report["problems"].append(f"{path}: {exc}")


def run(commandlet):
    project = Path(unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir()))
    output = project / "Saved/AshenWilderness/import_report.json"
    report = dict(assets=[], flipbooks=[], problems=[])
    try:
        import_batch(project, report, commandlet)
    except Exception as exc:
        report["problems"].append(str(exc))
    report["passed"] = not report["problems"]
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    for problem in report["problems"]:
        unreal.log_error(f"[ASH-B03] {problem}")
    unreal.log(f"[ASH-B03] {'PASS' if report['passed'] else 'FAIL'}: {output}")
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    headless = "-run=pythonscript" in unreal.SystemLibrary.get_command_line().lower()
    result = run(headless)
    if result and headless:
        sys.exit(result)
