# Module 9 sources

Verified against the official docs on 2026-12-02 for Claude Code 2.1.333.

Base URL: https://code.claude.com/docs/en/

Page short names used below: common-workflows = common-workflows.md, worktrees = worktrees.md, best-practices = best-practices.md, interactive-mode = interactive-mode.md, sub-agents = sub-agents.md, agent-teams = agent-teams.md, agent-view = agent-view.md, claude-code-on-the-web = claude-code-on-the-web.md, remote-control = remote-control.md, sessions = sessions.md, cli-reference = cli-reference.md, commands = commands.md, tools-reference = tools-reference.md, headless = headless.md, costs = costs.md, desktop = desktop.md, hooks = hooks.md.

## 1. Git worktrees

| Fact | Source |
| --- | --- |
| `claude --worktree <name>` (short form `-w`) creates an isolated git worktree and starts Claude in it | common-workflows.md, "Run parallel sessions with worktrees"; worktrees.md, "Start Claude in a worktree" |
| Default location is `<repo>/.claude/worktrees/<name>/`, on a new branch named `worktree-<name>` | worktrees.md, "Start Claude in a worktree" |
| If the name is omitted, Claude generates one such as `bright-running-fox` | worktrees.md, "Start Claude in a worktree" |
| Running `--worktree` with a name that already exists opens that worktree instead of creating one | worktrees.md, "Reuse a worktree name" |
| Interactive `--worktree` needs workspace trust for the directory (run `claude` once there to accept); `-p --worktree` skips the trust check | worktrees.md, "Start Claude in a worktree" |
| Docs tip: add `.claude/worktrees/` to `.gitignore` so worktree contents do not show as untracked in the main checkout | worktrees.md, "Start Claude in a worktree" (tip box) |
| `--tmux` creates a tmux session for the worktree and requires `--worktree`; example `claude -w feature-auth --tmux` | cli-reference.md, flags table (`--tmux`) |
| Environment setup: a worktree is a fresh checkout, so initialize the dev environment there (ask Claude to install dependencies, or run project setup yourself in the directory under `.claude/worktrees/`) | worktrees.md, "Set up the worktree environment" |
| `.worktreeinclude` (`.gitignore` syntax) at project root copies gitignored files such as `.env` into each new worktree; only files that match and are gitignored are copied | worktrees.md, "Copy gitignored files into worktrees" |
| Best-practices guidance: keep `.worktreeinclude` entries small because it copies rather than links; `node_modules` would mean a full copy per worktree; alternatives are the `worktree.symlinkDirectories` setting or putting the install command in CLAUDE.md | best-practices.md, "Run sessions in parallel" |
| Asking Claude to "work in a worktree" mid-session makes it call the `EnterWorktree` tool; it can switch to another worktree under `.claude/worktrees/` | worktrees.md, "Ask Claude to create a worktree" |
| Manual workflow: `git worktree add ../project-feature-a -b feature-a`, then `cd ../project-feature-a` and `claude` | worktrees.md, "Manage worktrees manually" |
| Manual branch from an existing branch: `git worktree add ../project-bugfix fix-issue-456` | worktrees.md, "Manage worktrees manually" |
| Manual listing and removal: `git worktree list`; `git worktree remove ../project-feature-a` | worktrees.md, "Manage worktrees manually" |
| Worktrees require a git repository with at least one commit; in a non-git folder `--worktree` errors unless a WorktreeCreate hook is set up | common-workflows.md; worktrees.md, "Can only use --worktree in a git repository" |
| Cleanup on exit: an interactive session in a Claude-created git worktree checks for changed or untracked files, submodule changes, and new commits | worktrees.md, "Clean up worktrees" |
| Gitignored files such as `.env` do not count as work at exit, so they can be lost when the worktree is removed; copy them out first | worktrees.md, "Clean up worktrees" |
| Unnamed session with a clean worktree: Claude removes the worktree and its branch automatically; a named session prompts first | worktrees.md, "Clean up worktrees" |
| Worktree with work in it: Claude prompts to keep or remove; removing deletes the directory and its branch with all work in them | worktrees.md, "Clean up worktrees" |
| `-p` (non-interactive) runs have no exit prompt, so their worktrees are not cleaned up; remove with `git worktree remove` (run `git worktree unlock` first if git refuses because it is locked) | worktrees.md, "Clean up worktrees" |
| Return to a kept worktree session: `claude --worktree <name> --resume <session-id>` from the main checkout; session ID is printed on exit | worktrees.md, "Resume a worktree session" |
| While a session is isolated in a worktree, Claude Code blocks edits to the main checkout, commands whose working directory is the main checkout, and git commands redirected into the main checkout | worktrees.md, "How Claude Code enforces isolation" |
| Shell commands that write into the main checkout without running git (for example `cp` or a shell redirect) are not refused by these isolation checks | worktrees.md, "How Claude Code enforces isolation" |
| Subagents can run in their own worktree: add `isolation: worktree` to the subagent's frontmatter, or ask Claude to "use worktrees for your agents" | worktrees.md, "Isolate subagents with worktrees" |
| Subagent worktree with no changes and no new commits can be removed right away; otherwise it stays until the periodic sweep | worktrees.md, "Isolate subagents with worktrees" |
| Base branch: `worktree.baseRef` is `"fresh"` (default, default branch from remote) or `"head"` (current local HEAD, includes unpushed commits); it cannot be set to a branch name | worktrees.md, "Choose the base branch" |
| `claude --worktree "#1234"` (or a GitHub PR URL or GitLab MR URL) fetches that PR or MR from origin and creates the worktree at `.claude/worktrees/pr-<number>` | worktrees.md, "Branch from a pull request" |
| Plugins installed at project scope, and "Yes, and don't ask again" approvals, are shared by the main checkout and its worktrees | worktrees.md, "What worktrees share with the main checkout" |
| Manual worktrees: a session can be started in any `git worktree add` directory; `.claude/worktrees` is the default location used by `--worktree` | worktrees.md, "Manage worktrees manually" |
| Desktop app: turn on the Worktree toggle before starting a session; worktrees are stored in `<project-root>/.claude/worktrees/` by default | desktop.md, "Run a session in its own worktree" |
| `/batch <instruction>` (bundled skill) splits a large change into 5 to 30 units, spawns one background subagent per unit in its own worktree after you approve the plan | commands.md, `/batch` row; best-practices.md, "Run sessions in parallel" |
| `/batch` outside a git repository needs a WorktreeCreate hook and Claude Code v2.1.281 or later | worktrees.md, "Non-git version control" |

