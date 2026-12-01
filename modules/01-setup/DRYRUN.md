# Module 1 dry run

- **Date:** 2026-12-01
- **Claude Code:** 2.1.333 (native install, linux-x64 under WSL 2), already signed in
- **Run by:** a Claude Code agent session. Interactive TUI steps can't be driven from inside a
  session, so they were stood in for with `claude -p` (headless) or checked against SOURCES.md only.
  Each row says which.
- **Practice repo:** `calc`, made for the run in a scratch folder outside the course repo. A
  2-module Python package (`calc/ops.py` with `add` and `divide`, `calc/__init__.py`), a
  `tests/test_ops.py` with 3 `unittest` tests, and a README naming the test command
  `python3 -m unittest`. No dependencies. `git init`, one commit on `main`.
- **Clone fallback:** `git clone --depth 1 https://github.com/pallets/itsdangerous.git` into its own
  empty folder. Its code and tests were **not** run (untrusted); only the clone, `git status`, the
  branch step and where the test command is documented were checked.

Key: **literal** = performed as written; **simulated** = stood in for with `claude -p`;
**docs-only** = not performable headless, checked against SOURCES.md.

## Exercise 1.1: Install and verify

| Step | How | Observed | Result |
|------|-----|----------|--------|
| 1. Install with the native installer | docs-only | Already installed natively (`claude doctor` reports `Running: native (2.1.333)`, `Config install method: native`). Installer not re-run | n.a. |
| 2. `claude --version` | literal | `2.1.333 (Claude Code)`, exit 0 | pass |
| 2. `claude doctor` | literal (`timeout 60 claude doctor </dev/null`) | Finished in about 2 s, exit 0, not interactive. Printed install method, version, platform, auto-update status and channel, API and sign-in connectivity, then `No installation issues found.` and a pointer to `/doctor` inside a session. No session started | pass |
| 3. Sign in through the browser, `/exit` | docs-only | Machine already signed in; the browser flow and `Login successful` can't be shown headless | n.a. |
| Done when | literal | Version is followed by `(Claude Code)`, and `claude doctor` runs | pass |
| Stretch: `claude auth status` | literal | Exit 0. Prints JSON: `loggedIn: true`, `authMethod: "claude.ai"`, the plan tier, and account and organization fields (redacted here). `claude doctor` shows `Auto-updates: enabled`, matching "native installs update themselves" | pass |

## Exercise 1.2: Pick a practice repo

| Step | How | Observed | Result |
|------|-----|----------|--------|
| 1. `cd` + `git status` | literal | `On branch main`, `nothing to commit, working tree clean` | pass |
| 2. `git switch -c claude-practice` | literal | `Switched to a new branch 'claude-practice'` | pass |
| 3. Find, run and note the test command | literal | README names `python3 -m unittest`; 3 tests, `OK`, 0.16 s. Noted in a file outside the repo. The run left untracked `__pycache__/` folders | pass |
| Stretch: time the run | literal | 0.16 s, so no single-file command needed | pass |
| If stuck: clone a project | literal (clone only) | Clone and `git switch -c claude-practice` worked. Its README does not name a test command; it is in `pyproject.toml` and needs pytest installed first. The exercise said "package manifest" without examples and said nothing about installing dependencies, and the If-stuck gave no clone command | fixed |

## Exercise 1.3: First read-only task

| Step | How | Observed | Result |
|------|-----|----------|--------|
| 1. `claude` from the repo root; trust dialog | docs-only | `-p` shows no trust dialog (SOURCES: Workspace trust) | n.a. |
| 2. Mode indicator, Shift+Tab to Manual | docs-only | No TUI headless. Checked that `--permission-mode default` is accepted (exit 0) and an invalid value is rejected with the list of choices. `claude --help` lists the `manual` alias, not `default`, among the choices, but `default` works | n.a. |
| 3. Ask the question | simulated: `claude -p --permission-mode default "Explain this repo's structure and how to run its tests."` (plus "Don't change any files.") | Correct structure and test command (`python3 -m unittest`, from the repo root). File reads ran without asking. Two Bash calls were **denied**, because `-p` can't show a prompt: a `git ls-files` + `cat` loop and `python3 -m unittest -v`. Claude said it had not run the tests because approval was needed | pass |
| 4. Read the permission prompt | simulated | Headless, the prompts became the 2 denials above. Interactively, those are exactly the prompts the learner would answer, so the Done-when ("answered at least one permission prompt or can explain why none appeared") holds. Step 4 now gives these two as examples | fixed |
| 5. Compare with the noted command | simulated | Same command as in 1.2 | pass |
| Stretch: `!git status` shows no changes | literal (`git status` in the shell) | Claude changed nothing, but `git status` shows `?? calc/__pycache__/` and `?? tests/__pycache__/` from the learner's own test run in 1.2. A learner could read that as Claude changing files. Stretch now says so | fixed |
| If stuck | docs-only | Consistent with SOURCES (auto start on v2.1.283+, `--permission-mode default`, reads run freely in Manual) | pass |

