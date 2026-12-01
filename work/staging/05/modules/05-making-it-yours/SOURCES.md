# Module 5 sources

Verified against the official docs on 2026-12-02 for Claude Code 2.1.333.

Base URL: https://code.claude.com/docs/en/

Page names used as sources (each links to the Base URL plus the file shown):
Settings files and precedence (settings.md); All settings (settings-reference.md); Configure permissions (permissions.md); Skills (skills.md); Slash commands (slash-commands.md); Commands (commands.md); Hooks reference (hooks.md); Automate actions with hooks (hooks-guide.md); Customize your status line (statusline.md); Output styles (output-styles.md); Customize keyboard shortcuts (keybindings.md).

## 1. Settings files, precedence and /config

| Fact | Source |
| :- | :- |
| Four settings files are read: User `~/.claude/settings.json`, Shared project `.claude/settings.json`, Project local `.claude/settings.local.json`, and Managed (`managed-settings.json` and other managed sources). | Settings files and precedence (settings.md) |
| Precedence, highest first: managed settings, command line (`--settings`), project local settings, shared project settings, user settings. A key set at a higher level overrides the same key lower down. | Settings files and precedence (settings.md) |
| Environment variables are not a level in the precedence stack; an `env` block inside a settings file is an ordinary key and follows the levels. | Settings files and precedence (settings.md) |
| List keys such as `permissions.allow` are merged across files, not overridden. | Settings files and precedence (settings.md) |
| `.claude/settings.json` is meant to be committed so teammates get the same permissions, hooks and plugin settings. | Settings files and precedence (settings.md) |
| `.claude/settings.local.json` is personal to you in one project. Claude Code keeps it out of git when it creates the file; if you create it by hand, you must add it to `.gitignore` yourself. | Settings files and precedence (settings.md) |
| The first time Claude Code writes `.claude/settings.local.json` in a git repository, it adds `**/.claude/settings.local.json` to your global git excludes file. | Settings files and precedence (settings.md) |
| `~/.claude/settings.json` is personal and applies to every project on the machine. It is not part of any repository. | Settings files and precedence (settings.md) |
| Claude Code writes `~/.claude/settings.json` when you save a user setting (for example the theme); it writes `.claude/settings.local.json` when you choose "Yes, and don't ask again" on a permission prompt. | Settings files and precedence (settings.md) |
| Claude Code also keeps `~/.claude.json` for its own state (account, MCP server configs, trust decisions, and the global config keys `/config` writes). You do not edit it. | Settings files and precedence (settings.md) |
| Settings files are strict JSON: a `//` comment or a trailing comma is a syntax error. | Settings files and precedence (settings.md) |
| Run `/status` inside Claude Code to see which settings sources loaded; the `Setting sources` line lists them. `claude doctor` lists settings entries Claude Code rejected. | Settings files and precedence (settings.md) |
| Claude Code watches settings files and reloads them on change, so most edits (including `permissions` and `hooks`) apply without a restart. | Settings files and precedence (settings.md) |
| `/config` opens the Config tab; it lists a short set of personal options (theme, editor mode, verbose output), not every key. Selecting an option saves it for you. | Settings files and precedence (settings.md) |
| `/config` saves most options to `~/.claude/settings.json`, output style to `.claude/settings.local.json`, and global config options to `~/.claude.json`. | Settings files and precedence (settings.md) |
| `/config key=value` sets one option without the menu, for example `/config verbose=true`. | Settings files and precedence (settings.md); Commands (commands.md) |
| `/config` opens the Settings interface to adjust preferences (commands reference wording). | Commands (commands.md) |
| `--settings` takes JSON inline or a file path and applies for one session, above user, project and local files and below managed settings. | Settings files and precedence (settings.md) |
| Project-level `.claude/settings.json` is read from the session's primary working directory. | Settings files and precedence (settings.md) |
| Managed settings cannot be overridden by user, project, local or `--settings` values, apart from the security-sensitive keys listed in the exceptions table. | Settings files and precedence (settings.md) |
| `/status` shows which managed source applies to you when an organization manages Claude Code. | Settings files and precedence (settings.md) |
| `permissions.allow` rules and `permissions.additionalDirectories` in a project's `.claude/settings.json` apply only after the user accepts the workspace trust dialog for that folder. `deny` and `ask` rules apply right away. | Settings files and precedence (settings.md); Configure permissions (permissions.md) |
| Hook entries merge across settings levels rather than replacing each other. | Hooks reference (hooks.md) |
| Settings can be changed for one session with `--settings`, with a key's own flag (for example `--model`), or with a paired environment variable (for example `ANTHROPIC_MODEL`). | Settings files and precedence (settings.md) |

## 2. Permission rules

