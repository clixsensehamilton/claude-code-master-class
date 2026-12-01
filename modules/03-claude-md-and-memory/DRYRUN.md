# Module 3 dry run

- **Date:** 2026-12-02 (log timestamps show 2026-12-01 UTC)
- **Claude Code:** 2.1.333 (native install, linux-x64 under WSL 2), already signed in
- **Run by:** a Claude Code agent session. Interactive TUI steps (`/memory`, `/context all`,
  permission prompts, `/exit`) can't be driven from inside a session, so they were stood in for with
  `claude -p` (headless) or checked against SOURCES.md only. Each row says which.
- **Practice repo:** `calc`, a 2-module Python package (`calc/ops.py` with `add` and `divide`),
  `tests/test_ops.py` with 3 `unittest` tests, a README naming `python3 -m unittest`, and a
  `.gitignore` for `__pycache__/`. `git init`, one commit on `main`, then branch `claude-memory`.
  It was first built in the staging `practice/` folder, then **moved to `/tmp/cc-mc03/calc`** (see
  "Environment finding" below). A snapshot of the finished repo is back in the staging
  `practice/calc`, and the `/init` output is kept as `practice/calc-CLAUDE.init.md`.
- **User scope:** never touched. No `~/.claude/CLAUDE.md`, `~/.claude/rules/` or settings were
  created or changed. The one auto memory folder the run created
  (`~/.claude/projects/<practice repo>/memory/`) was deleted at the end.

Key: **literal** = performed as written; **simulated** = stood in for with `claude -p`;
**docs-only** = not performable headless, checked against SOURCES.md.

## Environment finding

The first rule test (3.2) failed: Claude answered `feature/add-multiply`. `claude -p --debug`
showed every CLAUDE.md, `.claude/CLAUDE.md`, `CLAUDE.local.md` and `AGENTS.md` under the session
scratchpad being skipped with "not loading …: it, or what it links to, is in a session's
scratchpad … To load it, move it out of that folder." This is specific to running the dry run from
inside an agent session's scratchpad, not something a learner meets in their own repo, so the course
doesn't mention it. After moving the repo to `/tmp/cc-mc03/calc`, the same question returned a
`cc/` name. The failed run is a useful control: without the file in context, Claude picked
`feature/…`.

## Exercise 3.1: Generate a CLAUDE.md with /init

| Step | How | Observed | Result |
|------|-----|----------|--------|
| Setup: `git switch -c claude-memory` | literal | `Switched to a new branch 'claude-memory'` | pass |
| 1–2. `claude`, `/init`, approve write | simulated: `claude -p --permission-mode acceptEdits "/init"` | About 25 s. Claude wrote a 30-line file with Project, Commands (all tests, one module, one test), Structure and Conventions sections, and summarized it. It said it hadn't run the tests (Bash needed approval headless) and found no Cursor, Copilot, Codex or Gemini config | pass |
| 3. `git status` finds the file | literal | `?? CLAUDE.md` | pass |
| 4. Mark keep / cut / check | literal | Keep: test commands, "new ops must be exported from `__init__.py`". Cut: the Project paragraph and the Structure list (layout Claude can read). The Conventions lines were correct but derivable | pass |
| 5. Commit | literal | Committed with the trimmed version in 3.2 instead (no separate commit of the raw file); exercise keeps the separate commit so 3.2 shows a diff | pass |
| Done when | literal | New untracked CLAUDE.md shown by `git status` | pass |
| Stretch: `/context all` | docs-only | Interactive only | n.a. |
| If stuck: existing CLAUDE.md | docs-only | Matches SOURCES (/init suggests improvements instead of overwriting) | n.a. |

## Exercise 3.2: Trim, add a rule, prove it

| Step | How | Observed | Result |
|------|-----|----------|--------|
| 1–3. Trim, add branch rule, `wc -l`, commit | literal | 30 lines → 14 lines | pass |
| 4. New session, ask the branch question | simulated: `claude -p` with the exact exercise prompt | `cc/add-input-validation` | pass |
| Control (in the scratchpad, CLAUDE.md not loaded) | simulated | `feature/add-multiply` | as expected |
| Prompt without "Don't read any files" | simulated | One run (prompt said "following this project's rules") answered `cc/add-multiply` and said it went "by the project's branch rule in CLAUDE.md" while the file was **not** loaded, so it found it by reading the file. Exercise and demo prompts now forbid reading files, and If-stuck explains why | fixed |
| Done when | literal + simulated | Fewer lines than the `/init` version; answer starts with `cc/` | pass |
| Stretch: `/context all`, `/doctor prompt-audit` | docs-only | Interactive only | n.a. |

## Exercise 3.3: @import

