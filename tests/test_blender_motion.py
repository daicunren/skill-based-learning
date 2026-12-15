"""Optional end-to-end Blender tests. Set BLENDER_BIN to a Blender executable."""
import os
from pathlib import Path
import subprocess
import tempfile
import unittest


@unittest.skipUnless(os.environ.get("BLENDER_BIN"), "Set BLENDER_BIN to test in Blender")
class Motion(unittest.TestCase):
    def test_motion_in_background_blender(self):
        scripts = Path(__file__).resolve().parents[1] / "skills" / "indie-game-workflow" / "scripts"
        with tempfile.TemporaryDirectory() as folder:
            p = subprocess.run([os.environ["BLENDER_BIN"], "-b", "--factory-startup",
                                "--disable-autoexec", "--python-exit-code", "1",
                                "-P", str(Path(__file__).resolve()), "--", str(scripts), folder],
                               capture_output=True, text=True, errors="replace", timeout=90)
            self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
            self.assertIn("Motion checks OK", p.stdout)


def fixture():
    import bpy
    import runpy
    import sys
    import json
    scripts, folder = map(Path,sys.argv[-2:])
    scene = bpy.context.scene
    scene.frame_start, scene.frame_end = 1, 3
    camera = scene.camera
    camera.location = (0, 0, 6)
    camera.rotation_euler = (0, 0, 0)
    camera.data.type = "ORTHO"
    camera.data.ortho_scale = 5
    scene.render.resolution_x = scene.render.resolution_y = 400
    cube = bpy.data.objects["Cube"]
    second = cube.copy()
    second.name = "Moving"
    scene.collection.objects.link(second)
    bpy.context.view_layer.update()
    for frame, x in ((1,0), (2,2), (3,0)):
        second.location.x = x
        second.keyframe_insert(data_path="location", frame=frame)

    def check(tool, name, *args, error=None):
        path = folder / (name+".json")
        script = scripts / ("blender_"+tool+".py")
        sys.argv = ["blender", "--", str(path), *args]
        try:
            runpy.run_path(str(script), run_name="__main__")
        except (RuntimeError, ValueError) as exc:
            if not error or error not in str(exc):
                raise
        else:
            if error:
                raise AssertionError("Expected "+error)
        return json.loads(path.read_text()) if path.is_file() else None

    markers = ["--limit", "0.001", "--pair", "Cube", "0,1", "Moving", "0,1"]
    drift = check("contacts","motion",*markers,error="Gap exceeded")
    assert drift["pairs"][0]["gaps"] == [0,2,0]
    assert drift["pairs"][0]["worst_frame"] == 2
    assert check("contacts","hold",*markers,"--frames","1","1")["passed"]
    check("contacts","hold",*markers,error="new .json")
    check("contacts","invalid",*markers,"--pair","Cube","90","Moving","0",error="Out-of-range")
    assert check("framing","wide","Cube","--margin","0.1")["passed"]
    out = check("framing","edge","Moving",error="margin or depth")
    assert out["failed_frames"] == [2] and out["worst"]["mesh"] == "Moving"
    camera.data.type = "PERSP"
    assert check("framing","perspective","Cube")["passed"]
    camera.location.z = -3
    depth = check("framing","depth","Cube",error="margin or depth")
    assert all(r["depth_clip"] for r in depth["samples"])
    print("Motion checks OK")


if __name__ == "__main__":
    fixture()
