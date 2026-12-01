# Writer brief: Claude Code Master Class modules

You are writing one module of a Claude Code course for developers who can already code but are
new to Claude Code. The course goes from zero to pro: modules 1–6 are the core 1-day track and
modules 7–12 are the advanced track.

## Paths

- Course repo (READ ONLY for you): `/home/dev/repo/va/tasks/development/projects/AI/claude-code-masterclass`
  - Model module to copy in shape, tone and depth: `modules/01-setup/` (README.md, exercises.md,
    slides.md, DRYRUN.md). Read all of it before you write.
  - Templates: `templates/module-README.md`, `templates/exercises.md`, `templates/slides.md`
  - Theme (`.prompt` box for "type this"): `theme/masterclass.css`
  - Checker: `tools/check_modules.py`
- Your staging root: `S=/home/dev/repo/va/tasks/development/projects/AI/claude-code-masterclass/work/staging/NN`
  Write your module to `$S/modules/NN-slug/` (README.md, exercises.md, slides.md, DRYRUN.md, and
  copy SOURCES.md there from the research file you're given). Do NOT write into the course repo.
  The orchestrator moves the module in after review.
- Check: `python3 <repo>/tools/check_modules.py "$S"` must print `OK`.
- Practice repos for dry runs: `/tmp/cc-mcNN/` (NN = your module number). They must NOT be inside the
  scratchpad: Claude Code 2.1.333 refuses to load CLAUDE.md, rules and similar files from inside a
  session scratchpad ("not loading …: it … is in a session's scratchpad"), which would break every
  loading test. Delete `/tmp/cc-mcNN/` when you're done, after DRYRUN.md is written.
- `claude -p --debug "prompt"` swallows the prompt as a debug filter. Put the prompt first.

## Hard rules

1. **Facts come only from the module's SOURCES.md.** Every claim about Claude Code (commands,
   flags, keys, settings, file paths, behaviour, versions) must match a row in it. Keep each row's
   qualifiers ("can", "if eligible", "once approved"); never upgrade "can" to "will". Never use
   anything on its UNVERIFIED list. Flag version-sensitive facts inline, e.g. "(v2.1.283+)".
   If you want to say something that isn't in SOURCES.md, leave it out and list it in your report.
   You may point to earlier modules ("see Module 3") without restating their facts.
2. **Structure:** follow the template exactly.
   - **README.md:** `# Module N: Title`, then the stamp line
     `Verified against Claude Code 2.1.333 on 2026-12-02`, then `## What you'll be able to do`
     (3 bullets), `## Concepts` (one `###` per concept), `## Demo script`, `## Common mistakes`,
     `## Checkpoint` (4–5 questions, answers in `<details>`), `## Further reading`
     (official doc URLs from SOURCES.md only).
   - **exercises.md:** 4–5 exercises (`### Exercise N.M: Title`), each with all six bold
     fields: **Goal:**, **Setup:**, **Do:**, **Done when:**, **Stretch:**, **If stuck:**.
   - **slides.md:** 12–16 slides, one idea each, ≤ ~6 body lines. The title slide carries
     `<!-- _class: title -->`. Every other slide has `<!-- see: <exact README ## or ### heading> -->`.
     Demo prompts go in `<div class="prompt">` plus a fenced block, as in Module 1. Remove template
     guidance comments.
3. **Exercises are language-agnostic.** They work on any git repo the learner picks (the practice repo
   from Module 1). Every **Done when** is observable: a file exists, a command prints X, a hook
   fired, a test passes. Never "you understand X". Prompts are shown verbatim in fenced blocks.
   Exercises that change config tell the learner to work on a branch, and say how to undo the change.
4. **Tone:** plain, direct, second person, short paragraphs. No hype words ("powerful",
   "seamless", "revolutionary", "unlock"). Few em dashes. Practical over complete: teach the 20%
   used 80% of the time, then point to the docs.
5. **Pro-level depth (advanced modules 7–12):** go deeper. Real-world patterns, trade-offs and
   failure modes, plus at least one exercise that combines this module with earlier ones. Still,
   only sourced facts.

## Dry run (DRYRUN.md)

Perform every exercise step that can run non-interactively on this machine, inside `/tmp/cc-mcNN/`,
and log it. You are running inside Claude Code yourself, so interactive TUI steps can't be
driven; use `claude -p` to stand in where that's meaningful, and mark each step as **performed
literally / simulated / docs-only**. Claude Code 2.1.333 is installed and signed in. Rules:
- Create your own tiny practice repo (e.g. a 2-file Python package with a `python3 -m unittest`
  test). Don't run code you downloaded.
- Never change the real user config: `~/.claude/settings.json`, `~/.claude/CLAUDE.md`,
  `~/.claude/skills`, `~/.claude/agents`, user-scope MCP servers, installed plugins, or git
  global config. Use project or local scope inside the practice repo only. When an exercise
  needs user scope, mark it docs-only.
- Don't push anywhere, create GitHub repos, open PRs, or spend money beyond small `claude -p` runs
  (keep them few and short; add `--max-turns` where SOURCES supports it).
- Redact account emails, org names and tokens from anything you log.
Fix any exercise step that failed or was ambiguous. DRYRUN.md holds a date, the version, the
practice repo, and per exercise a table `step | literally/simulated/docs-only | observed | result`,
then "Changes made" and "Not verified".

## Before reporting

- Run `python3 <repo>/tools/check_modules.py "$S"` and get OK.
- Self-review: every Claude Code claim traces to a SOURCES row (no upgraded qualifiers, nothing
  UNVERIFIED), and every Done-when is observable on any repo.
- Report briefly: the files written, slide count, the check output, the dry-run summary, claims
  you left out for lack of a source, and any concerns.
