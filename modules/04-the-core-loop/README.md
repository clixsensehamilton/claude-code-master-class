# Module 4: The core loop

Verified against Claude Code 2.1.333 on 2026-12-02

This module is for developers who have Claude Code installed and a practice repo ready (Module 1).
It turns single prompts into a repeatable way of working: understand the code, plan the change,
make it, check it, and commit it. About 75 minutes: 25 for concepts, 10 for the demo, 40 for the
exercises.

## What you'll be able to do

- Explore an unfamiliar repo with questions, then plan a change in plan mode and approve the plan
- Give Claude a check to run, such as your test command, and ask for the evidence that it passed
- Undo an unwanted change with rewind, and have Claude write the commit for finished work

## Concepts

### The loop this course uses

This course works in five steps: **explore → plan → implement → verify → commit**. That order is
the course's method, not a sequence quoted from the docs. Each practice inside it comes from the
docs, and the sections below say which.

It fits how Claude works anyway. The docs describe an agentic loop of three phases: gather context,
take action, and verify results. The phases blend together, and Claude decides what each step needs.
You can interrupt at any point to steer it, add context, or ask for a different approach.

The steps are not all mandatory for every task. A one-line fix may need no plan. A task you only
want to understand needs no commit. Use the loop as the default and drop the steps a task doesn't
need.

### Understand the codebase first

Before you ask for a change, ask questions. The docs' recipe: `cd` to the project root, run
`claude`, then ask:

```text
give me an overview of this codebase
```

Then narrow down with follow-ups such as these, taken from the docs:

- `explain the main architecture patterns used here`
- `what are the key data models?`
- `find the files that handle user authentication`
- `trace the login process from front-end to database`

Tips from the docs: start broad and then narrow, ask about the coding conventions and patterns the
project uses, and ask for a glossary of project-specific terms. When you are exploring rather than
fixing something specific, a vague prompt such as "what would you improve in this file?" is fine.

For a big investigation, delegate it: "use a subagent to investigate how our auth system handles
token refresh". Broad codebase searches go to the built-in Explore agent. Subagents get their own
module later.

### Plan mode

In plan mode, in the docs' words, "Claude reads files, runs shell commands to explore, and writes a
plan, but does not edit your source." Use it for changes you want to review before they touch disk:
Claude makes no edits until you approve.

**Entering it.**

- At launch: `claude --permission-mode plan`.
- Mid-session: press Shift+Tab until the status bar shows `⏸ plan mode on`. The cycle runs
  `default` → `acceptEdits` → `plan`, then any optional modes.
- For one task: start the prompt with `/plan`, or use `/plan [description]` to enter plan mode and
  start that task.
- As a project's starting mode: `"permissions": {"defaultMode": "plan"}` in its
  `.claude/settings.json`. VS Code doesn't read this; it uses `claudeCode.initialPermissionMode`.

**What it allows.** Reads, exploring shell commands and writing the plan. Edits stay blocked until
you approve the plan, except in interactive terminal sessions with bypass permissions available.
Shell commands depend on the session: when auto mode is available and `useAutoModeDuringPlan` is on
(the default), a classifier reviews them, except critical-path removals. Without auto mode, any
command outside the built-in read-only set asks you first.

**Reviewing and approving.** When the plan is ready, Claude presents it and asks how to proceed.
The options are:

- **Yes, and use auto mode**
- **Yes, manually approve edits**
- **No, keep planning**

Approving exits plan mode and switches the session to the mode the option describes, and Claude
starts editing. If the `showClearContextOnPlanAccept` setting is on, the list gains a first option
that approves the plan and clears the planning context (version-gated). Before you approve, press
**Ctrl+G** to open the plan in your default text editor and change it. Plans are saved as files in
`~/.claude/plans`, or in the folder named by the `plansDirectory` setting.

**Leaving without approving.** Careful: at the approval prompt, Shift+Tab *approves* the plan. Press
Esc first to close the prompt, then Shift+Tab to leave plan mode. Or pick "No, keep planning" and
keep refining.

Two related options. For a vague goal, ask Claude to interview you and write the spec to a file such
as `SPEC.md`, then start a fresh session to build from it, so the build starts with a clean context.
And the `opusplan` model alias uses `opus` during plan mode, then switches to `sonnet` for execution;
set it with `claude --model opusplan` or `/model` (v2.1.265+ for the `/model` form).

### Give Claude a check to run

Claude stops when the work looks done. If there's nothing it can run to tell, "looks done" is all it
has to go on. So give it something that comes back pass or fail. It then makes the change, runs the
check, and if something broke, reads the output and fixes it before running the check again.

Checks the docs name: a test file, a build's exit code, a linter, a script that diffs output against
a fixture, a browser screenshot next to the mockup. If your repo has one, the most useful line in its
`CLAUDE.md` is the command that runs it (Module 3).

Put the check in the prompt:

```text
run the auth tests after, and keep going until they pass
```

Then ask for evidence: the command Claude ran and its output, or the screenshot. "All tests pass" on
its own tells you very little.

