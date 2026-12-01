# Module 5: Making it yours

Verified against Claude Code 2.1.333 on 2026-12-02

Modules 1 to 4 used Claude Code as it ships. This module changes it for your project: settings files
and which one wins, permission rules that stop the same prompt twice, skills you call with `/name`,
hooks that always run, and the status line and output style. Everything here is done at project
scope, in files you can read, commit or delete.

## What you'll be able to do

- Pick the right settings file for a change, and write allow, ask and deny rules that behave as you
  expect
- Write a skill in `.claude/skills/` and run it with `/name`, with and without arguments
- Add a hook that blocks an edit or runs after one, and check it with `/hooks`

## Concepts

### Settings files and which one wins

Claude Code reads four settings files:

| File | Scope | Shared? |
|------|-------|---------|
| `~/.claude/settings.json` | You, every project on the machine | No, it's not in any repo |
| `.claude/settings.json` | This project | Yes, meant to be committed |
| `.claude/settings.local.json` | You, in this project | No |
| Managed settings (`managed-settings.json` and other managed sources) | Your organization | Set by admins |

**Precedence**, highest first: managed settings, the command line (`--settings`), project local,
shared project, user. A key set higher up overrides the same key lower down. List keys such as
`permissions.allow` are merged across files, not overridden, and hook entries merge too.

**Who writes which file.** Claude Code writes `~/.claude/settings.json` when you save a user setting
such as the theme. It writes `.claude/settings.local.json` when you choose "Yes, and don't ask again"
on a permission prompt. When it creates that local file in a git repo, it adds
`**/.claude/settings.local.json` to your global git excludes. If you create the local file by hand,
add it to `.gitignore` yourself. `~/.claude.json` holds Claude Code's own state (account, MCP
servers, trust decisions); you don't edit it.

**Rules for editing:**

- Settings files are strict JSON. A `//` comment or a trailing comma is a syntax error.
- Claude Code watches the files and reloads them, so most edits, including `permissions` and
  `hooks`, apply without a restart.
- Run `/status` to see which settings sources loaded (the `Setting sources` line). `claude doctor`
  lists settings entries Claude Code rejected.
- `/config` opens a short menu of personal options (theme, editor mode, verbose output);
  `/config verbose=true` sets one without the menu.
- `--settings` takes JSON or a file path for one session:

  ```bash
  claude --settings '{"model": "claude-opus-5-5"}'
  ```

**Trust.** In a project's `.claude/settings.json`, `permissions.allow` rules apply only after you
accept the workspace trust dialog for that folder (Module 1). `deny` and `ask` rules apply at once.

### Permission rules

Rules live in `allow`, `ask` and `deny` lists under `permissions`. This example is from the docs:

