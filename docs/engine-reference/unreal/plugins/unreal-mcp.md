# Unreal MCP (ModelContextProtocol) — Project Ascendant usage

**Status:** ⚠️ Experimental engine plugin (UE 5.8, `Engine/Plugins/Experimental/ModelContextProtocol`).
**Adopted:** 2026-11-30, narrow adoption approved by the project owner (see `production/PROGRESS.md`).
**Verified against:** local UE 5.8.4 installed build (CL 58902052) and the Claude Code plugin
`EpicGames/unreal-engine-skills-for-claude-code-plugin` v3.1.2 (`0e27bde2`, MIT).

The editor runs an MCP server so Claude Code can query and drive the open editor through toolsets
(`ToolsetRegistry`). With tool search on (default), Claude sees three meta-tools: `list_toolsets`,
`describe_toolset`, `call_tool`.

## What is enabled in `ProjectAscendant.uproject`

All entries are `"Optional": true` (an engine without the plugin still opens the project) and
`"TargetAllowList": ["Editor"]` (the runtime modules and the `ModelContextProtocol.StartServer` cheat command
never link into Game, Client or Server targets).

| Plugin | Why |
| :--- | :--- |
| `ModelContextProtocol` | The server (HTTP, `localhost:8000/mcp`). Pulls in `ToolsetRegistry`. |
| `EditorToolset` | Actors, assets, Blueprints, materials, data tables, screenshots, `execute_tool_script`. |
| `AutomationTestToolset` | Discover and run `ProjectAscendant.*` automation tests, read results. |
| `LiveCodingToolset` | Live Coding compile from the running editor with MSVC diagnostics. |
| `GASToolsets` | Inspect abilities, effects, attributes and active tags (useful in PIE); play a cue on the selected actor (`ExecuteCueOnSelectedActor`, saves nothing). **Can also write:** `GameplayCueToolset` has `CreateCueNotifyAsset`, `AddCueTag`, `RemoveCueTag` (tag INI + new assets). |
| `GameplayTagsToolset` | List tags, tag info, find referencers. **Can also write:** `AddTag`, `RemoveTag`, `RenameTag` edit `Config/DefaultGameplayTags.ini`, and `RenameTag` also rewrites asset references. |

Tag and cue writes fall under rule 2 below: tag names follow `production/DECISIONS.md` (for example
`Class.Line.<Nhánh>.<Class>`), and new tags must come from the GDD, not from the agent.

**Not enabled, on purpose:**

- `AllToolsets` — it depends on `DataflowAgent` → `GeometryCollectionPlugin` → `Dataflow`, which this project
  disables. It also pulls PCG, GameFeatures, Conversation and other unused plugins.
- `ConfigSettingsToolset` — it would let the agent write `Config/*.ini`, which needs owner approval.
- `UMGToolSet`, `NiagaraToolsets` — add later in their own PR if a task needs them.

**Blocked in `Config/DefaultEditorPerProjectUserSettings.ini`** (`[/Script/ToolsetRegistry.ToolsetRegistrySettings]`,
`+BlockedNames=FabToolset`, approved by the owner 2026-11-30): the default-on `Fab` plugin registers a
`FabToolset` whenever `ToolsetRegistry` is enabled. It searches Fab and installs asset packs and code plugins,
which would bypass the asset-license and spending rules in `CLAUDE.md`. The block hides it from MCP only; the
Fab browser tab still works. Do not remove the block without owner approval.

Also present: `ToolsetRegistry.AgentSkillToolset` (comes with ToolsetRegistry; lists, reads and creates
in-editor Agent Skills). Creating skills writes assets, so it falls under rule 2 below.

Paper2D, PaperZD and Spine have no toolsets. Flipbooks, PaperZD animation and Spine assets are still built
by the scripts in `Tools/`.

## Per-user setup (nothing is committed for this)

1. Install the Claude Code plugin (skills + SessionStart hook; the hook needs Git Bash on Windows):
   `/plugin install unreal-engine-skills-for-claude-code@claude-plugins-official`
   The marketplace install takes no version. This page was checked against v3.1.2 (`0e27bde2`); after an
   update, re-read the plugin's `skills/unreal-mcp/SKILL.md` and hook before relying on this page.