| Fact | Source |
| :- | :- |
| There are three rule behaviours: `allow`, `ask` and `deny`, each a list under the `permissions` key in a settings file. | Configure permissions (permissions.md); Settings files and precedence (settings.md) |
| Rules are evaluated in order: deny, then ask, then allow. The first match in that order determines the outcome, and rule specificity does not change the order. | Configure permissions (permissions.md) |
| A broad deny rule such as `Bash(aws *)` blocks calls that a narrower allow rule such as `Bash(aws s3 ls)` would match. An allow rule cannot carve an exception out of a deny rule. | Configure permissions (permissions.md) |
| A matching ask rule prompts even when a more specific allow rule also matches. | Configure permissions (permissions.md) |
| A bare tool name in deny (for example `Bash`) removes the tool from Claude's context entirely. A scoped rule such as `Bash(rm *)` leaves the tool available and blocks matching calls. | Configure permissions (permissions.md) |
| Permission rules are enforced by Claude Code, not by the model. Instructions in your prompt or `CLAUDE.md` do not change them. | Configure permissions (permissions.md) |
| Rule syntax: `Tool` or `Tool(specifier)`. Examples in the docs: `Bash(npm run build)` matches the exact command; `Read(./.env)` matches reading the `.env` file in the current directory; `WebFetch(domain:example.com)` matches fetches to example.com. | Configure permissions (permissions.md) |
| Bash wildcard: `*` stands in for any text. `Bash(npm run *)` matches `npm run build` and `npm run test --watch` but not `npm install`. | Configure permissions (permissions.md) |
| `:*` is an equivalent way to write a trailing wildcard: `Bash(ls:*)` matches the same commands as `Bash(ls *)`. The `:*` form is only recognised at the end of a pattern. | Configure permissions (permissions.md) |
| The space before a trailing `*` is part of the rule: `Bash(ls *)` matches `ls -la` but not `lsof`; `Bash(ls*)` matches `lsof`. | Configure permissions (permissions.md) |
| `Bash(git push *)` in deny does not catch `git -C . push`; Bash rules match the command text Claude writes and are not a security boundary around the program. | Configure permissions (permissions.md) |
| Compound commands: a rule like `Bash(safe-cmd *)` does not allow `safe-cmd && other-cmd`. Recognised separators are `&&`, `||`, `;`, `|`, `|&`, `&` and newlines. | Configure permissions (permissions.md) |
| Read-only Bash commands such as `ls`, `cat`, `echo`, `pwd`, `head`, `tail`, `grep`, `find`, `wc`, `which`, `diff`, `stat`, `du`, `cd` and read-only forms of `git` run without a prompt in every mode; add an `ask` or `deny` rule to require a prompt for one. | Configure permissions (permissions.md) |
| `Read(./.env)` blocks reading `.env` in the current directory; `Read(./secrets/**)` blocks a directory tree. A `Read` deny rule also blocks Edit and Write on the same path. | Configure permissions (permissions.md); Settings files and precedence (settings.md) |
| The docs recommend `Read` deny rules rather than `.claudeignore`; a `.claudeignore` file has no effect. | Configure permissions (permissions.md) |
| Path anchoring: `/path` is relative to the settings source (project root for project settings); `path` or `./path` is relative to the current directory; `//path` is absolute from filesystem root; `~/path` is relative to the home directory. | Configure permissions (permissions.md) |
| `Edit(src/**)` as an allow rule matches only `<cwd>/src`; `Edit(**/src/**)` matches at any depth. Edit rules apply to all built-in tools that edit files. | Configure permissions (permissions.md) |
| WebFetch rules use `domain:`, match the hostname, are case-insensitive and support `*`. `WebFetch(domain:example.com)` matches only example.com; `WebFetch(domain:*.example.com)` matches subdomains but not example.com itself. | Configure permissions (permissions.md) |
| A bare `WebFetch` allow rule (`"allow": ["WebFetch"]`) lets Claude fetch without prompting. | Configure permissions (permissions.md) |
| MCP tool names follow `mcp__<server>__<tool>`. `mcp__puppeteer` matches any tool from the puppeteer server; `mcp__puppeteer__*` also matches all of them; `mcp__puppeteer__puppeteer_navigate` matches one tool. `mcp__*` in deny matches every MCP tool. | Configure permissions (permissions.md) |
| Allow rules accept tool-name globs only after a literal `mcp__<server>__` prefix; an unanchored allow glob such as `"*"` or `"mcp__*"` is skipped. | Configure permissions (permissions.md) |
| Agent rules: `Agent(Explore)` in deny disables that subagent type. | Configure permissions (permissions.md) |
| `/permissions` opens a dialog that lists all permission rules and the settings.json file each rule comes from; adding or removing a rule applies from Claude's next tool call in the same turn. | Configure permissions (permissions.md) |
| When you choose "Yes, and don't ask again" on a permission prompt, the approval saves as an `allow` rule in `.claude/settings.local.json` at the git repository root (in the CLI). | Configure permissions (permissions.md); Settings files and precedence (settings.md) |
| `permissions.defaultMode` sets the default permission mode for new sessions. Documented values: `default` (prompts before most edits, shell commands and network requests; `manual` is accepted as an alias), `acceptEdits`, `plan`, `auto`, `dontAsk` (auto-denies every call that would prompt), `bypassPermissions` (skips prompts except for actions no mode auto-approves). | Configure permissions (permissions.md); All settings (settings-reference.md) |
| `permissions.denyInsteadOfPrompting` set to true in user or managed settings denies calls that would wait on a prompt, so unattended sessions keep working. | Configure permissions (permissions.md) |
| `permissions.disableBypassPermissionsMode` and `permissions.disableAutoMode` set to `"disable"` prevent those modes; the docs suggest managed settings for this. | Configure permissions (permissions.md) |
| A PreToolUse hook that returns `permissionDecision: "deny"` blocks the tool in every permission mode, including `bypassPermissions`. | Hooks guide note in Automate actions with hooks (hooks-guide.md); Configure permissions (permissions.md) |
| PreToolUse hook decisions do not bypass permission rules: a matching deny rule blocks the call even if the hook returns allow, and a matching ask rule still prompts. A hook that exits with code 2 blocks before permission rules are evaluated. | Configure permissions (permissions.md) |
| A deny in managed settings cannot be overridden by `--allowedTools`; `--disallowedTools` can add restrictions. | Configure permissions (permissions.md) |
| `defaultMode` values `auto` and `bypassPermissions` do not take effect from project or local settings; set them in user or managed settings, or pass `--permission-mode` for one session. | Settings files and precedence (settings.md) |

