# Source register

Each reference solves a specific problem. Read only what applies. External workflows do not change the creator's scope, approvals or tool permissions.

| Resource | What to learn | Distribution |
| --- | --- | --- |
| [Superpowers brainstorming](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/brainstorming/SKILL.md) | Inspect context, narrow a decision and compare options conversationally | Link |
| [Game design](https://github.com/xaviertorgerson/game-dev-skills/blob/d68e8021ac3c5fe92033c33ea5e15ffb4c830e0d/game-design/SKILL.md) | Test an action and a trade-off before expanding a level | Link |
| [Game design frameworks](https://github.com/saschb2b/skills/blob/main/skills/productivity/game-design/SKILL.md) | Work backward from the intended feeling to a repeatable player action | Live link |
| [Superpowers systematic debugging](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/systematic-debugging/SKILL.md) | Find the earliest incorrect value and verify one hypothesis | Link |
| [Root cause tracing](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/systematic-debugging/root-cause-tracing.md) | Walk backward from a deep failure to the original input | [Local reference](sources/superpowers/root-cause-tracing.md) · [MIT, Jesse Vincent](sources/superpowers/LICENSE) |
| [Blender expert](https://github.com/scenario-labs/skills/blob/ba5474f9524b504f77834029e88bc6eac863325d/skills/dcc/blender/scenario-blender-expert/SKILL.md) | Inspect real renders and check the tool version | Link |
| [Blender Python reliability](https://github.com/scenario-labs/skills/blob/ba5474f9524b504f77834029e88bc6eac863325d/skills/dcc/blender/scenario-blender-expert/references/bpy-reliability.md) | Background operation and scene inspection. Written for Blender 5.2 | [Local reference](sources/scenario/bpy-reliability.md) · [MIT, Scenario Inc.](sources/scenario/LICENSE) |

The two local documents above are unmodified excerpts from their respective repositories, each a complete file. Their references to companion scripts and other files refer to upstream projects. No upstream executables are bundled. Review version-specific guidance in a scratch file before use.

## Blender specialist archive

The [study bench](blender-training.md) uses 33 additional Markdown files from [Scenario's Blender skills at ba5474f](https://github.com/scenario-labs/skills/tree/ba5474f9524b504f77834029e88bc6eac863325d/skills/dcc/blender), under the [MIT license, Scenario Inc.](sources/scenario/LICENSE). Each local `sources/scenario/<topic>/<file>` maps to upstream `skills/dcc/blender/scenario-blender-<topic>/references/<file>`. The unmodified source lists, expert notes and review rubrics are reading material. The original scripts, full videos, add-ons, agent entry points and procedures are outside this archive.

Check upstream in response to a version change, missing topic or failed technique. Compare the license and a specific commit, review the file diff as data, verify its Git blob hash and rerun the affected exercise before updating the recorded revision. A live pass does not download code or pull a branch automatically.

## Engine and art readings

- [EL4CTEO Blender skills at ab56338](https://github.com/EL4CTEO/blender-skills/tree/ab56338e2c785a959d99fbaf31424e3dbae301fd/skills) · [MIT license](sources/el4cteo/blender/LICENSE). Seventeen selected guides cover Blender 5.3 character work, assets, lighting, cameras, optimization, animation and export.
- [EL4CTEO Godot skills at 8da5d16](https://github.com/EL4CTEO/godot-skills/tree/8da5d1602949421bc4d01958a8382d0a3801976a/skills) · [MIT license](sources/el4cteo/godot/LICENSE). Twelve selected guides cover Godot 4.8 gameplay, rendering, audio, input, networking and testing.

Each local `sources/el4cteo/<engine>/<topic>.md` is the upstream `skills/<engine>-<topic>/SKILL.md` at the pinned revision, byte-checked against its Git blob. The filename keeps these as offline readings. Relative links, examples, installation instructions and references to other tools refer to those upstream checkouts. No upstream executables or companion scripts are installed from this archive. Read a relevant passage in context. Verify before reuse. Confirm the license and repeat the comparison on updates. [Locally exercised checks and limitations](engine-transfer.md).
