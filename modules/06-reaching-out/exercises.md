# Module 6 exercises

Use your practice repo from Module 1. Work on a branch, and keep every change at project or local
scope:

```bash
git switch -c claude-reach-practice
```

To undo everything at the end: `claude mcp remove cc -s project`, `rm -rf .claude/agents`, remove
any rules you added to `.claude/settings.local.json`, then `git switch claude-practice` and
`git branch -D claude-reach-practice`.

The MCP server in these exercises is Claude Code itself: `claude mcp serve` starts Claude as a stdio
MCP server. Nothing is downloaded. It exposes Claude Code's own tools, including file edits and a
shell, so treat it like any server with that much access.

### Exercise 6.1: Add a project MCP server
**Goal:** Add an MCP server for the whole project, and see where it is stored and how it is approved.
**Setup:** A terminal at the root of your practice repo, on `claude-reach-practice`.
**Do:**
1. Add the server at project scope:

   ```bash
   claude mcp add --scope project --transport stdio cc -- claude mcp serve
   ```

2. Look at what was written, and what Claude Code reports:

   ```bash
   cat .mcp.json
   claude mcp list
   claude mcp get cc
   ```

3. Start `claude`. When it asks about the project server from `.mcp.json`, read the prompt, then
   approve it.
4. Ask:

   ```text
   List the names of the tools you have from the cc MCP server, names only.
   ```

**Done when:** `.mcp.json` contains an `mcpServers` entry named `cc`, `claude mcp get cc` reports its
scope as the project config, and Claude listed tool names that start with `mcp__cc__`.
**Stretch:** Run `claude mcp reset-project-choices`, start `claude` again, and confirm the approval
prompt comes back.
**If stuck:** If `claude mcp add` fails on the name, check it uses only letters, numbers, hyphens
and underscores. If the server is missing in the session, check you approved it, then run
`claude mcp get cc` from the shell and read its status. If you added it without `--scope project`,
it went to local scope: `claude mcp remove cc` and add it again with the flag.

### Exercise 6.2: Limit what a server can do
**Goal:** Use permission rules to take one MCP tool away, whatever else is allowed.
**Setup:** The repo from 6.1 with `cc` approved.
**Do:**
1. Create or edit `.claude/settings.local.json` (personal, not committed) so it contains:

   ```json
   {
     "permissions": {
       "deny": ["mcp__cc__Read"]
     }
   }
   ```

2. In a new session, ask the question from 6.1 again.
3. Then ask:

   ```text
   Use the mcp__cc__Read tool, not your built-in Read, to read README.md and print its first line.
   ```

**Done when:** `mcp__cc__Read` is missing from the tool list, and Claude reports that it has no such
tool or that the call was denied.
**Stretch:** Change the rule to `mcp__cc` (the whole server) and ask for the tool list again. Then
put back the single-tool rule.
**If stuck:** If the tool is still listed, check the file is valid JSON and is in the repo's
`.claude/` folder, and that the server is named `cc` in `.mcp.json`. A bare tool name in deny
removes that tool from Claude's context entirely, which is why it vanishes from the list.

### Exercise 6.3: Let a built-in subagent explore
**Goal:** Delegate a read-only investigation and get a short summary back.
**Setup:** Your practice repo, any branch, in a session.
**Do:**
1. Ask:

   ```text
   use a subagent to investigate how the tests in this repo are organised and run. Ask it to report back in at most 5 bullet points, including the exact test command.
   ```

2. Watch which subagent Claude starts, and whether it runs in the background.
3. When the summary arrives, run the test command it named yourself.

**Done when:** Claude reported back a summary of at most about 5 bullets that names a test command,
and that command runs your tests.
**Stretch:** Run `/usage` and find the subagent's share of the usage.
**If stuck:** If Claude answers without starting a subagent, say "use the Explore subagent" in the
prompt. If the summary is long, that's the request, not the subagent: ask again with a tighter limit.

### Exercise 6.4: A reviewer that can't edit
**Goal:** Write a custom subagent with a hard tool limit and use it as a fresh reviewer.
**Setup:** The repo from 6.2. Make a small change to one source file yourself, such as a new
function with no test.
**Do:**
1. Create `.claude/agents/code-reviewer.md` (from the docs):

   ```markdown
   ---
   name: code-reviewer
   description: Reviews code for quality and best practices
   tools: Read, Glob, Grep
   model: sonnet
   ---

   You are a code reviewer. When invoked, analyze the code and provide
   specific, actionable feedback on quality, security, and best practices.
   ```

2. Start a new session and ask (swap in your file):

   ```text
   Use the code-reviewer subagent to review src/your_file.py. Ask it for at most 5 bullet points, and pass its answer back to me unchanged. Don't edit any files yourself.
   ```

3. Run `git status`.

**Done when:** the review came back with at most about 5 points about the file you changed, and
`git status` shows only your own change and the `.claude/` files.
**Stretch:** Combine with Module 4: write a three-line `SPEC.md` for your change, then ask the
reviewer to check the file against it ("report gaps that affect correctness and skip style").
Notice that it can't run `git diff` or the tests: it has no Bash tool. Decide whether to give it one.
**If stuck:** If Claude doesn't use the subagent, @-mention it: `@"code-reviewer (agent)"`. If it
isn't found, check the file is in `.claude/agents/`, has both `name` and `description`, and that
field names are spelled exactly (unknown fields are ignored without a warning).
