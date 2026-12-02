# Claude Code Master Class

A hands-on course that takes developers from their first Claude Code session to confident,
advanced use. Each module has a lesson, exercises and a slide deck built from the same source.

## Who it's for

Developers who can already code but are new to Claude Code. The exercises are language-agnostic:
you run them on a repo of your choice.

## Tracks

### Core track (1 day, about 7 hours)

| # | Module | Status |
|---|--------|--------|
| 0 | Terms and a short history (optional primer) | done |
| 1 | Setup and first session | planned |
| 2 | Talking to an agent | planned |
| 3 | CLAUDE.md and memory | planned |
| 4 | The core loop: explore, plan, implement, verify | planned |
| 5 | Making it yours: settings, permissions, slash commands, skills, hooks | planned |
| 6 | Reaching out: MCP servers and subagents | planned |

### Advanced track (multi-week)

| # | Module | Status |
|---|--------|--------|
| 7 | Headless mode and the Agent SDK | planned |
| 8 | GitHub and CI | planned |
| 9 | Parallel work: worktrees and background agents | planned |
| 10 | Plugins | planned |
| 11 | Safety and governance | planned |
| 12 | Capstone: a real feature from goal to merged PR | planned |

## Using it as a learner

1. Clone this repo.
2. Pick a practice repo: one under git, with tests, small enough to read. Module 1 explains how
   to choose one.
3. New to AI? Skim Module 0 (terms and history) first. Then start at Module 1 in `modules/` and work through each module's `README.md`, then its
   `exercises.md`.

## Using it as a presenter

1. Run `./build.sh` to render every module's `slides.md`.
2. Open the decks in `dist/`.

Speaker notes on each slide point to the matching section of the module's `README.md`.

## Layout

- `modules/NN-slug/`: `README.md` (lesson), `exercises.md`, `slides.md` (Marp deck)
- `templates/`: module and exercise templates
- `theme/`: shared slide theme
- `tools/`: module checker used by `./build.sh --check`
- `docs/plans/`: design and implementation plans