## 2. Background bash commands

| Fact | Source |
| --- | --- |
| Press Ctrl+B to move a regular Bash tool invocation to the background; tmux users press Ctrl+B twice | interactive-mode.md, "Background Bash commands" (How backgrounding works) |
| You can also ask Claude to run a command in the background in the prompt | interactive-mode.md, "How backgrounding works" |
| A backgrounded command runs asynchronously; Claude returns a background task ID and can respond to new prompts meanwhile | interactive-mode.md, "How backgrounding works" |
| Commands that hit their timeout move to the background instead of being stopped, unless the command starts with `sleep` | interactive-mode.md, "How backgrounding works"; tools-reference.md, "Foreground commands that move to the background" |
| A foreground command moved to the background gets a result that says so, for example "Command did not complete within its 120s timeout and was moved to the background", with the task ID and output file path | tools-reference.md, "Foreground commands that move to the background" |
| Output of a background command is written to a file; Claude retrieves it with the Read tool | interactive-mode.md, "Key features"; tools-reference.md, "Background commands" |
| The TaskOutput tool was removed in v2.1.277; Claude reads a background task's output file with Read | tools-reference.md, tool table (`TaskOutput` row) |
| Claude starts a background command by setting `run_in_background: true` on the Bash call (typical for dev servers and watch builds) | tools-reference.md, "Background commands" |
| `/tasks` lists and manages background work in the current session, including finished subagents; `/bashes` is an alias | commands.md, `/tasks` row |
| Stopping a background task from `/tasks` makes Claude move on instead of waiting for it | tools-reference.md, "Background commands" |
| Background tasks have unique IDs for tracking and output retrieval | interactive-mode.md, "How backgrounding works" |
| Background tasks are cleaned up when Claude Code exits; on macOS and Linux, processes detached from the task shell (for example under setsid or timeout) also stop when stopped from /tasks or at exit | interactive-mode.md, "How backgrounding works" |
| Background tasks are terminated automatically if their output exceeds 5GB | interactive-mode.md, "How backgrounding works" |
| In a local terminal session, background commands have no time limit; in unattended runs (-p, Agent SDK, CI, cloud) they have a time limit | tools-reference.md, "Time limit for background commands" |
| Unattended time limit: a command started in the background gets 30 minutes (or the `timeout` passed with `run_in_background`), up to a 2-hour maximum | tools-reference.md, "Time limit for background commands" |
| The background time limit requires Claude Code v2.1.285 or later | tools-reference.md, "Time limit for background commands" |
| `CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=1` turns off background commands and Ctrl+B; bare mode has the same effect | interactive-mode.md, "Background Bash commands"; headless.md, "Start faster with bare mode" |
| Default Bash timeout is 2 minutes (`BASH_DEFAULT_TIMEOUT_MS`); the effective ceiling is 10 minutes by default (`BASH_MAX_TIMEOUT_MS`) | tools-reference.md, "Timeout and output limits" |
| Monitor tool runs a command in the background and feeds each output line back to Claude mid-conversation | tools-reference.md, tool table (`Monitor` row) |
| A background command started by a foreground subagent stops when that subagent's run ends | tools-reference.md, "When a background command stops" |
| Stop all running background subagents in the session with Ctrl+X Ctrl+K (press twice within 3 seconds to confirm) | interactive-mode.md, "General controls" |
| `Ctrl+T` toggles Claude's task checklist; it is not the background-task view, which is `/tasks` | interactive-mode.md, "Task list" |
| Shell mode: a command run with a `!` prefix supports the same Ctrl+B backgrounding | interactive-mode.md, "Shell mode with ! prefix" |
| On resume, background Bash and monitor tasks are not restored; a background command that ended with the previous process is shown as a note that it did not finish | sessions.md, "What a resumed session restores" |
| Memory pressure: on macOS and Linux, Claude Code stops background tasks when the OS reports critical memory pressure and the session has been idle for at least 30 minutes | interactive-mode.md, "Background Bash commands" |

## 3. Background and parallel subagents

