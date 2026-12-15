"""Sample evaluated object origins in glTF axes for godot_markers.gd."""
import argparse
import json
import math
from pathlib import Path
import sys

import bpy


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--clip", required=True)
    parser.add_argument("--start", type=int, required=True)
    parser.add_argument("--end", type=int, required=True)
    parser.add_argument("--tolerance", type=float, required=True)
    parser.add_argument("names", nargs="+")
    a = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
    if a.end <= a.start or not math.isfinite(a.tolerance) or a.tolerance <= 0:
        parser.error("Choose a positive tolerance and a moving frame range.")
    if len(set(a.names)) != len(a.names) or not a.clip.strip():
        parser.error("Give a clip name and unique marker names.")
    scene = bpy.context.scene
    objects = [scene.objects[n] for n in a.names]
    frames = []
    original = scene.frame_current, scene.frame_subframe
    try:
        for f in range(a.start, a.end + 1):
            scene.frame_set(f)
            graph = bpy.context.evaluated_depsgraph_get()
            row = []
            for obj in objects:
                x, y, z = obj.evaluated_get(graph).matrix_world.translation
                row.append([x, z, -y])
            frames.append(row)
    finally:
        scene.frame_set(original[0], subframe=original[1])
    record = dict(clip=a.clip, start=a.start, names=a.names, frames=frames,
                  fps=scene.render.fps / scene.render.fps_base, tolerance=a.tolerance)
    data = json.dumps(record, allow_nan=False)
    with a.out.open("x", encoding="utf8") as stream:
        stream.write(data + "\n")


if __name__ == "__main__":
    main()
