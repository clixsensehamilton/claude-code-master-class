---
marp: true
theme: masterclass
paginate: true
---

<!-- _class: title -->

# Module 4: The core loop

Claude Code Master Class

---

## The loop this course uses

<!-- see: The loop this course uses -->

- **explore → plan → implement → verify → commit**
- The course's method, built from practices in the docs
- Claude's own loop: gather context, take action, verify results
- Drop the steps a task doesn't need

---

## Explore first

<!-- see: Understand the codebase first -->

- Ask before you change: `give me an overview of this codebase`
- Then narrow: patterns, data models, the files for one feature
- Ask for conventions and a glossary of project terms
- Big investigation? `use a subagent to investigate ...`

---

## Plan mode

<!-- see: Plan mode -->

- Reads files, runs shell commands to explore, writes a plan
- No edits to your source until you approve
- `claude --permission-mode plan`, or Shift+Tab to `⏸ plan mode on`
- One task: start the prompt with `/plan`

---

## Approving the plan

<!-- see: Plan mode -->

- **Yes, and use auto mode** · **Yes, manually approve edits** · **No, keep planning**
- **Ctrl+G**: edit the plan in your editor first
- Careful: Shift+Tab at this prompt **approves**
- To leave without approving: Esc, then Shift+Tab

---

## Give Claude a check to run

<!-- see: Give Claude a check to run -->

- Without a check, "looks done" is all Claude has
- Tests, build exit code, linter, fixture diff, screenshot
- Put the check command in CLAUDE.md (Module 3)
- Ask for evidence: the command and its output

---

## Demo: check with evidence

<!-- see: Demo script -->

<div class="prompt">

```text
Run the tests now and keep going until they pass. Then show me the exact command you ran and its output.
```

</div>

Then run the same command yourself with `!`

---

## Implement in small steps

<!-- see: Implement in small steps -->

- One change you can check per request
- Small, testable increments; behaviour stays the same
- Delegate, don't dictate: context and direction, not file lists
- Read each edit, or `git diff` afterwards

---

## Checkpoints and rewind

<!-- see: Checkpoints and rewind -->

- Every prompt that starts a turn makes a checkpoint
- Esc Esc on an empty prompt, or `/rewind`
- Restore code and conversation · conversation · code
- Summarize from here / up to here: files untouched

---

## What rewind can't undo

<!-- see: Checkpoints and rewind -->

- Files changed only by Bash commands
- Most subagent edits
- Your own outside edits can be lost: commit first
- Not version control: keep using Git

---

## Commits and pull requests

<!-- see: Commits and pull requests -->

<div class="prompt">

```text
Look at the uncommitted changes, run the tests, then commit them on this branch with a message you write. Don't push.
```

</div>

PRs: `gh` signed in, `create a pr`, then review it and ask for risks

---

## Attribution

<!-- see: Commits and pull requests -->

- Default: `Co-Authored-By` trailer on commits, "🤖 Generated with Claude Code" on PRs
- `"attribution": { "commit": "", "pr": "" }` hides them
- `includeCoAuthoredBy` is deprecated (v2.0.62)

---

## Course-correct early

<!-- see: Course-correct early, clear between tasks -->

- **Esc** stops at once and keeps the work so far
- Type and Enter while it works: a queued correction
- Two failed corrections? `/clear` and write a better prompt
- `/clear` between unrelated tasks; project memory stays

---

## Bug fixes and refactors

<!-- see: Bug fixes and refactors -->

<div class="prompt">

```text
look at token refresh in src/auth/, write a failing test that reproduces it, then fix it
```

</div>

Refactors: small, testable steps, then run the tests

---

## Common mistakes

<!-- see: Common mistakes -->

- Shift+Tab at the approval prompt to "get out"
- Approving a plan you haven't read
- Accepting "all tests pass" with no output
- Treating rewind as version control

---

## Your turn

<!-- see: Checkpoint -->

- Exercises 4.1 to 4.5 in `exercises.md`
- One small change, carried through the whole loop
- Then answer the checkpoint without notes