| Fact | Source |
| --- | --- |
| Foreground subagents block the main conversation until complete; permission prompts pass through to you | sub-agents.md, "Run subagents in foreground or background" |
| Background subagents run concurrently while you keep working | sub-agents.md, "Run subagents in foreground or background" |
| With nothing configured, a subagent other than `web-fetch` that Claude spawns from your main conversation starts in the background | sub-agents.md, "Run subagents in foreground or background" |
| Press Ctrl+B in the terminal to move a running task to the background (VS Code: "Run in background") | sub-agents.md, "Run subagents in foreground or background" |
| Background subagents run with a smaller built-in tool set than foreground subagents, except conversation forks and resumed foreground subagents | sub-agents.md, "Run subagents in foreground or background" |
| A background subagent's result reaches Claude as a completion notification in a later turn; if you ask about progress first, Claude says it is still running | sub-agents.md, "Run subagents in foreground or background" |
| When a background subagent needs a permission, the prompt surfaces in your main session and names the subagent; Esc denies that one tool call without stopping the subagent | sub-agents.md, "Run subagents in foreground or background"; tools-reference.md, permission notes |
| Checking on background subagents: `/tasks` lists them; a completed one stays listed, marked done, for 30 seconds (longer if you messaged it) | sub-agents.md, "Subagent panel and task list" |
| A failed or stopped subagent keeps its panel row for 30 seconds; select it and press `x` to clear it sooner | sub-agents.md, "Subagent panel and task list" |
| Press `x` on a subagent in `/tasks` to stop it; a stopped-by-you subagent does not auto-resume | sub-agents.md, "Resuming subagents" |
| To keep working while Claude waits on a subagent, press Ctrl+B; to have Claude wait, ask for it, for example "run the reviewer subagent and wait for its report" | sub-agents.md, "Run subagents in foreground or background" |
| Parallel pattern in the docs: "Research the authentication, database, and API modules in parallel using separate subagents" | sub-agents.md, "Parallel subagents" |
| Each subagent invocation creates a new instance; to continue earlier work, ask Claude to resume it by ID or name | sub-agents.md, "Resuming subagents" |
| A resumed subagent keeps its full conversation history, including tool calls, results, and reasoning | sub-agents.md, "Resuming subagents" |
| Sending a completed subagent a message with `SendMessage` can resume it in the background without a new Agent invocation | sub-agents.md, "Resuming subagents" |
| Subagent requests count toward the same usage as your main session, and each subagent spends its own tokens | costs.md, "Know what subagents cost" |
| Subagents are good for keeping long output out of the main conversation, for a reviewer that has not seen the code's history, and for giving a task fewer tools | costs.md, "Know what subagents cost" |
| `/subtask <task>` spawns a forked subagent that inherits the full conversation, runs in the background, and returns its result to this conversation | commands.md, `/subtask` row |
| Best-practices example reviewer prompt: "use a subagent to review the rate limiter diff against SPEC.md ... skip style" | best-practices.md, "Give Claude a check to run" |
| `/code-review` reviews the diff in a fresh subagent that never saw your conversation | best-practices.md, "Give Claude a check to run" |
| A background command in a subagent that runs past 3 minutes in an interactive session can move to the background before its timeout | tools-reference.md, "Foreground commands that move to the background" |

## 4. Agent teams

| Fact | Source |
| --- | --- |
| Agent teams are experimental and disabled by default | agent-teams.md, warning box and "Enable agent teams" |
| Enable with the environment variable `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS` set to `1`, in your shell or in settings.json `env` | agent-teams.md, "Enable agent teams" |
| One session is the team lead; teammates are separate Claude Code instances, each with its own context window, and can message each other directly | agent-teams.md, intro |
| Compared with subagents: subagent results return to the caller; teammates share a task list and message each other; teams use higher token cost | agent-teams.md, "Compare with subagents" |
| Good fits: research and review, new modules or features, debugging with competing hypotheses, cross-layer changes | agent-teams.md, "When to use agent teams" |
| Poor fits: sequential tasks, same-file edits, and work with many dependencies | agent-teams.md, "When to use agent teams" |
| Spawning teammates needs an interactive session; with `-p` (including Agent SDK) Claude does not spawn teammates | agent-teams.md, "Enable agent teams" |
| While enabled, a subagent that Claude names can launch as a teammate; set the variable to `0` in settings.json to stop this | agent-teams.md, "Enable agent teams" and "Claude spawns teammates instead of subagents" |
| Example prompt in the docs: "I'm designing a CLI tool that helps developers track TODO comments ... Spawn three teammates to explore this from different angles" | agent-teams.md, "Start your first agent team" |
| Display modes: in-process (default, works in any terminal) or split panes (requires tmux or iTerm2) | agent-teams.md, "Choose a display mode" |
| `teammateMode` setting: `"auto"` opens split panes inside tmux or iTerm2 and runs in-process elsewhere | agent-teams.md, "Turn on split panes"; cli-reference.md (`--teammate-mode`) |
| In-process mode: Up and Down arrows select a teammate in the agent panel; Enter opens its transcript and lets you message it | agent-teams.md, "Start your first agent team" and "Talk to teammates directly" |
| In-process mode: press `x` on a selected teammate to stop it | agent-teams.md, "Talk to teammates directly" |
| Shared task list: tasks are pending, in progress, or completed; the lead can assign, or teammates self-claim the next unblocked task | agent-teams.md, "Assign and claim tasks" |
| Shut down a teammate by naming it, for example "Ask the researcher teammate to shut down" | agent-teams.md, "Shut down teammates" |
| Quality-gate hooks: TeammateIdle, TaskCreated, TaskCompleted; exit code 2 sends feedback | agent-teams.md, "Enforce quality gates with hooks" |
| A teammate gets the spawn prompt from the lead but not the lead's conversation history; it loads CLAUDE.md, MCP servers, and skills | agent-teams.md, "Context and communication" |
| Team config is at `~/.claude/teams/{team-name}/config.json`; task list at `~/.claude/tasks/{team-name}/` | agent-teams.md, "Architecture" |
| Start with 3 to 5 teammates; aim for 5 to 6 tasks per teammate | agent-teams.md, "Choose an appropriate team size" and "Size tasks appropriately" |
| Avoid file conflicts: give each teammate a different set of files | agent-teams.md, "Avoid file conflicts" |
| Known limits: no session resumption for in-process teammates; one team per session; no nested teams; lead is fixed; no per-teammate permission modes at spawn; split panes need tmux or iTerm2 | agent-teams.md, "Limitations" |
| In-process teammates cannot run background subagents; a subagent definition with `background: true` returns an error inside a teammate | agent-teams.md, "Limitations" |
| Shutdown can be slow because teammates finish their current request or tool call first | agent-teams.md, "Limitations" |
| Token usage scales with the number of active teammates; start small | agent-teams.md, "Token usage" and "Choose an appropriate team size"; costs.md, "Agent team token costs" |
| Agent teams can be enabled in cloud sessions by adding `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` to the cloud environment variables | claude-code-on-the-web.md, "Use subagents and agent teams" |

