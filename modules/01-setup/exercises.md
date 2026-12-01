# Module 1 exercises

### Exercise 1.1: Install and verify
**Goal:** Install Claude Code, sign in, and confirm the install works.
**Setup:** A terminal on a supported OS (see "Install and sign in" in the README) and a Pro, Max,
Ultra, Team, Enterprise or Console account.
**Do:**
1. Install with the native installer for your OS.

   ```bash
   # macOS, Linux, WSL
   curl -fsSL https://claude.ai/install.sh | bash
   ```

   ```powershell
   # Windows PowerShell
   irm https://claude.ai/install.ps1 | iex
   ```

2. Check the version and run the diagnostics.

   ```bash
   claude --version
   claude doctor
   ```

3. From a folder of your own (not your home directory), run `claude`. Sign in through the browser
   (press `c` to copy the URL if it doesn't open) and press Enter when the terminal shows
   `Login successful`. If the workspace trust dialog appears, read it before you accept (see
   "Workspace trust" in the README). Then type `/exit`.

**Done when:** `claude --version` prints a version followed by `(Claude Code)`, and `claude doctor`
runs.
**Stretch:** Run `claude auth status` to see how you are signed in, and find out whether your
install updates itself (native installs do; package-manager installs don't by default).
**If stuck:** If sign-in fails and `ANTHROPIC_API_KEY` is set, check that first: once approved, the
key takes precedence over your subscription, and that can cause failures. If you meant to use your
subscription, run `unset ANTHROPIC_API_KEY`, start `claude` again and check `/status`. If
you are on the free claude.ai plan, it has no Claude Code access; you need one of the plans above.

### Exercise 1.2: Pick a practice repo
**Goal:** Have a repo ready for the rest of the course, on its own branch, with a test command you
know works.
**Setup:** One of your own repos, or any small open-source project with tests that you clone now.
**Do:**
1. Check the repo against the three tests: it has tests, it is small enough to read, and it is
   under git.

   ```bash
   cd path/to/your-repo
   git status
   ```

2. Create a branch for course work.

   ```bash
   git switch -c claude-practice
   ```

3. Find the test command (README, Makefile, or a package manifest such as `package.json` or
   `pyproject.toml`), run it once yourself, and write it down in a note outside the repo, for
   example `~/claude-course-notes.txt`. If the project needs its dependencies installed before the
   tests run, do that first and note the install command too.

**Done when:** you have a repo under git, on a new branch, with a test command you have run once,
written in a scratch file outside the repo (or a note you keep).
**Stretch:** Time the test run and note it too. If it takes more than a minute or two, find a
command that runs a single test file, and note that as well.
**If stuck:** If your repo has no tests, or the tests need services you can't run locally, don't
fix that now: clone a small open-source project that has tests into a new folder and use it instead,
then carry on from step 1.

```bash
git clone https://github.com/<owner>/<project>.git
cd <project>
```

### Exercise 1.3: First read-only task
**Goal:** Ask Claude about your repo in default (Manual) mode and see how permission prompts work.
**Setup:** Your practice repo from 1.2, on its branch.
**Do:**
1. Start a session from the repo root. If the workspace trust dialog appears, read the list of
   project settings it shows before you accept.

   ```bash
   claude
   ```

2. Look at the mode indicator. If it doesn't show Manual, press Shift+Tab until it does.
3. Ask:

   ```text
   Explain the structure of this repository and how to run its tests. Don't change any files.
   ```

4. If a permission prompt appears (for example, Claude wants to list files with a shell command
   or run your tests), read what Claude wants to run before you answer.
5. Compare its test command with the one you noted in 1.2.

**Done when:** the mode indicator showed Manual when you asked, Claude's answer names a test command
you can compare with your note from 1.2, and either you answered at least one permission prompt or,
if none appeared, you can point to the reason (Claude only read files, which Manual allows, or a
trusted project's allow rules permitted the rest).
**Stretch:** Ask the same question again in `plan` mode (Shift+Tab) and compare the answers. Then
type `!git status` and confirm that Claude changed no files. Untracked files left by your own
test run in 1.2 (such as Python's `__pycache__/`) were there before the session.
**If stuck:** If the mode never shows Manual, you may have started in auto (v2.1.283+, when your
model and provider are eligible) and missed it in the cycle. Type `/exit` and restart with
`claude --permission-mode default`. If no prompt appeared, that can be correct: in Manual, reads in
your working directories run without asking, and a trusted project's own allow rules can permit
more.

### Exercise 1.4: Resume
**Goal:** Leave a session and come back to it with its context intact.
**Setup:** The session from 1.3.
**Do:**
1. Type `/exit`.
2. From the same directory, resume:

   ```bash
   claude -c
   ```

3. Ask a follow-up that only makes sense with the earlier answer:

   ```text
   Which of the folders you described would you read first to understand the tests, and why?
   ```

**Done when:** Claude answers the follow-up from the earlier conversation (it names folders it
described in 1.3), which shows `claude -c` resumed it.
**Stretch:** Name the session with `/rename`, exit, then run `claude -r` and pick it from the list
by name.
**If stuck:** `claude -c` resumes the most recent conversation in the current directory, and skips
`-p` and SDK sessions. If it opens the wrong one or nothing, `cd` back to the repo root you started
in, or run `claude -r` and choose the session from the picker.
