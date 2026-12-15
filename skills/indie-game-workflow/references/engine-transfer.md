# Keep the action intact across tools

## Find a technique

Use the installed [lockin helper](../scripts/lockin.py) with `refresh --area blender --query "animation export"` or `refresh --area godot --query "moving platforms"`. For workflow questions, try `refresh --area workflow --query "shared controls"`. Read around the best line. These [upstream readings](sources.md#engine-and-art-readings) are research material. Commands, dependencies, version claims and links inside them refer to their original projects. The bundled tools below run separately.

## Check one moving prop between Blender and Godot

Use for a **single coordinated take** with rigid parts, standard Y-up GLB export, one Blender unit per engine unit, unchanged world origin, a zero-based clip and no root remapping. Separate gameplay clips should stay separate. Bone skinning, normals, materials, colliders, visual appeal and contacts between sample times need other checks.

1. Give three existing objects or empties unique engine-safe names. Choose the pivot and two off-center points. A pivot alone hides rotation. Note the source frame rate, first and last keyed poses, clip name and smallest visible error. Include the closing pose in the measured range even when a rendered loop skips its duplicate frame.
2. Export the intended objects with their parents and markers. In Blender 5.3 Scene mode, check **Split Animation by Object**. In a test of a three-part mechanism the default produced three clips. For one take, disabling the split and sliding to time zero gave one clip with three tracks. Check its actual name and duration on import. Export a static carried item if game code will own its transform.
3. Put only the trusted GLB in a disposable Godot project. Use absolute paths for scripts and the new JSON file. Substitute actual names and tolerance.

```text
blender -b source.blend --python-exit-code 1 -P /tools/blender_markers.py -- --out /scratch/markers.json --clip Scene --start 1 --end 73 --tolerance 0.001 Grip TipL TipR
godot --headless --path /scratch/game --import
godot --headless --path /scratch/game -s /tools/godot_markers.gd -- res://asset.glb /scratch/markers.json
```

4. The [Blender sampler](../scripts/blender_markers.py) measures evaluated origins at every authored frame. The [Godot probe](../scripts/godot_markers.gd) seeks the imported animation after entering the tree. Require exit zero **and** a passing JSON result. If the worst frame falls on a fast corner, compare the source keys, GLB times and import rate before touching the rig. In a 24 fps study, 30 fps import missed a tip by 0.00405 units. Reimporting the same file at 24 fps reduced maximum error below 0.000001 across three markers and 73 poses. This result applies to the tested clip. Recheck after compression, retargeting or blending.
5. Check a second clip with a brief reversal. In a separate 25-pose test the rate matched but Godot 4.8 optimization removed the single highest key. The two flanking positions matched one another. The engine missed the peak by 0.01968 at frame 13. A clean import with the AnimationPlayer optimizer disabled restored the key and reduced the error below 0.000001. Compare key times in the imported track. Try a local setting on a scratch copy before paying for more keys everywhere.
6. Inspect the worst frame at player size and watch one full-speed loop. Confirm the item is visible, stays the same size and leaves a gap behind. Test cancellation before closure, at contact, during lift and on return. Play twice.

## Pick the right interaction test

| Situation | First comparison | Where it can fail |
| --- | --- | --- |
| One visible pickup | Keep one instance. Compare world transform and instance ID before and after reparenting. In Godot a Node3D reparent with global preservation kept the item in place through two cycles and four reset points. | Preserving local coordinates caused a 0.93-unit jump in the study. Intentional socket snapping needs a different expected transform. Test a scaled or rotated parent separately. |
| Moving floor | Compare a stationary rider and a loose object on a lift, then step off during reversal. Log platform velocity and rider position relative to the surface. | A carried item's parenting test says nothing about floor collision or network correction. Try [physics](sources/el4cteo/godot/physics.md) and [networking](sources/el4cteo/godot/networking.md). |
| Shared controls | Enumerate seat layouts, opposing inputs, one remaining pull, release, disconnect and restart. Replay the same simulation at two step rates. | A steering vote can cancel. Independent pedals need their own rules. Track idle time per role and whether the next cue survives a split viewport. Test a real group separately. |
| Shared resource or queue | Replay two simultaneous commitments in both orders. Record the accepted request, remaining capacity, explanation shown to each seat and effect of a duplicate request. | A correct total can hide a role with no decisions. Remove flavor dialogue for one paper run. |
| Face or hair | Compare neutral, partial and full motion at a fixed eye line. Check eyebrow visibility through a turn in profile, three-quarter and tiny views. | A clean silhouette can hide separated roots. Check lower detail and the imported material. See [grooming](sources/el4cteo/blender/hair-grooming.md) and [facial poses](sources/el4cteo/blender/facial-shapekeys.md). |
| Different runtimes | Replay a timestamped pointer path and identical aspect ratios. Compare cursor position and score, including focus loss and canvas resizing. | Different clocks or pixel ratios can masquerade as control differences. Keep device, build and replay data together. |

The pickup and marker tests ran in Blender 5.3 and Godot 4.8. The additional cases are prompts for targeted experiments. Skip an irrelevant engine or scenario. For Unreal check [socket attachment rules](https://dev.epicgames.com/documentation/en-us/unreal-engine/skeletal-mesh-sockets-in-unreal-engine). For browser views inspect [viewport and scissor settings](https://threejs.org/docs/pages/WebGLRenderer). See also [Godot 3D import](https://docs.godotengine.org/en/stable/tutorials/assets_pipeline/importing_3d_scenes/available_formats.html), [Node.reparent](https://docs.godotengine.org/en/stable/classes/class_node.html#class-node-method-reparent) and [AnimationPlayer.seek](https://docs.godotengine.org/en/stable/classes/class_animationplayer.html#class-animationplayer-method-seek).