2. Register the server once per user, so every worktree session sees it:
   `claude mcp add --transport http --scope user unreal-mcp http://127.0.0.1:8000/mcp`
   Do not commit a `.mcp.json`. A committed file would offer the server (behind a one-time approval prompt) to every collaborator and every
   session (art-only and autonomous ones included), which is the team-wide config this adoption avoids.
3. Start the server by hand in the editor console: `ModelContextProtocol.StartServer`.
   **Do not set `bAutoStartServer=True`** (neither in `Saved/Config/.../EditorPerProjectUserSettings.ini` nor in
   `Config/`). `Tools/QA/run_headless_tests.sh` launches a normal editor process with `-ExecCmds`, so auto-start
   would make it try port 8000 too; while a GUI editor holds the port the bind fails, an error is logged, and the
   headless gate (which counts `Log*: Error` lines) fails.

The team-wide `enabledPlugins` entry in `.claude/settings.json` is deliberately **not** used.

## Rules for agents

1. **Read-mostly.** Allowed without asking: listing actors/assets/tags, inspecting GAS state in PIE, reading
   logs, taking editor screenshots, running `ProjectAscendant.*` automation tests, Live Coding compiles.
2. **No persistent writes to `Content/` or `Config/` through MCP** (creating, editing, moving, deleting
   `.uasset`/`.umap`; adding, removing or renaming gameplay tags or cue tags; creating cue notify assets;
   creating in-editor Agent Skills; console variables that persist) unless the owner approved it for that task. Content stays reproducible through committed scripts in `Tools/`, because
   binary diffs cannot be reviewed. When a write is approved: commit first, save before and after, review the diff.
3. **Never allow-list `mcp__unreal-mcp__call_tool`.** Every toolset action, including deletes and
   `execute_tool_script`, goes through that one tool. Only `list_toolsets` and `describe_toolset` are safe to allow.
   The deny rules in `.claude/settings.json` are `Bash(...)` patterns and do not cover MCP tools.
4. **Check which editor answers.** One editor owns port 8000 and has one checkout open; a session in another
   worktree would act on that checkout, not its own branch. The 5.8.4 server returns **no** instance metadata in
   `initialize` (the `projectDirectory` check in Epic's `operations.md` needs a newer build), so before anything
   beyond read-only calls, find the process that owns the port and compare its `.uproject` path with the
   session's working directory:
   `Get-NetTCPConnection -LocalPort 8000 -State Listen | % { (Get-CimInstance Win32_Process -Filter "ProcessId=$($_.OwningProcess)").CommandLine }`
   To run editors for several worktrees at once, give each its own port (`-ModelContextProtocolPort=<port>`)
   and register a matching server name.
5. **No MCP in unattended runs.** Do not drive the editor from sessions running with
   `--dangerously-skip-permissions` or bypass mode (Epic's own advice).
6. MCP results are not gate evidence on their own. Gate logs still come from `Tools/QA/run_headless_tests.sh`
   and the UBT build, as in `production/PROGRESS.md`.
7. Project documents still win: `CLAUDE.md`, `production/DECISIONS.md`, `production/ROADMAP.md`, ADRs and GDD
   take priority over the plugin's `unreal-mcp` skill, which does not carry the project note that the skills in
   `.claude/skills/` have.

## Security facts (checked in engine source, 5.8.4)

- Bind address is the HTTPServer default `localhost` (`HttpServerConfig.h`). `Config/` has no
  `[HTTPServer.Listeners]` override; do not add `DefaultBindAddress=any`.
- Origin-header validation rejects browser pages from non-localhost origins only (pages served from
  `localhost`, `127.0.0.1` or `[::1]` pass), and any local process running as the same user can connect.
- `execute_tool_script` limits imports to `json`, `math`, `datetime`, `copy`, `re`, `time`, and `open()` to
  read-only modes under the project directory (which includes `Saved/`, `Config/`, `Source/` and `.git`), and it
  can call every enabled toolset API.
- The server registers `FEngineAnalytics` as its analytics provider, so tool usage goes through Epic's engine
  analytics (tool identifiers are hashed) and follows the editor's usage-data privacy setting. The console
  variable `ModelContextProtocol.EnableAnalytics 0` turns MCP analytics off for the session.
- The proxy (`Extras/Proxy`) is not in the installed build, so the connection drops when the editor closes;
  reconnect with `/mcp` after restarting the editor.