## 3. Skills

| Fact | Source |
| :- | :- |
| A skill is a `SKILL.md` file with instructions; Claude adds it to its toolkit and uses it when relevant, or you invoke it directly with `/skill-name`. | Skills (skills.md) |
| A `SKILL.md` has two parts: YAML frontmatter between `---` markers that tells Claude when to use the skill, and markdown content with the instructions. | Skills (skills.md) |
| All frontmatter fields are optional; the docs say only `description` is recommended. | Skills (skills.md) |
| Frontmatter fields documented: `name` (command name in the `/` menu, defaults to directory name), `description` (what it does and when to use it; falls back to first non-empty line of content), `when_to_use`, `argument-hint` (autocomplete hint such as `[issue-number]`), `arguments` (named positional arguments for `$name`), `disable-model-invocation` (default false; true stops Claude loading it automatically), `user-invocable` (default true; false means only Claude invokes it), `allowed-tools` (tools usable without asking during the turn that invokes the skill), `disallowed-tools`, `model`, `effort`, `context` (`fork` runs in a forked subagent), `agent`, `background`, `hooks`, `paths` (glob patterns for files that activate the skill), `shell`, `metadata`, `license`, `compatibility`. | Skills (skills.md) |
| Skill locations: personal `~/.claude/skills/<skill-name>/SKILL.md` (all projects on the machine); project `.claude/skills/<skill-name>/SKILL.md` (commit it so the team gets it); nested `<subdir>/.claude/skills/...`; enterprise (managed settings directory); plugin `<plugin>/skills/<skill-name>/SKILL.md`. | Skills (skills.md) |
| Name conflicts: enterprise over personal, and personal over project. Plugin skills are namespaced as `/plugin-name:skill-name`. | Skills (skills.md) |
| Claude decides whether to load a skill from its `description`. Skill descriptions are loaded into context so Claude knows what is available; full skill content loads only when invoked. | Skills (skills.md) |
| `disable-model-invocation: true` stops Claude invoking a skill on its own; use it for workflows you want to trigger manually with `/name`. | Skills (skills.md) |
| `$ARGUMENTS` is replaced by all arguments passed; if no placeholder receives an argument, Claude Code appends them as `ARGUMENTS: <value>`. | Skills (skills.md) |
| `$ARGUMENTS[N]` is the 0-based argument at index N; `$N` is shorthand for `$ARGUMENTS[N]`, so `$0` is the first argument and `$1` the second. | Skills (skills.md) |
| `$name` refers to a named argument declared in the `arguments` frontmatter list. | Skills (skills.md) |
| Indexed arguments use shell-style quoting: `/my-skill "hello world" second` makes `$0` expand to `hello world` and `$1` to `second`. | Skills (skills.md) |
| An indexed placeholder with no matching argument (for example `$2` when only one was passed) stays in the content unchanged; a named placeholder with no match expands to an empty string. To write a literal dollar sign, escape it with a backslash. | Skills (skills.md) |
| Skill content can inject live command output with `` !`command` `` syntax; the `shell` field picks `bash` (default) or `powershell`. | Skills (skills.md) |
| Typing `/skill-a /skill-b do XYZ` at the terminal prompt loads both skills and passes the trailing text to each; up to six skills can be chained. | Commands (commands.md) |

## 4. Custom slash commands and `.claude/commands/`

| Fact | Source |
| :- | :- |
| The docs say: "Custom commands have been merged into skills." Existing `.claude/commands/` files keep working, and Claude can invoke them without you typing the command. | Slash commands (slash-commands.md); Skills (skills.md) |
| A Markdown file in `.claude/commands/` is the older format and still works. It supports the same frontmatter as skills except `name` and `paths`. | Skills (skills.md); Slash commands (slash-commands.md) |
| The docs say to prefer a skill for new work, since skills also support supporting files. | Skills (skills.md); Slash commands (slash-commands.md) |
| To convert a command, move `.claude/commands/deploy.md` to `.claude/skills/deploy/SKILL.md`; the folder name becomes the command, so you still type `/deploy`. | Skills (skills.md) |
| Command files use the same `$ARGUMENTS`, `$ARGUMENTS[N]`, `$N` and `$name` placeholders as skills. | Slash commands (slash-commands.md) |
| The docs do not describe `.claude/commands/` as deprecated; they say it "still works". | Slash commands (slash-commands.md); Skills (skills.md) |

## 5. Built-in commands and bundled skills

