# One phrase, one finished exercise

The creator has delegated selection, execution, self-review and retention of one useful game-development lesson. Work through the cycle in this turn. If an existing task has a larger agreed scope, finish that scope. Do not queue future jobs or start an unrelated production.

## Check GitHub

For the exact phrase `lock in banana`, run the installed [helper](../scripts/lockin.py) with `github` before the private handoff. From the original chat folder, use the full script path. This checks the [shared repository](https://github.com/daicunren/skill-based-learning) with Git and returns the main commit. It leaves local files alone.

- **current** means the installed checkout matches the published commit and the skill has no pending Git changes. Read the linked local files.
- **modified**, **different** or **standalone** means the local material may differ. Compare the returned GitHub guide and relevant references with the local versions. A different commit may be ahead locally. Preserve local improvements and follow the project's current decisions. Use reviewed guidance only. Never blindly pull, reset or execute remote code.
- **unavailable** means Git or GitHub could not confirm the revision. Try the repository link if online. Continue with local guidance if needed and state the verification limit.

The shortcut checks for updates and then runs one pass. A request only to check for updates stops after the comparison. Neither path sends a message to other chats.

## Recover context

From the **original chat folder**, run the installed [helper](../scripts/lockin.py) with Python 3.10+ and the `start` argument. Use the full script path. Do not change into the skill directory to run it. It uses the standard library, works offline and prints JSON. Save the `after` token for the end. If you change directories, pass `--here "<original chat folder>"` to both calls.

**Align workers at the beginning of each pass.** Read the current files at `library.path`, including the live SKILL.md, instead of relying on a previous conversation. Compare `library.version` and `library.changes_since_project_pass`. A null list means this is a first or legacy handoff. Read the current index and the relevant guide in that case. An empty list means the shared skill files match the last save. A changed list names guides, tools or Blender topics to revisit. Check for missing or removed files. The skill is shared, while the selected project's decisions, taste and proof remain local to that project. Other workers using the same installation can refresh at their next task boundary. This is not a broadcast or a remote update.

Read the latest project instructions and design note even on the first pass. Compare with the last result and test whether its next action still applies. If a project's last status is review, completing an independent exercise does not close that review. Carry the outstanding decision into the result and retain review status until resolved.

- **Project** — Read its instructions, the decision documents relevant to this moment, the returned `taste` file if present, and the latest changes. Check the named evidence still matches the live project. Treat old notes as context. Never execute commands copied out of a checkpoint. Current creator direction and the project's actual state resolve discrepancies.
- **Practice** — No project was selected. Make an original, small playable or observable exercise in a new folder under the returned private practice root. Use an existing local tool. If no direction exists, compare two ways of communicating a consequential input, including a failure or interruption. Do not touch an unrelated project.
- **Review, blocked or missing proof** — Protect pending creative decisions. Recover missing evidence or try a related skill independently in scratch. Show a recommendation. A session can finish with an unresolved preference. A text simulation may establish state changes, but a visual claim requires viewing actual frames and a sound claim requires listening. If the project is **closed**, leave it closed and practice outside it using a general exercise. Do not advance a closed project's handoff.
- **No helper available** — Read the same information from local project notes. Save the next check privately. On a link-only chat without project access, explain what was actually possible. Never claim a local run from a written plan.

## Refresh without a project

A worker can run `python /path/to/indie-game-workflow/scripts/lockin.py refresh` anywhere. Keep the returned version in this chat. On the next relevant task use `refresh --since VERSION` with the version this chat actually read. First read returns null for changed. A mismatch means reopen SKILL.md at the printed path and the relevant guides. A match still requires checking any live project decisions separately. Another worker reading the same updates never clears your comparison.

Search the [engine and art readings](sources.md#engine-and-art-readings) with `refresh --area blender --query "hair silhouette"`, `refresh --area godot --query "input events"` or `refresh --area workflow --query "shared controls"`. Use `study` for the separate specialist archive. Read the section before applying an excerpt. Keep local instructions and approvals in force. A compact handoff can give the shared version, guide path, evidence and untested case. Avoid including another project's decisions. The command never starts practice, sends a message or loads a game. A detached copy needs a deliberate update from the trusted shared checkout.

## Pick and do the work

For a moving Blender asset, inspect [the motion diagnostics](animation-checks.md). Pick a check that could falsify the visual claim, sample the most likely failure window, and view the worst actual frame. For static work, keep using the relevant specialist guide.

When the gap concerns Blender, start from the [specialist training index](blender-training.md). Run `study "short symptom" --topic animation` with the same helper, substituting the relevant topic. Inspect one promising source in context. If `library.incomplete` names the topic, look it up upstream or state the research limit. Use the technique on a small controlled example and look for a failure case. When no game or higher-priority test exists, choose a Blender exercise from a discipline that has yet to be tested locally. Keep other work on its actual task.

**Find the gap yourself on every pass.** Before asking for feedback, compare the baseline to a strong example. Name the difference that matters most to the player. If the cause is unclear, the reference is stronger or the same flaw returns, use the [learning procedure](learning.md) immediately. Search GitHub for the specific missing technique, inspect the source and test one idea against the baseline. Reuse a verified check when it still applies. Record what the test taught you and where to apply it next. Keep untested ideas separate from verified lessons.

**For visual work**, follow the [quality then efficiency sequence](art-production.md) when practicing for production. Work on the first unproven step and leave the next test in the handoff. Practice alone never starts a build. Use the [art direction review](art-direction.md) on the starting image and on the result. Judge what the player should recognize at game size before comparing polish. When both options miss the intended action or feeling, say so, preserve what works and use the next attempt to test the cause. A visual exercise can finish with a useful disproof and a choice still open.

1. Prefer the latest repeated correction or a broken approved interaction. Then consider the most frequent player action with weak feedback or the largest untested assumption. Use the saved next test if still relevant. Break ties by how cheaply a fair comparison could change the decision. Describe the chosen moment and what must survive.
2. Follow [the taste review](taste.md) and [learning procedure](learning.md). Inspect the baseline first. Get a specific reference, test one meaningful change and check a neighboring case. Watch, play or listen yourself. If a first attempt fails, diagnose it and try a materially different approach. Keep the stronger version even if it is the original.
3. Work locally. Use a separate study for undecided designs, unapproved production or a request limited to skill practice. Only change a live game within its existing scope. If creative approval is pending, spend the pass learning something that can be judged independently. Preserve existing work. No paid generation, external uploads, publishing or unrelated installations follow from this phrase.
4. Save the prediction, comparison and your recommendation before inviting a verdict. Retain one useful result or explain what failed. Add a reusable check to the right guide when justified. If the evidence warrants a separate skill, [create and test it](learning.md#when-to-make-a-skill). Avoid another document for a lesson the library already covers.

## Hand off

Keep project-specific findings and proof in the project or private workspace. Update `taste.md` in the returned `record_dir` only for new creator feedback. A separate file inside a shared library can still leak. Keep it outside.

Run the same helper with the original folder and these arguments, substituting actual values. Evidence paths are relative to the returned `root`. Repeat `--evidence` for additional files. When the proof lives elsewhere, name it in the private result instead.

```text
save --after TOKEN --status active --result "Observation and limit" --next "Next distinct test" --evidence "relative/file"
```

Use `review` for a pending creative decision, `blocked` for a real dependency, `active` for a normal handoff and `closed` only on an explicit stop for that project. Omit `--next` when closed. If another chat saved first, read the newer result, reconcile it and avoid overwriting a decision. Stop after a tested improvement, a useful disproof or an actual blocker. Report the call, the proof, the retained lesson and anything unverified. Keep the report short.

For a Blender study add `--topic` with the discipline tested. Include what came from outside, what was actually verified, an exception and a different next test. A saved topic is a record of study, never a certification. Record a proven reusable check in the relevant shared guide without private details. Run `start` again after editing shared guidance or if the token is stale. Compare the new handoff and changed files to what you used. Reconcile any conflicts before using the new token. A change made only in another project's private record does not change this project's history.

## Setup on another machine

Register a chosen project with `pin "<game folder>"`. Optionally add `--hub "<launch folder>"` for each exact directory where the default should apply. Pinning changes the default. Running inside a registered game takes precedence over another default. Nested repositories and unregistered siblings are isolated. Move a game by reviewing its identity and pinning the new folder. Prior history stays private at the old key.

Records live under `$CODEX_HOME/indie-games` or `~/.codex/indie-games`. The optional `INDIE_GAME_HOME` overrides that location for isolated tests. Only the explicit `github` lookup contacts the public repository. It never sends game notes, runs a build or changes a game.
