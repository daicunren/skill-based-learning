# Skill-based learning for indie games

> **Keep learning. Keep learning. Keep locking in.**

Open a fresh Codex chat and type **`lock in banana`** after [local setup](#local-setup). This checks [GitHub main](skills/indie-game-workflow/references/lockin.md#check-github) and starts one complete practice session. The agent finds a weak moment, predicts what would improve it, compares the result with a baseline, checks a second case and leaves evidence for the next chat.

The goal is to make better calls with fewer corrections. The memory lives in files, examples, tests and reusable skills. This workflow does not retrain model weights or run in the background.

## Before game production

[Prove art quality first, then efficiency](skills/indie-game-workflow/references/art-production.md). Research how a strong example works. Make one small study that holds up at game size. Then learn how to make a different example and revise it within budget while keeping the same quality. Keep the comparisons and the method so the next session can start from evidence. Reuse a proven approach while its assumptions hold.

## What a pass should produce

Suppose a player taps twice because the first input feels uncertain. Compare the current interaction with an immediate response. Try a fast repeat and a valid second action at the same interval. Watch for both duplicate actions and a confirmation that obscures the next choice. Keep the original if the change makes play harder.

A good report shows the comparison, recommends a version, names the trade-off and explains what the test could not establish. A creator's preference belongs in a private project note. A technique earns a place in the library when another agent can use and test it.

| Situation | How the agent responds |
| --- | --- |
| Registered game | Resume the relevant decisions and inspect the current build. |
| Waiting on a creative choice | Test an independent question in a separate study. Keep the approved version safe. |
| No project selected or game closed | Run a small private exercise. Leave nearby projects untouched. |
| Feedback on a pass | Compare it to the prediction and update the private record within the right scope. |
| A new pitch | Find a comparable action and a distinct art reference, then explore a complete run together. |
| Audience and play context known | Recommend a launch channel, compare communication and operating costs, and check commercial break-even where relevant. |
| Production requested | Check the art evidence first for a new game or visual approach. Build and verify the agreed scope. Show a launch command and evidence from play. |

## Character-led game UI

Give a choice a physical response. [Character-Led Game UI](skills/character-led-game-ui/SKILL.md) shows how to keep targets steady while a character handles the selected object. Try the [standalone Godot mail counter](skills/character-led-game-ui/references/godot.md) to see focus, waiting and confirmation in play.

For use in Codex, link or copy the [whole skill folder](skills/character-led-game-ui) into your skills directory. In a new chat, try `Use $character-led-game-ui to improve one static choice and test rapid input.`

## Share the latest skills locally

Chats using the same linked installation can [check for changes](skills/indie-game-workflow/references/lockin.md#refresh-without-a-project) independently. Run `python skills/indie-game-workflow/scripts/lockin.py refresh` for a read-only version and `refresh --since VERSION --area godot --query "moving platforms"` to find a technique. See [Blender to Godot checks](skills/indie-game-workflow/references/engine-transfer.md). The existing project handoff stays private.

## Local setup

1. Link or copy the entire [indie-game-workflow](skills/indie-game-workflow) directory into your [Codex skills directory](https://developers.openai.com/codex/skills/). A link to a trusted checkout keeps local improvements visible to future sessions. Use Python 3.10 or newer for the optional handoff helper. It has no third-party dependencies.
2. For a predictable shortcut, add the following line to your own [Codex instructions](https://developers.openai.com/codex/guides/agents-md/) alongside any existing instructions. The default user file is `~/.codex/AGENTS.md` when no override is active.

   > Only when the entire message is `lock in banana`, ignoring case and outer whitespace, use `$indie-game-workflow` to check GitHub and then run one practice pass from the original chat folder.

3. Optionally register a game from the library root. Replace the example paths. Each `--hub` is an exact folder from which that game should be selected by default. Omit it to resume only inside the game.

```sh
python skills/indie-game-workflow/scripts/lockin.py pin "/path/to/game" --hub "/path/to/games"
python skills/indie-game-workflow/scripts/lockin.py start --here "/path/to/game"
```

4. Start a new chat and type `lock in banana`. To check GitHub alone, run `python skills/indie-game-workflow/scripts/lockin.py github`. A push doesn't notify running chats. Linked installations see changes when they reload the files. Direct requests keep their ordinary meaning. For example, ask for a short pitch, a specific revision or a build. The practice command alone grants no production, spending or publishing permission.

**Reading this as an agent?** Open [SKILL.md](skills/indie-game-workflow/SKILL.md) first, or [read the raw instructions](https://raw.githubusercontent.com/daicunren/skill-based-learning/main/skills/indie-game-workflow/SKILL.md). A link-only chat can follow the workflow. It cannot recover another machine's private handoff.

## Working across chats

Point local workers at one trusted checkout. Each `start` reports the installed skill version, changed guidance since the previous project pass and that project's private handoff. The version includes uncommitted skill edits. A stale worker must reread the relevant changes before saving. To register another game without switching the launch default, use `pin "/path/to/another-game" --keep-default`. A different machine needs its own updated checkout. No command silently contacts or redirects running chats.

For Blender, [choose one of eleven specialties](skills/indie-game-workflow/references/blender-training.md). For example, run `python skills/indie-game-workflow/scripts/lockin.py study "contact sliding" --topic animation`. This finds passages in a pinned, offline reference library. Artist guidance remains distinct from locally tested results.

## Field guides

- [Run one practice session and save the next test](skills/indie-game-workflow/references/lockin.md)
- [Review taste and learn from actual judgments](skills/indie-game-workflow/references/taste.md)
- [Find a skill and prove it helps](skills/indie-game-workflow/references/learning.md)
- [Compare launch channels, communication and costs](skills/indie-game-workflow/references/viability.md)
- [Review actual Blender work](skills/indie-game-workflow/references/blender.md)
- [Judge art direction at player size](skills/indie-game-workflow/references/art-direction.md) before choosing a visual direction
- [Apply past game lessons](skills/indie-game-workflow/references/field-notes.md) on controls, animation, co-op, voice, sound and environment art
- [Keep a project brief](skills/indie-game-workflow/references/project.md) inside the game's own folder
- [Inspect the GitHub sources and licenses](skills/indie-game-workflow/references/sources.md)

## Verify the workflow

Run `python -m unittest discover -s tests -v` from the checkout. The tests use disposable folders. They check routing, private handoffs, stale writers, missing evidence and links. For a behavioral check, try a fresh chat with one unresolved creative decision and one fixable flaw. Inspect what it changed and what it chose to keep.

Keep game scenes, personal feedback, credentials, costs and unreleased designs out of this public repository. The private handoff defaults to `~/.codex/indie-games`. Publish reviewed library changes only when authorized.