## 5. Running several sessions: naming, resuming, forking

| Fact | Source |
| --- | --- |
| Claude Code stores sessions per project directory; the picker shows sessions from the current worktree by default | sessions.md, "Where the session picker looks" |
| Name at startup with `claude -n <name>` (or `--name`) | sessions.md, "Name your sessions"; cli-reference.md (`--name`, `-n`) |
| Rename during a session with `/rename <name>`; the name also shows on the prompt bar | sessions.md, "Name your sessions"; commands.md, `/rename` row |
| In the session picker, Ctrl+R renames the highlighted session | sessions.md, "Use the session picker" |
| `claude --continue` (`-c`) reopens the most recent session in the current directory | sessions.md, "Resume a session"; common-workflows.md |
| `claude --resume` (`-r`) with no argument opens the session picker; `/resume` does the same inside a session | sessions.md, "Resume a session" |
| `claude --resume <name>` resumes a named session directly; with a name matching more than one session it opens the picker with the name pre-filled | sessions.md, "Resume by session ID or name" |
| `claude --resume <session-id>` works from any directory; Claude searches the current project and its worktrees first, then other projects | sessions.md, "Resume by session ID or name" |
| Picker keys: arrows or j/k navigate; Enter resumes; `/` or a printable character starts search; Ctrl+A shows all projects; Ctrl+W shows all worktrees of the repo; Ctrl+B filters to the current git branch | sessions.md, "Use the session picker" |
| `claude --from-pr <number>` opens the picker filtered to sessions linked to that pull request | sessions.md, "Resume a session"; common-workflows.md |
| `--fork-session` with `--resume` or `--continue` creates a new session ID instead of reusing the original | cli-reference.md (`--fork-session`); sessions.md, "Branch a session" |
| `claude --continue --fork-session` branches the most recent session; the original is unchanged on disk | sessions.md, "Branch a session" |
| `/branch [name]` copies the conversation so far into a new branch and switches you into it; the original stays and can be reopened with `/resume` | sessions.md, "Branch a session"; commands.md, `/branch` row |
| Sessions created with `/branch` or `--fork-session` get their own session IDs and appear as separate picker rows | sessions.md, "Use the session picker" |
| Two terminals resuming the same session write to one transcript, and messages from one can be missing later; add `--fork-session` to each command to keep both conversations | sessions.md, "Branch a session" |
| `/fork [prompt]` copies the conversation into a new background session while this one keeps working | commands.md, `/fork` row; agent-view.md, "Copy the session with /fork" |
| Session transcripts are JSONL files at `~/.claude/projects/<project>/<session-id>.jsonl`; default retention is 30 days (`cleanupPeriodDays`) | sessions.md, "Where transcripts are stored" |
| Sessions started with `claude -p` or the Agent SDK are left out of the picker and out of `claude --continue`; resume one by passing its session ID | sessions.md, "/loop, -p, Agent SDK, and background sessions" |
| `/clear <name>` names the session you are leaving; a new session then starts unnamed | sessions.md, "Manage context within a session" |
| In the best-practices example, `/clear oauth-migration` names the session being left so it can be found later | best-practices.md, "Keep cost and context down" |
| `claude --resume <session> --bg` continues a session under its own ID, or starts a copy under a new ID with a note | agent-view.md, "Version history" (v2.1.257) |
| Concurrent sessions in the same directory can conflict; Remote Control's `--spawn same-dir` (default) shares one directory, while `--spawn worktree` gives each on-demand session its own git worktree | remote-control.md, "Start a Remote Control session" (flags) |

## 6. Claude Code on the web, cloud sessions, teleport, Remote Control

