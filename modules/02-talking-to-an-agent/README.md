# Module 2: Talking to an agent

Verified against Claude Code 2.1.333 on 2026-12-02

Module 1 got you into a session. This module is about what you say once you're there: how to
write a prompt Claude can act on, how to hand it files and images, how to steer it while it
works, and how to keep the session focused, so that answers stay good and usage stays low.

## What you'll be able to do

- Turn a vague request into a specific prompt that names the file, the symptom and a way to check
  the result, and point Claude at files with `@`
- Steer a running task: interrupt, queue a correction, or start over with `/clear`
- Read `/context` and `/usage`, and choose between `/clear`, `/compact`, a different model and a
  different effort level

## Concepts

### Be specific: context, scope, a way to check

A specific prompt names the file, describes the symptom, and says what "fixed" looks like. That
usually saves a round of corrections. The docs give two contrasts:

| Vague | Specific |
|-------|----------|
| fix the login bug | users report login fails after the session times out. look at token refresh in src/auth/, write a failing test that reproduces it, then fix it |
| add a calendar widget | the same request, plus: follow the pattern in HotDogWidget.php, and use no new libraries |

Three things to put in:

- **Context.** The file or folder, the symptom, and for a bug the command that reproduces it and
  the stack trace. Use the project's own domain language.
- **Scope.** What to change and what to leave alone. If you care which of two reasonable
  approaches Claude takes, say so up front: it can't read that preference from the code.
- **A way to check.** Something Claude can run that returns pass or fail: a test, a build's exit
  code, a linter. Then ask for evidence, meaning the command it ran and its output. "All tests
  pass" on its own tells you very little.

Vague prompts have their place. "What would you improve in this file?" is fine when you are
exploring, at the cost of more correction along the way. They also cost more: a request like
"improve this codebase" triggers broad scanning, while a specific one lets Claude work with
few file reads.

Two more tips from the docs:

- Claude tends to build the smallest thing that satisfies a request, so "be ambitious" still
  helps when you want more.
- To shape a vague idea, ask Claude to interview you until it could write the spec and then write
  it to `SPEC.md`. Start a fresh session to build from that file.

### Point at files with @

Module 1 showed that `@` opens path completion. What it does when you send the message:

- **A file:** its content goes into the conversation, if it fits the Read tool limit (25,000
  tokens by default). A text file larger than 256KB is not included.
- **A folder:** you get a file listing, not the contents of the files.
- **Extra context:** an `@` file reference also adds the `CLAUDE.md` files from that file's
  folder and its parent folders.

In the menu, Enter or Tab accepts the highlighted path, and a second Enter sends the message.
You can mention several files in one message, with relative or absolute paths. MCP resources use
the form `@server:resource`, for example `@github:repos/owner/repo/issues` (MCP comes later in
the course).

The docs list `@` as one way to hand Claude material you already have. The others are pasting a
screenshot (next concept) and piping command output into `claude -p` (Module 7).

### Show it an image

Three ways to give Claude an image:

- **Paste** from the clipboard: Ctrl+V, Cmd+V in iTerm2, or Alt+V on Windows and WSL. An
  `[Image #N]` chip appears at the cursor. On WSL both Ctrl+V and Alt+V are bound; use Alt+V if
  your terminal intercepts Ctrl+V.
- **Drag and drop** the file into the Claude Code window.
- **Give the path** in the prompt, as in the docs' example:
  `Analyze this image: /path/to/your/image.png`

You can use several images in one conversation. Ctrl+Click (Cmd+Click on Mac) on an `[Image #N]`
chip opens the image in your default viewer. A screenshot next to a mockup is also one of the
"ways to check" from the first concept.

### Steer while it works

You don't have to wait for Claude to finish before you speak.

- **Esc** stops the current response or tool call, and Claude keeps the work done so far
  (Module 1). On a permission prompt, Esc declines the action.
- **Type and press Enter while Claude works** to queue a message instead of interrupting. If
  Claude is running tool calls, the message reaches it as soon as those calls finish, within the
  same turn. If the turn ends first, queued messages go out in the order you typed them.
