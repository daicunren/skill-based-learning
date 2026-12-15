# Review the game look in Blender

**The concept is an editable Blender scene.** Show the actual models, materials, lights and player view the game will use. Do not substitute a generated illustration, a painted-over screenshot or an unrelated beauty render.

## First pass

1. Identify an existing visual reference and one specific property to study. Match the intended player camera, lens, aspect ratio and viewing distance. Agree on what must stay readable.
2. Check the installed Blender version. Start a separate scene or revision. Use reusable geometry, meaningful object names, usable pivots and material assignments. Pack or collect external dependencies. For scripting pitfalls see [Blender Python reliability](sources/scenario/bpy-reliability.md).
3. Compare two directions when taste is still open. Keep the camera and staging fixed. Change a meaningful variable such as shape language or material treatment. Show a representative close interaction or short motion sample when it drives the look.
4. Save each .blend, reopen it, render the same frame and inspect the actual output. Look for missing textures, floating contacts, bad silhouettes and details that disappear at game size. Share the editable file and rendered views with a short explanation of what differs.

## Keep revisions comparable

Record which version the creator selected, which parts to preserve and the next specific change. Give each revision a new name. If a camera change is intentional, show one previous-camera comparison too. Keep the approved scene, render, settings and review note together.

The included [recording helper](../scripts/blender_review.py) captures the saved scene's current frame, evaluated camera, color settings and file hash. Run from this skill's directory with Blender on PATH. Use a fresh output name for each pass.

```sh
blender --background --factory-startup --disable-autoexec "review-v03.blend" --python-exit-code 1 --python scripts/blender_review.py -- "review-v03.json"
```

It reads a saved file and refuses a missing camera or an existing output. The hash covers the .blend only. Keep external assets pinned separately. The JSON does not certify art quality, approval or engine parity.

## After the production signal

Import the approved assets into the chosen engine. Match camera projection, framing, scale and color management. Compare the same view and contact frames in Blender and in the running game. Identify any shader substitutions and restore the approved look before producing variations. An engine screenshot provides the evidence of runtime appearance.
