# Character-led choices in Godot 4

Try the [mail counter](../scripts/mail_counter.gd) from this skill's `scripts` folder with Godot 4 on your path. The standalone scripts were exercised with Godot 4.8. They need no project or imported assets.

```sh
godot --resolution 960x540 --script mail_counter.gd
godot --headless --script check_motion.gd
```

Move between couriers, click an envelope or use arrows and Enter. Keys 1–3 choose directly. M toggles reduced motion, R resets and Escape closes. Try resetting while “Sending…” is visible. The example simulates a short successful reply and sends nothing. [The checks](../scripts/check_motion.gd) exercise refusal, duplicate and stale replies separately. Passing these checks says nothing about perceived fun, frame cost or a real network.

## Separate movement from the decision

Keep stable choice IDs and a single input path. Hit-test in the layout's coordinates before applying visual offsets. If using Controls, let stationary focusable buttons own input and make decorative children ignore it. Preserve real keyboard focus and accessibility labels. In a stretched window, transform coordinates once. Test the first and last target with letterboxing.

[Choice motion](../scripts/choice_motion.gd) is an optional single-decision example. Call `aim(id)` on focus change, `advance(delta, reduced)` each frame and read `lift(id)` as a visual weight. Mark focus from `focus` immediately. The spring keeps velocity, bounds long steps and discards settled entries. Its clock is for presentation only. An instant marker can carry the whole interaction when focus changes faster than the arm can move.

Validate eligibility in gameplay. `submit(id)` returns a nonzero ticket once. Bind that ticket to its request. On reply, act only if `resolve(ticket, accepted)` succeeds. Play the seal only for acceptance. For refusal, name the reason and restore the legal choices. Use `reset()` for a new decision and keep the instance alive so old replies stay stale. Cancel callbacks when disposing of the screen. Scope the ticket to the instance. It is local bookkeeping, never server authority. For concurrent purchases or moves, use the game's existing per-action identifiers.

## Stage a prop

Start with a clear pose and a readable silhouette. In 2D, draw the prop and its grips under a shared local transform. Use [Godot custom drawing](https://docs.godotengine.org/en/stable/tutorials/2d/custom_drawing_in_2d.html) to test the shapes before paying for final art. In 3D, draw a dynamic label into a SubViewport and use its [ViewportTexture](https://docs.godotengine.org/en/stable/classes/class_viewporttexture.html) on a front-facing QuadMesh. Match the texture and quad aspect ratios. Refresh once on a content or language change. Keep a live viewport only when the print itself animates.

Test with marks in all four corners. A box face may sample just a fraction of the design. Inspect UVs before redrawing the art. Pick one owner for the pose. Derive each wrist target from a local grip on the prop, then solve shoulders and elbows. If the hand drives instead, parent the prop to the hand and solve the other grip. Check attachment error and reach separately. A glove can meet the cuff perfectly while the arm stretches impossibly far.

Project the confirmation onto the prop after animation. Compare its largest frame against the label, face and adjacent choice. In a worked test, a seal starting at twice its final size hid the text despite a clean resting frame. A smaller initial scale with a short recoil kept the emphasis. Tune this at actual display size. Preserve layout, input and readability before spending another pass on particles.
