# Working with this repository

Read [the game workflow](skills/indie-game-workflow/SKILL.md) when starting or resuming game work. The same instructions apply when a creator sends this repository link from another workspace. Keep the game itself in its own directory.

For library updates, preserve the creator's phrasing and decisions. Add a concrete check, a source and the limits of the lesson. Review upstream license, revision and contents before distributing material. Keep third-party guidance in its original scope. Strip project-specific and personal details. Confirm links resolve, rerun affected tests, and review the staged diff before publishing.

Run `python -m unittest discover -s tests -v` from the repository root after changing the workflow. For a substantial change, also exercise the actual skill in an isolated fresh context. Check whether it preserved a pending decision and left a useful next test. Leave private records outside this checkout.
