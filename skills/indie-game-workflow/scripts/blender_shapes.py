"""Background-only four-view geometry check. Does not save or modify the source file."""
import argparse
import sys
from pathlib import Path

import bpy
from mathutils import Matrix, Vector


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("png", type=Path)
    parser.add_argument("objects", nargs="+", help="Exact names of visible mesh objects")
    parser.add_argument("--center", type=float, nargs=3)
    parser.add_argument("--span", type=float, help="Width of each tile in Blender units")
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
    if not bpy.app.background:
        raise RuntimeError("Run in a separate Blender background process")
    path = args.png.resolve()
    if path.suffix.lower() != ".png" or not path.parent.is_dir() or path.exists():
        raise ValueError("Choose a fresh PNG in an existing folder")
    graph = bpy.context.evaluated_depsgraph_get()
    parts, bounds = [], []
    for name in dict.fromkeys(args.objects):
        obj = bpy.context.view_layer.objects.get(name)
        if not obj or obj.type != "MESH" or not obj.visible_get():
            raise ValueError("Expected a visible mesh named " + name)
        evaluated = obj.evaluated_get(graph)
        mesh = bpy.data.meshes.new_from_object(evaluated, depsgraph=graph)
        mesh.transform(evaluated.matrix_world)
        mesh.materials.clear()
        parts.append(mesh)
        bounds.extend(evaluated.matrix_world @ Vector(p) for p in evaluated.bound_box)
    low, high = [Vector(fn(p[i] for p in bounds) for i in range(3)) for fn in (min, max)]
    center = Vector(args.center) if args.center else (low + high) / 2
    # Source-space camera offsets and tile positions. Keep +X right in the top view.
    views = [((0,-1,0),(-1,1)), ((1,0,0),(1,1)), ((0,0,1),(-1,-1)), ((1,-1,.65),(1,-1))]
    turns = [Matrix.Identity(4) if d == (0,0,1) else
             Vector(d).to_track_quat("Z","Y").inverted().to_matrix().to_4x4() for d,_ in views]
    extent = max(abs((turn @ (p - center))[axis]) for p in bounds for turn in turns for axis in (0,1))
    span = args.span if args.span is not None else 2.38 * extent
    if span <= 0 or 2 * extent > span:
        raise ValueError("Bounds cross tile edges. Increase --span for both versions.")
    print("Reuse for the next version: --center", *center, "--span", span)
    scene = bpy.data.scenes.new("Shape check")
    for (_, (x,y)), turn in zip(views,turns):
        turn.translation = Vector((x*span/2,y*span/2,0)) - turn.to_3x3() @ center
        for mesh in parts:
            item = bpy.data.objects.new("Review",mesh)
            scene.collection.objects.link(item)
            item.matrix_world = turn
    camera = bpy.data.cameras.new("Review")
    camera.type = "ORTHO"
    camera.ortho_scale = 2*span
    camera.clip_start, camera.clip_end = span*.01, span*10
    scene.camera = bpy.data.objects.new("Review camera",camera)
    scene.collection.objects.link(scene.camera)
    scene.camera.location.z = 4*span
    scene.world = bpy.data.worlds.new("Slate")
    scene.world.color = (.045,.064,.088)
    scene.render.engine = "BLENDER_WORKBENCH"
    shading = scene.display.shading
    shading.light = "STUDIO"
    shading.color_type = "SINGLE"
    shading.single_color = (.65,.72,.8)
    shading.show_cavity = True
    shading.cavity_type = "BOTH"
    scene.render.resolution_x = scene.render.resolution_y = 900
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.filepath = str(path)
    bpy.ops.render.render(scene=scene.name,write_still=True)
    if not path.is_file():
        raise RuntimeError("PNG missing after render")


if __name__ == "__main__":
    main()
