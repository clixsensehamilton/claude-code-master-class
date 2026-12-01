# Module 3: CLAUDE.md and memory

Verified against Claude Code 2.1.333 on 2026-12-02

Every session starts with a fresh context window, so anything Claude should know every time has
to be written down. This module shows where to write it (CLAUDE.md, rules and auto memory), how
those files load, and how to keep them short enough that Claude follows them.

## What you'll be able to do

- Generate a CLAUDE.md with `/init`, cut it down to what Claude can't work out from the code, and
  prove a rule in it is followed
- Split instructions with `@path` imports and path-scoped rules in `.claude/rules/`
- See what is loaded with `/context all` and `/memory`, and find what auto memory saved

## Concepts

### What CLAUDE.md is and when it loads

A CLAUDE.md file is a markdown file of persistent instructions for a project, your personal
workflow or your whole organization. Claude reads it at the start of every session. Each session
begins with a fresh context window; CLAUDE.md files and auto memory are what carry knowledge from
one session to the next.

How the files are found:

- **At launch**, Claude Code loads `CLAUDE.md` and `CLAUDE.local.md` from the directory you started
  in **and every directory above it**.
- **Subdirectories load later.** A CLAUDE.md in a folder below your working directory is not loaded
  at launch. It loads once Claude reads, writes or edits a file in that folder (a single-file
  `cat` or `head` counts as a read). When it loads, a `Loaded` line with its path appears in the
  terminal.
- **Files add up; they don't replace each other.** Everything found is concatenated into context,
  from the filesystem root down to your working directory, so the instructions closest to where you
  started are read last. In each directory, `CLAUDE.local.md` comes after `CLAUDE.md`.
- **It is context, not configuration.** CLAUDE.md arrives as a user message after the system
  prompt. Claude treats it as guidance; nothing enforces it.

Two details that save confusion:

- Block-level HTML comments (`<!-- ... -->`) in CLAUDE.md are stripped before it reaches Claude,
  so you can leave notes for humans. Comments inside code blocks are kept.
- After `/compact`, Claude re-reads the project-root CLAUDE.md from disk. Nested CLAUDE.md files
  and path-scoped rules load again when they are needed.

If a repo has an `AGENTS.md` and no CLAUDE.md, `.claude/CLAUDE.md` or `CLAUDE.local.md` in the
working directory or above, Claude Code reads the `AGENTS.md` instead (v2.1.277+).

### Scopes and where each file lives

| Scope | Location | Who it's for | Load order |
|-------|----------|--------------|------------|
| Managed policy | macOS `/Library/Application Support/ClaudeCode/CLAUDE.md`; Linux and WSL `/etc/claude-code/CLAUDE.md`; Windows `C:\Program Files\ClaudeCode\CLAUDE.md` | Every user on the machine | 1st |
| User | `~/.claude/CLAUDE.md` | You, in all your projects | 2nd |
| Project | `./CLAUDE.md` or `./.claude/CLAUDE.md` | The team, through source control | 3rd |
| Local | `./CLAUDE.local.md` (add it to `.gitignore`) | You, in this project only | 4th |

**Precedence means order, not override.** The scopes load from broadest to most specific, and all
of them end up in context together. A managed CLAUDE.md loads first, and developers can't exclude
it. If two files contradict each other, Claude may resolve the conflict arbitrarily, so the fix is
to remove the contradiction, not to rely on load order.

Use the scopes like this: commands and conventions the whole team needs go in the project file;
your own preferences for one repo go in `CLAUDE.local.md`; preferences you want everywhere go in
`~/.claude/CLAUDE.md`.

### Imports with @path

A CLAUDE.md can pull in another file with `@path/to/file`. The imported file is expanded and loaded
into context alongside the CLAUDE.md that references it.

```markdown
# calc

- Team conventions: @docs/conventions.md
- Git workflow: @docs/git.md
```

The rules:

- Relative and absolute paths both work. A relative path resolves against **the file containing the
  import**, not your working directory.