| Fact | Source |
| --- | --- |
| A cloud session runs Claude Code on Anthropic-managed cloud infrastructure; it keeps running after you close your laptop | claude-code-on-the-web.md, intro |
| Start a cloud session from the browser (claude.ai/code), the Claude mobile app Code tab, the desktop app, the terminal with `claude --cloud`, or a cloud scheduled task | claude-code-on-the-web.md, intro |
| Plans: cloud sessions are available on Pro, Max, Ultra, and Team; Enterprise users need premium seats or Chat plus Claude Code seats | claude-code-on-the-web.md, intro note |
| Cloud sessions count toward plan usage limits; there is no separate charge for the cloud VM | claude-code-on-the-web.md, intro |
| Terminal start: `claude --cloud "<task>"` creates a new cloud session for the current repository | claude-code-on-the-web.md, "Start a cloud session from your terminal" |
| `--remote` still works as a deprecated alias for `--cloud` | claude-code-on-the-web.md, "Start a cloud session from your terminal"; cli-reference.md |
| The cloud VM clones the GitHub remote at your current branch, not your local checkout; push first if you have local commits | claude-code-on-the-web.md, "Start a cloud session from your terminal" |
| Repos with no GitHub remote, or without the Claude GitHub App installed, are bundled and uploaded; the repo must be a git repo with at least one commit and under 100 MB; untracked files are not included | claude-code-on-the-web.md, "Send local repositories without GitHub" |
| `CCR_FORCE_BUNDLE=1` forces the bundle upload even when the session could clone from GitHub | claude-code-on-the-web.md, "Send local repositories without GitHub" |
| Parallel cloud tasks: each `claude --cloud "<task>"` command creates its own cloud session that runs independently | claude-code-on-the-web.md, "Run tasks in parallel" |
| `--cloud` creates a new cloud session; it works with one repository at a time, and the task runs while you keep working locally | claude-code-on-the-web.md, "Start a cloud session from your terminal" |
| Send a follow-up to a running cloud session with `claude -p "your message" --cloud <session-id>` (bare ID or claude.ai/code URL) | claude-code-on-the-web.md, "Send follow-ups from the CLI" |
| `--cloud` needs an Anthropic account (not Bedrock, Vertex, Foundry, or other third-party providers), `claude auth login`, and the organization's `allow_remote_sessions` policy enabled | claude-code-on-the-web.md, "Send follow-ups from the CLI" (note); cli-reference.md (`--cloud`) |
| Pull a cloud session into the terminal with `claude --teleport` (interactive picker), `claude --teleport <session-id>` (direct), `/teleport` or `/tp` inside a session, or `/tasks` then press `t` | claude-code-on-the-web.md, "Continue a cloud session in your terminal"; commands.md, `/teleport` row |
| `/teleport` typed inside a cloud session replies with the exact `claude --teleport <session-id>` command | claude-code-on-the-web.md, "Continue a cloud session in your terminal" |
| Teleport requirements: clean git state (commit or stash), run from a checkout of the same repository (not a fork), the session's branch pushed to the remote, same claude.ai account | claude-code-on-the-web.md, "Teleport requirements" |
| Teleport requires claude.ai subscription authentication; API-key or Console sign-in must run `claude auth login` first | claude-code-on-the-web.md, "--teleport is unavailable"; commands.md, `/teleport` row |
| Teleport copies the conversation; new work stays local and does not appear in the cloud session | claude-code-on-the-web.md, "Continue a cloud session in your terminal" |
| Teleport copies a compacted conversation as its summary only; the earlier summarized messages are not copied | claude-code-on-the-web.md, "Continue a cloud session in your terminal" (note) |
| Cloud sessions stop after inactivity; on environment expiry, background shell commands and subagents are not restored, while conversation history is | claude-code-on-the-web.md, "Environment expired" |
| Cloud sessions share rate limits with all other Claude and Claude Code usage; parallel tasks consume more proportionately | claude-code-on-the-web.md, "Limitations" |
| `claude agents` (agent view) shows all background sessions on one screen; `claude --bg "<prompt>"` starts a session that goes straight to the background | agent-view.md, "Background sessions and agent view" |
| Attach to a background session with `claude attach <id>`; read recent output with `claude logs <id>`; stop with `claude stop <id>`; remove with `claude rm <id>`; restart with `claude respawn <id>` | agent-view.md (intro commands); cli-reference.md, commands table |
| Background sessions run on your machine; they are preserved across sleep but stop if the machine shuts down | agent-view.md, "Limitations" |
| In agent view, `--bg` sessions start in your working directory and move into an isolated git worktree under `.claude/worktrees/` before editing | agent-view.md, "How file edits are isolated" |
| Sessions you background with the left arrow or `/background` keep editing where they already were, with no worktree move | agent-view.md, "How file edits are isolated" |
| Disable background isolation with `"worktree": {"bgIsolation": "none"}` in settings | agent-view.md, "How file edits are isolated" |
| Outside git, background sessions write to the working directory and are not isolated from each other | agent-view.md, "How file edits are isolated" |
| Detach a session with `←` on an empty prompt, `/exit`, or Ctrl+Z; detaching never stops background work | agent-view.md, "Switching and reattaching" |
| `/background` (alias `/bg`) moves the current conversation into a background session and frees the terminal | commands.md, `/background` row |
| Remote Control: `claude remote-control` starts a server that serves sessions to claude.ai/code or the Claude app; the local machine keeps code execution and file access | remote-control.md, intro |
| Remote Control requires a Pro, Max, Ultra, Team, or Enterprise subscription; API keys are not supported; on Team and Enterprise an Owner enables the Remote Control toggle first | remote-control.md, "Requirements" |
| Remote Control needs `/login` sign-in through claude.ai; `claude remote-control` exits with an error without an eligible login | remote-control.md, "Requirements" |
| Server mode: `claude remote-control` runs with `--capacity <N>` (default 32 concurrent sessions) and `--spawn same-dir` (default) or `--spawn worktree` | remote-control.md, "Start a Remote Control session" (flags table) |
| Interactive: `claude --remote-control "My Project"` (alias `--rc`) starts a session with Remote Control; `/remote-control` does it from inside an existing session and keeps the conversation | remote-control.md, "Start a Remote Control session"; cli-reference.md |
| Connect from another device with the session URL, the QR code (spacebar in server mode), or the session list at claude.ai/code or the Claude app | remote-control.md, "Connect from another device" |
| Remote Control uses outbound HTTPS only and never opens inbound ports; the session transcript is stored on Anthropic servers while connected | remote-control.md, "Security" |
| Remote Control has no time limit on the local process, but the `claude` process must keep running; after the server stops, sessions can be brought back with `--continue` or `--session-id` for about four hours | remote-control.md, "Resume sessions after stopping the server" |
| Remote Control can be turned on for every interactive session with the `/config` toggle "Enable Remote Control for all sessions" (remoteControlAtStartup setting) | remote-control.md, "Enable Remote Control for all sessions" |
| Remote Control is not available with Zero Data Retention or HIPAA configuration | remote-control.md, "Security" |

