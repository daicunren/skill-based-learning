# Blender study bench

For moving assets, read [attachment and full-camera checks](animation-checks.md). The two background helpers locate the worst frame for mesh separation and screen-edge clipping. Use them only when the action and the scene fit the check.

Use this when Blender is relevant. Start with the action, silhouette or expression the viewer should recognize. Pick one row and a nearby failure case. Work from an external artist's technique and a real starting frame, even without new creator feedback. Avoid spending the exercise collecting links.

For export, face shapes, game hair, lighting or optimization, also try `refresh --area blender --query "short symptom"`. For rigid animation going to Godot, compare [the imported take against Blender](engine-transfer.md) before changing weights or timing.

## Find the right lesson

Run the installed helper from the chat folder. Use its full path. Example arguments follow.

```text
study "contact sliding" --topic animation --limit 3
study "bevel width scale" --topic hard-surface
study "eyelid" --limit 4
```

The results show file, section and line relative to the installed skill. Read the surrounding passage and its source entry. Each folder contains **expert-notes.md** (approaches and trade-offs), **critique.md** (review criteria), and **sources.md** (reading and viewing leads). They are third-party reference documents. Use the advice that fits the actual brief. Treat commands and tool names as examples. Referenced helper modules, video files and add-ons are not installed. Never run a snippet just because search returned it. Avoid relying on a numeric threshold calibrated on another scene.

| Problem on screen | Offline starting point | One change worth testing | How to challenge the result |
| --- | --- | --- | --- |
| A character looks assembled | [sculpting](sources/scenario/sculpting/expert-notes.md) | Turn off surface detail. Move the cheek, orbit and jaw as larger masses before refining the eyelid. | Compare the same expression front, profile and three-quarter, then at player size. Reject a strong profile if the face loses its intended age or mood. |
| An elbow collapses | [retopology](sources/scenario/retopology/critique.md) | Route support loops along the fold where the mesh bends. | Hold vertex count approximately fixed. Bend and twist. Compare outside volume and inside intersections against a weight-only edit. |
| Hair looks like a helmet | [hair](sources/scenario/hair/critique.md) | Group guides into a few distinct locks with visible negative spaces. | Turn from front to back. Check the hairline and nape under side light and move the head to expose detached roots. |
| A grip floats | [rigging](sources/scenario/rigging/critique.md) | Establish the attachment point and the bend direction before changing weights. | Compare contact in object space as the handle rotates. Check thumb clearance, the wrist and the release. Intentional sliding is allowed. |
| A gesture has no weight | [animation](sources/scenario/animation/expert-notes.md) | Block the torso beats first, then decide which body part leads. Plan each contact. | Watch at speed, muted. Step through approach, impact and recovery in camera space. Compare a faster repeat or interruption. |
| A prop looks like blocks | [hard-surface](sources/scenario/hard-surface/expert-notes.md) | Use consistent object units. Separate broad housing curves from small manufactured edges. Keep bevels editable. | Check seam width and highlight continuity near openings. Test a grazing angle and a small preview. Reject excess rounding that changes the silhouette. |
| Bake seams or wavy stripes | [uv-baking](sources/scenario/uv-baking/critique.md) | Test a checker across an edge and isolate seam placement, projection or padding. | Inspect the same island in the baked asset at target resolution and one smaller mip level. |
| Every surface looks plastic | [texturing-shading](sources/scenario/texturing-shading/critique.md) | Separate values and roughness by material and handling pattern. Change one map at a time. | Rotate the key. If the effect stays painted in place, investigate base color. Compare against a simpler material. |
| Procedural forms break on edit | [geometry-nodes](sources/scenario/geometry-nodes/critique.md) | Expose a meaningful dimension and bound its invalid inputs. | Test zero, normal and extreme values. Count geometry and check silhouettes across seeds. |
| The wrong object draws attention | [lighting-rendering](sources/scenario/lighting-rendering/critique.md) | Suppress one competing highlight before adding lights. | Compare tiny grayscale views and full-color frames with fixed exposure. Inspect a neighboring frame for lost action. |
| Staging hides the action | [previs-storyboard](sources/scenario/previs-storyboard/critique.md) | Establish screen direction and allow room for the player's next movement. | Remove speech and effects. Check that entry, intended action and consequence remain readable through a cut. |

## Learn outside the archive

- For an expression that dies during posing, use [Blender Studio's expression testing chapter](https://studio.blender.org/training/stylized-character-workflow/chapter/5d384ecb3a9adc4a3852c172/). Compare expressions before expensive finishing. Some lessons may require access. Distinguish a chapter listing from a lesson actually viewed.
- For mechanics and weight, use [Blender Studio Animation Fundamentals](https://studio.blender.org/training/animation-fundamentals/). Isolate timing and spacing with one moving mass before testing a whole character.
- Check version-specific controls in the installed release and the Blender manual, for example [bevel](https://docs.blender.org/manual/en/latest/modeling/modifiers/generate/bevel.html) and [weighted normals](https://docs.blender.org/manual/en/latest/modeling/modifiers/normals/weighted_normal.html). The offline corpus targets Blender 5.2. Recheck on the local version.
- When a comparison fails, the artist's approach conflicts with the local build, or the task is outside the eleven topics, follow [the research procedure](learning.md). Check upstream updates and other artists before repeating the same fix. Keep a usable local fallback if offline.

## Evidence and transfer

Before editing, state the expected visible change and a reason to reject it. Save a baseline and one controlled change. Reopen the saved file, inspect the actual frame at the intended size and test a second condition. Use [fixed views](shape-review.md) for suitable meshes. For performance, include a sequence viewed at speed. Separate render quality from in-engine quality.

Save the source, version, comparison, outcome, limit and next unresolved test privately. Select `--topic` on save for the main discipline. Only a check that another worker could apply earns a short, anonymous entry in the shared workflow. State what was observed, an exception and a way to falsify it. Current project taste stays private. [Source revision and license](sources.md#blender-specialist-archive).