Two commands help here. `/goal` sets a condition that a separate model checks after every turn, and
Claude keeps going until it is met. `/verify` has Claude build and run the app and look at the
result, which catches problems tests and typechecks miss. Both are recent; check that your build has
them with `/help`.

**Course advice: write the test first.** When you can, ask for a test that fails before the fix, so
the check proves something. The docs show the prompt shape: "write a failing test that reproduces
it, then fix it." Watch the diff too: if a test changed, read why.

### Implement in small steps

After the plan, let Claude do the work, but keep each request to one change you can check. The docs
say it about refactoring: work in small, testable increments and keep behaviour the same. The same
habit pays off for features.

Give context and direction, then let Claude choose files and commands ("delegate, don't dictate").
In Manual or after "Yes, manually approve edits", each edit asks first, so read it. In `acceptEdits`
you read the diff afterwards with `git diff`.

### Checkpoints and rewind

Claude Code tracks changes made by its file editing tools. Every prompt that starts a turn creates a
checkpoint. It keeps file snapshots for the 100 most recent checkpoints in a session; snapshots are
swept about 30 days after the session last saved one, and `cleanupPeriodDays` extends that.

**Open the rewind menu** with `/rewind` (aliases `/undo`, `/checkpoint`), or press Esc twice on an
empty prompt. If the prompt has text, double Esc clears it instead; Up recalls the cleared text.

The menu lists your prompts. Pick one, then choose an action:

| Action | What it does |
|--------|--------------|
| Restore code and conversation | Both go back to that point |
| Restore conversation | The conversation goes back; files stay |
| Restore code | Files go back; the conversation stays |
| Summarize from here / Summarize up to here | Compresses part of the conversation; files on disk don't change |
| Never mind | Closes the menu |

The two code options appear only when that checkpoint has tracked file changes to revert. Because
you can rewind, the docs call bolder attempts low-risk to try.

**Limits:**

- A file changed only by a Bash command is not tracked. Rewind undoes Bash changes only to files
  Claude had already edited with its file tools. Use Git for the rest.
- Subagent edits are usually not restored (a foreground forked skill is the exception).
- Restoring code can discard changes made outside Claude to a file Claude edited after that
  checkpoint. Commit or copy the file first.
- Symlinked and hard-linked paths are skipped, with a "Restored the code, but skipped N files"
  warning.

**Not a replacement for version control.** Checkpoints are for quick recovery inside a session.
Keep using Git for commits, branches and long-term history.

### Commits and pull requests

Claude can run git: it can run the tests to check a fix and commit the changes if you ask. The docs
give no step-by-step commit recipe, so this course uses one plain prompt:

```text
Look at the uncommitted changes, run the tests, then commit them on this branch with a message you write. Don't push.
```

Read the message with `git log -1` afterwards, and reword it with `git commit --amend` if needed.

**Pull requests.** With `gh` installed and signed in, Claude can open pull requests and read review
comments. The docs' recipe: summarise the changes, ask `create a pr`, then refine with something
like `enhance the PR description with more context about the changes`. Review the PR before you
submit it, and ask Claude to point out potential risks. When Claude creates the PR with
`gh pr create` (or `glab mr create`), the session is linked to it, and `claude --from-pr <number>`
finds that session later.

**Attribution.** By default, commits get a `Co-Authored-By` trailer and PR descriptions get
"🤖 Generated with Claude Code". The `attribution` setting changes that:

```json
{
  "attribution": { "commit": "", "pr": "" }
}
```

An empty `commit` hides commit attribution, an empty `pr` hides PR attribution, and
`"attribution": false` hides both. The older `includeCoAuthoredBy` is deprecated since v2.0.62 and
is ignored once `attribution.commit` or `attribution.pr` is set. `includeGitInstructions: false`
removes Claude Code's built-in commit and PR instructions entirely.

### Course-correct early, clear between tasks

- **Esc** stops Claude at once. The running tool call is canceled; Claude keeps the work so far and
  waits for you.
- **Queue a correction** without stopping: type it and press Enter while Claude works. Claude reads
  it as soon as the current tool calls finish, in the same turn.
- **`/btw`** answers a quick side question without adding it to the conversation.

The docs' rule of thumb: "Watch the first minute, press Esc the moment Claude drifts, and after two
failed corrections run /clear and write a better prompt instead of a third."

**`/clear` between tasks.** It starts a new conversation with empty context and keeps project
memory (aliases `/reset`, `/new`). Between unrelated tasks it costs nothing and stops the next task
paying for the previous one's history.

### Bug fixes and refactors

**Bug fix** (docs recipe): share the error, ask for fix suggestions, then apply the fix. Give the
command that reproduces it, the stack trace, the steps, and whether it's intermittent. A specific
prompt from the docs:

```text
users report login fails after the session times out. look at token refresh in src/auth/, write a failing test that reproduces it, then fix it
```