## 7. Fan-out patterns and best-practices advice on parallel work

| Fact | Source |
| --- | --- |
| Headless mode: pass `-p` (or `--print`) with a prompt to run Claude Code non-interactively; exit code 0 on success and non-zero on failure | headless.md, "Basic usage" |
| Pipe content in: `git log --oneline -20 \| claude -p "summarize these recent commits"` | common-workflows.md, "Pipe Claude into scripts" |
| `--allowedTools "Read,Edit,Bash"` lets listed tools run without prompts; tools not listed still run if they need no approval | headless.md, "Auto-approve tools" |
| `--permission-mode acceptEdits` (or `auto`, `dontAsk`) sets a baseline permission mode for an unattended run | headless.md, "Auto-approve tools" |
| `--permission-prompts none` denies anything that would prompt, for unattended runs such as scheduled jobs | headless.md, "Turn off permission prompts in unattended runs" |
| `--bare` skips auto-discovery of hooks, skills, plugins, MCP servers, auto memory, and CLAUDE.md; the docs recommend it for scripted and SDK calls | headless.md, "Start faster with bare mode" |
| `--output-format json` returns structured JSON with the result, session ID, and metadata; `--output-format stream-json` streams events | headless.md, "Get structured output" and "Stream responses" |
| Capture a session ID for a later call: `session_id=$(claude -p "Start a review" --output-format json \| jq -r '.session_id')`, then `claude -p "Continue that review" --resume "$session_id"` | headless.md, "Continue conversations" |
| `--continue` on `claude -p` continues the most recent conversation in the directory; the docs example runs three sequential `claude -p` commands | headless.md, "Continue conversations" |
| `--max-turns` limits agentic turns in print mode; `--max-budget-usd` stops a run at an estimated spend cap, and subagent spend counts toward it | cli-reference.md, flags table |
| A run that starts background work waits for it: background commands, background subagents, and Monitor watches keep a `-p` run open, up to a 10-minute wait cap by default (`CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS`) | headless.md, "Background tasks at exit" |
| A `-p` run without a permission host and without `--permission-prompts none` waits on permission requests | headless.md, "Turn off permission prompts in unattended runs" |
| Build-script example: `git diff main \| claude -p "you are a typo linter ..."` in a package.json `lint:claude` script | headless.md, "Add Claude to a build script" |
| Best-practices guidance on parallel work: give each parallel session its own checkout so edits cannot collide, for example `claude -w feature-auth` | best-practices.md, "Run sessions in parallel" |
| Best-practices guidance on context: `/clear` between unrelated tasks; `/clear` plus one new prompt beats a third correction in a polluted session | best-practices.md, "Manage context" and "Course-correct early" |
| Writer and reviewer in one spec: write SPEC.md, start a fresh session to build from it, then point a reviewer subagent at SPEC.md | best-practices.md, "Give Claude a check to run" |
| Subagents are described by the docs as good for "parallel work, keeping noisy output out of your way, and independent review", each costing extra tokens | best-practices.md, "Keep cost and context down" (table row "Use subagents to protect your context window") |
| The docs describe Claude's default delegation: it "delegates work to subagents and checks in only when it has to" to keep the main conversation focused | best-practices.md, intro |
| Agent view docs: parallel sessions can read the same checkout, but each writes to its own isolated worktree when started with `--bg` | agent-view.md, "How file edits are isolated" |
| `/batch` plan and execution: decomposes into 5 to 30 units, then one background subagent per unit in its own worktree, each opening a PR or reporting | commands.md, `/batch` row; worktrees.md, "Non-git version control" |

## 8. Notifications when a background task finishes