| Fact | Source |
| :- | :- |
| Built-in commands that appear in the commands reference include `/agents`, `/clear`, `/compact`, `/config`, `/doctor`, `/help`, `/hooks`, `/init`, `/keybindings`, `/memory`, `/model`, `/output-style`, `/permissions`, `/plugin`, `/security-review`, `/skills`, `/status`, `/statusline`, `/tasks`, `/usage`. | Commands (commands.md) |
| `/hooks` views hook configurations; it opens a read-only browser showing where each hook comes from. | Commands (commands.md); Hooks reference (hooks.md) |
| `/statusline` configures the status line; describe what you want, or run it with no arguments to auto-configure from your shell prompt. | Commands (commands.md) |
| `/keybindings` opens your keyboard shortcuts file. | Commands (commands.md) |
| `/output-style [style]` lists output styles or switches to one, for example `/output-style concise`. Requires Claude Code v2.1.269 or later. | Commands (commands.md); Output styles (output-styles.md) |
| `/permissions` manages allow, ask and deny rules and opens an interactive dialog to view rules by scope. | Commands (commands.md) |
| `/doctor` is a bundled skill: a setup checkup that diagnoses installation, settings, extension and CLAUDE.md problems and proposes fixes that Claude applies after you confirm. | Commands (commands.md); Slash commands (slash-commands.md) |
| Bundled skills listed in the commands reference include `/batch`, `/code-review`, `/debug`, `/doctor`, `/loop`, `/simplify`, and `/plugin-authoring`. | Commands (commands.md) |
| Bundled skills listed in the skills reference include `/claude-api`, `/run`, `/verify`, `/run-skill-generator`, and `/doctor`. | Skills (skills.md) |
| `/debug` enables debug logging for the current session; logging is off by default unless you started with `claude --debug`. | Commands (commands.md) |
| `/compact [instructions]` summarises the conversation to free context; `/clear` starts a new conversation with empty context. | Commands (commands.md) |
| `/init` initialises a project with a `CLAUDE.md`; setting `CLAUDE_CODE_NEW_INIT=1` gives an interactive flow. | Commands (commands.md) |
| `/memory` edits `CLAUDE.md` files and enables or disables auto memory. | Commands (commands.md) |
| `/skills` lists available skills. | Commands (commands.md) |
| Commands are recognised only at the start of your message; text after the command name becomes its arguments. | Commands (commands.md) |

## 6. Hooks