**Refactor** (docs recipe): find the legacy code, get recommendations, apply them in steps, then run
the tests for the refactored code. Keep each step small and testable, and keep behaviour the same.

Both are the loop: explore the error or the code, plan if the change is more than a line, implement,
run the check, commit.

## Demo script

About 10 minutes, on any repo with tests, on a branch with a clean `git status`. Pick one small
change in advance (a new tiny function, an input check, a clearer error message). The prompts
below use "add a `subtract` function"; swap in yours.

1. Start in plan mode from the repo root.

   ```bash
   claude --permission-mode plan
   ```

   Expected: the status bar shows `⏸ plan mode on`.

2. Explore.

   ```text
   give me an overview of this codebase, then tell me which files I would change to add a subtract function, and how the tests are run
   ```

   Expected: Claude reads files and answers. Show `!git status`: nothing changed.

3. Ask for the plan.

   ```text
   Plan this change: add a subtract function next to the existing operations, with a test. List the files you'll change and the command you'll run to check the work.
   ```

   Expected: Claude presents the plan and asks how to proceed. Read out the options. Press Ctrl+G
   to show the plan in an editor, close it, and warn the room that Shift+Tab here approves.

4. Approve with **Yes, manually approve edits**. Approve each edit as it comes, reading it aloud.

   Expected: the mode indicator leaves plan mode, and Claude starts editing.

5. Verify, with evidence.

   ```text
   Run the tests now and keep going until they pass. Then show me the exact command you ran and its output.
   ```

   Expected: a permission prompt for the test command; approve it. Claude shows the command and its
   output. Then run the same command yourself with `!`.

6. Make a change you don't want, then rewind it.

   ```text
   Add the line "TEMPORARY" at the top of README.md.
   ```

   Approve the edit. Press Esc twice on an empty prompt, select that prompt, choose **Restore
   code**. Expected: `!git diff README.md` prints nothing. If the repo has no `README.md`, use any
   file the earlier steps didn't touch.

7. Commit.

   ```text
   Look at the uncommitted changes, run the tests, then commit them on this branch with a message you write. Don't push.
   ```

   Expected: prompts for the git commands; then `!git log -1` shows Claude's message with a
   `Co-Authored-By` trailer (unless the `attribution` setting hides it).

8. Clear for the next task.

   ```text
   /clear
   ```

   Expected: a fresh conversation. Say why: the next task doesn't pay for this one's history.

## Common mistakes

- **Pressing Shift+Tab at the plan approval prompt to "get out".** That approves the plan. Press Esc
  first, then Shift+Tab, or choose "No, keep planning".
- **Approving a plan you haven't read.** Read the file list and the check it names. Press Ctrl+G to
  edit it before approving.
- **Accepting "all tests pass" on its own.** Ask for the command and its output, then run it
  yourself.
- **Treating rewind as version control.** It doesn't track files changed only by Bash, and usually
  not subagent edits. Commit on a branch.
- **Rewinding after editing a file yourself.** Restoring code can discard your outside changes to a
  file Claude edited after that checkpoint. Commit or copy it first.
- **A third correction in a drifting session.** After two failed corrections, `/clear` and write a
  better prompt.
- **One long session for unrelated tasks.** `/clear` between them.

## Checkpoint

1. You're in plan mode and the approval prompt is showing. You want to leave plan mode without
   approving. What do you press, and what must you not press first?
2. What can Claude do in plan mode, and what can't it do until you approve?
3. Claude says "Done, all tests pass." What do you ask for, and what do you do yourself?
4. Claude appended a line to a new file with `echo >>` in Bash, and you rewind with Restore code.
   Is the line gone? What do you use instead?
5. You finished one task and are starting an unrelated one in the same repo. What do you run, and
   what survives it?

<details><summary>Answers</summary>

1. Press Esc to close the approval prompt, then Shift+Tab. Don't press Shift+Tab first: at the
   approval prompt it approves the plan. ("No, keep planning" keeps you in plan mode.)
2. It reads files, runs shell commands to explore, and writes a plan. It doesn't edit your source
   until you approve (except in interactive terminal sessions with bypass permissions available).
3. Ask for the exact command it ran and its output. Then run the check yourself.
4. No. Files changed only by Bash aren't tracked, unless Claude had already edited that file with
   its file tools. Use Git (or delete the new file yourself).
5. `/clear`. It starts a new conversation with empty context; project memory is kept.

</details>

## Further reading

- [How Claude Code works](https://code.claude.com/docs/en/how-claude-code-works)
- [Best practices](https://code.claude.com/docs/en/best-practices)
- [Common workflows](https://code.claude.com/docs/en/common-workflows)
- [Permission modes](https://code.claude.com/docs/en/permission-modes)
- [Checkpointing](https://code.claude.com/docs/en/checkpointing)
- [Interactive mode](https://code.claude.com/docs/en/interactive-mode)
- [Commands](https://code.claude.com/docs/en/commands)
- [Model configuration](https://code.claude.com/docs/en/model-config)
- [Settings reference](https://code.claude.com/docs/en/settings-reference)