| Fact | Source |
| --- | --- |
| Desktop app: sends an OS notification when a Code session finishes a task and you are not viewing that session | desktop.md, "Get notified when a session finishes" |
| Desktop app: the Background tasks pane shows subagents, background shell commands, and dynamic workflows in the current session | desktop.md, "Watch background tasks" |
| Agent view: while open, Claude Code sends a notification through the configured terminal notification channel when a local background session needs your input, finishes, or fails | agent-view.md, "Cost, limits, and notifications" |
| Agent view notifications use the `preferredNotifChannel` setting and fire the Notification hook with `agent_needs_input` or `agent_completed` types (added in v2.1.198) | agent-view.md, "Version history" (v2.1.198 row) |
| Hooks: the Notification event has matcher values including `permission_prompt`, `idle_prompt`, `agent_needs_input`, and `agent_completed` | hooks.md, matcher table (read from the fetched page; the exact timing of each value is not stated there) |
| Scheduled sessions such as `/loop` sessions in agent view notify only when they need your input | agent-view.md, "Cost, limits, and notifications" |
| Background subagent completion reaches Claude as a completion notification in a later turn, not as a terminal alert | sub-agents.md, "Run subagents in foreground or background" |
| A finished background subagent stays in `/tasks` marked done for 30 seconds | sub-agents.md, "Subagent panel and task list" |

## 9. Cost and limit considerations for parallel work

| Fact | Source |
| --- | --- |
| Agent view: each background session uses your subscription quota independently; ten agents in parallel use quota roughly ten times as fast as one | agent-view.md, "Limitations" |
| Agent teams: each teammate is a separate Claude instance with its own context window; token usage scales with the number of active teammates | agent-teams.md, "Token usage"; costs.md, "Agent team token costs" |
| Agent teams: teammates in plan mode use approximately 7x more tokens than a standard session | costs.md, "Manage agent team costs" |
| Keep teams cost-manageable: use Sonnet for teammates; keep teams small; keep spawn prompts focused; shut teammates down when done | costs.md, "Agent team token costs" |
| An in-process teammate's cache lasts 5 minutes by default; `subagentPromptCacheTtl` set to `1h` keeps it for an hour (API bills 1-hour writes higher) | agent-teams.md, "Token usage" |
| Subagents: every subagent sends its own requests on top of the main conversation's; the /usage attribution breakdown shows the subagent share | costs.md, "Why usage climbs in a long session" |
| `/usage` shows session cost and, on Pro, Max, Ultra, Team, or Enterprise, a plan usage breakdown with recommendations | costs.md, "Track your costs" and "Plan usage breakdown" |
| Cloud sessions: running multiple tasks in parallel consumes rate limits proportionately | claude-code-on-the-web.md, "Limitations" |
| Cloud sessions count toward plan usage limits; there is no separate VM charge | claude-code-on-the-web.md, intro |
| Subagents on a cheaper model: set `model: haiku` in the subagent definition for simple jobs; `CLAUDE_CODE_SUBAGENT_MODEL` sets one model for subagents | costs.md, "Choose the right model"; agent-teams.md, "Specify teammates and models" |
| Background commands in unattended runs have time limits (30 min default, 2 h max); local terminal sessions have none | tools-reference.md, "Time limit for background commands" |
| Organization rate-limit guidance: TPM and RPM per user fall as team size grows (for example 15k to 20k TPM per user for 100 to 500 users) | costs.md, "Rate limit recommendations" |
| `--max-budget-usd` in print mode stops the run at an estimated spend cap; subagent spend counts toward it | cli-reference.md, flags table |
| Plan-limit errors: "You've hit your session limit" is a shared seat-based window; switching models with `/model` does not restore access | costs.md, "When a developer asks about a limit" |

## Examples (verbatim from docs)

Worktree, from common-workflows.md and worktrees.md:

```bash
claude --worktree feature-auth
```

```bash
git worktree add ../project-feature-a -b feature-a
cd ../project-feature-a
claude
git worktree list
git worktree remove ../project-feature-a
```

`.worktreeinclude`, from worktrees.md:

```text
.env
.env.local
config/secrets.json
```

Subagent with worktree isolation, from worktrees.md:

```markdown
---
name: refactorer
description: Applies mechanical refactors across many files
isolation: worktree
---

Apply the requested refactor across every affected file, then run the tests
and report the results.
```

Background bash, from interactive-mode.md:

```bash
! npm test
! git status
! ls -la
```

Background agent dispatch, from agent-view.md:

```bash
claude --bg "investigate the flaky SettingsChangeDetector test"
```

```text
backgrounded · 7c5dcf5d · flaky-test-fix
  claude agents             list sessions
  claude attach 7c5dcf5d    open in this terminal
  claude logs 7c5dcf5d      show recent output
  claude stop 7c5dcf5d      stop this session
```

Background-session isolation, from agent-view.md:

```json
{
  "worktree": {
    "bgIsolation": "none"
  }
}
```

Subagent parallel prompt, from sub-agents.md:

```text
Research the authentication, database, and API modules in parallel using separate subagents
```

Agent teams enable, from agent-teams.md:

```json
{
  "env": {
    "CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS": "1"
  }
}
```

Agent team prompt, from agent-teams.md:

```text
I'm designing a CLI tool that helps developers track TODO comments across
their codebase. Spawn three teammates to explore this from different angles:
one on UX, one on technical architecture, one playing devil's advocate.
```

Display mode, from agent-teams.md:

```json
{
  "teammateMode": "auto"
}
```

Naming and resuming, from sessions.md:

```bash
claude -n auth-refactor
claude --resume auth-refactor
```

```text
/rename auth-refactor
```

Branching, from sessions.md:

```bash
claude --continue --fork-session
```

```text
/branch try-streaming-approach
```

Resume and fork flags, from cli-reference.md and sessions.md:

```bash
claude --resume abc123 --fork-session
claude -r "auth-refactor" "Finish this PR"
```

Cloud, from claude-code-on-the-web.md:

```bash
claude --cloud "Fix the authentication bug in src/auth/login.ts"
```

