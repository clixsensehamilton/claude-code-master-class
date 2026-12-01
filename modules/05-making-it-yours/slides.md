---
marp: true
theme: masterclass
paginate: true
---

<!-- _class: title -->

# Module 5: Making it yours

Claude Code Master Class

---

## Four settings files

<!-- see: Settings files and which one wins -->

- `~/.claude/settings.json`: you, every project
- `.claude/settings.json`: the project, committed
- `.claude/settings.local.json`: you, this project, not committed
- Managed: your organization

---

## Which one wins

<!-- see: Settings files and which one wins -->

- Managed › `--settings` › local › project › user
- List keys like `permissions.allow` merge across files
- Strict JSON: no comments, no trailing commas
- `/status` shows the sources; edits reload without restart

---

## Permission rules

<!-- see: Permission rules -->

```json
"permissions": {
  "allow": ["Bash(npm run test *)"],
  "deny":  ["Read(./.env)"]
}
```

Checked **deny → ask → allow**; first match wins

---

## Rule syntax

<!-- see: Permission rules -->

- `Bash(npm run *)`: any `npm run …`, not `npm install`
- `Bash(ls *)` ≠ `Bash(ls*)`: the space counts
- `Read(./secrets/**)`: a whole tree; also blocks edits
- `WebFetch(domain:example.com)` · `mcp__server`

---

## What rules don't do

<!-- see: Permission rules -->

- `safe-cmd && other` isn't allowed by `Bash(safe-cmd *)`
- `git -C . push` gets past `Bash(git push *)`
- CLAUDE.md can't change them; Claude Code enforces them
- `.claudeignore` does nothing

---

## Skills

<!-- see: Skills -->

- `.claude/skills/<name>/SKILL.md` → `/name`
- Frontmatter says when; markdown says how
- Claude picks a skill by its `description`
- `disable-model-invocation: true`: only you start it

---

## Skill arguments and live context

<!-- see: Skills -->

- `$ARGUMENTS`: everything after the command
- `$0`, `$1`: one argument each; quote spaces
- `` !`git diff HEAD` ``: command output goes in when it loads
- `/skills` lists what's available

---

## Commands are now skills

<!-- see: Custom commands are now skills -->

- `.claude/commands/deploy.md` still works
- New work: `.claude/skills/deploy/SKILL.md`, still `/deploy`
- Bundled: `/code-review`, `/simplify`, `/debug`, `/verify`

---

## Hooks: always run

<!-- see: Hooks -->

- Event → matcher → handler, in a settings file
- `PreToolUse` can block · `PostToolUse` runs after
- `Stop`, `UserPromptSubmit`, `SessionStart`, `Notification`
- Event JSON arrives on stdin

---

## Exit codes

<!-- see: Hooks -->

- **0**: success; JSON on stdout is applied
- **2**: block; stderr is the message
- **other**: non-blocking error; the action goes ahead
- A hook deny beats every mode; a hook allow doesn't beat a deny rule

---

## Demo: block an edit

<!-- see: Demo script -->

<div class="prompt">

```text
Add the line "edited" to the end of do-not-edit.txt.
```

</div>

Watch for: "Blocked: …" from the hook · then `/hooks`

---

## Hooks run as you

<!-- see: Hooks -->

- Full user permissions: review and test before adding
- Wait for workspace trust in interactive sessions
- Missing `jq`? The docs' script exits 0 and blocks nothing
- `"disableAllHooks": true` turns them all off

---

## Status line and output style

<!-- see: Status line and output style -->

- `statusLine`: your script, session JSON on stdin
- `/statusline` to describe one
- `/output-style concise` (v2.1.269+): saved to local settings
- A style is an instruction; a hook is a guarantee

---

## Which tool for which job

<!-- see: Which tool for which job -->

- Know it every session → CLAUDE.md
- Stop or force a prompt → permission rule
- Repeatable task → skill
- Must always or never happen → hook

---

## Your turn

<!-- see: Checkpoint -->

- Exercises 5.1 to 5.5, on a `claude-config-practice` branch
- Project scope only; undo with `rm -rf .claude`
- Then answer the checkpoint without notes