- Imported files can import others, up to four hops deep.
- For a path with spaces, put a backslash before each space. A path in quotes is not imported at all.
- An `@` inside a code span or a fenced code block stays literal, so `` `@README` `` is not an import.
- An import that resolves outside the working directory is **external**. The first time Claude Code
  meets external imports in a project, it shows an approval dialog listing the files. If you
  decline, they stay disabled and the dialog doesn't come back.
- Imports **don't save context**. The imported file loads together with the CLAUDE.md that imports
  it. They help you organize, not slim down.

### Rules files and path-scoped rules

For instructions that don't all belong in one file, put markdown files in `.claude/rules/` in your
project. Every `.md` file there is found, including in subfolders.

- A rule **without** `paths` frontmatter loads at launch, with the same priority as
  `.claude/CLAUDE.md`.
- A rule **with** `paths` frontmatter is path-scoped. It loads only when Claude reads, writes or
  edits a matching file (a single-file `cat` or `head` counts too).

```markdown
---
paths:
  - "src/api/**/*.ts"
---

# API rules

- Every endpoint validates its input before touching the database.
```

Patterns are relative to the directory that contains the `.claude` folder. Some examples:
`**/*.ts` (any depth), `src/**/*` (everything under `src`), `*.md` (anywhere), `/*.md` (the base
directory only), `src/components/*.tsx` (not subfolders). Brace expansion works too.

Things to know:

- `paths` is the only field Claude Code reads from a rule. Any other field is ignored without an
  error.
- If the frontmatter isn't valid YAML, the rule loads as if it had no `paths`, so it applies
  everywhere. `claude --debug` shows the parse error.
- Personal rules in `~/.claude/rules/` apply to every project on your machine and load before
  project rules. Neither set overrides the other.
- A rule is still always-in-context guidance. A multi-step procedure that only matters for some
  tasks fits better in a skill.

### Auto memory and /memory

Auto memory is the notes Claude saves for itself as it works, so you don't repeat yourself. Each
note has a type: `user`, `feedback`, `project` or `reference`. Claude skips anything it can derive
from the code or that your CLAUDE.md files already say.

- **On by default** in local sessions.
- **Where:** `~/.claude/projects/<project>/memory/`. The `<project>` part comes from the git
  repository, so worktrees and subfolders of one repo share a directory. It is machine-local and
  isn't shared across machines or cloud environments.
- **What's inside:** a `MEMORY.md` index with one line per memory, plus topic files.
- **What loads:** the first 200 lines or 25KB of `MEMORY.md`, whichever comes first, at session
  start. Topic files are not loaded at startup; Claude reads them when it needs them. (The limit is
  for `MEMORY.md` only. A CLAUDE.md that loads at launch is loaded whole if it is 4 MiB or smaller.)

**"Remember" vs "add to CLAUDE.md".** Asking Claude to *remember* something saves it to auto memory.
Asking it to *add something to CLAUDE.md*, or editing the file through `/memory`, writes to
CLAUDE.md. Use CLAUDE.md for what the team should share; auto memory is yours, on this machine.

**`/memory`** lets you edit CLAUDE.md files, turn auto memory on or off, and view auto memory
entries. Its list shows CLAUDE.md, CLAUDE.local.md and other memory locations across user and
project scopes, **including files that don't exist yet. Selecting one that doesn't exist creates
it.**

To turn auto memory off:

- for one project: set `"autoMemoryEnabled": false` in that project's settings
- for you, everywhere: use the toggle in `/memory`, which saves `autoMemoryEnabled` to
  `~/.claude/settings.json`
- for one shell: `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1`

### Generating a starting file with /init

`/init` ("Initialize project with a CLAUDE.md guide") has Claude analyze the codebase and create a
file with the build commands, test instructions and project conventions it finds. If a CLAUDE.md
already exists, `/init` suggests improvements instead of overwriting it. It also reads Cursor and
Copilot rules and folds the relevant parts in.