- **Ctrl+Enter** or Ctrl+X Ctrl+S sends queued messages right away (Ctrl+Enter: v2.1.275+).
  Pressing Up from the first line of the input box pulls queued messages back to edit them.
- **Slash commands** typed while Claude works are queued until the turn ends, except a few such as
  `/status` and `/usage`, which run at once. `/model` and `/effort` also take effect as soon as
  you send them.
- **`/btw`** answers a quick side question without adding it to the conversation, and doesn't
  interrupt the turn.

When to stop correcting: press Esc the moment Claude drifts. After two failed corrections, don't
try a third. Run `/clear` and write one better prompt that folds in what you learned; the docs say
that works better almost every time.

One limit on undoing: checkpoints cover only files Claude edited with its own file tools. A file
that only a Bash command touched is not restored by rewind.

### What fills the context window

The context window is everything Claude has in view: your instructions, the files it reads, its
own responses, and content that never appears in your terminal. Before you type anything,
`CLAUDE.md`, auto memory, MCP tool names and skill descriptions are already loaded. Each file read
adds more.

`/context` shows a live breakdown by category, with suggestions for saving space. Run it before you
decide between `/clear` and `/compact`.

Claude Code compacts automatically as you approach the limit, so a full window does not end the
session. After compaction, the system prompt, the project-root `CLAUDE.md`, unscoped rules and auto
memory are re-loaded from disk, and up to five recently modified files that Claude read or edited
are re-read. `/autocompact` (v2.1.221+) sets how full the window gets before that happens, for
example `/autocompact 500k`.

Running out of room is rarely the problem anymore. The reason to manage context is quality and
cost: a focused context gives better answers and costs less.

### /clear or /compact

Both shrink the context. They differ in what survives.

| | `/clear` | `/compact [focus]` |
|---|---|---|
| What it does | Starts a new conversation with empty context (aliases `/reset`, `/new`) | Summarizes the conversation so far |
| Use it when | You switch to unrelated work | You're about to start a long new task in the same thread of work |
| What survives | Nothing from the conversation; the old one stays resumable | The summary, plus what is re-loaded after compaction |

- `/clear` between unrelated tasks costs nothing and stops the next task paying for the
  previous one's history. `/clear oauth-migration` labels the conversation you're leaving, so you
  can find it in the `/resume` picker.
- `/compact focus on the auth bug fix` keeps what you choose, instead of what the automatic pass
  guesses is important.
- `/compact` is itself a large request: it reads the whole conversation to summarize it.
- To compact only part of a conversation, open `/rewind`, select a message, and choose
  **Summarize from here** or **Summarize up to here**.

### Effort and thinking

Effort is the main control for how long Claude thinks. It replaces most of what people used to do
with prompt wording: "think step by step", "be thorough" and "think hard" are ordinary prompt
text, not keywords.

- **Levels:** low, medium, high, xhigh and max for Opus 5.5, Sonnet 5.5 and Haiku 5.5 (Opus 4.6
  and Sonnet 4.6 have no xhigh). The 5.5 models and Fable 5.2 default to medium; the docs say a
  new session runs Opus 5.5 at medium on most plans and providers. Defaults vary by model, so
  check yours.
- **When to change it:** `/effort high` or `/effort xhigh` when edge cases are easy to miss;
  `/effort low` for quick back-and-forth. Save `max` for a hard problem; on ordinary tasks it
  tends to overthink.
- **How:** `/effort` alone opens a slider, `/effort <level>` sets it, and `/effort auto` clears
  the saved level for the active model. A change applies to your next message. `--effort` sets it
  for one session at launch.
- **One turn only:** put the word `ultrathink` anywhere in a prompt to ask for deeper reasoning on
  that turn without changing the session's effort. Typed in the terminal it also raises that turn
  to xhigh (v2.1.311+).

