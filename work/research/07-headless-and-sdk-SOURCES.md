# Module 7 sources

Verified against the official docs on 2026-12-02 for Claude Code 2.1.333.

Base URL: https://code.claude.com/docs/en/

Other domains referenced (links only, not fetched as pages): https://platform.claude.com (Claude Console, API keys), https://github.com/anthropics/claude-agent-sdk-typescript and https://github.com/anthropics/claude-agent-sdk-python (SDK changelogs).

Pages fetched (all under the base URL): `headless.md`, `cli-reference.md`, `agent-sdk/overview.md`, `agent-sdk/python.md`, `agent-sdk/typescript.md`, `agent-sdk/quickstart.md`, `agent-sdk/migration-guide.md`, `permission-modes.md`, `settings.md`, `authentication.md`.

Short names used in the tables below: `headless.md` = https://code.claude.com/docs/en/headless.md; `cli-reference.md` = https://code.claude.com/docs/en/cli-reference.md; `overview.md` = https://code.claude.com/docs/en/agent-sdk/overview.md; `python.md` = https://code.claude.com/docs/en/agent-sdk/python.md; `typescript.md` = https://code.claude.com/docs/en/agent-sdk/typescript.md; `quickstart.md` = https://code.claude.com/docs/en/agent-sdk/quickstart.md; `migration-guide.md` = https://code.claude.com/docs/en/agent-sdk/migration-guide.md; `permission-modes.md` = https://code.claude.com/docs/en/permission-modes.md; `settings.md` = https://code.claude.com/docs/en/settings.md; `authentication.md` = https://code.claude.com/docs/en/authentication.md.

## 1. `claude -p` / `--print` and stdin