Set `CLAUDE_CODE_NEW_INIT=1` before running `/init` for an interactive flow: it asks which of
CLAUDE.md files, skills and hooks to set up, explores with a subagent, asks follow-up questions, and
shows a proposal you review before it writes anything.

Treat the result as a draft. In the docs' words, `/init` generates a starting version, and "From
there the work is mostly removing lines."

### What to put in CLAUDE.md, and what to leave out

CLAUDE.md is "the place you write down what you'd otherwise re-explain." It works best when it only
holds what Claude couldn't work out from the code itself.

| Put in | Leave out |
|--------|-----------|
| The exact test, typecheck and lint commands | A description of your architecture and file layout: Claude reads the repo itself |
| Places where the code is misleading | Anything Claude can derive from the code |
| Decisions that aren't written down in the repo | Multi-step procedures: make them a skill |
| Anything you've had to correct twice | Rules for one part of the codebase: make them path-scoped rules |
| Concrete, checkable rules: "Use 2-space indentation", not "Format code properly" | Contradictions with your other CLAUDE.md files |

When to add a line: Claude makes the same mistake a second time, a code review catches something
Claude should have known, you type the same correction again, or a new teammate would need the same
context.

Keep it short and current:

- **Under 200 lines per file.** Longer files use more context and reduce adherence. Claude Code
  shows a startup warning and a `/status` warning when a file is over the recommended length.
- **Group** related lines under headings and bullets.
- **Don't shout.** Adding IMPORTANT or ALL CAPS probably won't fix an ignored line, and piling on
  emphasis tends to make Claude over-apply the rule. A line that is still ignored means the file is
  too long or the rule belongs in a hook.
- **Must-always rules aren't CLAUDE.md rules.** If something has to happen every time, use a hook, a
  deny rule or a managed setting. CLAUDE.md is for guidelines.
- **Review it.** `/doctor prompt-audit` (v2.1.283+) checks your instruction files for outdated
  content, missing files or commands, and contradictions. It changes nothing until you ask Claude to
  apply the edits.

### Seeing what's loaded

| To check | Use |
|----------|-----|
| Which CLAUDE.md files are in context | `/context all`, then look under **Memory files** |
| A subdirectory CLAUDE.md | It isn't listed under Memory files; watch for the `Loaded` line with its path in the terminal |
| Every memory location, and auto memory entries | `/memory` |
| A file that is too long | the warning in `/status` and at startup |
| A rule whose frontmatter won't parse | `claude --debug` |
| Exactly which instruction files load, when and why | an `InstructionsLoaded` hook |

If Claude ignores a rule, check that its file is loaded before you rewrite the rule.

## Demo script

About 10 minutes, on a demo repo with tests, on a new branch. Start from a clean `git status`.

1. Generate a CLAUDE.md.

   ```bash
   git switch -c demo-memory
   claude
   ```

   ```text
   /init
   ```

   Expected: Claude reads the repo, writes the file (approve the write if your mode asks), and summarizes what it wrote:
   commands, structure, conventions.

2. Find the file and read it with the room.

   ```text
   !git status
   ```

   Expected: one new untracked CLAUDE.md. Open it in your editor. Point at each section and ask:
   "Could Claude work this out from the code?" Delete the lines where the answer is yes, such as the
   description of the folder layout. Keep the test command and any gotcha.

3. Add a rule Claude can't guess, then save the file.

   ```markdown
   ## Rules

   - Branch names start with `cc/`, then a short kebab-case description, for example `cc/fix-login-timeout`.
   ```

4. Restart so the edited file is read at session start, then prove the rule.

   ```text
   /exit
   ```

   ```bash
   claude
   ```

   ```text
   I want to start work on adding input validation. What should I name the branch? Answer in one line. Don't read any files or run any commands.
   ```

   Expected: a name starting with `cc/`. Point out that "don't read any files" matters: it stops
   Claude from finding the rule by opening CLAUDE.md, so the answer shows the rule came from
   context.

5. Show what's loaded.

   ```text
   /context all
   ```

   Expected: the project CLAUDE.md under **Memory files**.

