# Module 4 exercises

Use your practice repo from Module 1, on its `claude-practice` branch, with a clean `git status`.
Pick one small change you'll carry through 4.2 to 4.5: a new tiny function, an input check, or a
clearer error message. The prompts below say "add a subtract function"; swap in yours.

### Exercise 4.1: Explore before you change
**Goal:** Learn enough about the repo to plan a change, without changing anything.
**Setup:** A terminal at the root of your practice repo. `git status` shows nothing to commit.
**Do:**
1. Start in plan mode.

   ```bash
   claude --permission-mode plan
   ```

2. Check that the status bar shows `⏸ plan mode on`.
3. Ask for the overview, then narrow down:

   ```text
   give me an overview of this codebase
   ```

   ```text
   explain the main architecture patterns used here, and tell me the command that runs the tests
   ```

   ```text
   find the files I would change to add a subtract function, and the test file that covers them
   ```

4. Type `!git status`.

**Done when:** Claude has named the files you'd change and a test command, and `!git status` shows
no changes made by Claude.
**Stretch:** Ask for a glossary of the project's own terms, then ask about its coding conventions.
Note one convention you'd want Claude to follow in 4.2.
**If stuck:** If the status bar doesn't show plan mode, press Shift+Tab until it shows
`⏸ plan mode on`. If Claude asks to run a shell command, read it first: in plan mode, commands
outside the built-in read-only set can ask for approval. Untracked files from your own earlier test
runs (such as `__pycache__/`) were there before the session.

### Exercise 4.2: Plan, edit the plan, approve
**Goal:** Get a written plan, change it before approving, and watch Claude carry it out.
**Setup:** The plan-mode session from 4.1.
**Do:**
1. Ask for the plan:

   ```text
   Plan this change: add a subtract function next to the existing operations, with a test. List the files you'll change and the command you'll run to check the work.
   ```

2. When the approval prompt appears, read the file list and the check it names. Don't press
   Shift+Tab yet: at this prompt, Shift+Tab approves.
3. Press **Ctrl+G** to open the plan in your editor. Add one line, for example the convention you
   noted in 4.1. Save and close the editor.
4. Choose **Yes, manually approve edits**. Read each edit before you approve it.

**Done when:** `git diff` (or `git status` for new files) shows the change and the test from the
plan, and the plan you edited is what Claude followed.
**Stretch:** Run the same planning prompt again on a fresh session, but this time choose
**No, keep planning** and ask for one change to the plan. Then press Esc to close the prompt and
Shift+Tab to leave plan mode without approving.
**If stuck:** If Ctrl+G opens nothing or an editor you don't know, close it and skip step 3; the
rest still works. If you approved by mistake, carry on: 4.4 shows how to rewind.

### Exercise 4.3: Make the test the check
**Goal:** Have Claude prove the change with a check, and ask for the evidence.
**Setup:** The session from 4.2, with the change made.
**Do:**
1. Ask:

   ```text
   Run the tests now and keep going until they pass. Then show me the exact command you ran and its output.
   ```

2. Approve the test command when asked, after reading it.
3. Run the same command yourself with `!`, for example `!python3 -m unittest`.
4. Read `!git diff` and check whether any existing test file changed. If one did, ask why.

**Done when:** Claude showed a command and its output, and the same command, run by you, passes.
**Stretch:** Ask for a test that fails first, so the check proves something:

```text
write a failing test for subtract with a negative result, run it and show me it fails, then make it pass
```

**If stuck:** If the tests fail for a reason unrelated to your change, stop and run them on a clean
checkout (`git stash`, run, `git stash pop`). If they already failed before, tell Claude the
command that runs only your new test.

### Exercise 4.4: Rewind an unwanted change
**Goal:** Undo one of Claude's edits with a checkpoint, and see where checkpoints stop.
**Setup:** The same session. Note which files are already changed (`!git status`).
**Do:**
1. Ask for a change you don't want, on a file nothing else has changed:

   ```text
   Add the line "TEMPORARY" at the top of README.md.
   ```

   Approve the edit.
2. With the prompt empty, press Esc twice (or type `/rewind`).
3. Pick the "TEMPORARY" prompt and choose **Restore code**.
4. Type `!git diff README.md`.

**Done when:** `!git diff README.md` prints nothing, and your change from 4.2 is still there.
**Stretch:** Ask Claude to create a new file with a shell command, then rewind:

```text
Using a bash command only, run: echo note > scratch.txt
```

Rewind past it with Restore code and check `!ls scratch.txt`. The file is still there, because
Bash changes aren't tracked. Delete it yourself with `!rm scratch.txt`.
**If stuck:** If double Esc clears your typed text instead of opening the menu, the prompt wasn't
empty; press Esc twice again. If Restore code isn't offered, that checkpoint has no tracked file
changes; pick the "TEMPORARY" prompt itself. If the repo has no `README.md`, use any file you
haven't changed.

### Exercise 4.5: Commit, then clear
**Goal:** Finish the loop: have Claude commit the checked work, then start the next task clean.
**Setup:** The session from 4.4, with the change from 4.2 and its passing test.
**Do:**
1. Ask:

   ```text
   Look at the uncommitted changes, run the tests, then commit them on this branch with a message you write. Don't push.
   ```

2. Read each git command before you approve it.
3. Type `!git log -1` and read the message.
4. Type `/clear`, then ask `what did we just change?`

**Done when:** `git log -1` shows a commit on `claude-practice` with Claude's message, and after
`/clear` Claude no longer knows the earlier conversation.
**Stretch:** Run the whole loop again on a second small change in one go: plan mode, plan, Ctrl+G,
approve, check with evidence, commit, `/clear`. Time it.
**If stuck:** To undo the commit but keep the changes, run `git reset --soft HEAD~1`. To reword the
message, run `git commit --amend`. If Claude asks to run `git push`, decline it: this course doesn't
push practice work.