| Fact | Source |
| :- | :- |
| Add `-p` (or `--print`) to any `claude` command to run it non-interactively | headless.md (Basic usage) |
| The CLI commands table describes `claude -p "query"` as "Query via SDK, then exit" | cli-reference.md (CLI commands) |
| The flag is listed as `--print, -p`: "Print response without interactive mode" | cli-reference.md (CLI flags) |
| Claude Code exits 0 on success and non-zero when the run fails, so scripts can branch on exit status | headless.md (Basic usage) |
| An invalid flag is reported on stderr before the run starts; a failure inside the run (such as missing authentication) is printed as the result on stdout | headless.md (Basic usage) |
| Non-interactive mode reads stdin: `cat file \| claude -p "..."` pipes data in, and stdout can be redirected | headless.md (Examples > Pipe data through Claude) |
| The CLI commands table lists `cat file \| claude -p "query"` as "Process piped content" | cli-reference.md (CLI commands) |
| Piped stdin is capped at 10MB; past the cap Claude Code exits with an error and a non-zero status; write larger input to a file and pass its path | headless.md (Pipe data through Claude, note) |
| If Claude Code cannot read stdin, it prints a warning to stderr and continues with the prompt from the command line | headless.md (Pipe data through Claude) |
| `--bare` skips auto-discovery of hooks, skills, custom commands, subagents, installed plugins, MCP servers, auto memory and CLAUDE.md, to reduce startup time | headless.md (Start faster with bare mode); cli-reference.md (`--bare`) |
| Without `--bare`, `-p` discovers and loads hooks, skills, MCP servers and CLAUDE.md the way an interactive session would | headless.md (Start faster with bare mode) |
| Without `--bare`, a `-p` session runs hooks from the project's `.claude/settings.json` and connects servers from `.mcp.json`, even in a folder you have never trusted; there is no workspace trust dialog and no per-server approval prompt | headless.md (Start faster with bare mode) |
| `--bare` does not read OAuth credentials or the system keychain; set `ANTHROPIC_API_KEY` or supply `apiKeyHelper` | headless.md (Start faster with bare mode) |
| With `--bare`, hooks in `~/.claude/settings.json` and MCP servers in `.mcp.json` do not run; hooks passed with `--settings` also do not run | headless.md (Start faster with bare mode) |
| `--bare` is "the recommended mode for scripted and SDK calls that don't need hooks, and will become the default for `-p` in a future release" | headless.md (Start faster with bare mode, note) |
| Claude Code rejects `--bg`, and rejects `--cloud` with a task description, when combined with `-p` | headless.md (Basic usage) |
| After Claude finishes its turn and stdin has closed, a `-p` run can stay open for background work it started; by default it stops anything still running after 10 minutes of continuous idle waiting and drops the partial result (`CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS` changes this; `0` waits without a cap) | headless.md (Background tasks at exit) |
| A SIGTERM stop makes `claude -p` exit with code 143; send SIGINT (or the Agent SDK's `interrupt()`) first to end the turn cleanly | headless.md (Stop a run with SIGTERM) |

## 2. Output formats

| Fact | Source |
| :- | :- |
| `--output-format` options: `text` (default), `json`, `stream-json` | headless.md (Get structured output); cli-reference.md (`--output-format`) |
| `json`: "structured JSON with result, session ID, and metadata" | headless.md (Get structured output) |
| With `--output-format json`, the text answer is in the `result` field | headless.md (Customize the system prompt); headless.md (Get structured output, jq tip) |
| The session identifier is in a field named `session_id` (`jq -r '.session_id'`) | headless.md (Continue conversations) |
| The `json` payload includes `total_cost_usd` and a per-model cost breakdown; the figure is a client-side estimate | headless.md (Pipe data through Claude) |
| With `--json-schema` and `--output-format json`, the validated output is in `structured_output`; the field is absent if the run ends without valid structured output (for example, Claude declined) | headless.md (Get structured output) |
| `stream-json` is "newline-delimited JSON for real-time streaming"; each line is one event object | headless.md (Get structured output); headless.md (Stream responses) |
| Find each `result` message by its `type`, because a task notification can follow a result and start another turn | headless.md (Stream responses) |
| A successful `result` message holds the final response text, the running cost total, and session metadata | headless.md (Stream responses) |
| The first stream event is `system/init`, with model, tools, MCP servers and loaded plugins (startup events such as `plugin_install` or hook events can come first) | headless.md (Read session metadata) |
| `--include-partial-messages` requires `--print` and `--output-format stream-json` | cli-reference.md (`--include-partial-messages`) |
| `--input-format` accepts `text` or `stream-json` for print mode | cli-reference.md (`--input-format`) |
| `--replay-user-messages` requires `--input-format stream-json` and `--output-format stream-json` | cli-reference.md (`--replay-user-messages`) |
| `--verbose`: "Enable verbose logging, shows full turn-by-turn output" | cli-reference.md (`--verbose`) |
| `--prompt-suggestions` requires `--print`, `--output-format stream-json`, and `--verbose` (the only flag row that states `--verbose` as a requirement for stream-json output) | cli-reference.md (`--prompt-suggestions`) |
| The `typescript.md` SDK result message type carries `type: "result"`, `subtype`, `session_id`, `duration_ms`, `is_error`, `num_turns`, `result`, `total_cost_usd`, `usage`, `modelUsage`, `permission_denials` and `structured_output` (SDK message schema, not the CLI JSON schema) | typescript.md (SDKResultMessage) |
| Under `stream-json`, denied permissions appear as `permission_denied` system messages, and the final result lists them in `permission_denials` | headless.md (Turn off permission prompts in unattended runs) |

## 3. Controlling tools and permissions headless

| Fact | Source |
| :- | :- |
| `--allowedTools` (alias `--allowed-tools`): tools that execute without a permission prompt, apart from reads from network paths | cli-reference.md (`--allowedTools`) |
| `--allowedTools` accepts a comma-separated list in the docs' examples: `--allowedTools "Read,Edit,Bash"` | headless.md (Auto-approve tools) |
| `--allowedTools` also accepts space-separated quoted rules in the CLI reference: `"Bash(git log *)" "Bash(git diff *)" "Read"` | cli-reference.md (`--allowedTools`) |
| Rule syntax: `Bash(git diff *)` matches `git diff` with or without arguments; the space before `*` matters, because `Bash(git diff*)` would also match `git diff-index` | headless.md (Create a commit) |
| `--disallowedTools` (alias `--disallowed-tools`): a bare tool name removes that tool from Claude's context (`"Edit"`, `"*"`, `"mcp__*"`); a scoped rule such as `Bash(rm *)` leaves the tool available and denies only matching calls | cli-reference.md (`--disallowedTools`) |
| `--tools` restricts built-in tools: `""` disables all, `"default"` is the default set, or names such as `"Bash,Edit,Read"`; it does not affect MCP tools | cli-reference.md (`--tools`) |
| Calls to tools you did not list still run if they need no approval; in a Manual mode `claude -p` run, a call that needs approval is denied unless something approves it (a `PermissionRequest` hook or `--permission-prompt-tool`) | headless.md (Auto-approve tools) |
| With Claude Code v2.1.302 or later, `claude -p` runs start in Manual mode when nothing sets a permission mode | headless.md (Auto-approve tools); permission-modes.md (Default Mode) |
| Starting mode table: "`claude -p` or the Agent SDK" starts in `default` | permission-modes.md (Default Mode) |
| `default` is the Manual mode; the CLI accepts `manual` as an alias for `default` | permission-modes.md (Permission Modes table); cli-reference.md (`--permission-mode`) |
| Non-interactive `-p` denial: "Calls needing approval are denied unless you approve them with an allow rule, hook, `canUseTool` callback, or `--permission-prompt-tool`" | permission-modes.md (Non-Interactive Mode (`-p`) and Agent SDK) |
| `--permission-mode` accepts `default`, `acceptEdits`, `plan`, `auto`, `dontAsk`, `bypassPermissions`, or `manual` | cli-reference.md (`--permission-mode`) |
| Permission modes table: `default`, `acceptEdits`, `plan`, `auto`, `dontAsk`, `bypassPermissions` | permission-modes.md (Permission Modes) |
| `acceptEdits`: reads, file edits, and common filesystem commands (`mkdir`, `touch`, `mv`, `cp`) run without asking | permission-modes.md (Permission Modes); headless.md (Auto-approve tools) |
| `dontAsk`: "Claude Code auto-denies every tool call that would otherwise prompt you"; read-only actions and calls approved by `permissions.allow` or a PreToolUse hook still run; `AskUserQuestion` is denied even if an allow rule matches | permission-modes.md (dontAsk Mode) |
| `dontAsk` is documented for "CI pipelines or restricted environments where you pre-define what Claude may do" | permission-modes.md (dontAsk Mode) |
| `--permission-mode auto` sends most actions to a classifier instead of a prompt | headless.md (Auto-approve tools); cli-reference.md (`--permission-mode`) |
| `--permission-prompts none` (v2.1.259+): anything that would prompt is denied unless a `PermissionRequest` hook allows it; Claude is told not to retry; it removes tools that need a person, such as `AskUserQuestion` | headless.md (Turn off permission prompts in unattended runs) |
| `--permission-prompt-tool` names an MCP tool (`mcp__<server>__<tool>`) that handles permission prompts in non-interactive mode | cli-reference.md (`--permission-prompt-tool`) |
| `--dangerously-skip-permissions` is "Equivalent to `--permission-mode bypassPermissions`" | cli-reference.md (`--dangerously-skip-permissions`); permission-modes.md (bypassPermissions) |
| `bypassPermissions`: "disables permission prompts and safety checks so tool calls execute immediately, including writes to protected paths" | permission-modes.md (bypassPermissions Mode and `--dangerously-skip-permissions`) |
| Warning on bypass: use only in isolated environments such as containers, VMs or dev containers without internet access; it "offers no protection against prompt injection or unintended actions" | permission-modes.md (bypassPermissions Mode) |
| In bypass, allow rules have no effect; deny rules still block; each action in "Actions no mode auto-approves" still prompts or is denied | permission-modes.md (bypassPermissions Mode) |
| On Linux and macOS, Claude Code refuses to start in bypass as root or under sudo unless it detects a recognized sandbox; non-interactive mode shows no warning dialog | permission-modes.md (bypassPermissions Mode) |
| The `--allowedTools` example in the docs runs the test suite with `Bash,Read,Edit` listed: `claude -p "Run the test suite and fix any failures" --allowedTools "Bash,Read,Edit"` | headless.md (Auto-approve tools) |

## 4. Limits and control

| Fact | Source |
| :- | :- |
| `--max-turns`: "Limit the number of agentic turns (print mode only). No limit by default." | cli-reference.md (`--max-turns`) |
| `--max-budget-usd` exists: "Stop the run once estimated spend on API calls reaches this amount (print mode only)" | cli-reference.md (`--max-budget-usd`) |
| The `--max-budget-usd` cap uses a client-side estimate that can differ from the bill; subagent spend counts; spend can pass the cap, so leave headroom | cli-reference.md (`--max-budget-usd`) |
| On reaching the budget cap, background work is stopped instead of waited for | headless.md (Background tasks at exit) |
| `--model` takes an alias (`sonnet`, `opus`, `haiku`, `fable`) or a full model name, and overrides the `model` setting and `ANTHROPIC_MODEL` | cli-reference.md (`--model`) |
| `--append-system-prompt` appends text to the default system prompt; `--append-system-prompt-file` loads it from a file | cli-reference.md (System prompt flags); headless.md (Customize the system prompt) |
| `--system-prompt` replaces the entire default system prompt; `--system-prompt-file` loads the replacement from a file | cli-reference.md (System prompt flags) |
| Replacing the system prompt also starts the run without the git status snapshot | headless.md (Customize the system prompt) |
| `--json-schema`: "Get validated JSON output matching a JSON Schema after the agent completes its workflow (print mode only)"; an invalid schema makes Claude Code exit with an error; `format` is accepted as an annotation and not enforced | cli-reference.md (`--json-schema`); headless.md (Get structured output) |
| Structured-output example: `claude -p "Extract the main function names from auth.py" --output-format json --json-schema '{...}'` | headless.md (Get structured output) |
| `--fallback-model` accepts a comma-separated list tried in order when the primary model is overloaded or unavailable | cli-reference.md (`--fallback-model`) |

## 5. Sessions in headless mode

| Fact | Source |
| :- | :- |
| `--continue` (`-c`) loads the most recent conversation in the current directory; `claude -p --continue` includes `-p`, SDK and `/loop` sessions | cli-reference.md (`--continue`) |
| Plain `claude --continue` (without `-p`) skips sessions created with `claude -p` or the Agent SDK | cli-reference.md (`--continue`) |
| `--resume` (`-r`) resumes a session by ID or name, or takes the absolute path to a session's `.jsonl` transcript | cli-reference.md (`--resume`); headless.md (Continue conversations) |
| Sessions can be resumed from another directory: Claude Code finds the session by ID in any project on the machine | headless.md (Continue conversations) |
| `--session-id` sets a specific conversation ID and "must be a valid UUID" | cli-reference.md (`--session-id`) |
| `--no-session-persistence`: sessions are not saved to disk and cannot be resumed; print mode only; `CLAUDE_CODE_SKIP_PROMPT_HISTORY` does the same in any mode | cli-reference.md (`--no-session-persistence`) |
| Capture the ID for multi-turn scripts: `session_id=$(claude -p "Start a review" --output-format json \| jq -r '.session_id')`, then `claude -p "Continue that review" --resume "$session_id"` | headless.md (Continue conversations) |
| Sequential follow-ups without an ID: `claude -p "Now focus on the database queries" --continue` | headless.md (Continue conversations) |
| Python SDK `resume` (session ID to resume) and `continue_conversation` (continue most recent); TypeScript equivalents `resume` and `continue` | python.md (ClaudeAgentOptions); typescript.md (Options) |

## 6. Auth for scripts and CI

| Fact | Source |
| :- | :- |
| Precedence 3: `ANTHROPIC_API_KEY` is sent as the `X-Api-Key` header; "In non-interactive mode (`-p`), the key is always used when present" | authentication.md (Authentication precedence) |
| Precedence order: 1 cloud provider variables; 2 `ANTHROPIC_AUTH_TOKEN`; 3 `ANTHROPIC_API_KEY`; 4 `apiKeyHelper`; 5 `CLAUDE_CODE_OAUTH_TOKEN`; 6 Anthropic profile and federation credentials; 7 subscription OAuth from `/login` | authentication.md (Authentication precedence) |
| `ANTHROPIC_API_KEY` in interactive mode asks once for approval; in `-p` it is used without asking | authentication.md (Authentication precedence) |
| If a subscription is active and `ANTHROPIC_API_KEY` is set, Claude Code uses the key once approved; `unset ANTHROPIC_API_KEY` falls back to the subscription | authentication.md (Authentication precedence) |
| `claude setup-token` "Generate a long-lived OAuth token for CI and scripts"; it prints the token and does not save it; "Requires a Claude subscription" | cli-reference.md (CLI commands); authentication.md (Generate a long-lived token) |
| The token is a one-year OAuth token and needs a Pro, Max, Ultra, Team or Enterprise plan; it cannot establish Remote Control sessions or fetch claude.ai connectors; local MCP servers still work | authentication.md (Generate a long-lived token) |
| Set the token with `export CLAUDE_CODE_OAUTH_TOKEN=your-token` (macOS, Linux, WSL) or `$env:CLAUDE_CODE_OAUTH_TOKEN` (PowerShell) | authentication.md (Generate a long-lived token) |
| `CLAUDE_CODE_OAUTH_TOKEN` is "for CI pipelines and scripts where browser login isn't available"; `/login` while it is set switches the session to the new login | authentication.md (Authentication precedence, item 5) |
| Bare mode does not read `CLAUDE_CODE_OAUTH_TOKEN`; a script that passes `--bare` should use `ANTHROPIC_API_KEY` or `apiKeyHelper` | authentication.md (Generate a long-lived token); headless.md (Start faster with bare mode) |
| `apiKeyHelper`, `ANTHROPIC_API_KEY` and `ANTHROPIC_AUTH_TOKEN` apply to the CLI and the surfaces that wrap it, "including ... the Agent SDK, and GitHub Actions" | authentication.md (Credential management) |
| The Agent SDK reads the key from the environment of the process that runs the agent; it does not load `.env` files | quickstart.md (Set your API key) |
| Cloud provider selection for the SDK: `CLAUDE_CODE_USE_BEDROCK=1`, `CLAUDE_CODE_USE_VERTEX=1`, `CLAUDE_CODE_USE_FOUNDRY=1` (plus `CLAUDE_CODE_USE_ANTHROPIC_AWS=1` with `ANTHROPIC_AWS_WORKSPACE_ID`) | quickstart.md (Set your API key) |
| "Unless previously approved, Anthropic does not allow third party developers to offer claude.ai login or rate limits for their products, including agents built on the Claude Agent SDK" | overview.md (Get started, note); quickstart.md (note) |

## 7. Using -p in scripts

| Fact | Source |
| :- | :- |
| `package.json` lint example pipes `git diff main` into `claude -p "..."` and is run with `npm run lint:claude`; piping the diff means Claude needs no Bash permission to read it | headless.md (Add Claude to a build script) |
| Review script example: `gh pr diff "$1" \| claude -p --append-system-prompt "..." --output-format json`, with the text in the `result` field | headless.md (Customize the system prompt) |
| Pipe-into-file example: `cat build-error.txt \| claude -p 'concisely explain the root cause of this build error' > output.txt` | headless.md (Pipe data through Claude) |
| Extract the text result with `claude -p "Summarize this project" --output-format json \| jq -r '.result'` | headless.md (Get structured output, tip) |
| Streaming: `--output-format stream-json --verbose --include-partial-messages` piped to `jq -rj` filters text deltas | headless.md (Stream responses) |
| Build-script and CI runs: "In CI or other scripted environments, add `--bare`" | headless.md (Examples, intro) |
| A broken user, project or local settings file in a `-p` run is skipped with a warning on stderr (text format); the rest of the file still applies; run `claude doctor` to see what was dropped | settings.md (Broken settings in a -p run) |
| A `-p` run waits up to 10 minutes for background work; set `BASH_DEFAULT_TIMEOUT_MS` to let a long subagent command finish | headless.md (Background tasks at exit; Give a long subagent command more time) |
| Headless docs point to GitHub Actions and GitLab CI/CD pages for using the Agent SDK in pipelines | headless.md (Next steps) |

## 8. The Agent SDK

| Fact | Source |
| :- | :- |
| The Agent SDK "gives you the same tools, agent loop, and context management that power Claude Code", programmable in Python and TypeScript | overview.md (intro); headless.md (intro) |
| Overview table: the Agent SDK is "A library that runs the Claude Code binary, with Claude Code's capabilities, such as built-in tools, permissions, sessions, and hooks", for embedding in an application "in a process you operate" | overview.md (Compare the Agent SDK to other Claude tools) |
| Built-in tools are described as "Read, write, edit files, run commands, and search the web" (the individual tool list is on the tools reference page, not fetched) | overview.md (Capabilities) |
| Capabilities listed: built-in tools, hooks, subagents, MCP, permissions, sessions, skills/commands/memory, plugins | overview.md (Capabilities) |
| Python package name: `claude-agent-sdk`; install `pip install claude-agent-sdk` inside a virtual environment (`python3 -m venv .venv`, `source .venv/bin/activate`) | python.md (Installation); quickstart.md (Install the SDK) |
| Python alternative install with uv: `uv init` then `uv add claude-agent-sdk` | quickstart.md (Install the SDK) |
| TypeScript package name: `@anthropic-ai/claude-agent-sdk`; install `npm install @anthropic-ai/claude-agent-sdk` | typescript.md (Installation); quickstart.md (Install the SDK) |
| Prerequisites: "Node.js 18.14+ or Python 3.10+" | quickstart.md (Prerequisites) |
| Both SDKs bundle a native Claude Code binary, so most installs need no separate Claude Code install; exceptions: a pip source-distribution install (for example ARM64 Windows), or an npm install that skips optional dependencies (`npm ci --omit=optional`) | quickstart.md (Install the SDK, note) |
| TypeScript `query()` signature: `query({ prompt, options }): Query`, where `prompt` is `string \| AsyncIterable<SDKUserMessage>`; it "Creates an async generator that streams messages as they arrive" | typescript.md (query) |
| Python `query(prompt=..., options=ClaudeAgentOptions(...))` returns an async iterator; the page's example is titled "Example - With options" | python.md (Minimal query() Example) |
| Options (Python `ClaudeAgentOptions` / TypeScript `Options`): `allowed_tools` / `allowedTools`, `permission_mode` / `permissionMode`, `system_prompt` / `systemPrompt`, `cwd`, `mcp_servers` / `mcpServers`, `hooks`, `agents`, `setting_sources` / `settingSources`, `max_turns` / `maxTurns`, `max_budget_usd` / `maxBudgetUsd`, `model`, `resume`, `continue_conversation` / `continue` | python.md (ClaudeAgentOptions); typescript.md (Options Fields) |
| `allowed_tools` / `allowedTools` "does not restrict Claude to only these tools"; unlisted tools fall through to the permission mode and `can_use_tool` / `canUseTool`; use `disallowed_tools` to block | python.md (ClaudeAgentOptions); typescript.md (Options Fields) |
| `permissionMode` omitted and nothing else sets a mode: the session starts in `default` | typescript.md (Options Fields) |
| `system_prompt` accepts a string, `{"type": "preset", "preset": "claude_code"}` (with optional `"append"`), `{"type": "custom", "prompt": "..."}` or `{"type": "file", "path": "..."}`; TypeScript: `systemPrompt` default is "minimal prompt" | python.md (ClaudeAgentOptions); typescript.md (Options Fields) |
| `mcp_servers` / `mcpServers` take MCP server configurations (dict, or path to a config file in Python); `agents` defines subagents programmatically; `hooks` takes hook configurations | python.md (ClaudeAgentOptions); typescript.md (Options Fields) |
| `setting_sources` default: when omitted (and `skills` is not set), `query()` loads user, project and local settings, the same as the CLI; `[]` disables user, project and local settings; with `skills` set and the field unset, only user and project load | python.md (ClaudeAgentOptions) |
| `settingSources` (TypeScript) defaults to CLI defaults (all sources); `[]` disables user, project and local settings | typescript.md (Options Fields) |
| Omitting `settingSources` loads `~/.claude/settings.json`, `.claude/settings.json`, `.claude/settings.local.json`, CLAUDE.md files and custom commands | migration-guide.md (Settings sources default) |
| Pass `settingSources: []` (or `setting_sources=[]`) to run isolated from filesystem settings; Python SDK 0.1.59 and earlier treated an empty list the same as omitting it | migration-guide.md (Settings sources default, note) |
| Subagents, hooks, MCP and permissions each have their own SDK page (linked from the overview) | overview.md (Capabilities) |
| Python message union: `UserMessage \| AssistantMessage \| SystemMessage \| ResultMessage \| StreamEvent \| RateLimitEvent \| ConversationResetMessage`; `StreamEvent` only arrives with `include_partial_messages=True` | python.md (Message Types) |
| Python `ResultMessage` fields: `subtype`, `duration_ms`, `duration_api_ms`, `is_error`, `num_turns`, `session_id`, `stop_reason`, `total_cost_usd`, `usage`, `result`, `structured_output`, `model_usage`, `permission_denials`, `errors`, `api_error_status`, `uuid`, `terminal_reason` | python.md (Message Types, ResultMessage) |
| TypeScript `SDKResultMessage` uses the same snake_case field names (`session_id`, `total_cost_usd`, `result`, `permission_denials`, `structured_output`) with a `subtype` such as `success`, `error_max_turns`, `error_during_execution`, `error_max_budget_usd` | typescript.md (SDKResultMessage) |
| TypeScript `SDKSystemMessage` init fields include `session_id`, `tools`, `mcp_servers`, `model`, `permissionMode`, `plugins`, `claude_code_version` | typescript.md (SDKSystemMessage) |
| Quickstart pattern: `async for message in query(...)`; check `isinstance(message, ResultMessage)` (Python) or `message.type === "result"` (TypeScript) for the final outcome | quickstart.md (Build an agent that finds and fixes bugs) |
| Quickstart pattern: `allowed_tools` / `allowedTools` pre-approves tools; `permission_mode="acceptEdits"` / `permissionMode: "acceptEdits"` auto-approves edits | quickstart.md (Build an agent that finds and fixes bugs) |
| Managed Agents is the option where "Have Anthropic host the agent", with sessions in an Anthropic-managed cloud sandbox; the Client SDK is for calling the Claude API directly from your own code | overview.md (Compare the Agent SDK to other Claude tools) |

## 9. When to use `-p` vs the SDK

| Fact | Source |
| :- | :- |
| "It's available as a CLI for scripts and CI/CD, or as Python and TypeScript packages for full programmatic control" | headless.md (intro) |
| The headless page says it "covers using the Agent SDK via the CLI (`claude -p`)"; structured outputs, tool approval callbacks and native message objects are in the SDK packages | headless.md (intro) |
| To drive the same agent loop from a language other than Python or TypeScript, run the CLI as a subprocess with `-p` and `--output-format json` | overview.md (Compare the Agent SDK to other Claude tools) |
| Terminal CLI is "built for daily interactive use"; the Agent SDK is for embedding Claude Code's agent in your own Python or TypeScript application | overview.md (Compare the Agent SDK to other Claude tools) |
| Approval hooks in non-interactive runs: an Agent SDK app with a `canUseTool` callback, or `--permission-prompt-tool` | headless.md (Turn off permission prompts in unattended runs) |

## 10. Renames

| Fact | Source |
| :- | :- |
| "The Claude Code SDK has been renamed to the **Claude Agent SDK**" | migration-guide.md (Overview) |
| TypeScript package: old `@anthropic-ai/claude-code`, new `@anthropic-ai/claude-agent-sdk` | migration-guide.md (What's Changed) |
| Python package: old `claude-code-sdk`, new `claude-agent-sdk` | migration-guide.md (What's Changed) |
| Python type renamed: `ClaudeCodeOptions` to `ClaudeAgentOptions` (import `claude_code_sdk` becomes `claude_agent_sdk`) | migration-guide.md (Python: ClaudeCodeOptions renamed to ClaudeAgentOptions) |
| In Claude Agent SDK v0.1.0 the SDK no longer uses Claude Code's system prompt by default; use `systemPrompt: { type: "preset", preset: "claude_code" }` to restore it | migration-guide.md (System prompt no longer default) |
| Branding: "Claude Code" or "Claude Code Agent" may not be used in a product built on the SDK; allowed names include "Claude Agent" | overview.md (Branding guidelines) |

## Examples (verbatim from docs)

Source: headless.md (Basic usage)

```bash
claude -p "Find and fix the bug in auth.py" --allowedTools "Read,Edit,Bash"
```

Source: headless.md (Basic usage)

```bash
claude -p "What does the auth module do?"
```

Source: headless.md (Basic usage, bare mode)

```bash
claude --bare -p "Summarize README.md" --allowedTools "Read"
```

Source: headless.md (Examples > Pipe data through Claude)

```bash
cat build-error.txt | claude -p 'concisely explain the root cause of this build error' > output.txt
```

Source: headless.md (Examples > Add Claude to a build script)

```json
{
  "scripts": {
    "lint:claude": "git diff main | claude -p \"you are a typo linter. for each typo in this diff, report filename:line on one line and the issue on the next. return nothing else.\""
  }
}
```

Source: headless.md (Examples > Get structured output)

```bash
claude -p "Summarize this project" --output-format json
```

```bash
claude -p "Extract the main function names from auth.py" \
  --output-format json \
  --json-schema '{"type":"object","properties":{"functions":{"type":"array","items":{"type":"string"}}},"required":["functions"]}'
```

```bash
# Extract the text result
claude -p "Summarize this project" --output-format json | jq -r '.result'
```

Source: headless.md (Examples > Stream responses)

```bash
claude -p "Explain recursion" --output-format stream-json --verbose --include-partial-messages
```

```bash
claude -p "Write a poem" --output-format stream-json --verbose --include-partial-messages | \
  jq -rj 'select(.type == "stream_event" and .event.delta.type? == "text_delta") | .event.delta.text'
```

Source: headless.md (Examples > Auto-approve tools)

```bash
claude -p "Run the test suite and fix any failures" \
  --allowedTools "Bash,Read,Edit"
```

Source: headless.md (Examples > Auto-approve tools)

```bash
claude -p "Apply the lint fixes" --permission-mode acceptEdits
```

Source: headless.md (Examples > Turn off permission prompts in unattended runs)

```bash
claude -p "Update the dependency pins and run the tests" --permission-mode auto --permission-prompts none
```

Source: headless.md (Examples > Create a commit)

```bash
claude -p "Look at my staged changes and create an appropriate commit" \
  --allowedTools "Bash(git diff *),Bash(git log *),Bash(git status *),Bash(git commit *)"
```

Source: headless.md (Examples > Customize the system prompt)

```bash
gh pr diff "$1" | claude -p \
  --append-system-prompt "You are a security engineer. Review for vulnerabilities." \
  --output-format json
```

Source: headless.md (Examples > Continue conversations)

```bash
# First request
claude -p "Review this codebase for performance issues"

# Continue the most recent conversation
claude -p "Now focus on the database queries" --continue
claude -p "Generate a summary of all issues found" --continue
```

```bash
session_id=$(claude -p "Start a review" --output-format json | jq -r '.session_id')
claude -p "Continue that review" --resume "$session_id"
```

Source: headless.md (Stop a run with SIGTERM; Background tasks at exit)

```bash
BASH_DEFAULT_TIMEOUT_MS=300000 claude -p "<prompt>"
```

Source: authentication.md (Generate a long-lived token)

```bash
claude setup-token
```

```bash
export CLAUDE_CODE_OAUTH_TOKEN=your-token
```

Source: python.md (Minimal query() Example; titled "Example - With options" on the page)

```python
import asyncio
from claude_agent_sdk import query, ClaudeAgentOptions


async def main():
    options = ClaudeAgentOptions(
        system_prompt="You are an expert Python developer",
        permission_mode="acceptEdits",
    )

    async for message in query(prompt="Create a Python web server", options=options):
        print(message)


asyncio.run(main())
```

Source: typescript.md (Minimal query() Example section: the page has no minimal example; this is the function signature as written there)

```typescript
function query({
  prompt,
  options
}: {
  prompt: string | AsyncIterable<SDKUserMessage>;
  options?: Options;
}): Query;
```

Source: quickstart.md (Build an agent that finds and fixes bugs; the only verbatim TypeScript `query()` example found in the docs, and it uses options)

```typescript
import { query } from "@anthropic-ai/claude-agent-sdk";

// Agentic loop: streams messages as Claude works
for await (const message of query({
  prompt: "Review utils.py for bugs that would cause crashes. Fix any issues you find.",
  options: {
    allowedTools: ["Read", "Edit", "Glob"], // Auto-approve these tools
    permissionMode: "acceptEdits" // Auto-approve file edits
  }
})) {
  // Print human-readable output
  if (message.type === "assistant" && message.message?.content) {
    for (const block of message.message.content) {
      if ("text" in block) {
        console.log(block.text); // Claude's reasoning
      } else if ("name" in block) {
        console.log(`Tool: ${block.name}`); // Tool being called
      }
    }
  } else if (message.type === "result") {
    console.log(`Done: ${message.subtype}`); // Final result
  }
}
```

Source: quickstart.md (Install the SDK, Python pip tab)

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install claude-agent-sdk
```

Source: quickstart.md (Install the SDK, TypeScript tab)

```bash
npm install @anthropic-ai/claude-agent-sdk
npm install --save-dev tsx
```

Source: quickstart.md (Set your API key)

```bash
export ANTHROPIC_API_KEY=your-api-key
```

Source: migration-guide.md (Migrate a TypeScript or JavaScript project; Migrate a Python project)

```typescript
// Before
import { query, tool, createSdkMcpServer } from "@anthropic-ai/claude-code";

// After
import { query, tool, createSdkMcpServer } from "@anthropic-ai/claude-agent-sdk";
```

```python
# Before
from claude_code_sdk import query, ClaudeCodeOptions

# After
from claude_agent_sdk import query, ClaudeAgentOptions
```

## UNVERIFIED (kept out of the lesson)

Not confirmed in the fetched docs. Do not state these as fact in the lesson without a further source.

- **Full JSON schema of `--output-format json`.** The docs name `result`, `session_id`, `total_cost_usd` and `structured_output`, and say the payload has "metadata", but no page gives the complete top-level field list for the CLI json object. The TypeScript `SDKResultMessage` is the closest documented schema, but it describes SDK stream messages, not the CLI json output.
- **Whether `--verbose` is a hard requirement for `stream-json`.** Every docs example pairs them, and only `--prompt-suggestions` states that it requires `--verbose`. The lesson can say "the docs always pair them", not "required".
- **The stdin message format for `--input-format stream-json`.** The flag and its valid values are verified; the JSON line schema a caller must send on stdin is not on the pages fetched.
- **Fan-out over many files.** None of the docs examples loops over files in a shell. Any fan-out example in the course would be original and must not be presented as a docs example.
- **A minimal (no-options) Python `query()` example.** The Python page shows only the "With options" version.
- **A minimal TypeScript `query()` example.** `typescript.md` has only the signature; the quickstart example is the closest verbatim one and includes options.
- **The full list of built-in tool names available to the SDK** (for example `Write`, `WebFetch`). The overview gives only a description with a link to the tools reference page, which was not fetched.
- **Exit codes other than 0, non-zero and 143.** No fetched page lists exit code 1 or other specific values.
- **The CLI-side `--output-format json` fields `usage`, `duration_ms` and `num_turns`.** They are documented only on the SDK result schema, not for the CLI json output.
- **Pages not fetched and therefore not used:** `agent-sdk/permissions.md`, `agent-sdk/hooks.md`, `agent-sdk/subagents.md`, `agent-sdk/mcp.md`, `agent-sdk/sessions.md`, `agent-sdk/structured-outputs.md`, `agent-sdk/claude-code-features.md`, `tools-reference.md`, `settings-reference.md`. Facts about hooks, subagents, MCP and sessions in the Agent SDK should come from those pages before use.
- **The date `--bare` becomes the default for `-p`.** The docs say "in a future release" with no version or date.
- **Whether `claude -p` starts in `default` on builds before v2.1.302.** The fetched pages state the v2.1.302 behavior; the older behavior is not documented on them.

## Version-sensitive (flag in the lesson)

- **v2.1.302+:** `claude -p` runs with no permission mode set start in Manual mode, and approval-needing calls are denied (headless.md, Auto-approve tools; permission-modes.md, Default Mode). The installed build (2.1.333) is above this.
- **v2.1.200+:** `manual` is accepted as an alias for `default` in `--permission-mode` (cli-reference.md, `--permission-mode`).
- **v2.1.259+:** `--permission-prompts` exists; earlier versions reject it as an unknown option (headless.md, Turn off permission prompts in unattended runs).
- **v2.1.257+:** `--continue` can open a finished background session; `bypassPermissions` set in a project or local settings file is ignored before this version (cli-reference.md, `--continue`; settings.md, Troubleshoot a setting that doesn't apply).
- **v2.1.286+:** before this, an interactive `--bare` session connected MCP servers, every `--bare` session sent system reminders, and background tasks stayed available; the docs describe the limits as applying from this version (headless.md, Start faster with bare mode).
- **v2.1.221+:** `-p` with `--mcp-config` waits up to 30 seconds (`MCP_TIMEOUT`) for pending servers before the first turn (headless.md, Fail CI when a plugin or MCP server doesn't load).
- **v2.1.199+:** `--permission-prompt-tool` cannot approve MCP tools that require user interaction (cli-reference.md, `--permission-prompt-tool`).
- **v2.1.223+:** session ID search for `--resume` covers every project on the machine; earlier it covered only the current project and its worktrees (cli-reference.md, `--resume`).
- **v2.1.295+:** when background work starts another turn, `-p` prints each turn's result with the default `text` output; with `json` output it prints only the last turn's result. Before v2.1.295, `text` output also printed only the last turn (headless.md, Background tasks at exit).
- **Python SDK 0.1.59 and earlier:** an empty `setting_sources=[]` list is treated the same as omitting the option (migration-guide.md, Settings sources default).
- **SDK v0.1.0:** the system prompt is no longer Claude Code's by default (migration-guide.md, System prompt no longer default). Code written for v0.0.x that relied on the default must pass the preset explicitly.
- **Python `resource_links`** requires SDK 0.2.150 and Claude Code v2.1.257 (python.md, Message Types).
- **TypeScript `SystemMessage` `plugin_errors`** requires SDK 0.3.283 or later; `capabilities` requires Claude Code v2.1.205 (typescript.md, SDKSystemMessage).
- **`--prompt-suggestions`** needs `--verbose` (cli-reference.md, `--prompt-suggestions`).
- **`--bare` default for `-p`:** the docs say it "will become the default for `-p` in a future release" (headless.md, note). When that happens, scripts that rely on hooks, CLAUDE.md or MCP servers without `--bare` will change behavior.