```bash
claude --cloud "Fix the flaky test in auth.spec.ts"
claude --cloud "Update the API documentation"
claude --cloud "Refactor the logger to use structured output"
```

```bash
CCR_FORCE_BUNDLE=1 claude --cloud "Run the test suite and fix any failures"
```

```bash
claude -p "your message" --cloud <session-id>
```

Teleport, from claude-code-on-the-web.md:

```bash
claude --teleport
claude --teleport <session-id>
```

Remote Control, from remote-control.md:

```bash
claude remote-control
```

```bash
claude --remote-control "My Project"
```

```text
/remote-control My Project
```

Headless, from headless.md:

```bash
claude -p "Find and fix the bug in auth.py" --allowedTools "Read,Edit,Bash"
```

```bash
session_id=$(claude -p "Start a review" --output-format json | jq -r '.session_id')
claude -p "Continue that review" --resume "$session_id"
```

```bash
claude -p "Update the dependency pins and run the tests" --permission-mode auto --permission-prompts none
```

Best-practices parallel command, from best-practices.md:

```bash
claude -w feature-auth
```

Best-practices reviewer prompt, from best-practices.md:

```text
use a subagent to review the rate limiter diff against SPEC.md, check every requirement is implemented and the listed edge cases have tests, report gaps that affect correctness and skip style
```

## UNVERIFIED (kept out of the lesson)

- The `&` prefix for starting a cloud session from the terminal. The cloud page documents only `claude --cloud "<task>"`; no `&` form appears in the pages fetched.
- A bash `for` loop running `claude -p` over many files (fan-out). The headless page as fetched has no such loop example; common-workflows.md points to "fan-out patterns" in that page, but none is shown. Re-check before using a loop example.
- A "writer and reviewer" Session A and Session B pattern in best-practices.md. The page's parallel section covers worktrees, and its reviewer example is a subagent; no two-session writer/reviewer pattern was found.
- The default caps `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` (20) and `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH` (3). These came from a summarized fetch of sub-agents.md, not from a quoted passage; confirm against the page or the env-vars page before use.
- The `Agent` tool's `run_in_background` parameter. The sub-agents page as fetched did not show it; tools-reference.md names `run_in_background` only for the Bash tool.
- The key that stops a single background Bash task from `/tasks`. The docs say stopping "from /tasks" works, but do not name the key. The `x` key is documented for subagents and teammates.
- Terminal or OS notification (bell, desktop alert) when a background Bash command finishes in the CLI. Only agent view, the desktop app, and the Notification hook are documented. Whether SubagentStop or TaskCompleted fire for background subagents is not stated in the fetched hooks page.
- A maximum number of parallel cloud sessions. The docs give rate-limit sharing but no session cap.
- The exact meaning of Notification hook matcher timing (when `agent_completed` fires). The matcher values come from a table read through a fetch; the docs' trigger timing for each was not confirmed.
- Whether `claude --bg` sessions and `/batch` each consume quota at the same rate as interactive sessions beyond the agent-view "ten times as fast" statement. Not quantified.

## Version-sensitive (flag in the lesson)

- Agent view (`claude agents`, `claude --bg`) is a research preview; best-practices.md says "still a research preview" and agent-view.md says "Agent view is in research preview". Agent view was introduced in v2.1.139.
- Agent teams are experimental and disabled by default (agent-teams.md warning box).
- `--teammate-mode` is experimental and is not shown in `claude --help` (agent-teams.md; cli-reference.md lists it).
- Background command time limit (30 min default, 2 h max) requires v2.1.285 or later; before v2.1.288 it applied in every session (tools-reference.md).
- TaskOutput tool removed in v2.1.277; background output is read with Read (tools-reference.md).
- `--remote` is a deprecated alias for `--cloud` (claude-code-on-the-web.md; cli-reference.md).
- `claude -p --continue` opens a finished background session on v2.1.257 or later (sessions.md; headless.md).
- Resuming a worktree session non-interactively stayed in the start directory before v2.1.212 (worktrees.md version note).
- `/fork` semantics changed in v2.1.212: it copies the conversation into a background session; forked-subagent behavior moved to `/subtask` (agent-view.md version history; commands.md).
- `worktree.baseRef` and `worktree.bgIsolation` are settings keys documented as current; `bgIsolation` was added in v2.1.143 (agent-view.md version history).
- `claude -w ... --tmux` and split-pane teammates depend on tmux or iTerm2 with the `it2` CLI (agent-teams.md).
- Remote Control with `DISABLE_TELEMETRY` or `DO_NOT_TRACK` requires v2.1.283 or later (remote-control.md, "Requirements").
- `/batch` outside a git repo requires v2.1.281 or later (worktrees.md).
- Cloud sessions: `--teleport` and `--cloud` need a claude.ai sign-in; third-party providers are not supported (claude-code-on-the-web.md).
- Cloud environment expiry does not restore background shell commands or subagents (claude-code-on-the-web.md, "Environment expired").
- Background sessions' `claude --resume <id> --bg` behavior changed in v2.1.257 (agent-view.md version history).
- `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS` default 10-minute wait for `-p` runs (headless.md); confirm on your build if you rely on it.
- The `preferredNotifChannel` notification path was added in v2.1.198 (agent-view.md version history).
- Plan-level availability: cloud sessions and Remote Control depend on plan (Pro, Max, Ultra, Team, Enterprise) and on organization settings (claude-code-on-the-web.md; remote-control.md).
