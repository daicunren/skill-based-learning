"""Measure evaluated mesh vertices inside a perspective or orthographic camera, in background Blender."""
import argparse
import json
from pathlib import Path
import sys

import bpy
import numpy as np


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    parser.add_argument("meshes", nargs="+")
    parser.add_argument("--margin", type=float, default=0.0, help="Minimum fraction of frame size")
    parser.add_argument("--frames", type=int, nargs=2)
    args = parser.parse_args(sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else [])
    if not bpy.app.background or args.report.suffix.lower() != ".json" or args.report.exists():
        raise ValueError("Use a fresh JSON path in a separate background process")
    scene = bpy.context.scene
    render = scene.render
    first, last = args.frames or (scene.frame_start, scene.frame_end)
    if render.use_border or first > last or not 0 <= args.margin < 0.5:
        raise ValueError("Use full frame, ascending frames and margin in [0, 0.5)")
    rows = []
    for frame in range(first, last+1):
        scene.frame_set(frame)
        graph = bpy.context.evaluated_depsgraph_get()
        if scene.camera is None:
            raise ValueError("Scene needs an active camera")
        cam = scene.camera.evaluated_get(graph)
        if cam.data.type not in ("PERSP", "ORTHO"):
            raise ValueError("Use perspective or orthographic projection")
        projection = cam.calc_matrix_camera(graph, x=render.resolution_x, y=render.resolution_y,
                     scale_x=render.pixel_aspect_x, scale_y=render.pixel_aspect_y)
        vp = projection @ cam.matrix_world.normalized().inverted()
        for name in args.meshes:
            obj = bpy.context.view_layer.objects.get(name)
            if not obj or obj.type != "MESH":
                raise ValueError(f"Expected a mesh: {name}")
            ob = obj.evaluated_get(graph)
            verts = ob.data.vertices
            if not verts:
                raise ValueError(f"Empty mesh: {name} frame {frame}")
            pos = np.empty(3*len(verts), dtype=np.float32)
            verts.foreach_get("co", pos)
            m = np.array(vp @ ob.matrix_world)
            projected = pos.reshape(-1, 3) @ m[:,:3].T + m[:,3]
            if not np.isfinite(projected).all():
                raise ValueError("Nonfinite projection")
            w = projected[:,3]
            depth = bool(((w <= 0) | (np.abs(projected[:,2]) > w)).any())
            xy = projected[:,:2] / np.maximum(w[:,None], 1e-12)
            margin = float((1-np.max(np.abs(xy)))*0.5)
            rows.append(dict(frame=frame, mesh=name, margin=margin, depth_clip=depth))
    worst = min(rows,key=lambda r:r["margin"])
    bad = sorted({r["frame"] for r in rows if r["depth_clip"] or r["margin"] < args.margin})
    result = dict(worst=worst, limit=args.margin, failed_frames=bad, passed=not bad, samples=rows)
    with args.report.open("x", encoding="utf-8") as stream:
        json.dump(result, stream, indent=2, allow_nan=False)
    print("FRAMING", worst, "failed frames", len(bad))
    if bad:
        raise RuntimeError("Frame margin or depth check failed. See JSON.")


if __name__ == "__main__":
    main()
