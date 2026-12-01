# Module 5 dry run

- **Date:** 2026-12-02
- **Claude Code:** 2.1.333 (native install, linux-x64 under WSL 2), already signed in
- **Run by:** the orchestrating Claude Code session. Interactive steps (`/permissions`, `/status`,
  `/skills`, `/hooks`, the trust dialog, the status line, `/output-style`) can't be driven from inside
  a session, so they were stood in for with `claude -p` or checked against SOURCES.md only.
- **Practice repo:** `/tmp/cc-mc05`, a 1-module Python package (`calc/ops.py` with `add`,
  `tests/test_ops.py` with one `unittest` test) on branch `claude-practice`, repo-local git
  identity. Every config file was written under its `.claude/`. No user-scope file was changed.
  Deleted after this file was written.
- **`jq`:** not installed on this machine, and there was no way to install it without root or a
  downloaded binary. A 6-line Python stand-in that only answers
  `jq -r '.tool_input.file_path // empty'` was put on `PATH` for the hook runs, so those rows are
  **simulated**. The status line command was not run.

Key: **literal** = performed as written; **simulated** = stood in for with `claude -p` (or the jq
stand-in); **docs-only** = not performable headless, checked against SOURCES.md.

## Exercise 5.1: Rules that stop the prompts

| Step | How | Observed | Result |
|------|-----|----------|--------|
| Setup: fake `.env` | literal | Created | pass |
| 1. `.claude/settings.json` with allow + deny | literal | Written | pass |
| 2. Trust dialog | docs-only | Headless, the untrusted folder printed: `Ignoring 1 permissions.allow entry from .claude/settings.json: this workspace has not been trusted.` This matches the SOURCES row (allow waits for trust; deny applies at once), and is why step 2 tells the learner to accept the dialog | pass |
| 4. Run tests, read `.env` (untrusted) | simulated: `claude -p` | Tests needed approval (allow ignored); `.env` read denied. Claude said it would not work around the deny with `cat` | pass (deny) |
| 4. Run tests (allow applied) | simulated: same file passed with `--settings .claude/settings.json` | `python3 -m unittest -v` ran without approval; `OK` | pass |
| 3. `/permissions` | docs-only | Interactive only | n.a. |
| If stuck: `cat` is a different tool | docs-only | Claude chose not to use `cat` here, but SOURCES gives no row saying a `Read` deny covers Bash; the exercise says not to rely on it | n.a. |

## Exercise 5.2: Your first skill

| Step | How | Observed | Result |
|------|-----|----------|--------|
| 1. Docs `diff-summary` skill | literal | Written to `.claude/skills/diff-summary/SKILL.md` | pass |
| 2. Change a file | literal | Added `divide` with no test | pass |
| 3. `/diff-summary` | simulated: `claude -p "/diff-summary"` | Two bullets on the change, then risks (no zero check, float result, no tests). It also flagged the untracked `.env` | pass |
| 3. `/skills` | docs-only | Interactive only | n.a. |

## Exercise 5.3: A skill that takes arguments

| Step | How | Observed | Result |
|------|-----|----------|--------|
| 1. `explain-file` skill | literal | Written | pass |
| 2. `/explain-file calc/ops.py "new to this codebase"` | simulated: `claude -p` | Explained `calc/ops.py` for a newcomer, with an easy-to-miss point (string joining). Said no files changed | pass |
| Done when: no files changed | literal (`git status`) | Only `.claude/` and `.env` untracked | pass |
| Stretch: one argument | not run | Behaviour of a leftover `$1` is from SOURCES | n.a. |

## Exercise 5.4: A hook that always blocks

| Step | How | Observed | Result |
|------|-----|----------|--------|
| 2–3. Script, `chmod`, hand test **without jq** | literal | `jq: command not found`, then `exit=0`. The script blocks nothing when `jq` is missing. Setup now says to check `jq --version` first, and step 3 tests the script by hand | fixed |
| 3. Hand test with jq stand-in | simulated | `Blocked: ... matches protected pattern ...`, `exit=2` | pass |
| 4–5. Register, ask for the edit (without jq) | literal | The edit went through: the hook ran, failed to read the path, exited 0 | fixed (as above) |
| 4–5. Register, ask for the edit (jq stand-in) | simulated: `claude -p --permission-mode acceptEdits` | Claude: "A PreToolUse hook ... blocked the edit". File unchanged. Hooks ran in `-p` in the untrusted folder, matching SOURCES ("In `-p` or SDK sessions the folder is treated as trusted") | pass |
| Stretch: `PostToolUse` log | simulated (jq stand-in) | After one edit, `.claude/edits.log` held the edited file's absolute path | pass |
| `/hooks` | docs-only | Interactive only | n.a. |

## Exercise 5.5: Status line and output style

| Step | How | Observed | Result |
|------|-----|----------|--------|
| All steps | docs-only | Status line and output style are interactive. Keys, the inline command and where the style is saved match SOURCES | n.a. |

## README demo script

| Step | How | Observed | Result |
|------|-----|----------|--------|
| 2. Rules | simulated (5.1) | As above | pass |
| 3. Skill | simulated (5.2) | As above | pass |
| 4. Hook | simulated (5.4) | First draft demoed the hook on `.env`. A `Read(./.env)` deny also blocks Edit and Write on it, so the deny rule, not the hook, would block. Demo now uses `do-not-edit.txt` | fixed |
| 1, 5, 6 | docs-only | Interactive only | n.a. |

## Changes made

- **exercises.md 5.4:** `jq --version` in Setup, and a hand test of the script (step 3), because
  without `jq` the docs' script silently allows every edit.
- **README.md demo step 4:** protect `do-not-edit.txt`, not `.env`, so the hook is what blocks.
- **README.md demo step 5 and exercise 5.5:** switch back by running `/output-style` and picking
  Default; `/output-style default` is not in SOURCES.
- **exercises.md 5.5 Stretch:** replaced "run `/statusline`" with a `padding` change, because SOURCES
  doesn't say which file `/statusline` writes to and it may be user scope.
- **exercises.md 5.1 If stuck:** says a `Read` deny is not a sandbox against `cat`.

## Not verified

- The trust dialog, `/permissions`, `/status`, `/skills`, `/hooks`, the status line, `/output-style`
  and the file it writes. These need a real terminal.
- The docs' hook script with the real `jq` (only with the stand-in).
- Whether Claude picks `diff-summary` unprompted (5.2 Stretch).
