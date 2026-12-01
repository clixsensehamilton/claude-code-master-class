---
marp: true
theme: masterclass
paginate: true
---

<!-- _class: title -->

# Module 2: Talking to an agent

Claude Code Master Class

---

## Vague versus specific

<!-- see: Be specific: context, scope, a way to check -->

- "fix the login bug"
- "users report login fails after the session times out. look at token refresh in src/auth/,
  write a failing test that reproduces it, then fix it"
- Vague is fine for exploring; it costs more correction

---

## Context, scope, a way to check

<!-- see: Be specific: context, scope, a way to check -->

- **Context:** the file, the symptom, the repro command, the stack trace
- **Scope:** what to change, what to leave alone, which approach you prefer
- **Check:** a test or build that returns pass or fail
- Ask for evidence: the command it ran and its output

---

## Point at files with @

<!-- see: Point at files with @ -->

- A file: its contents (up to the Read limit; not over 256KB)
- A folder: a listing, not the contents
- Also adds that folder's `CLAUDE.md` files and its parents'
- Several files per message; relative or absolute paths

---

## Show it an image

<!-- see: Show it an image -->

- Paste: Ctrl+V, Cmd+V (iTerm2), Alt+V (Windows, WSL) → `[Image #N]`
- Drag and drop, or give the file path
- Ctrl+Click (Cmd+Click) a chip to open it

---

## Steer while it works

<!-- see: Steer while it works -->

- **Esc** stops; the work so far is kept
- **Type + Enter** queues a message; it arrives when the tool calls finish
- **Ctrl+Enter** sends queued messages now (v2.1.275+)
- **Up** pulls a queued message back to edit
- `/btw` for a side question that doesn't interrupt

---

## Two corrections, then start over

<!-- see: Steer while it works -->

- Esc the moment Claude drifts
- After two failed corrections: `/clear`
- One better prompt that folds in what you learned
- Rewind doesn't restore files a Bash command changed

---

## What fills the context window

<!-- see: What fills the context window -->

- Loaded before you type: `CLAUDE.md`, memory, MCP tools, skills
- Then every file read and every response
- `/context`: a live breakdown by category
- Auto-compacts near the limit; the session goes on

---

## /clear or /compact

<!-- see: /clear or /compact -->

- `/clear`: new, empty conversation. Unrelated work next
- `/compact focus on ...`: a summary you steer. Related work next
- `/compact` is itself a large request
- `/clear <name>` labels the old one for `/resume`

---

## Effort, not magic words

<!-- see: Effort and thinking -->

- "think hard", "be thorough": ordinary text
- `/effort low` quick back-and-forth · `high`/`xhigh` tricky edge cases
- `max` for hard problems only
- `ultrathink` in a prompt: deeper reasoning for that one turn

---

## Pick a model

<!-- see: Pick a model -->

- `/model`: Enter saves as default, `s` for this session only
- `claude --model haiku` for one session
- `opus` complex reasoning · `sonnet` daily coding · `haiku` simple tasks
- Aliases change by release; check the table for yours

---

## Watch usage and cost

<!-- see: Watch usage and cost -->

- `/usage` (`/cost`, `/stats`): plan bars, or tokens and cost on an API key
- Unrelated tasks in one session: all re-read every turn
- Cheaper: `/clear`, specific prompts, lower effort, smaller model

---

## Find an old prompt

<!-- see: Find an old prompt -->

- Up and Down: history per working directory
- Ctrl+R: reverse search; again for older matches
- Esc Esc with text: clear and save the draft
- Up after Ctrl+C clears a draft: it's back (v2.1.288+)

---

## Demo: vague, then specific

<!-- see: Demo script -->

<div class="prompt">

```text
fix the edge cases in <path/to/file>
```

</div>

Then `/clear` and the specific version, with a test and "show me the command and its output".

Watch for: the two `git diff --stat` results

---

## Demo: redirect and compact

<!-- see: Demo script -->

<div class="prompt">

```text
Change of plan: only the files under <folder>, then stop.
```

</div>

Typed while Claude works, then `/context`, `/compact focus on ...`, `/context`.

Watch for: the queued message landing; a smaller Messages figure

---

## Your turn

<!-- see: Checkpoint -->

- Exercises 2.1 to 2.5 in `exercises.md`
- Then answer the checkpoint without notes