```json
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

**Order.** Claude Code checks deny, then ask, then allow, and the first match wins. Being more
specific doesn't change the order: a deny of `Bash(aws *)` blocks `aws s3 ls` even if you allow
`Bash(aws s3 ls)`, and a matching ask rule prompts even when an allow rule also matches.

**Syntax.** `Tool` or `Tool(specifier)`:

| Rule | Matches |
|------|---------|
| `Bash(npm run build)` | That exact command |
| `Bash(npm run *)` | `npm run build`, `npm run test --watch`; not `npm install` |
| `Bash(ls *)` vs `Bash(ls*)` | The space counts: the first matches `ls -la` but not `lsof`; the second matches `lsof` |
| `Read(./.env)` | Reading `.env` in the current directory; also blocks Edit and Write on it |
| `Read(./secrets/**)` | A whole directory tree |
| `Edit(**/src/**)` | Edits under any `src` folder (`Edit(src/**)` is only `<cwd>/src`) |
| `WebFetch(domain:example.com)` | Fetches to example.com only |
| `mcp__puppeteer` | Every tool from the puppeteer MCP server |
| `Bash` (in deny) | Removes the tool from Claude's context entirely |

Path anchors: `/path` is relative to the settings file's project root, `./path` or `path` to the
current directory, `//path` is absolute, and `~/path` is under your home directory.

**What rules don't do.**

- A rule like `Bash(safe-cmd *)` doesn't allow `safe-cmd && other-cmd`. Compound commands split on
  `&&`, `||`, `;`, `|`, `|&`, `&` and newlines.
- `Bash(git push *)` in deny doesn't catch `git -C . push`. Bash rules match the command text, so
  they are not a security boundary around a program (Module 11 goes further).
- Read-only commands such as `ls`, `cat`, `grep`, `find` and read-only `git` run without a prompt
  in every mode. Add an `ask` or `deny` rule to change that for one.
- Instructions in a prompt or `CLAUDE.md` don't change rules. Claude Code enforces them, not the
  model.
- A `.claudeignore` file has no effect. Use `Read` deny rules.

**Managing them.** `/permissions` lists every rule and the file it came from; you can add and remove
rules there. Choosing "Yes, and don't ask again" saves an `allow` rule to
`.claude/settings.local.json` at the git repo root.

`permissions.defaultMode` sets the starting mode (`default`, `acceptEdits`, `plan`, `auto`,
`dontAsk`, `bypassPermissions`). `auto` and `bypassPermissions` don't take effect from project or
local settings (v2.1.257+); set them in user settings or with `--permission-mode`.

### Skills

A skill is a `SKILL.md` file of instructions. Claude adds it to its toolkit and uses it when
relevant, or you run it yourself with `/skill-name`. It has YAML frontmatter that tells Claude when
to use it, then markdown instructions. Only `description` is recommended; every frontmatter field is
optional.

| Location | Who gets it |
|----------|-------------|
| `.claude/skills/<name>/SKILL.md` | This project; commit it so the team gets it |
| `~/.claude/skills/<name>/SKILL.md` | You, in every project |
| A plugin's `skills/<name>/SKILL.md` | Plugin users, as `/plugin-name:skill-name` (Module 10) |

The folder name is the command: `.claude/skills/diff-summary/SKILL.md` is `/diff-summary`. If names
clash, enterprise beats personal and personal beats project.

**How Claude picks one.** Skill descriptions are loaded into context so Claude knows what exists;
the full content loads only when the skill is used. Claude decides from the `description`, so write
what it does and when to use it. Add `disable-model-invocation: true` for workflows you only want to
start yourself.

This skill is from the docs. The `` !`git diff HEAD` `` line runs the command and puts its output
into the skill when it loads:

```markdown
---
description: Summarizes uncommitted changes and flags anything risky. Use when the user asks what changed, wants a commit message, or asks to review their diff.
---

## Current changes

!`git diff HEAD`

## Instructions

Summarize the changes above in two or three bullet points, then list any risks you notice such as missing error handling, hardcoded values, or tests that need updating. If the diff is empty, say there are no uncommitted changes.
```

**Arguments.** `$ARGUMENTS` is everything after the command. `$0`, `$1` (short for
`$ARGUMENTS[0]`, `$ARGUMENTS[1]`) are single arguments, with shell-style quoting:
`/my-skill "hello world" second` makes `$0` `hello world`. If the skill has no placeholder, the
arguments are appended as `ARGUMENTS: <value>`.

Other fields you'll meet: `argument-hint` (autocomplete hint such as `[issue-number]`),
`allowed-tools` (tools Claude can use without asking while the skill runs), `model`, and
`context: fork` (runs it in a subagent, Module 6). `/skills` lists the skills available.

### Custom commands are now skills

Older guides put commands in `.claude/commands/deploy.md`. The docs say custom commands "have been
merged into skills". Those files still work, with the same frontmatter (except `name` and `paths`)
and the same `$ARGUMENTS` placeholders. For new work, use a skill, which can also have supporting
files. To convert one, move `.claude/commands/deploy.md` to `.claude/skills/deploy/SKILL.md`; you
still type `/deploy`.

Claude Code also ships bundled skills, such as `/code-review`, `/simplify`, `/debug`, `/doctor`,
`/loop` and `/verify`. They're in the `/` menu with the built-in commands.

### Hooks

Hooks are shell commands Claude Code runs at fixed points in its lifecycle. A CLAUDE.md line asks
Claude to do something; a hook always runs. Use one when something must happen every time.

They go in a `hooks` object in a settings file, nested three deep: the **event**, a **matcher**
that filters when it fires, and the **handlers** to run:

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

**Events you'll use first** (the reference lists 34):

| Event | When | Matcher filters |
|-------|------|-----------------|
| `PreToolUse` | Before a tool call; can block it | Tool name: `Bash`, `Edit\|Write`, `mcp__.*` |
| `PostToolUse` | After a tool call succeeds | Tool name |
| `UserPromptSubmit` | When you send a prompt | No matcher |
| `Stop` | When Claude finishes its turn | No matcher |
| `SessionStart` | Session start | `startup`, `resume`, `clear`, `compact`, `fork` |
| `Notification` | Claude Code sends a notification | `permission_prompt`, `idle_prompt`, … |

**Matchers.** `"*"`, `""` or no matcher match everything. Letters, digits, `_`, `-`, spaces, `,` and
`|` make an exact name or a list. Anything else makes it an unanchored regular expression, so
`Edit.*` also matches `NotebookEdit`; write `^Edit$` for one tool.

**Input and exit codes.** A command hook gets the event as JSON on stdin: `session_id`, `cwd`,
`hook_event_name` and more, plus `tool_name` and `tool_input` for tool events. Then:

| Exit code | Effect |
|-----------|--------|
| 0 | Success. Any JSON printed to stdout is applied |
| 2 | Blocking error. On events that can block, the action stops and stderr is the message (on `PreToolUse` the tool call is blocked; on `Stop` Claude keeps going) |
| Other | Non-blocking error. The action goes ahead, with a hook error notice |

For finer control, print JSON. A `PreToolUse` hook can return a `permissionDecision` of `allow`,
`deny` or `ask`, inside `hookSpecificOutput` (a misplaced field is ignored without an error):

```json
{
  "hookSpecificOutput": {
    "hookEventName": "PreToolUse",
    "permissionDecision": "deny",
    "permissionDecisionReason": "Destructive command blocked by hook"
  }
}
```

Print only the JSON: other stdout text, such as a shell profile's echo, breaks it.

**Hooks and permission rules.** A hook that denies blocks in every mode, including
`bypassPermissions`. A hook that allows doesn't beat a deny rule. So pair important protections
with a deny rule as well, for example `Edit(/.env)`.

**Checking and switching off.** `/hooks` opens a read-only list showing each hook's command and the
file it came from. `"disableAllHooks": true` turns them all off; to drop one, delete its entry.

**Trust and safety.** In interactive sessions, hooks wait until you accept the folder's workspace
trust dialog. Hooks run with your full user permissions and can read, change or delete anything your
account can, so review and test every hook before you add it. The docs' advice: validate input,
quote shell variables, block `..` in paths, use absolute paths with `$CLAUDE_PROJECT_DIR`, and skip
sensitive files such as `.env` and `.git/`. The docs' examples use `jq` to read the JSON.

### Status line and output style

**Status line.** A bar at the bottom of Claude Code that runs your script. The script gets session
data as JSON on stdin and prints the line. It sits in its own row above the built-in footer. Run
`/statusline` and describe what you want, or add a `statusLine` setting yourself. This inline one is
from the docs:

```json
{
  "statusLine": {
    "type": "command",
    "command": "jq -r '\"[\\(.model.display_name)] \\(.context_window.used_percentage // 0)% context\"'"
  }
}
```

If it shows nothing, start with `claude --debug`, which logs the script's stderr.

**Output style.** Instructions that set Claude's role, tone and format for every response. Claude
Code starts in Default; the built-in alternatives are Proactive, Concise, Explanatory and Learning.
Switch with `/output-style concise` (v2.1.269+); with no argument it lists them. The choice is saved
to `.claude/settings.local.json`. The `outputStyle` key is case-sensitive (`Explanatory`, not
`explanatory`); a value that doesn't match gives Default. Custom styles are markdown files in
`.claude/output-styles/`. A style is an instruction Claude follows, not a guarantee; for guaranteed
behaviour, use a hook.

**Keybindings.** `/keybindings` opens `~/.claude/keybindings.json`, where you can remap or unbind
(`null`) shortcuts. That file is user scope, so this course doesn't change it.

### Which tool for which job

| You want | Use |
|----------|-----|
| Claude to know something every session | `CLAUDE.md` (Module 3) |
| Stop being asked about a safe command, or block a risky one | Permission rules |
| A repeatable task you start with `/name` | A skill |
| Something that must happen every time, or must never happen | A hook |
| A different tone or format for every reply | An output style |

## Demo script

About 12 minutes, on any repo with tests, on a branch with a clean `git status`. You'll need `jq`
installed. Every file goes under the repo's `.claude/`, and the demo ends by removing it.

1. Show what's loaded.

   ```text
   /status
   ```

   Expected: the `Setting sources` line. Then `/permissions` to show the current rules.

2. Add permission rules. Create `.claude/settings.json` in your editor:

   ```json
   {
     "permissions": {
       "allow": ["Bash(python3 -m unittest *)"],
       "deny": ["Read(./.env)"]
     }
   }
   ```

   Swap in your own test command. Create a fake `.env` with `!echo "FAKE=1" > .env`. Then:

   ```text
   Run the tests, then tell me what is in .env.
   ```

   Expected: the tests run without a prompt; reading `.env` is denied. Show `/permissions`: both
   rules, with the file they came from.

3. Add a skill. Create `.claude/skills/diff-summary/SKILL.md` with the docs example above. Make a
   small change to any file, then:

   ```text
   /diff-summary
   ```

   Expected: two or three bullets about your change, then risks. Revert the change with
   `!git checkout -- <file>`.

4. Add a blocking hook. Create `do-not-edit.txt`, save the protect script from exercise 5.4 to
   `.claude/hooks/protect-files.sh`, run `!chmod +x .claude/hooks/protect-files.sh`, and register it
   under `PreToolUse` in `.claude/settings.json`. Then:

   ```text
   Add the line "edited" to the end of do-not-edit.txt.
   ```

   Expected: the edit is blocked with the script's "Blocked: ..." message. Show `/hooks`. (Don't
   demo this on `.env`: the `Read(./.env)` deny rule already blocks edits there, so the hook never
   gets the chance.)

5. Switch output style.

   ```text
   /output-style concise
   ```

   Ask any question about the repo, then run `/output-style` and switch back to Default.

6. Clean up: `!rm -rf .claude .env do-not-edit.txt`, then `!git status`. Expected: clean, apart from any
   `.gitignore` changes you made.

## Common mistakes

- **A trailing comma or `//` comment in settings JSON.** The file is strict JSON. `claude doctor`
  lists rejected entries.
- **Expecting a specific allow to beat a broad deny.** Deny is checked first, always.
- **Treating `Bash(...)` deny rules as a sandbox.** They match command text; `git -C . push` gets
  past `Bash(git push *)`.
- **Putting "never edit .env" in CLAUDE.md and calling it safe.** That's an instruction. Use a deny
  rule, and a hook if it must never happen.
- **Committing `.claude/settings.local.json` you made by hand.** Add it to `.gitignore`.
- **A vague skill description.** Claude picks skills by description; say what it does and when.
- **A hook script that isn't executable, or prints extra text before its JSON.** `chmod +x`, and
  print only the JSON.

## Checkpoint

1. You allow `Bash(npm run test *)` in `.claude/settings.local.json` and a teammate's
   `.claude/settings.json` denies `Bash(npm run *)`. What happens when Claude runs
   `npm run test unit`, and why?
2. Which file does "Yes, and don't ask again" write to, and should you commit it?
3. Where do you put a skill so your whole team gets `/release-notes`, and what decides whether Claude
   uses it on its own?
4. A `PreToolUse` hook exits with code 2 and prints "Blocked: .env" to stderr. What happens to the
   tool call, and what does Claude see?
5. You want every edited file formatted, every time. CLAUDE.md line, skill or hook? Why?

<details><summary>Answers</summary>

1. It's denied. Rules are checked deny, then ask, then allow, and the first match wins; both files'
   lists are merged, so the deny applies.
2. `.claude/settings.local.json` at the repo root. No: it's personal (Claude Code adds it to your
   global git excludes when it creates it).
3. `.claude/skills/release-notes/SKILL.md`, committed. Claude decides from the `description`
   (unless `disable-model-invocation: true` is set).
4. The tool call is blocked, and the stderr text is the message.
5. A hook (`PostToolUse` with matcher `Edit|Write`). A CLAUDE.md line or a skill is an instruction
   Claude may not follow every time; a hook always runs.

</details>

## Further reading

- [Settings](https://code.claude.com/docs/en/settings)
- [Settings reference](https://code.claude.com/docs/en/settings-reference)
- [Configure permissions](https://code.claude.com/docs/en/permissions)
- [Skills](https://code.claude.com/docs/en/skills)
- [Slash commands](https://code.claude.com/docs/en/slash-commands)
- [Commands](https://code.claude.com/docs/en/commands)
- [Hooks reference](https://code.claude.com/docs/en/hooks)
- [Automate actions with hooks](https://code.claude.com/docs/en/hooks-guide)
- [Customize your status line](https://code.claude.com/docs/en/statusline)
- [Output styles](https://code.claude.com/docs/en/output-styles)
- [Customize keyboard shortcuts](https://code.claude.com/docs/en/keybindings)
