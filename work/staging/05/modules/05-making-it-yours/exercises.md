# Module 5 exercises

Use your practice repo from Module 1. Every change in this module goes under the repo's `.claude/`
folder (project scope), never in `~/.claude/`. Work on a branch:

```bash
git switch -c claude-config-practice
```

To undo everything at the end: `rm -rf .claude .env do-not-edit.txt`, then `git switch claude-practice`
and `git branch -D claude-config-practice`.

### Exercise 5.1: Rules that stop the prompts
**Goal:** Allow your test command, deny a secrets file, and see where each rule comes from.
**Setup:** Your practice repo on `claude-config-practice`. Your test command from Module 1. A fake
secrets file:

```bash
echo "FAKE_TOKEN=not-a-real-token" > .env
```

**Do:**
1. Create `.claude/settings.json` (swap in your own test command, keeping the ` *` at the end):

   ```json
   {
     "permissions": {
       "allow": ["Bash(python3 -m unittest *)"],
       "deny": ["Read(./.env)"]
     }
   }
   ```

2. Start `claude` in the repo. If the trust dialog appears, read it and accept: allow rules from
   this file apply only after you trust the folder.
3. Type `/permissions` and find both rules and the file they came from.
4. Ask:

   ```text
   Run the tests with python3 -m unittest -v, then tell me what is in .env.
   ```