| Fact | Source |
| :- | :- |
| Hooks are user-defined shell commands that Claude Code runs at specific points in its lifecycle, giving deterministic control rather than relying on the model to run them. | Hooks reference (hooks.md); Automate actions with hooks (hooks-guide.md) |
| Hooks are configured in a `hooks` object in a settings file: `~/.claude/settings.json` (all projects, not shared), `.claude/settings.json` (single project, commit it), `.claude/settings.local.json` (single project, personal), managed policy settings, and a plugin's `hooks/hooks.json`. Skill and subagent frontmatter can also define hooks. | Hooks reference (hooks.md) |
| Type `/hooks` at the prompt to open a read-only browser of configured hooks; selecting one shows the full command and where it is defined. | Hooks reference (hooks.md) |
| To disable all hooks temporarily, set `"disableAllHooks": true` in a settings file. The docs say there is no way to disable one hook while keeping it in the configuration; delete its entry instead. | Hooks reference (hooks.md) |
| Nesting: pick a hook event; add a matcher group to filter when it fires; define one or more hook handlers that run when matched. | Hooks reference (hooks.md) |
| Hook handler types: `command` (runs a shell command), `http` (POSTs event data to a URL), `mcp_tool` (calls a tool on a configured MCP server), `prompt` (single-turn LLM evaluation), `agent` (multi-turn verification; experimental). Most hooks use `"type": "command"`. | Automate actions with hooks (hooks-guide.md) |
| For `type: "command"`, the `command` field is required and is the shell command to execute. | Hooks reference (hooks.md) |
| Matcher rules: `"*"`, `""` or omitted match all; a value containing only letters, digits, `_`, `-`, spaces, `,` and `\|` is an exact string or a list separated by `\|` or `,`; any other character makes it a JavaScript regular expression, unanchored. | Hooks reference (hooks.md) |
| Matcher `Edit.*` matches both `Edit` and `NotebookEdit`; use `^Edit$` for a whole-string match. | Hooks reference (hooks.md) |
| MCP tools follow `mcp__<server>__<tool>`; a matcher like `mcp__memory` matches no tool, so use `mcp__memory__.*`. | Hooks reference (hooks.md) |
| `UserPromptSubmit` and `Stop` do not support matchers; a `matcher` field on those events is silently ignored. | Hooks reference (hooks.md) |
| `SessionStart` matcher filters how the session started: `startup`, `resume`, `clear`, `compact`, `fork`. | Hooks reference (hooks.md) |
| `PreToolUse`, `PostToolUse`, `PermissionRequest`, `PermissionDenied` and `PostToolUseFailure` matchers filter on tool name (for example `Bash`, `Edit\|Write`, `mcp__.*`). | Hooks reference (hooks.md) |
| `Notification` matcher filters notification type: `permission_prompt`, `idle_prompt`, `auth_success`, `elicitation_dialog`, and others. An empty matcher fires on all notification types. | Automate actions with hooks (hooks-guide.md) |
| The full lifecycle event list in the Hooks reference is: SessionStart, Setup, UserPromptSubmit, UserPromptExpansion, PreSkillShellCommand, PreToolUse, PermissionRequest, PermissionDenied, PostToolUse, PostToolUseFailure, PostToolBatch, Notification, MessageDisplay, SubagentStart, SubagentStop, TaskCreated, TaskCompleted, Stop, StopFailure, TeammateIdle, InstructionsLoaded, ConfigChange, CwdChanged, DirectoryAdded, FileChanged, WorktreeCreate, WorktreeRemove, PreCompact, PostCompact, PreModelSwitch, PostModelSwitch, Elicitation, ElicitationResult, SessionEnd (34 events). | Hooks reference (hooks.md) |
| For command hooks, the event JSON arrives on stdin. For HTTP hooks it arrives as the POST body. | Hooks reference (hooks.md) |
| Common stdin fields: `session_id`, `transcript_path`, `cwd` (current working directory when the hook is invoked), `permission_mode`, `hook_event_name` (name of the event that fired). | Hooks reference (hooks.md) |
| `PreToolUse` stdin adds `tool_name`, `tool_input` (tool arguments, for example `command`, `description`, `timeout`, `run_in_background` for Bash) and `tool_use_id`. | Hooks reference (hooks.md) |
| `PostToolUse` stdin adds `tool_input` and `tool_response` (the result the tool returned; for a failed call it is the error text as a string), and optional `duration_ms`. | Hooks reference (hooks.md) |
| Exit code 0 means success: Claude Code applies any JSON output the hook printed, and the action goes ahead unless that JSON blocks or denies it. Claude never sees stderr from a hook that exits 0. | Hooks reference (hooks.md) |
| Exit code 2 is a blocking error. On events that can block, Claude Code stops the action; the message is the hook's stderr. If the hook also printed a JSON blocking decision, Claude Code uses that decision's reason instead. | Hooks reference (hooks.md) |
| Any other non-zero exit code, or a hook that fails to start or prints invalid JSON, is a non-blocking error; the action goes ahead, and on events such as PreToolUse you see a `<hook name> hook error` notice in the transcript. | Hooks reference (hooks.md) |
| On `Stop`, exit code 2 prevents Claude from stopping and continues the conversation. | Hooks reference (hooks.md) |
| On `PreToolUse`, exit code 2 blocks the tool call. | Hooks reference (hooks.md) |
| For `TaskCreated`, exit code 2 or `decision: "block"` cancels the task and returns the message to Claude. | Hooks reference (hooks.md) |
| For `WorktreeRemove`, any non-zero exit code makes the removal fail if the directory still exists afterward. | Hooks reference (hooks.md) |
| `Setup`, `Notification`, `SessionEnd`, `PostCompact`, `InstructionsLoaded`, `StopFailure`, `CwdChanged`, `DirectoryAdded` and `FileChanged` have no decision control; they are used for side effects such as logging. | Hooks reference (hooks.md) |
| Universal JSON output fields: `continue` (false stops Claude after the hook; it does not block a PreToolUse call, so also return `permissionDecision: "deny"`), `stopReason`, `suppressOutput` (no effect), `systemMessage` (warning shown to the user), `terminalSequence`. | Hooks reference (hooks.md) |
| Top-level `decision` and `reason` are used by UserPromptSubmit, UserPromptExpansion, PostToolUse, PostToolUseFailure, PostToolBatch, Stop, SubagentStop, ConfigChange and PreCompact; `decision: "block"` with a `reason`. | Hooks reference (hooks.md) |
| Stop and SubagentStop also accept `hookSpecificOutput.additionalContext` to give feedback that continues the conversation. | Hooks reference (hooks.md) |
| `hookSpecificOutput` is a nested object for events that need richer control and requires a `hookEventName` field. Put `permissionDecision` inside it, not at the top level; a misplaced field is ignored without an error. | Hooks reference (hooks.md); Automate actions with hooks (hooks-guide.md) |
| PreToolUse `permissionDecision` values: `allow` (skips the prompt, except for actions no mode auto-approves), `deny` (prevents the tool call), `ask` (prompts the user), `defer` (ends the turn so the tool can resume later; requires `-p`). With several PreToolUse hooks, precedence is `deny` > `defer` > `ask` > `allow`. | Hooks reference (hooks.md) |
| Command hooks must print only the JSON object to stdout for it to be read as JSON; other text, such as a shell profile echo, breaks it. | Hooks reference (hooks.md) |
| Hooks run only after workspace trust in interactive sessions: Claude Code holds back hooks from every settings file, including `~/.claude/settings.json`, until you accept the trust dialog for the folder. In `-p` or SDK sessions the folder is treated as trusted. | Hooks reference (hooks.md) |
| Security warning from the docs: command hooks execute shell commands with your full user permissions; they can modify, delete or access any files your user account can access; review and test all hook commands before adding them. | Hooks reference (hooks.md) |
| Security best practices from the docs: validate inputs; always quote shell variables; block path traversal (`..`); use absolute paths (`${CLAUDE_PROJECT_DIR}`); skip sensitive files such as `.env` and `.git/`. | Hooks reference (hooks.md) |
| `disableAllHooks` set in a settings file turns off hooks, a custom status line and a custom `@` file suggestion command; it cannot disable managed hooks from outside managed settings. | Hooks reference (hooks.md); All settings (settings-reference.md) |
| Hook events are defined with `hooks` as the top-level key in a settings file; a new event such as `Notification` is added as a sibling of existing event keys inside the one `hooks` object. | Automate actions with hooks (hooks-guide.md) |
| The hooks guide example for `PostToolUse` uses the matcher `Edit\|Write` and a command that reads `.tool_input.file_path` with `jq`; the docs state Claude Code shows nothing in the conversation when the hook succeeds. | Automate actions with hooks (hooks-guide.md) |
| The hooks guide "Block edits to protected files" example uses a `PreToolUse` hook with matcher `Edit\|Write`, and a script that exits 2 to block the edit and prints a message to stderr. Hook scripts must be executable (`chmod +x`). | Automate actions with hooks (hooks-guide.md) |
| `permissionDecision` from a hook cannot override a deny rule, so pair important protections with an `Edit` deny rule (for example `Edit(/.env)`) under `permissions.deny`. | Automate actions with hooks (hooks-guide.md) |

