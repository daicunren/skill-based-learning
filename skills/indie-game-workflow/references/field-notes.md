# Lessons from indie game work

These are review techniques drawn from earlier projects. Each has a way to check whether it helps the current game.

## Make every role matter

Write a timeline for one ordinary stretch and one high-pressure moment. Under each, mark who decides, what information they use and who notices the outcome. A role can be vital but still boring if it spends most of the round waiting. Time the longest idle stretch during a real session. Swap roles and observe which ones people avoid.

For shared controls, separate the player's intended action, the visible animation and the simulation response. Log them in that order. A successful button press with a delayed hand animation can look like dropped input. Test simultaneous controls, interrupted actions, a disconnected player and the second round.

## Give physical controls readable feedback

A mechanical interaction has preparation, contact, travel and release. Show the finger hitting the switch before the switch reacts. Differentiate a palm grip, a pinch and a flat press. Examine a short clip at normal speed, then step through the contact frames. Check wrist, thumb, knuckles, sleeve and object together.

For manual driving, record throttle, brake, clutch, selected gear, engaged gear and engine speed together. Try a slow start, an interrupted shift and a stall recovery. A sound or visible response should explain a refused shift. Decide deliberately how much of this complexity the player actually needs.

## Preserve the approved shot

Keep the camera and framing fixed when comparing revisions. A close-up prop may need material definition that a distant silhouette can skip. Spend effort where the player looks. For repeated scenery, check long sightlines for obvious tiling, identical spacing and mechanical repetition. Compare varied clusters against a simple readable route.

## Check motion at the point of contact

Watch hands at the switch and shoes at floor level. During a planted interval, compare the contact point against a fixed surface marker. Look for sliding, gaps between cuffs and shoes, floating fingers and intersections. Compare the same frames before and after engine import. Test camera comfort separately from body motion. A moving body can sell weight while the horizon stays readable.

## Make voice chat legible

Keep a per-player speaker signal after mute and push-to-talk controls and before audio mixing. Test that a muted player never lights up, music never triggers a speaker icon and two simultaneous talkers remain identifiable. Check voice through a camera cut and a round restart. Test a remote client as well as the host. Test internet conditions separately from a local network.

## Review sound by ear

Isolate gameplay cues, then listen in the full mix during conversation. Test a quiet action, the loudest event and two overlapping actions. Listen for obvious loop seams, clipping, delayed contact and masked speech. Confirm the mix on the actual playback route before calling it reviewed. A waveform alone cannot establish clarity.

## Deliver something testable

Include the launch command, required player count, one action to try, one way to fail and a retry. Test clean startup, loading into the intended scene and completing a second run. Record whether evidence came from a script, a real client, a group session or creator feedback. When an assumption fails, change the check that let it through.