6. Show a path-scoped rule. Create `.claude/rules/tests.md` with a `paths` glob that matches the
   repo's test files (see "Rules files and path-scoped rules"), with one line: "Put a one-line
   comment starting with `Covers:` directly above every test you add." Then:

   ```text
   Add one test for an edge case you think is missing. Don't run the tests.
   ```

   Expected: once Claude opens the test file, the rule loads, and the new test has a `Covers:`
   comment. Show it with `!git diff`.

7. Show auto memory.

   ```text
   Remember that I prefer short test names.
   ```

   ```text
   /memory
   ```

   Expected: Claude says it saved the note. In `/memory`, point at the CLAUDE.md entries, the auto
   memory toggle, and the auto memory entries. Warn the room: selecting a file that doesn't exist
   yet creates it.

## Common mistakes

- **Keeping everything `/init` wrote.** It's a draft. Remove what Claude can read from the code and
  keep commands, gotchas and decisions.
- **Describing the architecture and file layout.** Claude reads the repo itself. Write down only what
  isn't in there.
- **Adding IMPORTANT to a rule that keeps being missed.** It probably won't help. Shorten the file, or
  move a must-always rule into a hook or deny rule.
- **Personal preferences in the shared CLAUDE.md.** Put them in `CLAUDE.local.md` (and add it to
  `.gitignore`) or in `~/.claude/CLAUDE.md`.
- **Writing an import in backticks or quotes.** `` `@docs/x.md` `` and `@"docs/x.md"` are not
  imported. Write `@docs/x.md` as plain text.
- **Using imports to save context.** Imported files load with the file that imports them. To load
  something only when it's needed, use a path-scoped rule or a skill.
- **Clicking around in `/memory`.** Selecting a file that doesn't exist creates it, and the auto
  memory toggle writes to `~/.claude/settings.json`.
- **Expecting a subdirectory CLAUDE.md at launch.** It loads when Claude touches a file in that folder,
  and it doesn't appear under Memory files in `/context`.

## Checkpoint

1. You start Claude in `repo/` and there are CLAUDE.md files in `repo/`, in `repo/api/` and in the
   parent folder above `repo/`. Which load at launch, and when does the other one load?
2. Your team's CLAUDE.md says "use tabs" and your `CLAUDE.local.md` says "use spaces". Which wins?
3. You import `@docs/style.md` from `.claude/CLAUDE.md`. Where does Claude look for `docs/style.md`,
   and does the import reduce the context the file costs?
4. A rule about database migrations matters only when Claude touches `db/migrations/`. Where do you
   put it, and what makes it load?
5. You ask Claude to "remember that we deploy on Thursdays". Where does that go, and how much of it
   loads next session?

<details><summary>Answers</summary>

1. The one in `repo/` and the one in the parent folder load at launch (the working directory and
   every directory above it). `repo/api/CLAUDE.md` loads once Claude reads, writes or edits a file
   in `repo/api/`.
2. Neither replaces the other: both load, local after project. Conflicting instructions may be
   resolved arbitrarily, so remove the contradiction.
3. In `.claude/docs/style.md`: relative imports resolve against the file containing the import. No:
   imported files load together with the CLAUDE.md that imports them.
4. In a file under `.claude/rules/` with `paths` frontmatter such as `"db/migrations/**/*"`. It
   loads when Claude reads, writes or edits a matching file.
5. Auto memory, in `~/.claude/projects/<project>/memory/`: a line in `MEMORY.md` plus a topic file.
   The first 200 lines or 25KB of `MEMORY.md` load at session start; the topic file is read on
   demand. If the team should know it too, ask Claude to add it to CLAUDE.md instead.

</details>

## Further reading

- [How Claude remembers your project](https://code.claude.com/docs/en/memory)
- [Best practices](https://code.claude.com/docs/en/best-practices)
- [Commands](https://code.claude.com/docs/en/commands)
- [Environment variables](https://code.claude.com/docs/en/env-vars)
- [CLI reference](https://code.claude.com/docs/en/cli-reference)
