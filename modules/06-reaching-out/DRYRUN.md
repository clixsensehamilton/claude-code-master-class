# Module 6 dry run

- **Date:** 2026-12-02
- **Claude Code:** 2.1.333 (native install, linux-x64 under WSL 2), already signed in
- **Run by:** the orchestrating Claude Code session. Interactive steps (the `.mcp.json` approval
  prompt, `/mcp`, `/usage`, @-mentions, watching background subagents) can't be driven from inside a
  session, so they were stood in for with `claude -p` or checked against SOURCES.md only.
- **Practice repo:** `/tmp/cc-mc06`, a 1-module Python package with one `unittest` test, on branch
  `claude-practice`, repo-local git identity. Deleted after this file was written.
- **MCP server:** `claude mcp serve`, the installed Claude Code itself. No MCP server code was
  downloaded or run. Added at project scope only, so it lived in the practice repo's `.mcp.json`
  and went with it. No user-scope server was added.

Key: **literal** = performed as written; **simulated** = stood in for with `claude -p`;
**docs-only** = not performable headless, checked against SOURCES.md.

## Exercise 6.1: Add a project MCP server

| Step | How | Observed | Result |
|------|-----|----------|--------|
| 1. `claude mcp add --scope project --transport stdio cc -- claude mcp serve` | literal | `Added stdio MCP server cc with command: claude mcp serve to project config`, `File modified: .../.mcp.json` | pass |
| 2. `cat .mcp.json` | literal | `mcpServers.cc` with `type: stdio`, `command: claude`, `args: [mcp, serve]` | pass |
| 2. `claude mcp list` | literal | `cc: claude mcp serve - ⏸ Pending approval (run \`claude\` to approve)`, plus the account's claude.ai connectors (redacted) | pass |
| 2. `claude mcp get cc` | literal | `Scope: Project config (shared via .mcp.json)`, status pending approval, and the remove command `claude mcp remove cc -s project` (used in the undo line) | pass |
| 3. Approval prompt | docs-only | `-p` shows no approval prompt (SOURCES). Interactive only | n.a. |
| 4. List the tools | simulated: `claude -p` | 25 tools named `mcp__cc__…` (Agent, Bash, Edit, Read, Write and others). The server loaded in `-p` without approval | pass |

## Exercise 6.2: Limit what a server can do

| Step | How | Observed | Result |
|------|-----|----------|--------|
| Baseline: tool allowed | simulated: `claude -p --allowedTools mcp__cc__Read` | Claude read a file through `mcp__cc__Read` | pass |
| Deny in `.claude/settings.json` plus `--allowedTools mcp__cc__Read` | simulated | Claude: "There's no `mcp__cc__Read` tool in this session". Deny beat the allow, and the tool was gone from context | pass |
| 1–2. Deny in `.claude/settings.local.json`, list tools | simulated | Same list as 6.1 without `mcp__cc__Read` | pass |
| Stretch: whole-server rule | not run | `mcp__cc` matches the whole server per SOURCES | n.a. |

## Exercise 6.3: Let a built-in subagent explore

| Step | How | Observed | Result |
|------|-----|----------|--------|
| 1. Delegate the investigation | simulated: `claude -p --output-format json` | A five-bullet summary: layout, framework, no test config, the command `python3 -m unittest discover -s tests -t .` (and plain `python3 -m unittest`), dependencies. It said the subagent needed approval to run the tests in `-p` | pass |
| 3. Run the named command | literal | `OK` | pass |
| 2. Which subagent, background | docs-only | Not visible in `-p` output | n.a. |
| Stretch: `/usage` | docs-only | Interactive only | n.a. |

## Exercise 6.4: A reviewer that can't edit

| Step | How | Observed | Result |
|------|-----|----------|--------|
| 1. `.claude/agents/code-reviewer.md` | literal | Docs example written | pass |
| 2. Review via the subagent | simulated: `claude -p --output-format json` | Five specific bullets on `calc/ops.py` (zero division, types, docstrings, floats, tests). It said: "I did not diff against `HEAD`, so I can't say which of these lines are the uncommitted changes." | pass |
| 3. `git status` | literal | Only the learner's change, `.claude/`, `.mcp.json` | pass |
| Observation | | Without Bash the reviewer could not see the diff. The README and the 6.4 Stretch now say so, and the prompt names the file to review | fixed |

## README demo script

| Step | How | Observed | Result |
|------|-----|----------|--------|
| 1. Add, `cat`, `list` | literal (6.1) | As above | pass |
| 2. Approval, `/mcp` | docs-only | The first draft expected `/mcp` to show `cc` as connected. SOURCES has no row for `/mcp` status labels (UNVERIFIED), so the step now checks the tools in step 3 instead | fixed |
| 3–4. Tool names, deny one | simulated (6.1, 6.2) | As above | pass |
| 5. Reviewer subagent | simulated (6.4) | As above | pass |

## Changes made

- **README.md, Managing and authenticating:** `/mcp` described only as the OAuth sign-in place, not
  as a server status list (status labels are UNVERIFIED).
- **README.md demo step 2:** expected result no longer relies on `/mcp` labels.
- **README.md and exercises.md 6.4:** the reviewer has no Bash, so it can't see `git diff`; name the
  files to review.

## Not verified

- The project-server approval prompt, `/mcp`, `/agents`, `/usage`, @-mentioning a subagent, and
  background subagent prompts. These need a real terminal.
- Remote HTTP servers and OAuth: no third-party server was connected.
- `claude mcp reset-project-choices` (6.1 Stretch).
