# Animation checks in Blender

**Before shipping a moving object**, judge the action in the player view across a full cycle. Verify attachments and camera coverage separately. A clean hero pose can hide a detached seam or a clipped extremity. Use these optional helpers on saved test scenes. Run background Blender from the skill folder or substitute absolute paths. Use fresh output filenames. Both report failures in JSON and return a failing process status with the flags below. Neither saves a scene.

## Attachment points

For two known mesh vertices intended to coincide, track the distance between their evaluated world positions. Choose the frame window in which they should be attached. Select two ends and a midpoint for a long seam. Add a separate unaffected attachment as a control. Specify tolerance in Blender units based on the subject size and camera, and inspect the reported worst frame.

```sh
blender -b --factory-startup --disable-autoexec shot.blend --python-exit-code 1 -P scripts/blender_contacts.py -- gap.json --frames 1 48 --limit 0.001 --pair Body 82 Trim 0 --pair Body 94 Trim 12
```

Use comma-separated indices for the centroid of a marker, for example `--pair Body 82 Trim 0,240`. For a centered Solidify modifier the two skins can sit half a thickness apart from the intended centerline. Inspect the evaluated indices first and confirm that the points actually correspond. Do not increase tolerance just to pass. Use one surface if that is the designed contact. Prefer common rest positions and matching rig influences for fixed seams. Skip this zero-gap check for intended sliding, offset, changing vertex order, instances and loose fabric. A finite set of points does not prove a whole seam.

## Camera coverage

```sh
blender -b --factory-startup --disable-autoexec shot.blend --python-exit-code 1 -P scripts/blender_framing.py -- frame.json Body Trim --margin 0.06 --frames 1 48
```

The [framing helper](../scripts/blender_framing.py) checks the projected vertices of named meshes against the active orthographic or perspective camera, with near/far clipping. A margin of 0.06 reserves six percent on each side, independently in width and height. It returns the tightest margin, affected frames and per-mesh samples. Negative means beyond the edge. Inspect the tightest frame and the opposite extreme. Try changing the camera angle before shrinking an important subject. It checks integer frames only and cannot judge occlusion, motion blur, postprocessing, instances or intentionally cropped compositions.

## Evidence and limits

In a private Blender 5.3 Cycles swim study, the [contact helper](../scripts/blender_contacts.py) found a rigid fin root lagging behind the spine. Using the same skin weighting across the joint fixed the centerline. A single outer surface still produced a false alarm until paired markers accounted for the membrane thickness. A separate pass detected a tail leaving frame despite the initial shot fitting. Repeating the projection check after reframing confirmed the new margin over the loop. These checks are portable diagnostics, not art direction.

For visual review, watch the actual clip, then check silhouette, reversals, spacing, phase, and the wrap from last frame to first. A cyclic pose at frame N+1 should coincide with frame 1. Keep N+1 out of the exported loop to avoid an extra hold.

Sources to study — [Blender dependency graph](https://docs.blender.org/api/current/bpy.types.Depsgraph.html) for evaluation, [traveling spine wave example](https://github.com/KahnSvaer/SkelatonProceduralAnimations) for delayed rotations and [the animation rubric](sources/scenario/animation/critique.md) for visual checks. The tools here are original implementations.