| Step | How | Observed | Result |
|------|-----|----------|--------|
| 1–2. `docs/conventions.md`, `@docs/conventions.md` in CLAUDE.md | literal | Files written, committed | pass |
| 3. Ask where to record a change | simulated: exact exercise prompt (an earlier run used "I just changed what divide returns") | "Add one line to `docs/CHANGES.md`, at the top … Start the line with the date as YYYY-MM-DD". No approval dialog (the import is inside the repo) | pass |
| Done when | simulated | Names `docs/CHANGES.md` and the date format, no files read | pass |
| Stretch: `CLAUDE.local.md` + `.gitignore` | docs-only | Not run; plain git behaviour plus SOURCES (local scope, add to `.gitignore`) | n.a. |

## Exercise 3.4: Path-scoped rule

| Step | How | Observed | Result |
|------|-----|----------|--------|
| 1. `.claude/rules/tests.md` with `paths: ["tests/**/*.py"]` | literal | Written, committed | pass |
| 2–3. Ask for one test, `git diff` | simulated: `claude -p --permission-mode acceptEdits "Add a test that add() works with negative numbers. Don't run the tests."` | Diff adds `test_add_negative_numbers` with `# Covers: add() handles negative operands, alone and mixed with positives.` directly above. Claude also applied the imported conventions (decided a new test isn't a user-visible change) | pass |
| Done when | literal | `Covers:` line present; `python3 -m unittest` → `OK`. Test reverted with `git checkout` afterwards | pass |
| If stuck: broken YAML + `claude --debug` | literal: removed a closing quote, ran `claude -p "Reply with the word ok." --debug` | The debug log contained `[WARN] Failed to parse YAML frontmatter: YAML Parse error: Unexpected EOF`. It was written to the debug log file, not to the terminal output of `-p`. Rule restored afterwards | pass |
| Note on `--debug` | literal | `claude -p --debug "prompt"` failed with "Input must be provided…": `--debug` took the prompt as its filter argument. Putting the prompt first worked. Not in the exercise (which runs `claude --debug` interactively) | n.a. |
| Stretch: rule in a subfolder | docs-only | Matches SOURCES (rules discovered recursively) | n.a. |

## Exercise 3.5: What's loaded, and auto memory

| Step | How | Observed | Result |
|------|-----|----------|--------|
| 1. `/context all` | docs-only | Interactive only | n.a. |
| 2. `/memory` list | docs-only | Interactive only. Warnings about creating missing files and the toggle writing user settings come from SOURCES | n.a. |
| 3. "Remember that I prefer short test names." | simulated: `claude -p` | "I've saved that to memory". Created `MEMORY.md` (one index line) and `short-test-names.md` with frontmatter `type: feedback`, under `~/.claude/projects/-tmp-cc-mc03-calc/memory/`, matching the path rule in SOURCES | pass |
| 4. `ls` + `grep -ril "test name"` | literal | `grep` printed the `MEMORY.md` path (the index line is "Short test names"); the topic file says "test method names" and didn't match, which the Done-when allows | pass |
| Done when | literal | Satisfied | pass |
| Stretch (user scope) | docs-only | Never run against the real `~/.claude`. The backup / append / undo snippet was run with `HOME` set to a throwaway folder, for both "no file before" and "file existed" cases: each ended with the original state | pass |
| Cleanup | literal | The created memory folder was deleted | done |

## README demo script

| Step | How | Observed | Result |
|------|-----|----------|--------|
| 1–2. `/init`, `git status` | simulated (as 3.1) | As 3.1 | pass |
| 3–4. Rule, restart, prove | simulated (as 3.2) | Prompt changed to forbid reading files after the finding in 3.2 | fixed |
| 5. `/context all` | docs-only | Interactive only | n.a. |
| 6. Path-scoped rule | simulated (as 3.4) | As 3.4 | pass |
| 7. Remember, `/memory` | simulated / docs-only | As 3.5 | pass |

## Changes made

- **exercises.md 3.2, README demo step 4, slides:** the proving prompt says "Don't read any files or
  run any commands"; If-stuck explains that without it Claude may find the rule by opening the file.
- **exercises.md 3.2 If-stuck:** names `feature/…` as the typical answer when the file isn't loaded
  (seen in the control run).
- **exercises.md 3.5 Done when:** accepts a match in `MEMORY.md`, a topic file, or both, since the
  wording differs between them.
- **exercises.md 3.5 Stretch:** checks the user file by behaviour (British spelling) rather than by
  `/context all`, because SOURCES only documents Memory files for the project CLAUDE.md.

## Not verified

- `/context all`, `/memory` (list, toggle, auto memory view), the `Loaded` line for subdirectory
  files, the external-import approval dialog, the `/status` length warning, `/doctor prompt-audit`
  and `CLAUDE_CODE_NEW_INIT=1`. These need a real terminal.
- Where `/init` writes its file in general. In this run it wrote `CLAUDE.md` at the repo root, but
  the docs don't state the path, so the course tells learners to use `git status`.
- Whether the interactive `/init` asks before writing; headless it wrote under `acceptEdits`.
- Whether auto memory is on by default for `-p` sessions in general (it saved here).
