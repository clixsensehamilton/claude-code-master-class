# Goal card: Module __NN__ (__SLUG__) review

Source: the owner's instruction of 2026-12-02 ("continue the modules up to pro level … complete it")
and the plan `docs/plans/2026-12-02-modules-2-12.md`. The definition of done is Module 1's (design doc,
"Definition of done").

Module under review: `__S__/modules/__NN__-__SLUG__/` (a staging copy. The course repo is
`/home/dev/repo/va/tasks/development/projects/AI/claude-code-masterclass`, and its
`modules/01-setup/` is the reference model.)

## Scope
- **May edit:** `README.md`, `exercises.md`, `slides.md` and `DRYRUN.md` in the module folder above.
- **Must not edit:** that folder's `SOURCES.md` (the fact authority), anything in the course repo,
  or the user's Claude config.

## Requirements
- **R1: a newcomer can complete it alone.** A developer who has finished the earlier modules
  can complete every exercise in `exercises.md` using only this module's `README.md` and
  `exercises.md` plus the earlier modules. Specifically:
  - every step says exactly what to type or do;
  - every Claude Code term, command, key, setting or file an exercise relies on is explained in
    `README.md`, or explicitly pointed to in an earlier module;
  - no step depends on information that exists only in `slides.md`, `SOURCES.md` or `DRYRUN.md`.
- **R2: every claim is sourced.** Every claim about Claude Code's behaviour, commands, flags,
  keys, settings, files, modes or versions in `README.md`, `exercises.md` and `slides.md` matches a
  row in this module's `SOURCES.md`. Qualifiers are kept ("can" never becomes "will", and
  conditions are not dropped). The claims are a set: enumerate them.
- **R3: nothing unverified is used.** No item from SOURCES.md's `## UNVERIFIED` list is stated or
  taught.
- **R4: every check is observable on any repo.** Each exercise's **Done when** is an observable
  check that works on any git repo in any language. Exercises that change config say how to undo it.
- **R5: the module check passes.** `python3 /home/dev/repo/va/tasks/development/projects/AI/claude-code-masterclass/tools/check_modules.py __S__`
  prints `OK` and exits 0.
- **R6: the dry run is honest.** `DRYRUN.md` exists, marks each step as literally / simulated /
  docs-only, and its "performed literally" claims are plausible for this machine. Exercise fixes it
  reports are reflected in `exercises.md`. It contains no account emails or tokens.
- **R7: depth and tone.** The module matches Module 1's structure and plain tone (no hype words:
  powerful, seamless, revolutionary, unlock). __DEPTH__

## Done when
- A reviewer reading as the target learner finds no blocking gap (R1).
- Each claim maps to a SOURCES row, with no unmatched or overstated claims (R2).
- A search for each UNVERIFIED item finds none taught (R3).
- Each Done-when is listed with why it is observable on any repo (R4).
- The checker prints OK, exit 0 (R5).
- DRYRUN.md is checked as in R6.
- A tone and depth read finds no blocking issue (R7).

## Out of scope
- Re-verifying facts against the live docs (SOURCES.md is the authority).
- Interactive-only behaviour that can't be performed here.

## Decisions (owner; do not re-litigate)
- The audience is developers new to Claude Code; exercises are language-agnostic.
- Facts come only from SOURCES.md (Claude Code 2.1.333, verified 2026-12-02).
- Plain, direct, second person, no hype.