Extended thinking is the reasoning Claude does before it answers. Opus 5.5, Sonnet 5.5, Haiku 5.5
and the Fable models always use it, so the Alt+T (Option+T on macOS) toggle has no effect on them.
Thinking output is collapsed by default; Ctrl+O toggles verbose mode to show it.

### Pick a model

- **In a session:** `/model` opens a picker. Enter switches and saves the model as your default;
  `s` switches for this session only. In the picker, the left and right arrows adjust effort.
  `/model sonnet` switches at once. Alt+P (Option+P on macOS) switches models without clearing
  your prompt.
- **At launch:** `claude --model opus`.
- **Which wins:** `/model` in the session, then `--model`, then `ANTHROPIC_MODEL`, then the `model`
  key in a settings file, then `ANTHROPIC_DEFAULT_MODEL` for new sessions.

The aliases, and what they resolve to on 2.1.333 (aliases change between releases):

| Alias | Use | Resolves to on 2.1.333 |
|-------|-----|------------------------|
| `opus`, `best` | Complex reasoning | Opus 5.5 |
| `sonnet` | Daily coding | Sonnet 5.5 (on the Anthropic API) |
| `haiku` | Simple, fast tasks | Haiku 5.5 |
| `fable` | | Fable 5.2 |
| `opusplan` | Opus in plan mode, Sonnet for execution | |

Also listed: `default`, `sonnet[1m]` and `opus[1m]`. The costs page says Sonnet handles most coding
tasks well at lower cost than Opus; keep Opus for complex architectural decisions or multi-step
reasoning.

### Watch usage and cost

`/usage` (aliases `/cost`, `/stats`) shows session cost, plan usage limits and activity stats.
`/stats` opens it on the Stats tab. It runs even while Claude is responding.

- On a Pro, Max, Ultra, Team or Enterprise plan you see plan usage bars and activity stats, broken
  down by skill, subagent, plugin and MCP server. The Session block's token usage is meant for API
  users.
- The dollar figure is worked out locally from token counts at list price, unless an administrator
  sets a pricing table.
- The totals reset when `/clear` starts a new session (v2.1.211+).

What drives usage: a session that has collected several unrelated tasks re-reads all of them on
every turn, and a one-line question in a session
open all day still draws usage for the whole conversation. The prompt cache lasts about an hour on
a subscription and five minutes on an API key.

The habits that help, all from this module: clear between unrelated tasks, compact with a focus,
write specific prompts, press Esc early when Claude heads the wrong way, and lower effort or switch
model for simple tasks. `/context` shows what is using space, and `/mcp` lets you disable MCP
servers you aren't using.

### Find an old prompt

- **Up and Down** move through history once the cursor is on the first or last row of the input.
  History is kept per working directory, so Up reaches prompts from past sessions of the same
  project.
- **Ctrl+R** starts a reverse search; press it again for older matches. In fullscreen rendering it
  opens a search dialog instead: Enter puts the match in the prompt, Esc cancels.
- **Esc Esc with text in the input** clears it and saves the draft to history, so Up brings it
  back. (On an empty input, Esc Esc opens the rewind menu, as in Module 1.)
- **Ctrl+C cleared a draft by mistake?** Press Up once on the empty prompt to get it back
  (v2.1.288+).

## Demo script

About 12 minutes, on any repo with tests, on a branch. Pick one function with an edge case the
code doesn't handle (an empty list, a zero, a missing key) before you start.

1. Start a session and show the baseline.

   ```bash
   claude
   ```

   ```text
   /context
   ```

   Expected: a breakdown by category. Point out that `CLAUDE.md`, MCP tools and skills are there
   before anyone has typed a prompt.

2. Send a vague prompt.

   ```text
   fix the edge cases in <path/to/file>
   ```

   Expected: Claude picks the edge cases and the behaviour itself. In the dry run it changed three
   things, including the exception another function raises, and then asked whether that was
   wanted. Show `!git diff --stat`, then undo with `!git stash -u`.