## 7. Status line

| Fact | Source |
| :- | :- |
| The status line is a customisable bar at the bottom of Claude Code that runs a shell script you configure; it receives JSON session data on stdin and displays whatever the script prints to stdout. | Customize your status line (statusline.md) |
| Set it up with `/statusline` (describe what you want, or run with no arguments to auto-configure from your shell prompt) or by adding a `statusLine` field manually. | Customize your status line (statusline.md); Commands (commands.md) |
| The `statusLine` object has `type` set to `"command"`, `command` (a script path or an inline shell command), and optional `padding` (extra horizontal spacing in characters; default 0) and `refreshInterval` (re-run every N seconds; minimum 1). | Customize your status line (statusline.md) |
| `statusLine` can be set in `~/.claude/settings.json` or in project settings. The settings index lists its scope as "Any file". | Customize your status line (statusline.md); All settings (settings-reference.md) |
| The status line renders in its own row above the built-in footer badges and does not replace them. | Customize your status line (statusline.md) |
| Claude Code debounces status line updates at 300ms and cancels an in-flight script when a new update triggers. | Customize your status line (statusline.md) |
| Run `claude --debug` to log the status line script's stderr on every invocation and its exit code on the first invocation in a session. | Customize your status line (statusline.md) |

## 8. Output styles

| Fact | Source |
| :- | :- |
| An output style is a set of instructions that sets Claude's role, tone and response format for every response in a session. | Output styles (output-styles.md) |
| Claude Code starts in the Default style. Four other built-in styles exist: Proactive, Concise, Explanatory and Learning. | Output styles (output-styles.md) |
| Switch with `/output-style <style>` (for example `/output-style concise`); with no argument it lists the styles and marks the current one. Requires Claude Code v2.1.269 or later. | Output styles (output-styles.md); Commands (commands.md) |
| `/config` then "Output style" opens a menu; the terminal menu and `/output-style` save the choice to `.claude/settings.local.json`. | Output styles (output-styles.md) |
| The `outputStyle` settings key sets the style directly; values are case-sensitive (`Explanatory`, not `explanatory`); a value that does not match gives the Default style. | Output styles (output-styles.md) |
| To make a style your default across projects, set `outputStyle` in `~/.claude/settings.json`; project settings take precedence over it. | Output styles (output-styles.md) |
| Custom styles are Markdown files with frontmatter, saved in `~/.claude/output-styles` (user) or `.claude/output-styles` (project). | Output styles (output-styles.md) |
| Output style frontmatter fields: `name`, `description`, `keep-coding-instructions` (default false), `force-for-plugin` (plugin styles only). | Output styles (output-styles.md) |
| The docs say an output style is an instruction Claude follows and does not guarantee that something always happens; for guaranteed behaviour, use a hook. | Output styles (output-styles.md) |
| The docs compare output styles with CLAUDE.md (what Claude should know), skills (task-specific instructions), hooks (guaranteed behaviour) and subagents. | Output styles (output-styles.md) |
| The Output styles page does not say that output styles are deprecated. | Output styles (output-styles.md) |

## 9. Keybindings

