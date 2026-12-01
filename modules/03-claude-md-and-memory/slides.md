---
marp: true
theme: masterclass
paginate: true
---

<!-- _class: title -->

# Module 3: CLAUDE.md and memory

Claude Code Master Class

---

## Every session starts fresh

<!-- see: What CLAUDE.md is and when it loads -->

- CLAUDE.md: instructions Claude reads at the start of every session
- Auto memory: notes Claude saves for itself
- Both are context, not enforced configuration

---

## How CLAUDE.md files load

<!-- see: What CLAUDE.md is and when it loads -->

- At launch: your directory **and every directory above it**
- Subdirectories: when Claude touches a file there
- All files concatenated, root first; closest is read last
- HTML comments are stripped: notes for humans

---

## Four scopes

<!-- see: Scopes and where each file lives -->

| Scope | File |
|-------|------|
| Managed | `/etc/claude-code/CLAUDE.md` (Linux) |
| User | `~/.claude/CLAUDE.md` |
| Project | `./CLAUDE.md` or `./.claude/CLAUDE.md` |
| Local | `./CLAUDE.local.md` (gitignore it) |

---

## Precedence is order, not override

<!-- see: Scopes and where each file lives -->

- Loads broadest to most specific: managed → user → project → local
- All of them stay in context together
- Contradictions may be resolved arbitrarily: remove them

---

## Imports with @path

<!-- see: Imports with @path -->

```markdown
- Team conventions: @docs/conventions.md
```

- Relative to the file that imports, up to four hops
- Not in backticks, not in quotes
- Outside the repo: approval dialog the first time
- Doesn't save context

---

## Path-scoped rules

<!-- see: Rules files and path-scoped rules -->

```markdown
---
paths:
  - "src/api/**/*.ts"
---
- Every endpoint validates its input first.
```

Loads only when Claude reads, writes or edits a match

---

## Auto memory

<!-- see: Auto memory and /memory -->

- `~/.claude/projects/<project>/memory/`: `MEMORY.md` + topic files
- First 200 lines or 25KB of `MEMORY.md` load; topic files on demand
- "Remember X" → auto memory; "add X to CLAUDE.md" → CLAUDE.md
- Machine-local; on by default in local sessions

---

## /memory

<!-- see: Auto memory and /memory -->

- Edit CLAUDE.md files, view auto memory entries
- Lists files that don't exist yet: selecting one **creates** it
- The toggle writes to `~/.claude/settings.json`

---

## /init gives you a draft

<!-- see: Generating a starting file with /init -->

- Analyzes the repo: commands, tests, conventions
- Existing CLAUDE.md? It suggests improvements instead
- `CLAUDE_CODE_NEW_INIT=1` for an interactive flow
- "From there the work is mostly removing lines"

---

## What goes in, what stays out

<!-- see: What to put in CLAUDE.md, and what to leave out -->

- **In:** exact commands, misleading code, unwritten decisions, things corrected twice
- **Out:** architecture and layout, anything in the code
- Under 200 lines, concrete, current
- No IMPORTANT. Must-always rules → hook or deny rule

---

## Seeing what's loaded

<!-- see: Seeing what's loaded -->

- `/context all` → **Memory files**
- `/memory` → every location, auto memory entries
- `/status` → too-long warnings
- `claude --debug` → rule frontmatter parse errors

---

## Demo: prove the rule

<!-- see: Demo script -->

<div class="prompt">

```text
I want to start work on adding input validation. What should I name the branch? Answer in one line. Don't read any files or run any commands.
```

</div>

Watch for: a name starting with `cc/`, from context alone

---

## Common mistakes

<!-- see: Common mistakes -->

- Keeping everything `/init` wrote
- Shouting IMPORTANT instead of shortening
- Imports in backticks, or to "save context"
- Clicking a missing file in `/memory`

---

## Your turn

<!-- see: Checkpoint -->

- Exercises 3.1 to 3.5 in `exercises.md`, on branch `claude-memory`
- Then answer the checkpoint without notes
