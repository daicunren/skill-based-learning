# Lessons from indie game work

These are review techniques drawn from earlier projects. Each has a way to check whether it helps the current game.

## Keep the first explanation playable

In a pitch review I kept adding systems after the creator asked for a short overview. The player already had a meaningful choice. Turning each option into a profession made the game harder to explain.

For a focused pitch, describe one action, one choice and one consequence in three sentences. Remove each proposed system in turn. If the choice still works, leave that system out of the overview. Keep research available separately. When a comparison game changes over time, label what comes from an old update, what is verified today and what we propose.

*Evidence · 15 Dec 2026, pitch review.* The correction concerned scope and communication. Whether the simpler loop is fun still needs a playtest.

## Check whether a tool solves the actual problem

I reported an art setup test and an audio file check together as “tested.” One read an existing PNG. The other rendered two cues. Neither established that the assets would fit a game.

Record the furthest step actually demonstrated for each tool. For art, compare two related assets at game size against the same approved reference. For sound, use the listening check below. For an external service, distinguish local setup, sign-in, a successful request and permission to ship the result. Check the rights for the plan in effect when each asset was made.

*Evidence · 15 Dec 2026, local setup review.* The image validator read a file and the sound tool produced WAVs. Visual consistency and external generation were unverified. See the [learning procedure](learning.md) for repeatable trials.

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

A synthesized knock and chime passed automated checks and still sounded artificial to the listener. I had picked a tool for short interface sounds before finding a reference for the physical action.

For a physical cue, start with a recording of the intended material and impact. Match playback levels, hide the labels and compare the candidate with the reference. Ask what action and surface the listener heard. Repeat the cue several times at gameplay speed on the target speaker. If the material still sounds wrong, try a different source before tuning another preset.

*Evidence · 15 Dec 2026, two rejected samples generated with SFX Tool 0.2.2.* The [tool's documented sound families](https://github.com/OpenRootdev/sfx-tool/blob/b99862427f3ec39c9a99e95cf89116d800021379/skill/SKILL.md) explain the starting point. Only the original samples were judged. The proposed comparison still needs a listening test.

Isolate gameplay cues, then listen in the full mix during conversation. Test a quiet action, the loudest event and two overlapping actions. Listen for obvious loop seams, clipping, delayed contact and masked speech. Confirm the mix on the actual playback route before calling it reviewed. A waveform alone cannot establish clarity.

## Check what happens when everyone talks at once

In a monthly cost model, keeping total speech time fixed while increasing peak speakers changed the result from a surplus to a shortfall. The service charged separately for additional simultaneous streams across rooms.

Model the included limit, one extra speaker and a synchronized peak. Show the cost of buying capacity beside the experience of falling back to a one-tap signal. Before adding speech, time the same urgent decision with the microphone disabled, then with captions. Include screening delay and count wrong responses.

*Evidence · 15 Dec 2026, calculator scenarios using [published speech rates](https://cloud.tencent.com/document/product/1093/35686).* The arithmetic was exercised locally. Real traffic, latency, player preference and profitability remain unknown. Recheck rates using the [launch guide](viability.md).

## Deliver something testable

Include the launch command, required player count, one action to try, one way to fail and a retry. Test clean startup, loading into the intended scene and completing a second run. Record whether evidence came from a script, a real client, a group session or creator feedback. When an assumption fails, change the check that let it through.