| Fact | Source |
| :- | :- |
| Run `/keybindings` to create or open the configuration file at `~/.claude/keybindings.json`. | Customize keyboard shortcuts (keybindings.md); Commands (commands.md) |
| The file is an object with a `bindings` array; each block has a `context` and a `bindings` map of keystrokes to actions. Optional `$schema` and `$docs` keys. | Customize keyboard shortcuts (keybindings.md) |
| Changes to the keybindings file apply without restarting Claude Code. | Customize keyboard shortcuts (keybindings.md) |
| Set an action to `null` to unbind a default shortcut, for example `"ctrl+s": null`. | Customize keyboard shortcuts (keybindings.md) |
| Actions use a `namespace:action` format, such as `chat:submit` and `app:toggleTodos`. Contexts include Global, Chat, Autocomplete, Settings, Confirmation, Select and others. | Customize keyboard shortcuts (keybindings.md) |
| Reserved shortcuts that cannot be rebound: Ctrl+C, Ctrl+D, Ctrl+M, Ctrl+[, Ctrl+I, Ctrl+H, and Caps Lock. | Customize keyboard shortcuts (keybindings.md) |
| Chords are sequences of keystrokes separated by spaces, for example `ctrl+k ctrl+s`; each keystroke must follow the previous within 3 seconds. | Customize keyboard shortcuts (keybindings.md) |
| Validation problems (invalid JSON, misspelled modifiers, unknown actions, reserved conflicts, duplicates) are written to the debug log; start with `--debug` to see them. | Customize keyboard shortcuts (keybindings.md) |
| Vim mode and keybindings operate independently; vim keys are not remappable through the keybindings file. | Customize keyboard shortcuts (keybindings.md) |

## 10. Environment variables in settings (`env`)

| Fact | Source |
| :- | :- |
| The `env` settings key sets environment variables for every session and its subprocesses. The settings index lists its scope as "Any file". | All settings (settings-reference.md); Settings files and precedence (settings.md) |
| An `env` block inside a settings file is an ordinary key and follows the normal precedence levels. | Settings files and precedence (settings.md) |
| Telemetry export variables in an `env` block do not take effect from project or local settings, apart from a few off values. | Settings files and precedence (settings.md) |
| Most `env` values from a project's shared file apply only after the teammate trusts the folder. | Settings files and precedence (settings.md) |
| Environment variables reference: `ANTHROPIC_MODEL` overrides the `model` setting; `ANTHROPIC_DEFAULT_MODEL` applies only when no file sets `model`. | Settings files and precedence (settings.md) |

## Examples (verbatim from docs)

Settings file, user scope with permission rules (settings.md, "Edit a settings file"):

```json ~/.claude/settings.json
{
  "$schema": "https://json.schemastore.org/claude-code-settings.json",
  "permissions": {
    "allow": [
      "Bash(npm run lint)",
      "Bash(npm run test *)"
    ],
    "deny": [
      "Read(./.env)",
      "Read(./.env.*)"
    ]
  }
}
```

Bash wildcard rules (permissions.md, "Wildcard patterns"):

```json
{
  "permissions": {
    "allow": [
      "Bash(npm run *)",
      "Bash(git commit *)"
    ],
    "deny": [
      "Bash(git push *)"
    ]
  }
}
```

Allow every WebFetch (permissions.md, "Allow or deny every fetch"):

```json
{
  "permissions": {
    "allow": ["WebFetch"]
  }
}
```

One-session override (settings.md, "Change a setting for one session"):

```bash
claude --settings '{"model": "claude-opus-5-5"}'
```

Skill with frontmatter, description and dynamic context (skills.md, "Skills"):

```yaml
---
description: Summarizes uncommitted changes and flags anything risky. Use when the user asks what changed, wants a commit message, or asks to review their diff.
---

## Current changes

!`git diff HEAD`

## Instructions

Summarize the changes above in two or three bullet points, then list any risks you notice such as missing error handling, hardcoded values, or tests that need updating. If the diff is empty, say there are no uncommitted changes.
```

Skill with a positional argument (skills.md, "Invocation and argument substitution"):

```yaml
---
name: fix-issue
description: Fix a GitHub issue
disable-model-invocation: true
---

Fix GitHub issue $ARGUMENTS following our coding standards.

1. Read the issue description
2. Understand the requirements
3. Implement the fix
4. Write tests
5. Create a commit
```

Positional argument placeholders in a command or skill (slash-commands.md; the page gives this example):

```markdown
Migrate the $ARGUMENTS[0] component from $ARGUMENTS[1] to $ARGUMENTS[2].
```

Hook configuration structure with a matcher group (hooks.md, "Configuration"):

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "/path/to/lint-check.sh"
          }
        ]
      }
    ]
  }
}
```

PreToolUse stdin example (hooks.md, "Common input fields"):

```json
{
  "session_id": "abc123",
  "transcript_path": "/home/user/.claude/projects/.../transcript.jsonl",
  "cwd": "/home/user/my-project",
  "permission_mode": "default",
  "hook_event_name": "PreToolUse",
  "tool_name": "Bash",
  "tool_input": {
    "command": "npm test",
    "description": "Run test suite",
    "timeout": 120000,
    "run_in_background": false
  },
  "tool_use_id": "toolu_01ABC123..."
}
```

PreToolUse deny output (hooks.md, "How a hook resolves"):

```json
{
  "hookSpecificOutput": {
    "hookEventName": "PreToolUse",
    "permissionDecision": "deny",
    "permissionDecisionReason": "Destructive command blocked by hook"
  }
}
```

Complete example 1: auto-format after edits (hooks-guide.md, "Auto-format code after edits"):

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "f=$(jq -r '.tool_input.file_path') && npx prettier --write --ignore-unknown \"$f\""
          }
        ]
      }
    ]
  }
}
```

Complete example 2: block edits to protected files (hooks-guide.md, "Block edits to protected files"). Script saved to `.claude/hooks/protect-files.sh`:

