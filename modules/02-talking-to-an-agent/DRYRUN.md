# Module 2 dry run

- **Date:** 2026-12-02
- **Claude Code:** 2.1.333 (native install, linux-x64 under WSL 2), already signed in on a
  subscription
- **Run by:** a Claude Code agent session. Interactive TUI steps can't be driven from inside a
  session, so they were stood in for with `claude -p` (headless) or checked against SOURCES.md only.
- **Practice repo:** `calc`, made for the run in a scratch folder outside the course repo:
  `calc/ops.py` with `add`, `divide` and `average` (`average([])` raises `ZeroDivisionError`, the
  planted edge case), `calc/__init__.py`, `tests/test_ops.py` with 3 `unittest` tests, a README
  naming `python3 -m unittest`, a `.gitignore` for `__pycache__/`. `git init`, one commit on
  `main`, then `git switch -c claude-practice`. Tests: `OK`.
- **Cost:** 18 `claude -p` runs in all, 8 of them bare slash commands (`/context`, `/compact`,
  `/clear`, `/usage`, `/status`, `/effort`). One attempt was refused by the plan's 5-hour usage limit
  and re-run once the limit reset.

Key: **literal** = performed as written; **simulated** = stood in for with `claude -p`;
**docs-only** = not performable headless, checked against SOURCES.md.

## Exercise 2.1: Vague versus specific

| Step | How | Observed | Result |
|------|-----|----------|--------|
| 1. Vague prompt | simulated: `claude -p --permission-mode acceptEdits --allowedTools "Bash(python3 -m unittest*)" "fix the edge cases in calc/ops.py"` | 7 turns. Claude picked three edge cases itself: `divide` by zero now raises `ValueError` (it used to raise `ZeroDivisionError`, a behaviour change), `average([])` raises `ValueError`, and `average` accepts generators. Added 4 tests, ran the suite (7 OK), and flagged the `divide` change as a decision for the user | pass |
| 2. `git diff --stat`, `git stash -u` | literal | `calc/ops.py` +5, `tests/test_ops.py` +15: 2 files, 20 insertions. Stash left a clean tree | pass |
| 3. `/clear` | simulated (a new `-p` run is a fresh conversation) | n.a. | n.a. |
| 4. Specific prompt | simulated, same flags: "average() in calc/ops.py raises ZeroDivisionError when it gets an empty list. It should return 0.0 instead. Write a failing test ... Change nothing else. Run python3 -m unittest and show me the command you ran and its output." | 7 turns. One test, one 2-line guard. It reported the test failing first with `ZeroDivisionError` at `calc/ops.py:10`, then printed the command `python3 -m unittest` and its output (`Ran 4 tests ... OK`), and said those were the only changes | pass |
| 5. `git diff --stat` | literal | 2 files, 5 insertions (against 20 for the vague run) | pass |
| Done when | literal | Two diffstats to compare; the specific answer contains the test command and its output | pass |
| Stretch: Up / Ctrl+R | docs-only | Interactive only | n.a. |
| If stuck: undo | literal | `git restore .` + `git stash drop` returned the repo to a clean tree. The first draft of the If-stuck mixed `git restore` and `git clean -n` and didn't undo the specific run's new files cleanly; rewritten to stash both and drop per `git stash list` | fixed |

## Exercise 2.2: Point at files with @

| Step | How | Observed | Result |
|------|-----|----------|--------|
| 1. `@calc/ops.py` question | simulated: `claude -p "Using only @calc/ops.py, which function would fail on an empty list? Name the file and quote the line."` | 1 turn and no Read tool call, so the file's content arrived with the prompt. Named `average` in `calc/ops.py`, quoted `return sum(values) / len(values)` at `calc/ops.py:10` | pass |
| 2. `grep -n` the quote | literal | `10:    return sum(values) / len(values)`, same line number | pass |
| 3. `@tests/` (folder) | simulated on Haiku at low effort | 2 turns: Claude got the listing, then read the file itself, and listed `__init__.py` and `test_ops.py` with what each holds. Matches SOURCES (a folder gives a listing; reading contents took a tool call) | pass |
| Path menu, Tab to accept | docs-only | Interactive only | n.a. |
| Done when | simulated | Quoted line found by `grep -n` at the given number; folder answer lists its files | pass |

## Exercise 2.3: Interrupt and redirect

| Step | How | Observed | Result |
|------|-----|----------|--------|
| 1–3. Queue a message, Esc and redirect | docs-only | Queueing and Esc need a live TUI. Steps checked against SOURCES section 4 (queued message delivered when tool calls finish; Esc keeps work; Esc on a permission prompt declines). On a repo as small as `calc` the summary finishes in a few seconds, so If-stuck says to queue straight after sending | n.a. |
| Stretch: Up to edit a queued message, `/btw` | docs-only | Interactive only | n.a. |

