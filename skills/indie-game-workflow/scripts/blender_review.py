"""Write a reproducible camera record for the active saved scene. Run inside Blender."""

import hashlib
import json
import sys
from pathlib import Path

import bpy


def review():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if len(args) != 1 or Path(args[0]).suffix.lower() != ".json":
        raise ValueError("Pass one new .json path after --")
    output = Path(args[0])
    if not bpy.data.filepath or bpy.data.is_dirty:
        raise ValueError("Reopen a saved .blend before recording a review")
    source = Path(bpy.data.filepath)
    scene = bpy.context.scene
    if scene.camera is None or scene.camera.type != "CAMERA":
        raise ValueError("Set an active scene camera before review")
    camera = scene.camera.evaluated_get(bpy.context.evaluated_depsgraph_get())
    lens = camera.data
    render = scene.render
    view = scene.view_settings
    with source.open("rb") as stream:
        digest = hashlib.sha256()
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    record = {
        "blend": source.name,
        "sha256": digest.hexdigest(),
        "blender": bpy.app.version_string,
        "scene": scene.name,
        "frame": scene.frame_current,
        "camera": camera.name,
        "type": lens.type,
        "lens_mm": lens.lens,
        "ortho_scale": lens.ortho_scale,
        "sensor": [lens.sensor_fit, lens.sensor_width, lens.sensor_height],
        "shift": [lens.shift_x, lens.shift_y],
        "world_matrix": [list(row) for row in camera.matrix_world],
        "resolution": [render.resolution_x, render.resolution_y, render.resolution_percentage],
        "pixel_aspect": [render.pixel_aspect_x, render.pixel_aspect_y],
        "engine": render.engine,
        "display": scene.display_settings.display_device,
        "color": [view.view_transform, view.look, view.exposure, view.gamma],
    }
    with output.open("x", encoding="utf-8") as handle:
        json.dump(record, handle, indent=2, ensure_ascii=False)
        handle.write("\n")
    print("Review recorded:", output.name)


if __name__ == "__main__":
    review()