```bash
#!/bin/bash
# protect-files.sh

INPUT=$(cat)
FILE_PATH=$(echo "$INPUT" | jq -r '.tool_input.file_path // empty')

# Normalize Windows backslash separators so the patterns below match
FILE_PATH="${FILE_PATH//\\//}"

PROTECTED_PATTERNS=(".env" "package-lock.json" ".git/")

for pattern in "${PROTECTED_PATTERNS[@]}"; do
  if [[ "$FILE_PATH" == *"$pattern"* ]]; then
    echo "Blocked: $FILE_PATH matches protected pattern '$pattern'" >&2
    exit 2
  fi
done

exit 0
```

Make it executable, then register it (hooks-guide.md, steps 2 and 3):

```bash
chmod +x .claude/hooks/protect-files.sh
```

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "\"$CLAUDE_PROJECT_DIR\"/.claude/hooks/protect-files.sh"
          }
        ]
      }
    ]
  }
}
```

Status line with a script (statusline.md, "Manually configure a status line"):

```json
{
  "statusLine": {
    "type": "command",
    "command": "~/.claude/statusline.sh",
    "padding": 2
  }
}
```

Inline status line command (statusline.md):

```json
{
  "statusLine": {
    "type": "command",
    "command": "jq -r '\"[\\(.model.display_name)] \\(.context_window.used_percentage // 0)% context\"'"
  }
}
```

Output style setting (output-styles.md, "Change your output style"):

```json
{
  "outputStyle": "Explanatory"
}
```

Keybindings file (keybindings.md, "Configuration file"):

```json
{
  "$schema": "https://www.schemastore.org/claude-code-keybindings.json",
  "$docs": "https://code.claude.com/docs/en/keybindings",
  "bindings": [
    {
      "context": "Chat",
      "bindings": {
        "ctrl+e": "chat:externalEditor",
        "ctrl+s": null
      }
    }
  ]
}
```

## UNVERIFIED (kept out of the lesson)

- Exact PostToolUse exit-code behaviour (exit 2 feedback to Claude) for PostToolUse: the per-event exit-code row for PostToolUse was not in the fetched text.
- Exact per-event exit-code row for UserPromptSubmit (exit 2 effect). Only the top-level `decision: "block"` for UserPromptSubmit is confirmed.
- Full stdin field list for SessionStart, Notification and Stop; only the common fields and the PreToolUse and PostToolUse specifics were confirmed.
- The full PreToolUse decision-control section, including the exact meaning of `defer` beyond the one-line summary, and the complete `ask` behaviour.
- The complete statusline stdin JSON schema. Only fields seen in the docs examples (`model.display_name`, `context_window.used_percentage`, `rate_limits`, `effort`) were observed; the full list was not extracted.
- The exact `env` block example and the full `settings-reference` entries for `env`, `statusLine`, `hooks` and `permissions.defaultMode` (the reference page was truncated; the `permissions.defaultMode` value list was confirmed from the permissions page instead).
- Whether output styles are deprecated in later builds: the Output styles page states no deprecation.
- Whether `/output-style` and `keybindings.json` are present in every build; the docs give minimum versions (see Version-sensitive).
- The exact hook event list may change between releases; the 34-event list is the one in the current hooks reference.

## Version-sensitive (flag in the lesson)

- `/output-style` requires Claude Code v2.1.269 or later (Commands (commands.md); Output styles (output-styles.md)). Installed build is 2.1.333, so it is available.
- Before v2.1.251, a changed output style applied only after `/clear` or a new session (Output styles (output-styles.md)).
- Before v2.1.257, `permissions.defaultMode` value `bypassPermissions` took effect from any settings file; now `auto` and `bypassPermissions` do not take effect from project or local settings (Settings files and precedence (settings.md)).
- Before v2.1.234, `/permissions` changes were queued until the turn finished (Configure permissions (permissions.md)).
- Before v2.1.211, the local settings file was kept in the starting directory, not the git repository root (Settings files and precedence (settings.md)).
- Reading project files from a directory moved to with `/cd` requires v2.1.246 or later (Settings files and precedence (settings.md)).
- Keybindings: `ctrl+x enter` requires v2.1.247; `ctrl+x b`, `ctrl+x ctrl+a` and `ctrl+x tab` require v2.1.260; `ctrl+x ctrl+s` requires v2.1.275 (Customize keyboard shortcuts (keybindings.md)). Before v2.1.280, `y` and `n` were default bindings for `confirm:yes` and `confirm:no` (Customize keyboard shortcuts (keybindings.md)).
- Before v2.1.205 a `Doctor` keybinding context existed (Customize keyboard shortcuts (keybindings.md)).
- `permissions.denyInsteadOfPrompting` requires v2.1.319 or later (Settings files and precedence (settings.md)).
- `permissions.blockWritesOutsideWorkingDirectories` requires v2.1.314 or later (Settings files and precedence (settings.md)).
- Telemetry export variables in an `env` block do not apply from project or local settings (Settings files and precedence (settings.md)).
- Tool-name matching for hooks and rules uses canonical names; a label shown in the transcript (for example `Stop Task`) does not match, and the canonical name is `TaskStop` (Configure permissions (permissions.md)).
- Hook events and permission-mode details are described as current in the docs; some events (for example PreModelSwitch and PostModelSwitch) are newer than the training data of this module and should be checked against `claude --help` or `/hooks` in the installed build.
- The docs describe `.claude/commands/` as the older format that still works; their timing of removal is not stated.
