# Review the game look in Blender

For a specific problem, use the [eleven-topic Blender study bench](blender-training.md) and inspect the most relevant specialist notes. Read only what you need for this shot.

**The concept is an editable Blender scene.** Show the actual models, materials, lights and player view the game will use. Do not substitute a generated illustration, a painted-over screenshot or an unrelated beauty render.

For a new direction, a character or a look that feels wrong, use the [art direction review](art-direction.md) at the rough shape stage and again before presenting options. A technical pass and a preference between two versions leave open whether either fits the brief.

## First pass

1. Identify an existing visual reference and one specific property to study. Match the intended player camera, lens, aspect ratio and viewing distance. Agree on what must stay readable.
2. Check the installed Blender version. Start a separate scene or revision. Use reusable geometry, meaningful object names, usable pivots and material assignments. Pack or collect external dependencies. For scripting pitfalls see [Blender Python reliability](sources/scenario/bpy-reliability.md).
3. Compare two directions when taste is still open. Keep the camera and staging fixed. Change a meaningful variable such as shape language or material treatment. Show a representative close interaction or short motion sample when it drives the look.
4. Save each .blend, reopen it, render the same frame and inspect the actual output. Look for missing textures, floating contacts, bad silhouettes and details that disappear at game size. Share the editable file and rendered views with a short explanation of what differs.

## Keep revisions comparable

For animation, inspect the full motion and the actual contact interval. The [animation checks](animation-checks.md) measure mesh separation after deformation and find the most tightly framed point, including frames between key poses.

**When a display or label disappears at a grazing angle**, compare a primary view and the shallowest real viewpoint. Lock geometry, exposure and camera. Compare moving the offending light against reducing material gloss, each starting from the same baseline. Inspect text, object separation and any new hot spots. In a Blender 5.3 Cycles exercise with a physical keypad, moderate bevels clarified key edges but the reflected area light still obscured the readout. Reducing specular intensity on nonmetal surfaces left a pale glare. Moving the source around the prop at the same distance restored the numerals in both views. Do not assume one angle works for a moving camera, or alter an intentionally reflective surface before checking the light.

For quick silhouette and attachment checks on individual mesh props, [render four fixed angles](shape-review.md) before spending time on final lighting. Preserve the camera and scale across revisions. Follow with a player-view check.

For procedural curve details, check the first render for unexpected white strokes. A curve helper can accept a material argument without assigning it to the curve data. Reopen the saved scene and count visible curves intended to be shaded that have no active material. Inspect dark strokes against light surfaces and metal outlines at player size too. A populated slot alone cannot confirm the right color. This caught missing assignments in a Blender 5.3.0 Cycles still review. Exclude deliberately unshaded guides.

Record which version the creator selected, which parts to preserve and the next specific change. Give each revision a new name. If a camera change is intentional, show one previous-camera comparison too. Keep the approved scene, render, settings and review note together.

The included [recording helper](../scripts/blender_review.py) captures the saved scene's current frame, evaluated camera, color settings and file hash. Run from this skill's directory with Blender on PATH. Use a fresh output name for each pass.

```sh
blender --background --factory-startup --disable-autoexec "review-v03.blend" --python-exit-code 1 --python scripts/blender_review.py -- "review-v03.json"
```

It reads a saved file and refuses a missing camera or an existing output. The hash covers the .blend only. Keep external assets pinned separately. The JSON does not certify art quality, approval or engine parity.

## After the production signal

Check the [preproduction evidence](art-production.md) first. Import the approved assets into the chosen engine. Match camera projection, framing, scale and color management. Compare the same view and contact frames in Blender and in the running game. Identify any shader substitutions and restore the approved look before producing variations. An engine screenshot provides the evidence of runtime appearance.
