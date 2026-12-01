# Claude Code Master Class: Design

Date: 2026-12-01
Status: approved (brainstorming session, 2026-12-01)

## Goal

Take developers who are new to Claude Code from their first session to confident, advanced use,
through a hands-on repo of lessons and exercises plus a slide deck for live teaching.

## Decisions

| Question | Decision |
|----------|----------|
| Audience | Developers new to Claude Code (they can already code) |
| Format | Hands-on repo + lessons **and** a slide deck / live workshop |
| Scope | Core 1-day intensive (modules 1–6) + advanced multi-week track (modules 7–12) |
| Practice stack | Language-agnostic: exercises run on any repo the learner picks |
| Approach | **A: one source, both outputs.** Lessons are written once in markdown; slides are a condensed sibling built with Marp |

Rejected: separate repo and deck (B: two places to update on every feature change); deck-first
(C: thin hands-on content).

## Curriculum

### Core track: 1-day intensive (~7h)

1. **Setup and first session**: install, auth, permission modes, first task on your own repo
2. **Talking to an agent**: specific prompts, @-mentions, images, interrupting and correcting, `/clear` vs `/compact`
3. **CLAUDE.md and memory**: project, user and local scopes; what belongs in them and what doesn't; `/init`
4. **The core loop**: explore → plan (plan mode) → implement → verify with tests; checkpoints and rewind
5. **Making it yours**: settings and permissions, slash commands, skills, hooks
6. **Reaching out**: MCP servers, subagents, when to delegate

### Advanced track: multi-week

7. Headless mode and the Agent SDK
8. GitHub and CI: PR review, Actions integration
9. Parallel work: worktrees, background agents, fan-out
10. Plugins: packaging skills, hooks and commands for a team
11. Safety and governance: permissions, sandboxing, secrets, review gates
12. **Capstone**: drive a real feature on your own repo from goal to merged PR

## Repo layout

```
claude-code-masterclass/
  README.md                 course overview, tracks, how to use
  modules/
    01-setup/
      README.md             the lesson: concept, demo script, common mistakes, checkpoint
      exercises.md          language-agnostic exercises (template below)
      slides.md             Marp deck condensed from README.md
    02-talking-to-an-agent/
    ...
  theme/masterclass.css     shared Marp theme
  templates/                module + exercise templates
  build.sh                  renders slides to dist/; --check validates modules
  dist/                     gitignored build output
  docs/plans/               design and implementation plans
```

## Slides build

- Marp (`npx @marp-team/marp-cli`), with no global install. Outputs HTML, PDF and PPTX into `dist/`.
- `slides.md` has one idea per slide; speaker notes in `<!-- -->` point back to the README section.
- Demo slides show the exact prompt to type, so the presenter can demo live or fall back to a screenshot.
- `build.sh --check` fails if a slide has no matching README heading or the module lacks a
  `Verified against Claude Code <version>` stamp.

## Exercise format

```
### Exercise N.M: <title>
Goal:       one sentence
Setup:      what to have open (any repo with at least one test)
Do:         numbered steps, with prompts shown verbatim
Done when:  an observable check (a file exists, a test passes, a hook fired)
Stretch:    optional harder variant
If stuck:   the most common failure and its fix
```

- Every "Done when" can be checked on any repo.
- Module 1 includes "pick your practice repo": has tests, small enough to read, under git; the
  fallback is cloning a small open-source project.
- Each module ends with a 3–5 question checkpoint, with answers in a collapsed `<details>`.

## Definition of done (per module)

1. **Facts verified:** each feature claim checked against current Claude Code docs; version stamp set.
2. **Dry run:** the exercises are actually performed on a sample repo in a scratch copy.
3. **Fresh-reader review:** an independent reviewer reads it as a newcomer and flags gaps (gauntlet-loop pattern).
4. **`build.sh --check` passes** and the slides render.

## Build order

1. Repo skeleton, templates, theme, `build.sh`.
2. **Pilot:** Module 1 end to end, with all four checks. The owner reviews it.
3. Only after the pilot is approved: modules 2–6, then 7–12.

## Out of scope (for now)

- Video recordings, an LMS/quiz platform, and a shared starter app.
- Publishing or pushing to any remote (only when the owner asks).
