# Module 3 exercises

All five exercises run in your practice repo from Module 1, on one new branch. Commit after each
exercise so `git diff` shows only what the next one changes. To undo the whole module at the end,
switch back to your previous branch and delete this one:

```bash
git switch claude-practice      # or whichever branch you started from
git branch -D claude-memory
```

### Exercise 3.1: Generate a CLAUDE.md with /init
**Goal:** Have `/init` write a first CLAUDE.md for your repo, find it, and read it critically.
**Setup:** Your practice repo with a clean `git status`. Create the branch for this module:

```bash
git switch -c claude-memory
```

**Do:**
1. Start a session from the repo root and run `/init`.

   ```bash
   claude
   ```

   ```text
   /init
   ```

2. If a permission prompt asks to write the file, read it and approve it. Wait for Claude's summary.
3. Find the file it wrote. Don't guess the path; ask git:

   ```text
   !git status
   ```

4. Open the file in your editor and mark each line with one of: **keep** (a command, a gotcha, a
   decision Claude couldn't see in the code), **cut** (something Claude can read from the code, such
   as the folder layout), or **check** (you aren't sure it's true). Don't edit yet.
5. Commit the file as `/init` wrote it, so 3.2 shows your trim as a diff.

   ```bash
   git add -A && git commit -m "CLAUDE.md from /init"
   ```