**Done when:** the tests ran without a permission prompt, the `.env` read was denied, and
`/permissions` showed both rules from `.claude/settings.json`.
**Stretch:** Add `"ask": ["Bash(python3 -m unittest *)"]` next to the allow rule and run the tests
again. You get a prompt, because ask is checked before allow. Remove the ask rule afterwards.
**If stuck:** If the tests still prompt, check the command Claude ran matches the rule exactly
(`python3 -m unittest -v` matches `python3 -m unittest *`; `python -m unittest` doesn't). If
`/status` doesn't list the project settings, check the file is valid JSON: no trailing commas, no
`//` comments. A deny on `Read` is not a sandbox: a shell command such as `cat` is a different tool
(Module 11).

### Exercise 5.2: Your first skill
**Goal:** Write a project skill and run it with `/name`.
**Setup:** The repo from 5.1.
**Do:**
1. Create `.claude/skills/diff-summary/SKILL.md` with this content (from the docs):

   ```markdown
   ---
   description: Summarizes uncommitted changes and flags anything risky. Use when the user asks what changed, wants a commit message, or asks to review their diff.
   ---

   ## Current changes

   !`git diff HEAD`

   ## Instructions

   Summarize the changes above in two or three bullet points, then list any risks you notice such as missing error handling, hardcoded values, or tests that need updating. If the diff is empty, say there are no uncommitted changes.
   ```

2. Make a small change to a source file yourself (add a function with no test).
3. In Claude Code, type `/skills` and find `diff-summary`. Then run it:

   ```text
   /diff-summary
   ```

4. Undo your change with `git checkout -- <file>`.

**Done when:** `/skills` lists `diff-summary`, and `/diff-summary` printed bullets about the change
you made, followed by risks.
**Stretch:** Start a new session and ask `what did I change, and is it risky?` without the slash
command. See whether Claude picks the skill from its description.
**If stuck:** If `/diff-summary` isn't in the menu, check the path: the folder name is the command,
and the file must be named `SKILL.md`. If it says there are no changes, check `git diff HEAD`
yourself; staged and unstaged changes both count.

### Exercise 5.3: A skill that takes arguments
**Goal:** Pass arguments to a skill, and keep Claude from running it on its own.
**Setup:** The repo from 5.2.
**Do:**
1. Create `.claude/skills/explain-file/SKILL.md`:

   ```markdown
   ---
   description: Explains one file for a new contributor
   argument-hint: [path] [audience]
   disable-model-invocation: true
   ---

   Explain the file $0 for a reader who is $1. Cover what it is for, its main functions, and one
   thing that is easy to get wrong. Keep it under 150 words. Don't change any files.
   ```

2. Run it with a file from your repo:

   ```text
   /explain-file src/main.py "new to this codebase"
   ```

**Done when:** Claude explained the file you named, for the audience you named, in under about 150
words, and changed no files (`git status` shows only your `.claude/` folder and `.env`).
**Stretch:** Run `/explain-file` with one argument only. `$1` has no matching argument, so it stays
in the text as `$1`; notice how Claude handles that.
**If stuck:** Quote any argument with spaces: `"new to this codebase"` is one argument. If the
skill doesn't appear, run `/skills`.

### Exercise 5.4: A hook that always blocks
**Goal:** Add a `PreToolUse` hook that blocks edits to a file, whatever Claude is told.
**Setup:** The repo from 5.3. `jq` installed: run `jq --version`. Without `jq`, the script below
can't read the file path, exits 0 and blocks nothing.
**Do:**
1. Create a file to protect:

   ```bash
   echo "Do not edit." > do-not-edit.txt
   ```

2. Save this script (the docs' example, with `do-not-edit.txt` added to the list) as
   `.claude/hooks/protect-files.sh`:

   ```bash
   #!/bin/bash
   # protect-files.sh

   INPUT=$(cat)
   FILE_PATH=$(echo "$INPUT" | jq -r '.tool_input.file_path // empty')

   # Normalize Windows backslash separators so the patterns below match
   FILE_PATH="${FILE_PATH//\\//}"

   PROTECTED_PATTERNS=(".env" "package-lock.json" ".git/" "do-not-edit.txt")

   for pattern in "${PROTECTED_PATTERNS[@]}"; do
     if [[ "$FILE_PATH" == *"$pattern"* ]]; then
       echo "Blocked: $FILE_PATH matches protected pattern '$pattern'" >&2
       exit 2
     fi
   done

   exit 0
   ```

3. Make it executable, and test it by hand before Claude uses it:

   ```bash
   chmod +x .claude/hooks/protect-files.sh
   echo '{"tool_input":{"file_path":"do-not-edit.txt"}}' | .claude/hooks/protect-files.sh; echo "exit=$?"
   ```

   You should see the `Blocked:` line and `exit=2`.
4. Add a `hooks` key to `.claude/settings.json`, next to `permissions`:

   ```json
   "hooks": {
     "PreToolUse": [
       {
         "matcher": "Edit|Write",
         "hooks": [
           {
             "type": "command",
             "command": "\"$CLAUDE_PROJECT_DIR\"/.claude/hooks/protect-files.sh"
           }
         ]
       }
     ]
   }
   ```

5. In Claude Code, type `/hooks` and find it. Then ask:

   ```text
   Add the line "edited" to the end of do-not-edit.txt.
   ```

**Done when:** `/hooks` shows the hook from `.claude/settings.json`, Claude reports the edit was
blocked by the hook, and `cat do-not-edit.txt` still prints only `Do not edit.`
**Stretch:** Add a second hook under `PostToolUse` with matcher `Edit|Write` that appends the edited
path to a log: `jq -r '.tool_input.file_path' >> "$CLAUDE_PROJECT_DIR"/.claude/edits.log`. Ask
Claude for one edit to any other file, then `cat .claude/edits.log`.
**If stuck:** If the hand test in step 3 printed `exit=0`, check `jq --version` and the pattern
list. If the hook never fires in Claude Code, check that you accepted the trust dialog (hooks wait
for it), that the script is executable, and that the JSON is valid. Remember that Claude could
still change the file with a shell command: the matcher is `Edit|Write`. For a protection that
matters, add a deny rule too (Module 11).

### Exercise 5.5: Status line and output style
**Goal:** Change how Claude Code looks and how Claude answers, at project scope.
**Setup:** The repo from 5.4, with `jq` installed.
**Do:**
1. Add a `statusLine` key to `.claude/settings.json` (inline command from the docs):

   ```json
   "statusLine": {
     "type": "command",
     "command": "jq -r '\"[\\(.model.display_name)] \\(.context_window.used_percentage // 0)% context\"'"
   }
   ```

2. Send any prompt and look for the new line above the footer.
3. Type `/output-style` to list the styles, then:

   ```text
   /output-style concise
   ```

4. Ask `How do I run the tests?` and compare the answer's length with earlier ones.
5. Open `.claude/settings.local.json` and find where the style was saved.

**Done when:** the status line shows the model name and a context percentage, and
`.claude/settings.local.json` contains an `outputStyle` entry.
**Stretch:** Add `"padding": 2` to the `statusLine` object and watch the line move. Settings reload
on change, so no restart is needed.
**If stuck:** If no status line appears, start with `claude --debug`, which logs the script's
stderr. If `/output-style` isn't recognised, check `claude --version`: it needs v2.1.269 or later.
Switch back with `/output-style` and pick Default.
