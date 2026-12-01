# Module 2 exercises

All five run on your practice repo from Module 1, on its `claude-practice` branch. Start each
session from the repo root with `claude`.

### Exercise 2.1: Vague versus specific
**Goal:** Send the same request twice, once vague and once specific, and compare what Claude
changed.
**Setup:** Your practice repo, with a clean `git status`. Pick one function with an edge case the
code doesn't handle: an empty list, a zero, a missing key, an empty string. Write down the file,
the function, the edge case and what it should do instead. Edits happen in this exercise, so
accept them when asked (or switch to `acceptEdits` with Shift+Tab).
**Do:**
1. Send the vague version:

   ```text
   fix the edge cases in <path/to/file>
   ```

2. When Claude finishes, record what it changed, then put the changes aside:

   ```text
   !git diff --stat
   ```

   ```text
   !git stash -u
   ```

3. Start a fresh conversation:

   ```text
   /clear
   ```

4. Send the specific version, filled in with your notes from Setup:

   ```text
   <function> in <path/to/file> fails when <the edge case>. It should <expected behaviour>. Write a failing test that reproduces it, then fix it. Change nothing else. Run <your test command> and show me the command you ran and its output.
   ```

5. Record what it changed this time:

   ```text
   !git diff --stat
   ```

**Done when:** you have two `git diff --stat` outputs to compare, and the answer to the specific
prompt contains your test command and its output.
**Stretch:** Press Up on the empty prompt, or Ctrl+R and type `edge`, to find the vague prompt in
your history. Then ask "Why did you pick those edge cases?" and see what Claude assumed.
**If stuck:** If the vague run asked you to choose between options, that's fine: note that it had
to ask, choose one, and carry on. Afterwards, keep the specific fix or set it aside with
`git stash -u` too. Then `git stash list` shows your stashes; run `git stash drop` once for each one
you don't want.

### Exercise 2.2: Point at files with @
**Goal:** Make Claude answer from a file you chose, then see what `@` does with a folder.
**Setup:** A fresh session in your practice repo (`/clear` if you continue from 2.1). Pick a source
file under 256KB.
**Do:**
1. Type `@`, start typing the file's path, press Tab to accept it, then finish the prompt:

   ```text
   @<path/to/file> Which function in this file is most likely to fail on unusual input? Quote the line and give its line number.
   ```

2. Check the quoted line yourself:

   ```bash
   grep -n "<a few words of the quoted line>" <path/to/file>
   ```

3. Now mention a folder:

   ```text
   What is in @<folder>/ ?
   ```

**Done when:** the answer to step 1 names the file you mentioned and quotes a line that `grep -n`
finds at the line number Claude gave, and the answer to step 3 lists the folder's files.
**Stretch:** Mention two files in one message and ask how they relate, for example a source file
and its test.
**If stuck:** If no path menu appears, check that `@` is at the start of a word. If Claude says it
can't see the file's contents, the file may be over 256KB or over the Read tool limit; pick a
smaller file.

### Exercise 2.3: Interrupt and redirect
**Goal:** Change Claude's course mid-task twice: once by queueing a message, once with Esc.
**Setup:** A session in your practice repo. Pick one folder with two to five files in it.
**Do:**
1. Start a task that reads many files:

   ```text
   Summarise every file in this repository, one paragraph each. Don't change any files.
   ```

2. While Claude is working, type this and press Enter:

   ```text
   Change of plan: only the files under <folder>, then stop.
   ```

   It is queued, and reaches Claude when its current tool calls finish.
3. Send the first prompt again. This time press Esc while Claude is working, then type:

   ```text
   Stop. Instead, list the three largest files under <folder> and say what each one is for.
   ```

**Done when:** the answer after step 2 covers only files under `<folder>`, and after step 3 Claude
answers the new question instead of carrying on with the summary.
**Stretch:** While Claude works, queue a message, then press Up from the first line of the input
to pull it back and edit it before it's sent. Or ask a side question with `/btw` and check that
the turn keeps going.
**If stuck:** If Claude finishes before you can type, your repo is small: queue the message
straight after pressing Enter on the first prompt. If a permission prompt appears, answer it
first; Esc on a permission prompt declines that action rather than redirecting the task.

### Exercise 2.4: Read /context, then compact and clear
**Goal:** See what `/compact` and `/clear` do to the context window.
**Setup:** Keep the session from 2.3, so the context holds several files Claude has read. Have
a notes file open outside the repo.
**Do:**
1. Run `/context` and note the total tokens and the **Messages** row.

   ```text
   /context
   ```

2. Compact with a focus, then look again:

   ```text
   /compact focus on what <folder> does
   ```

   ```text
   /context
   ```

3. Clear, then look again:

   ```text
   /clear
   ```

   ```text
   /context
   ```

**Done when:** your notes show the total and the Messages row smaller after `/compact` than
before, and smaller again after `/clear`.
**Stretch:** Run `/usage` before and after `/clear`; the session totals reset on `/clear`
(v2.1.211+). Or run `/clear <name>` instead and find that name in the `/resume` picker.
**If stuck:** In a short session the drop after `/compact` is small, because up to five recently
read files are re-read after compaction. Read a few more files first (Exercise 2.3 does that) and
compact again.

### Exercise 2.5: One task on another model and effort
**Goal:** Run a single quick task on a smaller model at low effort without changing your saved
settings.
**Setup:** Your practice repo. Exit any running session.
**Do:**
1. Start a session with the model and effort set for this session only:

   ```bash
   claude --model haiku --effort low
   ```

2. Check the model, then ask a quick question:

   ```text
   /status
   ```

   ```text
   In one sentence, what does @<path/to/file> <function> return for <a simple input>?
   ```

3. Type `/exit`, start plain `claude` again and run `/status`.

**Done when:** `/status` in step 2 shows the Haiku model, and `/status` in step 3 shows your usual
model again.
**Stretch:** In a normal session, open `/model`, pick Sonnet and press `s` (this session only),
then try `/effort high` on a task where edge cases matter. Undo afterwards: `/effort auto` clears
the saved effort level for the model.
**If stuck:** If your usual model didn't come back in step 3, you probably pressed Enter in a
`/model` picker at some point, which saves the model as your default. Open `/model`, select your
previous model and press Enter to save it back.
