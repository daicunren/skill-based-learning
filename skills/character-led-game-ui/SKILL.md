---
name: character-led-game-ui
description: Design or critique playful game menus where a character, hand or prop responds to the player. Use for static choice screens, tactile hover and press feedback, comic game-show reveals, and testing fast input during UI animation. Skip ordinary websites, dense utility lists and unrelated character modeling.
---

# Let the cast handle the choice

Make the player feel what their input did. A courier raises an envelope on focus. The envelope dents on press. The seal lands only once the game accepts the route. Even on mute, the player can tell what they pointed at, what they sent and what changed.

## Pick the smallest useful change

Inspect the existing interaction at playing size. Find the moment the player loses the connection between action and consequence. Keep a baseline. Name one prediction and a reason to keep the old version, such as obscuring the price or delaying a second turn.

Use the project's approved look, input rules and camera. For a critique, explain the change. For a study, isolate one playable choice. Treat a proposed look as pending until the creator adopts it. Preserve existing decisions and scope when applying the skill.

Look at a relevant visual reference and a process source. State one choice they inform. [Aquastar’s Sushiro work](https://aqua-star.co.jp/works/Sushirodakko/) gives the cast distinct personalities in short game animations. Borrow the division of attention between character and outcome. Design original poses, props and graphics. The timings below are starting points for experiments.

## Direct the action

- **Compose at rest.** Give each choice a short name, a recognizable silhouette and a steady location. Put the label on a quiet area of the object. Use the cast's eyes or pose to lead attention there. Reserve a clear area for confirmation. A useful comic palette pairs dark ink and warm paper with one bright color per object. Fit it to the game's lighting.
- **Point.** Mark focus immediately by shape or outline. Let the nearest eyes lead, then lift or turn the prop over roughly 100–180 ms. Nearby characters can glance over a beat later. Give one actor the big gesture. Keep the click area fixed and generous. When focus reverses, continue from the present pose and velocity.
- **Press.** Show contact on the input frame. Let a hand compress the surface, a lever turn or an envelope flex. Keep the object attached through the entire action. If the game must wait, show a distinct pending state with the chosen label still readable.
- **Resolve.** Confirm once on an accepted result. Try a short overshoot and settle, one material sound and a facial reaction. A sharp stamp or a few ink rays work when the stakes justify it. A rejected choice should relax, explain the reason and allow a valid retry. Keep private choices private. A local selection does not establish a group outcome.
- **Return control.** Let the rules decide when input opens. Allow a new legal action through trailing effects. Make repeated interactions quieter. If a whole cast gets in the way, use just a fingertip, a shadow or the changed object.

For example, a shopkeeper might set down the highlighted item, then pull the price tag taut on press. Keep the balance and cost visible. A fast inventory may only need the tag. With reduced motion, retain the focus mark, contact state and result while removing travel, shake and particles.

## Try to break it

Compare at game speed, then inspect the frame before contact, contact itself and recovery. Watch on mute at the smallest supported size. Check long translations, an edge choice, keyboard or controller focus, a direction reversal, a double press, a refusal and a late result after reset. For touch, keep the primary action available without hover. Check sound under conversation when that matters.

Ask whether you can point out the active choice and read the consequence throughout. Check the fingers at maximum reach, the eye line and the first impact frame. Reduce or drop any effect that hides the target, makes the next action wait or implies a false result. Keep evidence of what failed. Report what was actually played, what was simulated and what still needs a player verdict.

For Godot implementation or a runnable example, see [the motion and attachment guide](references/godot.md). The reference includes an original mail counter, a reusable focus controller and executable timing checks.