## Exercise 2.4: Read /context, then compact and clear

| Step | How | Observed | Result |
|------|-----|----------|--------|
| Build up context | simulated: one `-p` run that read all 5 files and summarised them (6 turns) | Session resumed by ID for the next steps (`claude -p -r <id>`) | pass |
| 1. `/context` | simulated (`-p -r <id> "/context"`) | Works headless and prints the breakdown table. Total **38k / 400k**, Messages **22.8k** | pass |
| 2. `/compact focus on ...` then `/context` | simulated | `/compact` returned an empty result and kept the same session ID. Then total **36.5k**, Messages **21.3k** | pass |
| 3. `/clear` then `/context` | simulated | `/clear` returned a new session ID; `/context` on it: total **17.1k**, Messages **1.9k** | pass |
| Done when | simulated | Smaller after `/compact`, smaller again after `/clear` | pass |
| Finding | simulated | An earlier, smaller try (one 1-turn conversation, then `/compact`) did not show a clean drop. The drop is small in a short session, which fits SOURCES (up to five recently read files are re-read after compaction). Setup now says to keep the 2.3 session, If-stuck explains the small drop, and the demo script says to expect it | fixed |
| Stretch: `/usage` | simulated (`claude -p "/usage"`) | Works headless; on this subscription it shows plan usage bars and a breakdown by skill, subagent and plugin (figures not logged). Reset on `/clear` not checked | partial |

## Exercise 2.5: One task on another model and effort

| Step | How | Observed | Result |
|------|-----|----------|--------|
| 1. `claude --model haiku --effort low` | simulated: same flags with `-p` | Both flags accepted. The JSON result's model usage listed only `claude-haiku-5-5`; 1 turn, about a fortieth of the cost of the same-sized Opus run in 2.2 | pass |
| 2. `/status` | docs-only | Headless prints `/status isn't available in this environment.` SOURCES says it shows the model interactively | n.a. |
| 2. Quick `@` question | simulated | Correct answer (`average([2, 4])` returns `3.0`) | pass |
| 3. Plain `claude`, `/status` | docs-only | Flags apply to one session only; nothing saved. Default runs in this dry run used `claude-opus-5-5`, so a flag-free start was back on the usual model | pass |
| Stretch: `/model` + `s`, `/effort`, `/effort auto` | docs-only | `claude -p "/effort"` prints a usage line listing low, medium, high, xhigh, max and auto, matching SOURCES. Picker not drivable headless | n.a. |

## README demo script

| Step | How | Observed | Result |
|------|-----|----------|--------|
| 1. `/context` baseline | simulated | Table shows system prompt, MCP tools, skills and custom agents before any user message | pass |
| 2–3. Vague, then specific | simulated (as 2.1) | As 2.1; the "Expected" text quotes what the dry run saw | pass |
| 4. Queued correction | docs-only | As 2.3 | n.a. |
| 5. Compact and compare | simulated (as 2.4) | As 2.4; "Expected" warns the drop is small in a short session | pass |
| 6. Haiku at low effort | simulated (as 2.5, via flags) | As 2.5. The demo uses the picker + `s` so the room sees it; not drivable headless | partial |
| 7. `/usage` | simulated | Plan usage bars on a subscription | pass |
| 8. Ctrl+R | docs-only | Interactive only | n.a. |

## Changes made

- **exercises.md, 2.1 If stuck:** undo rewritten: stash the specific result too, then drop stashes
  by `git stash list`.
- **exercises.md, 2.4 Setup and If stuck:** keep the 2.3 session so there is something to compact;
  explain that the drop after `/compact` is small in a short session.
- **exercises.md, 2.3 If stuck:** on a small repo, queue the redirect right after sending.
- **exercises.md, 2.5:** uses the launch flags as the main path so nothing is saved; the picker and
  `/effort` are in Stretch, with `/effort auto` and `/model` + Enter as the undo.
- **README.md, Demo script steps 2 and 5:** "Expected" text written from what this run saw.

## Not verified

- Every interactive key: the `@` path menu and Tab, image paste and drag and drop (and drag and
  drop on WSL in particular), Esc mid-turn, queued messages, Ctrl+Enter, Up to edit a queue,
  `/btw`, Ctrl+R, Esc Esc draft save, Up after Ctrl+C, Alt+P, the `/model` picker and its `s` key,
  the `/effort` slider.
- `/status` output (unavailable headless).
- That `/usage` totals reset on `/clear`.
- Automatic compaction near the limit, and `/autocompact`.
- `ultrathink` raising a turn to xhigh.
