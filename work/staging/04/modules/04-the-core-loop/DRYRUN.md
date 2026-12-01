# Module 4 dry run

- **Date:** 2026-12-02
- **Claude Code:** 2.1.333 (native install, linux-x64 under WSL 2), already signed in
- **Run by:** the orchestrating Claude Code session. Interactive TUI steps (Shift+Tab, Ctrl+G, the
  approval prompt, Esc Esc, the rewind menu, `/clear`) can't be driven from inside a session, so they
  were stood in for with `claude -p` or checked against SOURCES.md only. Each row says which.
- **Practice repo:** `/tmp/cc-mc04`, a 2-module Python package (`calc/ops.py` with `add` and
  `divide`, `tests/test_ops.py` with 3 `unittest` tests, a README naming `python3 -m unittest`,
  `.gitignore` for `__pycache__/`). `git init` on branch `claude-practice`, repo-local git identity,
  one commit. Deleted after this file was written.

Key: **literal** = performed as written; **simulated** = stood in for with `claude -p`;
**docs-only** = not performable headless, checked against SOURCES.md.

## Exercise 4.1: Explore before you change

| Step | How | Observed | Result |
|------|-----|----------|--------|
| 1–2. Start in plan mode, check status bar | simulated: `claude -p ... --permission-mode plan` | Flag accepted. Status bar is TUI only | pass |
| 3. Overview and narrowing questions | simulated (the three prompts combined into one) | Correct file table; named `calc/ops.py`, `tests/test_ops.py` and `python3 -m unittest`. Said it had not run the tests because plan mode only allowed reading. Saved its plan as a file under `~/.claude/plans/` (matches SOURCES; the file was removed after the run) | pass |
| 4. `git status` | literal | Empty: no changes | pass |

## Exercise 4.2: Plan, edit the plan, approve

| Step | How | Observed | Result |
|------|-----|----------|--------|
| 1. Ask for the plan | simulated (4.1 run) | A plan naming the files and the check. Headless, Claude said it had no tool to submit the plan for approval | pass |
| 2–3. Approval prompt, Ctrl+G | docs-only | Option names and the Shift+Tab warning match SOURCES (Permission modes) | n.a. |
| 4. Approve, make the change | simulated: `claude -p ... --permission-mode acceptEdits --allowedTools "Bash(python3 -m unittest*)"` | `calc/ops.py` and `tests/test_ops.py` modified; `subtract` plus `test_subtract` | pass |

## Exercise 4.3: Make the test the check

| Step | How | Observed | Result |
|------|-----|----------|--------|
| 1. "Run the tests ... show me the exact command and its output" | simulated (same run as 4.2) | Claude showed `python3 -m unittest -v` and its output: 4 tests, `OK` | pass |
| 3. Run it yourself | literal | `Ran 4 tests`, `OK` | pass |
| 4. Did an existing test change? | literal (`git diff`) | Only an import line and a new method in the test file | pass |
| Stretch: failing test first | docs-only | Prompt shape matches the SOURCES row ("write a failing test that reproduces it, then fix it"); kept as course advice | n.a. |

## Exercise 4.4: Rewind an unwanted change

| Step | How | Observed | Result |
|------|-----|----------|--------|
| 1–4. Esc Esc / `/rewind`, Restore code | docs-only | Menu actions, empty-prompt rule and the "code options only with tracked changes" rule match SOURCES (Checkpointing) | n.a. |
| Stretch: Bash file survives rewind | docs-only | Matches "Bash command changes not tracked" | n.a. |

## Exercise 4.5: Commit, then clear

| Step | How | Observed | Result |
|------|-----|----------|--------|
| 1–2. Commit prompt | simulated: `claude -p` with git and test commands allowed | Commit "Add subtract operation with tests" on `claude-practice`; no push. Claude first tried `pytest` and `python -m unittest`, which were not allowed, then ran `python3 -m unittest discover`. Interactively those would be prompts to read, which step 2 covers | pass |
| 3. `git log -1` | literal | Claude's message with a `Co-Authored-By: Claude ...` trailer (matches the default attribution row) | pass |
| 4. `/clear` | docs-only | Interactive only | n.a. |
| If stuck: `git reset --soft HEAD~1` | not run | Plain git | n.a. |

## README demo script

| Step | How | Observed | Result |
|------|-----|----------|--------|
| 1–3. Plan mode, explore, plan | simulated (4.1 run) | As above | pass |
| 4. Approve with manual edits | docs-only | Interactive only | n.a. |
| 5. Verify with evidence | simulated (4.3 run) | As above | pass |
| 6. Rewind | docs-only | As 4.4 | n.a. |
| 7. Commit | simulated (4.5 run) | As above | pass |
| 8. `/clear` | docs-only | Interactive only | n.a. |

## Changes made

- **exercises.md, 4.5 If stuck:** replaced a sentence claiming nothing leaves the machine until
  approved (no source row) with "decline `git push`".
- No change from the runs themselves: every simulated step behaved as the exercise says.

## Not verified

- Shift+Tab cycle and the status bar, the approval prompt and its options, Ctrl+G, Esc Esc, the
  rewind menu, `/rewind`, `/plan`, `/goal`, `/verify`, `/btw`, `/clear`. These need a real terminal.
- `opusplan` and the `attribution` setting were not exercised.