3. Clear, and send the specific version.

   ```text
   /clear
   ```

   ```text
   <function> in @<path/to/file> fails when <the edge case>. It should <expected behaviour>. Write a failing test that reproduces it, then fix it. Change nothing else. Run <your test command> and show me the command you ran and its output.
   ```

   Expected: one test, one fix, and the test command with its output in the answer. Compare
   `!git diff --stat` with step 2.

4. Queue a correction while Claude works.

   ```text
   Summarise every file in this repository, one paragraph each. Don't change any files.
   ```

   While it works, type this and press Enter:

   ```text
   Change of plan: only the files under <folder>, then stop.
   ```

   Expected: the message is queued, reaches Claude when its current tool calls finish, and the
   answer covers only that folder.

5. Compact with a focus, and compare.

   ```text
   /context
   ```

   ```text
   /compact focus on the fix to <function>
   ```

   ```text
   /context
   ```

   Expected: a smaller Messages figure and total after compacting. The drop is small in a short
   session, because recently read files are re-read.

6. Run one quick task on a smaller model at low effort.

   ```text
   /model
   ```

   Pick Haiku and press `s` (this session only). Then:

   ```text
   /effort low
   ```

   ```text
   In one sentence, what does <function> return for <a simple input>?
   ```

   Expected: a fast, short answer. `/status` shows the model. Set it back with `/effort auto` and
   `/model`.

7. Check what the session cost.

   ```text
   /usage
   ```

   Expected: plan usage bars on a subscription, or session token usage and cost on an API key.

8. Find the vague prompt again with Ctrl+R, typing `edge`. Press Esc to cancel.

## Common mistakes

- **Prompts with no way to check.** Claude says "done" and you can't tell. Name the test or
  command, and ask for the command it ran and its output.
- **Correcting a third time.** After two failed corrections, `/clear` and write one better prompt.
- **One long session for everything.** A session holding several unrelated tasks re-reads all of
  them on every turn. `/clear` when you switch tasks.
- **Expecting `/compact` to empty the window.** It summarizes, and recently read files are re-read
  afterwards. To start clean, use `/clear`.
- **`@` on a folder and expecting its contents.** You get a listing. Mention the files you mean.
- **"think hard" to get more reasoning.** That's ordinary text. Use `/effort`, or `ultrathink` for
  one turn.
- **Pressing Enter in the `/model` picker for a one-off.** That saves the model as your default.
  Press `s` for this session only.

## Checkpoint

1. Rewrite "fix the tests" into a specific prompt. Which three things did you add?
2. Claude is reading the wrong folder. How do you redirect it without losing the work so far, and
   without waiting for it to finish?
3. You've finished a bug fix and are moving to an unrelated feature. `/clear` or `/compact`? Why?
4. What do you get when you `@`-mention a folder, and what else does an `@` file mention add to
   context?
5. A task is simple and you want it cheaper. Name two settings you can change, and the commands.

<details><summary>Answers</summary>

1. Context (the file, the symptom, the command that reproduces it), scope (what to change and what
   not to), and a way to check (a test command, and "show me the command and its output").
2. Type the correction and press Enter to queue it; it reaches Claude when the current tool calls
   finish. Or press Esc, which keeps the work done so far, and then type the correction.
3. `/clear`. The work is unrelated, so the old conversation only crowds out the files you need
   next and costs tokens on every message. `/compact` is for carrying on related work.
4. A folder gives a file listing, not the files' contents. A file mention also adds the
   `CLAUDE.md` files from that file's folder and its parents.
5. Effort (`/effort low`) and model (`/model`, for example Haiku or Sonnet, pressing `s` for this
   session only). You can also set both at launch with `--effort` and `--model`.

</details>

## Further reading

- [Best practices](https://code.claude.com/docs/en/best-practices)
- [Common workflows](https://code.claude.com/docs/en/common-workflows)
- [Interactive mode](https://code.claude.com/docs/en/interactive-mode)
- [Commands](https://code.claude.com/docs/en/commands)
- [Context window](https://code.claude.com/docs/en/context-window)
- [Model configuration](https://code.claude.com/docs/en/model-config)
- [Manage costs](https://code.claude.com/docs/en/costs)
