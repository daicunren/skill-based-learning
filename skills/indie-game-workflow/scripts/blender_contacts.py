"""Compare animated mesh attachment markers after modifiers. Run via background Blender."""
import argparse
import json
import math
from pathlib import Path
import sys

import bpy


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    parser.add_argument("--pair", nargs=4, action="append", required=True,
                        metavar=("MESH_A", "INDICES_A", "MESH_B", "INDICES_B"),
                        help="A vertex number or comma-separated numbers to average")
    parser.add_argument("--frames", type=int, nargs=2, metavar=("FIRST", "LAST"))
    parser.add_argument("--limit", type=float, required=True, help="Maximum gap in Blender units")
    args = parser.parse_args(sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else [])
    if not bpy.app.background:
        raise ValueError("Run in a separate Blender background process.")
    if args.report.suffix.lower() != ".json" or args.report.exists():
        raise ValueError("Supply a new .json output path.")
    if not math.isfinite(args.limit) or args.limit < 0:
        raise ValueError("Provide a finite nonnegative gap limit.")
    scene = bpy.context.scene
    first, last = args.frames or (scene.frame_start, scene.frame_end)
    if first > last:
        raise ValueError("Empty frame range.")
    def marker(name, raw):
        indices = tuple(int(i) for i in raw.split(","))
        if min(indices) < 0 or len(set(indices)) != len(indices):
            raise ValueError("Each marker needs distinct nonnegative indices")
        return name, indices
    pairs = [(marker(a,i), marker(b,j)) for a, i, b, j in args.pair]
    markers = {point for pair in pairs for point in pair}
    objects = {}
    for name, indices in markers:
        obj = bpy.context.view_layer.objects.get(name)
        if not obj or obj.type != "MESH":
            raise ValueError(f"Invalid mesh marker {name}:{indices}")
        objects[name] = obj
    counts = {}
    samples = [[] for pair in pairs]
    for frame in range(first, last+1):
        scene.frame_set(frame)
        graph = bpy.context.evaluated_depsgraph_get()
        positions = {}
        for name, obj in objects.items():
            visible = obj.evaluated_get(graph)
            geom = visible.data
            count = len(geom.vertices)
            if counts.setdefault(name, count) != count:
                raise ValueError(f"{name} changes vertex count on frame {frame}.")
            for key in markers:
                if key[0] != name:
                    continue
                if max(key[1]) >= count:
                    raise ValueError(f"Out-of-range vertex {key}")
                points = [geom.vertices[i].co for i in key[1]]
                positions[key] = visible.matrix_world @ (sum(points[1:], points[0]) / len(points))
        for (left, right), series in zip(pairs, samples):
            gap = (positions[left] - positions[right]).length
            if not math.isfinite(gap):
                raise ValueError(f"Nonfinite distance on frame {frame}.")
            series.append(gap)
    results = []
    for pair, values in zip(pairs, samples):
        peak = max(values)
        results.append(dict(pair=pair, max_gap=peak, worst_frame=first+values.index(peak),
                            failures=sum(d > args.limit for d in values), gaps=values))
    report = dict(version=bpy.app.version_string, scene=scene.name, frames=[first,last],
                  limit=args.limit, units="Blender units", pairs=results,
                  passed=all(row["failures"] == 0 for row in results))
    with args.report.open("x",encoding="utf-8") as stream:
        json.dump(report, stream, indent=2, ensure_ascii=False, allow_nan=False)
    print("CONTACTS",report["passed"],"worst gap",max(row["max_gap"] for row in results))
    if not report["passed"]:
        raise RuntimeError("Gap exceeded limit. Inspect the worst frames in the report.")


if __name__ == "__main__":
    main()
