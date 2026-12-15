# Four angles in one Blender render

Use [blender_shapes.py](../scripts/blender_shapes.py) for isolated mesh silhouettes and contact between rigid parts. This applies the fixed-view principle from [Blender Modeler](https://github.com/calebrisc/blender-modeler). The helper uses Blender's built-in Workbench renderer. It snapshots evaluated visible mesh objects at the saved frame into a temporary scene in a background process. It never saves the input file.

From the skill directory, pass the source file, a fresh PNG name and one or more exact object names. The destination directory must exist.

```sh
blender --background --factory-startup --disable-autoexec prop.blend --python-exit-code 1 --python scripts/blender_shapes.py -- check-01.png Body Handle
```

Read the tiles from left to right, top to bottom. They look from negative Y, positive X, overhead and three-quarter. Reuse the printed `--center X Y Z --span W` after the object names on the next revision. If a version clips, increase the span for both. Compare the narrowest gap, the overlap of parts and the outer contour. Confirm any suspected issue in the game view before editing. A visible seam can be intentional.

Tested on Blender 5.3.0 for two existing props, repeated framing and rejection of an undersized span. An overhead angle exposed a split hidden in a side view. Use another approach for curves, instanced geometry or material, rig and motion reviews. The sheet cannot verify animation or in-game appearance.
