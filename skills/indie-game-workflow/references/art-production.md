# Art quality first, then efficiency

Use this before producing a new game or changing how its art is made. Work in a small private study outside the production files. Choose a moment that represents both what players will notice and what the team will have to make repeatedly. For a one-off piece, use a likely revision as the second case. Scale the study to the job.

## 1. Learn how to get the look

- **Define good before making variants.** From the brief and the strongest relevant reference, name what the player should notice first, the intended feeling and a plausible wrong reading. Set a visible pass condition and a failure case. Include the camera, smallest intended view, motion and device constraints that matter.
- **Research the gap.** [Inspect an artist's breakdown and the relevant tool or engine source](learning.md). Identify a concrete relationship worth trying. For example, how does the brightest edge lead the eye to the moving hand? Record the source, the prediction and where the method might fail.
- **Make one representative study.** Start with staging, proportions, silhouette and separation from the background. Check light and materials, then detail. For motion, watch the approach, contact and recovery at play speed. For an interface, try the actual choice and feedback at the smallest layout. Prioritize the part of the style that carries the action.
- **Look at the result.** Preserve the baseline. Change one important variable and [compare matched views](art-direction.md). Test a harder neighboring case such as a turn, a competing highlight or a second player entering the frame. For randomized work, hold the seed for comparison and try another seed for robustness. Use a disposable engine scene when the result depends on runtime effects.

Judge each version against the target. If both fail, diagnose the visible miss and try a different technique. Keep a passing example as the quality reference before optimizing. A useful check from [Riot's discussion of gameplay clarity](https://www.riotgames.com/en/news/valorant-shaders-and-gameplay-clarity) is to test whether a silhouette stays legible against changing surroundings within the rendering budget. Choose a treatment appropriate to this game's style.

## 2. Learn how to repeat it efficiently

1. **Find the expensive step.** Record the first method's setup, hands-on work, waiting and rework. Estimate the likely number of pieces and revisions. Use the project's time and performance limits. If no budget exists, state a practical comparison with the first method and the expected workload.
2. **Research that step.** Pick one change such as shared geometry, a reusable lighting setup, an animation rig or an export preset. Predict what it should save and which detail could suffer. Keep the simple method if it already fits and extra setup would cost more than it saves.
3. **Repeat and revise.** Make a different example of comparable difficulty. Compare both methods on the same task, including a realistic late change. Reopen the editable source and check the delivered result. Repeat the visual checks from step 1. Test that a unique variation stays independent. When runtime matters, measure the same scene on the target device.
4. **Count the whole cost.** Compare setup plus expected repeats and revisions, including cleanup. Separate measured time from estimates. Count manual fixes or independent edit targets if that better captures the bottleneck. A smaller edit count alone cannot establish time saved. Reject a shortcut that loses quality, editability or performance.

## 3. Decide whether to start

| Evidence | Action |
| --- | --- |
| Quality missing or untested | Keep studying the largest visible gap. Defer efficiency work. |
| Look works but repeat cost or revision quality fails | Preserve the good example. Change the bottleneck and test the revision again. |
| Both pass | Save the method and evidence. Proceed within an existing build request. Keep pending decisions open. |

Stop polishing when both checks pass and the next experiment is unlikely to change a visible result or meaningful cost. A plateau below target still leaves a gap. Try a different approach or report the specific constraint and next test if blocked. Never infer creative approval from a technical result.

Leave a short [private record](project.md#art-review) with the target, matched captures, source, repeat cost, failure case, recommendation and remaining uncertainty. On resume, reuse evidence for the same style, scale, tools and constraints. Recheck only what changed. A still image cannot establish motion quality or engine performance.

## Worked example from a private prop study

[Joppe Stijf's radio breakdown](https://80.lv/articles/prop-art-tips-creating-a-realistic-radio-receiver-in-blender-marmoset-toolbag) suggests checking bevel width and part separation early. In a separate Blender 5.3 study, the first rounded casing had broken corners. A bevel modifier gave a continuous edge highlight while the grille and controls remained distinct at 640 × 400 and in a second 320 × 200 view.

The second radio used two versions of the grille, one with separate meshes and one with [linked duplicates](https://github.com/blender/blender/blob/0949438474226e55c4a572d8283916c158d65a48/source/blender/editors/object/object_add.cc#L5075-L5076). The revision shortened ten slats by 9% in mesh space. After reopening, one shared mesh edit produced the same rendered RGB pixels as ten independent mesh edits in both views. Make a copy of the mesh before changing just one slat.

In 40 alternating trials per method, the median scripted setup and revision took 6.58 ms with separate meshes and 5.50 ms with shared meshes, excluding rendering. The small timing difference alone hardly matters here. The useful result is having one place to revise the shape. These were still renders. Artist time and runtime performance remain unmeasured.
