"""Optional Blender 5.3 / Godot 4.8 round trip in a fresh project."""
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

TOOLS = Path(__file__).resolve().parents[1] / "skills/indie-game-workflow/scripts"
BL, GD = os.getenv("BLENDER_BIN"), os.getenv("GODOT_BIN")


@unittest.skipUnless(BL and GD, "Set BLENDER_BIN and GODOT_BIN for the cross-engine test")
class Transfer(unittest.TestCase):
    def test_take_and_position(self):
        with tempfile.TemporaryDirectory() as path:
            root = Path(path)
            game = root / "scratch"
            game.mkdir()
            (game / "project.godot").write_text('config_version=5\n[application]\nconfig/name="Test"\n')
            build = root / "make.py"
            build.write_text("""
import bpy
sc = bpy.context.scene
sc.frame_end = 25
sc.render.fps = 24
cube = bpy.data.objects['Cube']
cube.name = 'Travel'
for frame, x in [(1,0), (13,1), (25,0)]:
    cube.location = (x,1,2)
    cube.keyframe_insert('location', frame=frame)
sc.frame_set(1)
bpy.ops.export_scene.gltf(filepath='scratch/unit.glb', export_animation_mode='SCENE',
    export_anim_scene_split_object=False, export_anim_slide_to_zero=True,
    export_frame_range=True, export_force_sampling=True)
""")
            def execute(*args, status=0):
                r = subprocess.run(args, cwd=root, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                   encoding="utf8", errors="replace", timeout=90)
                self.assertEqual(r.returncode, status, r.stdout[-2000:])
                return r.stdout

            ref = root / "markers.json"
            execute(BL, "-b", "--factory-startup", "--python-exit-code", "1", "-P", build,
                    "-P", TOOLS / "blender_markers.py", "--", "--out", ref, "--clip",
                    "Scene", "--start", "1", "--end", "25", "--tolerance", ".001", "Travel")
            gd = [GD, "--headless", "--path", game]
            execute(*gd, "--import")
            settings = game / "unit.glb.import"
            settings.write_text(settings.read_text().replace("animation/fps=30", "animation/fps=24"))
            def imported(folder, optimize):
                dest = root / folder
                dest.mkdir()
                for name in ("unit.glb", "project.godot"):
                    (dest / name).write_bytes((game / name).read_bytes())
                config = settings.read_text()
                if not optimize:
                    config = config.replace('_subresources={}',
                        '_subresources={"nodes":{"PATH:AnimationPlayer":{"optimizer/enabled":false}}}')
                (dest / settings.name).write_text(config)
                command = [GD, "--headless", "--path", dest]
                execute(*command, "--import")
                return [*command, "-s", TOOLS / "godot_markers.gd", "--", "res://unit.glb", ref]

            # Godot 4.8 can drop the apex on an optimized, symmetric translation.
            sample = execute(*imported("optimized", True), status=2)
            self.assertIn('"frame":13', sample)
            cmd = imported("unoptimized", False)
            self.assertIn('"passed":true', execute(*cmd))
            data = json.loads(ref.read_text())
            data["frames"][12][0][0] += .1
            ref.write_text(json.dumps(data))
            self.assertIn('"frame":13', execute(*cmd, status=2))
            data["clip"] = "Absent"
            ref.write_text(json.dumps(data))
            self.assertIn("Missing take", execute(*cmd, status=2))