## Exercise 1.4: Resume

| Step | How | Observed | Result |
|------|-----|----------|--------|
| 1. `/exit` | docs-only | Not performable headless | n.a. |
| 2. `claude -c` from the same directory | simulated: `claude -c -p "What did I ask you in the previous session?"` | It **did** continue the `-p` session from 1.3 (same session ID) and answered from it. SOURCES says `claude -c` skips `-p` and SDK sessions; this is `-p` continuing `-p`, which is not what the exercise does. Recorded as **verified by docs, not literally performable headless**. The exercise was not changed on the strength of `-p`-only behaviour | n.a. |
| 3. Follow-up question | docs-only | Interactive only | n.a. |
| Stretch: `/rename`, `claude -r` | docs-only | `claude --help` lists `-r, --resume [value]` (by ID or name, or a picker) and `-n, --name` | n.a. |
| If stuck | docs-only | Matches SOURCES (Ending, resuming, one-shot) | pass |

## README demo script

| Step | How | Observed | Result |
|------|-----|----------|--------|
| 1. `claude --version`, `claude doctor` | literal | As in 1.1: a version followed by `(Claude Code)`, then a diagnostics report, and no session | pass |
| 2. Start a session | docs-only | Starting with plain `claude` left the presenter dependent on whether the session opens in auto. Now `claude --permission-mode default`, with a line explaining the flag | fixed |
| 3. Shift+Tab to Manual | docs-only | Reworded for a session that starts in Manual: cycle through and come back to Manual. The cycle order matches SOURCES | fixed |
| 4. Read-only question | simulated (same as 1.3) | Reads ran without asking; Claude tried shell commands, which would prompt interactively. Expected text holds | pass |
| 5. `@README.md` | docs-only | Assumes the demo repo has a `README.md`, but the script says "any repo with tests". Added a fallback | fixed |
| 6. `!git status` | docs-only | Interactive only | n.a. |
| 7. Interrupt with Esc | docs-only | In Manual, the "summarise every file" prompt is likely to start with a shell-command prompt (1.3 showed Claude reaching for `git ls-files` + `cat`). Now says to press Esc while Claude is working, after answering any prompt | fixed |
| 8. `/status`, `/usage` | docs-only | Interactive only | n.a. |
| 9. `/exit`, `claude -c` | docs-only | Interactive session, so `-c` applies as documented | n.a. |

## Changes made

- **exercises.md, 1.2 step 3:** name example manifests (`package.json`, `pyproject.toml`), and say to
  install dependencies first and note that command. The cloned project needed both.
- **exercises.md, 1.2 If stuck:** clone into a new folder, with a `git clone` example, then carry on
  from step 1.
- **exercises.md, 1.3 step 4:** examples of what a prompt may ask (a shell command to list files,
  running the tests), taken from the commands Claude tried.
- **exercises.md, 1.3 Stretch:** untracked `__pycache__/` folders from the learner's own test run
  were there before, so they don't mean Claude changed files.
- **README.md, Demo script step 2:** start with `claude --permission-mode default` and explain the flag.
- **README.md, Demo script step 3:** reworded for a session that starts in Manual.
- **README.md, Demo script step 5:** fallback when the repo has no `README.md`.
- **README.md, Demo script step 7:** press Esc while Claude is working, after answering any prompt.
- **slides.md:** no change. The demo slides don't show the launch command; "Check your mode, then
  switch it" already shows `claude --permission-mode default`, and every see-note still matches a
  README heading.

## Not verified

- The install itself, browser sign-in, the trust dialog, the mode indicator, Shift+Tab, `@`, `!`,
  Esc, Esc Esc, `/status`, `/usage`, `/rename`, the `claude -r` picker, and interactive
  `/exit` → `claude -c`. These need a real terminal.
- Whether a fresh interactive session on this machine would open in auto or Manual.