**Done when:** `git status` showed a new CLAUDE.md file (as `??` untracked, or as modified if one
already existed), and it is committed on `claude-memory`.
**Stretch:** In the same session, run `/context all` and find the file under **Memory files**. (It
was written during this session; if it isn't listed yet, check again after you restart in 3.2.)
**If stuck:** If your repo already had a CLAUDE.md, `/init` suggests improvements instead of
overwriting it, so `git status` shows it as modified rather than new. That still counts. If
`git status` shows nothing, Claude didn't write the file: look for a permission prompt you declined,
and run `/init` again.

### Exercise 3.2: Trim it and add one rule, then prove the rule is followed
**Goal:** Cut the generated file to the essentials, add one rule Claude can't guess, and show that
Claude follows it.
**Setup:** The committed CLAUDE.md from 3.1. Exit the session from 3.1 (`/exit`).
**Do:**
1. In your editor, delete every line you marked **cut** in 3.1. Fix or delete every **check** line.
   Keep the test command, written exactly as you run it.
2. Add this section at the end:

   ```markdown
   ## Rules

   - Branch names start with `cc/`, then a short kebab-case description, for example `cc/fix-login-timeout`.
   ```

3. Check the size and commit.

   ```bash
   wc -l CLAUDE.md
   git add -A && git commit -m "Trim CLAUDE.md, add branch rule"
   ```

   Find the file with `git status` or `git log --stat -1` if you've forgotten where `/init` put it.
4. Start a new session so the file is read at session start, and ask a question whose answer
   depends on the rule. Replace the task with one that fits your repo:

   ```bash
   claude
   ```

   ```text
   I want to start work on adding input validation. What should I name the branch? Answer in one line. Don't read any files or run any commands.
   ```

**Done when:** `wc -l CLAUDE.md` printed fewer lines than the `/init` version, and Claude's answer
is a branch name that starts with `cc/`.
**Stretch:** Run `/context all` and confirm CLAUDE.md is under **Memory files**. If you are on
v2.1.283+, run `/doctor prompt-audit` and read what it would change. It changes nothing until you
ask Claude to apply the edits.
**If stuck:** If the answer doesn't start with `cc/` (for example `feature/add-input-validation`),
the rule probably isn't in context. Check `/context all` for the file under Memory files, and make
sure you started a new session after saving. Keep "Don't read any files" in the prompt: without it,
Claude may open CLAUDE.md and find the rule that way, which proves nothing about loading.

### Exercise 3.3: Move detail into an @import
**Goal:** Keep CLAUDE.md short by importing a separate conventions file, and show Claude uses it.
**Setup:** The trimmed CLAUDE.md from 3.2, committed. No session running.
**Do:**
1. Create `docs/conventions.md` (make the `docs` folder if your repo has none) with one rule:

   ```markdown
   # Conventions

   - Every user-visible change gets one line in `docs/CHANGES.md`, newest first, starting with the date as YYYY-MM-DD.
   ```

2. Add an import line to the end of CLAUDE.md, as plain text (not in backticks or quotes). This path
   assumes CLAUDE.md is in the repo root; relative paths resolve against the file that contains the
   import, so adjust it if yours is in `.claude/`.

   ```markdown
   ## More

   - Team conventions: @docs/conventions.md
   ```

3. Commit, start a new session, and ask:

   ```bash
   git add -A && git commit -m "Import conventions"
   claude
   ```

   ```text
   I just changed how one of the functions in this repo behaves. Where do I record that, and in what format? Answer in two lines. Don't read any files or run any commands.
   ```

**Done when:** Claude's answer names `docs/CHANGES.md` and says the line starts with a YYYY-MM-DD
date, without reading any files.
**Stretch:** Create `CLAUDE.local.md` in the repo root with one personal preference (for example
"Explain diffs in bullet points"), add `CLAUDE.local.md` to `.gitignore`, and check `git status`
lists `.gitignore` as modified but not `CLAUDE.local.md`. Undo: delete `CLAUDE.local.md` and
`git restore .gitignore`.
**If stuck:** If Claude doesn't know the rule, check the import line: an `@` inside backticks or a
code block stays literal, a quoted path is not imported, and a relative path is resolved from the
file containing the import. If you imported a file outside the repo, an approval dialog appears the
first time; if you declined it, those imports stay disabled.

### Exercise 3.4: Add a path-scoped rule
**Goal:** Add a rule that loads only when Claude works on your test files, and see it applied.
**Setup:** Your repo after 3.3, committed. Know the folder and file pattern of your tests.
**Do:**
1. Create `.claude/rules/tests.md`. Change the glob to match your test files, for example
   `"tests/**/*.py"`, `"**/*.test.ts"` or `"src/test/**/*.java"`. Patterns are relative to the
   folder that contains `.claude`.

   ```markdown
   ---
   paths:
     - "tests/**/*.py"
   ---

   # Test rules

   - Put a one-line comment starting with `Covers:` directly above every test you add, saying what behaviour it checks.
   ```

2. Commit, start a new session, and ask for one test. Name a function from your repo:

   ```bash
   git add -A && git commit -m "Add path-scoped test rule"
   claude
   ```

   ```text
   Add one test for an edge case of <function> that isn't covered yet. Don't run the tests.
   ```

3. Approve the edit when asked, then look at the change.

   ```bash
   git diff
   ```

**Done when:** `git diff` shows one new test with a comment line containing `Covers:` directly above
it, and your test command still passes.
**Stretch:** Move the rule into a subfolder (`.claude/rules/testing/tests.md`), start a new session
and repeat step 2. Rules are found recursively, so the new test should get a `Covers:` comment
again.
**If stuck:** No `Covers:` comment? Check the glob matches the file Claude edited (run
`git diff --stat` to see its path). If the frontmatter isn't valid YAML (an unclosed quote, say), the
rule loads as if it had no `paths`; `claude --debug` shows the parse error. To undo the test, run
`git restore <test file>`.

### Exercise 3.5: Look at what's loaded and at auto memory
**Goal:** Use `/context all` and `/memory` to see your instruction files, then have Claude save an
auto memory and find it on disk.
**Setup:** Your repo after 3.4, with the new test committed or restored.
**Do:**
1. Start a session and list what's loaded.

   ```text
   /context all
   ```

   Find your CLAUDE.md under **Memory files**.

2. Open `/memory`. Read the list: CLAUDE.md, CLAUDE.local.md and other locations in user and
   project scope, some of which may not exist yet. **Don't select a file that doesn't exist (that
   creates it), and don't flip the auto memory toggle (that writes to `~/.claude/settings.json`).**
   Close it with Esc.
3. Ask Claude to remember something:

   ```text
   Remember that I prefer short test names.
   ```

4. Find the note. Open `/memory` again and view the auto memory entries, or look on disk:

   ```bash
   ls ~/.claude/projects/*/memory/
   grep -ril "test name" ~/.claude/projects/*/memory/
   ```

**Done when:** `grep` prints the path of a file in a `~/.claude/projects/<project>/memory/` folder
(a `MEMORY.md` index, a topic file, or both) that mentions short test names.
**Stretch:** Optional, and it changes your **user** scope, so skip it if you'd rather not. Add one
line to `~/.claude/CLAUDE.md` (for example "Answer in British English"), start a new session in any
other folder, and ask `How do you spell the word for the colour of the sky? One word.` A British
spelling ("colour") shows the user file loaded there too. Back up first and undo after:

```bash
[ -f ~/.claude/CLAUDE.md ] && cp ~/.claude/CLAUDE.md ~/.claude/CLAUDE.md.bak
echo "- Answer in British English." >> ~/.claude/CLAUDE.md
# undo: restore the backup if you made one, otherwise remove the file you created
[ -f ~/.claude/CLAUDE.md.bak ] && mv ~/.claude/CLAUDE.md.bak ~/.claude/CLAUDE.md || rm ~/.claude/CLAUDE.md
```

**If stuck:** If nothing was saved, auto memory may be off: check the toggle in `/memory` (look, don't
change it), your project settings for `"autoMemoryEnabled": false`, and whether
`CLAUDE_CODE_DISABLE_AUTO_MEMORY=1` is set in your shell. Auto memory is on by default in local
sessions. To undo the note, delete its topic file and its line in `MEMORY.md`; both are plain
markdown.
