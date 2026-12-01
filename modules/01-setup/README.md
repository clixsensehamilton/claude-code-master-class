# Module 1: Setup and first session

Verified against Claude Code 2.1.333 on 2026-12-01

This module is for developers who can code but haven't used Claude Code yet. By the end you have
it installed, signed in, pointed at a practice repo, and you know how to steer, stop and resume a
session. Every later module builds on this.

## What you'll be able to do

- Install Claude Code, sign in, and check the install with `claude --version` and `claude doctor`
- Choose a practice repo and start a session in it
- Say which permission mode you are in and switch modes
- Use the core keys and commands of a session: interrupt, rewind, `@`, `!`, `/`
- Exit a session and resume it later

## Concepts

### What Claude Code is

Claude Code is an agent that works in your terminal. You give it a task in plain language, and it
reads files, runs commands and edits code in your project to get that task done. It works through
the steps itself, asking you before it does anything your permission mode doesn't already allow.

The terminal is where this course starts, but the same agent also runs in:

- the VS Code extension (also works in Cursor)
- the JetBrains plugin (needs the CLI installed)
- the Desktop app (bundled; Linux is in beta)
- the web at claude.ai/code, and in the mobile app

### Install and sign in

**Requirements.** macOS 13+, Windows 10 1809+ or Server 2019+, Ubuntu 20.04+, Debian 10+, or
Alpine 3.19+ (run `apk add bash curl` first). 4 GB+ RAM, an x64 or ARM64 CPU, and an internet
connection. It works in Bash, Zsh, PowerShell and CMD.

**Install.** The native installer is the recommended method, and it needs no Node.js.

```bash
# macOS, Linux, WSL
curl -fsSL https://claude.ai/install.sh | bash
```

```powershell
# Windows PowerShell (no admin needed)
irm https://claude.ai/install.ps1 | iex
```

Other methods, one line each:

- Windows CMD: `curl -fsSL https://claude.ai/install.cmd -o install.cmd && install.cmd && del install.cmd`
- Homebrew: `brew install --cask claude-code` (the stable channel, about a week behind;
  `claude-code@latest` tracks the latest release)
- WinGet: `winget install Anthropic.ClaudeCode`
- apt, dnf and apk packages also exist
- npm: `npm install -g @anthropic-ai/claude-code@latest` needs Node.js 22+ and installs the same
  native binary. Don't use `sudo`.

On native Windows, install Git for Windows so Claude can use Bash; without it, it falls back to
PowerShell. On Windows, WSL 2 supports sandboxing and WSL 1 does not.

**Verify.**

- `claude --version` prints the version followed by `(Claude Code)`.
- `claude doctor` runs read-only diagnostics on your install and settings without starting a
  session. Inside a session, `/doctor` (alias `/checkup`) runs diagnostics and proposes fixes.

**Updates.** Native installs update themselves in the background; the new version takes effect the
next time you start Claude Code. Run `claude update` to update now. Package-manager installs (Homebrew,
WinGet and the rest) don't auto-update by default.

**Sign in.** You need a Pro, Max, Ultra, Team, Enterprise or Console account. The free claude.ai
plan does not include Claude Code. Teams on a cloud provider can use Amazon Bedrock, Google Cloud's
Agent Platform (formerly Vertex AI) or Microsoft Foundry instead.

The first time you run `claude`, it opens your browser to sign in. If the browser doesn't open,
press `c` to copy the URL. When the terminal shows `Login successful`, press Enter. Later, `/login`
switches accounts and `/logout` signs out. Outside a session, use `claude auth status`.

**The API key gotcha.** If the `ANTHROPIC_API_KEY` environment variable is set, it takes precedence
over your subscription once you approve it, and that can cause failures. If you meant to use your
subscription, run `unset ANTHROPIC_API_KEY`, start Claude again and check `/status`.

### Pick your practice repo

Every exercise in this course runs on a repo you choose, in any language. A good practice repo:

- **has tests** you can run with one command, so you can check Claude's work
- **is small enough to read**, so you can tell whether Claude's explanation is right
- **is under git**, so every change is visible in `git diff` and easy to undo

If none of your repos fits, clone any small open-source project that has tests. Either way, create a
new branch before you start, for example `git switch -c claude-practice`, and do all course work
there.

### Workspace trust

The first time you start an interactive session in a folder you haven't trusted, Claude Code shows
the **workspace trust dialog**. Read it before you accept: trusting the folder turns on the
project's own settings, namely the allow rules in its `.claude/settings.json` and any
`additionalDirectories`, and the dialog lists them for you to review. A repo you cloned from a
stranger can ship allow rules, so look at that list.

In a git repo, trust applies to the whole repo from its root. Outside git, it applies to the folder
you started in and its subfolders.

If you start Claude from your home directory, trust lasts for that session only and the dialog comes
back on every launch. Start from your project folder instead. No trust dialog appears with
`claude -p` or in SDK sessions.

### Permission modes

The permission mode decides what Claude may do without asking you first. When Claude wants to do
something your mode doesn't allow, such as run a shell command in Manual, it asks you first: that
question is a **permission prompt**. Read the prompt, then answer it.

| Mode | Runs without asking | Use it when |
|------|---------------------|-------------|
| `default` (shown as Manual; alias `manual`) | Reads in your working directories. Everything else asks | Learning, unfamiliar repos, anything you want to watch step by step |
| `acceptEdits` | Reads, file edits, and `mkdir`, `touch`, `mv`, `cp` | You trust the task and will review the diff afterwards |
| `plan` | Read-only exploration; nothing is changed | You want a plan before any change |
| `auto` | A background classifier reviews actions instead of you | Longer tasks where you don't want to answer every prompt |
| `dontAsk` | Only tools you pre-approved; everything else is denied | CI and other unattended runs |
| `bypassPermissions` | Everything | Only inside an isolated container or VM |

Things to know:

- **Check your mode, don't assume it.** On v2.1.283+ an interactive session starts in `auto` when
  your model and provider are eligible; otherwise it starts in Manual. Look at the mode indicator
  when a session opens.
- **Shift+Tab** cycles `default` → `acceptEdits` → `plan`, then any optional modes you have
  enabled. `dontAsk` is not in the cycle.
- **`--permission-mode <mode>`** sets the starting mode, for example
  `claude --permission-mode default`. The alias `manual` works on v2.1.200+. To start in auto, use
  `--permission-mode auto` (the old `--enable-auto-mode` flag was removed in v2.1.111).
- **Auto falls back to prompting** after 3 blocked actions in a row or 20 in total.
- **Bypass is dangerous.** `bypassPermissions` (or `--dangerously-skip-permissions`) gives no
  protection against prompt injection. It must be enabled at launch, it refuses to run as root or
  under `sudo`, and deny rules still apply. Never use it on your own machine.

### Your first session

Start Claude from the root of your practice repo:

```bash
cd path/to/your-repo
claude
```

Then type a request in plain language and press Enter. The keys and prefixes you will use all the
time:

| Key or prefix | What it does |
|---------------|--------------|
| Esc | Interrupts Claude and keeps the work done so far |
| Esc Esc (on an empty prompt) | Opens the rewind menu (also `/checkpoint`, `/undo`) |
| `@` | Autocompletes a file path, so you can point at a file |
| `!` at the start | Runs a shell command and adds its output to the session |
| `/` | Opens the menu of commands and skills |
| `\` + Enter or Ctrl+J | New line without sending (works in any terminal) |
| Ctrl+V, Cmd+V (iTerm2) or Alt+V (Windows/WSL) | Pastes an image as an `[Image #N]` chip |
| Ctrl+C | Interrupts; when idle, clears the prompt, and a second press exits |

Shift+Enter also makes a new line in some terminals, and Option+Enter does on macOS when Option is
set as Meta.

Commands for this module:

| Command | What it does |
|---------|--------------|
| `/help` | Lists help and commands |
| `/clear` | Starts a fresh conversation (aliases `/reset`, `/new`); the old one stays resumable |
| `/compact [instructions]` | Compacts the conversation, with optional instructions |
| `/status` | Shows status; use it to confirm how you are signed in |
| `/usage` | Shows usage (aliases `/cost`, `/stats`) |
| `/model` | Switches model and saves it as your default; press `s` in the picker for this session only |
| `/exit` | Ends the session (alias `/quit`); Ctrl+D twice also exits |

You will meet `/init`, `/memory`, `/permissions` and `/config` in later modules.

### Ending and resuming

Conversations are saved, so you can pick up where you left off:

- `claude -c` (`--continue`) resumes the most recent conversation in the current directory. It
  skips `-p` and SDK sessions.
- `claude -r` (`--resume`) opens a picker, or resumes a session by ID or name.
- Inside a session, `/resume` (alias `/continue`) does the same, and `/rename` gives the current
  session a name you can find later.

`claude -p "query"` runs one query and exits, with no interactive session. Module 7 covers it.

## Demo script

About 8 to 10 minutes, on any repo with tests. Use a branch, and start with nothing else open.

1. Show the install in a plain terminal.

   ```bash
   claude --version
   claude doctor
   ```

   Expected: a version number followed by `(Claude Code)`, then a diagnostics report. No session
   starts.

2. Start a session from the repo root, in Manual mode.

   ```bash
   cd path/to/demo-repo
   claude --permission-mode default
   ```

   Expected: if this folder hasn't been trusted yet, the workspace trust dialog appears. Point out
   the list of project settings it would turn on, then accept. Explain the flag: without it, v2.1.283+
   starts in auto when the model and provider are eligible.

3. Point at the mode indicator: it shows Manual. Press Shift+Tab to cycle through the modes, saying
   each mode name out loud as it passes, until it shows Manual again.

   Expected: the indicator moves `default` → `acceptEdits` → `plan`, then any optional modes you
   have enabled, and back to Manual.

4. Ask a read-only question.

   ```text
   Explain what this repository does in three sentences, then tell me how to run its tests. Don't change any files.
   ```

   Expected: Claude reads files without asking (reads are allowed in Manual). If it wants to run a
   command, a permission prompt appears; read the prompt to the room before answering.

5. Point at one file with `@`.

   ```text
   What does @README.md say about setup that you didn't mention?
   ```

   Expected: `@` opens path completion as you type; Claude answers using that file. If the repo
   has no `README.md`, point at any file it does have.

6. Run a shell command yourself with `!`.

   ```text
   !git status
   ```

   Expected: the command's output appears in the session, and Claude can refer to it next.

7. Interrupt on purpose.

   ```text
   Summarise every file in this repository, one paragraph each.
   ```

   Press Esc after a few seconds, while Claude is working (if a permission prompt comes up first,
   answer it, then press Esc once Claude is working again). Expected: Claude stops and keeps what
   it had done so far. Then press Esc twice on the empty prompt to show the rewind menu, and close
   it again.

8. Show where to check the account and usage.

   ```text
   /status
   ```

   Then `/usage`. Expected: status and usage screens. Mention the `ANTHROPIC_API_KEY` gotcha here.

9. Exit and resume.

   ```text
   /exit
   ```

   ```bash
   claude -c
   ```

   ```text
   What was the test command you told me earlier?
   ```

   Expected: the earlier conversation is back, and Claude answers from it.

## Common mistakes

- **`ANTHROPIC_API_KEY` is set and sign-in misbehaves.** Once approved, the key takes precedence
  over your subscription, and that can cause failures. Run `unset ANTHROPIC_API_KEY`, restart, and check `/status`.
- **Signing in with a free claude.ai account.** The free plan has no Claude Code access. Use a Pro,
  Max, Ultra, Team, Enterprise or Console account.
- **Running `sudo npm install -g`.** Don't use `sudo`. Prefer the native installer; if you use npm,
  it needs Node.js 22+.
- **Starting Claude in your home directory.** Trust lasts one session there and the dialog returns
  every launch. `cd` into the project first.
- **Assuming you are in Manual mode.** On v2.1.283+ you may start in auto. Read the mode indicator,
  or start with `claude --permission-mode default`.
- **Using bypass to stop the prompts.** It has no protection against prompt injection. Use
  `acceptEdits` or `auto` instead, and keep bypass for isolated containers or VMs.
- **`claude -c` opens the wrong conversation, or none.** It resumes the most recent conversation in
  the current directory. Run it from the folder you worked in, or use `claude -r` to pick one.

## Checkpoint

1. Which command checks your install without starting a session?
2. You have a Pro subscription, but sign-in keeps failing and `ANTHROPIC_API_KEY` is set in your
   shell. What is going on, and what do you do?
3. In `default` (Manual) mode, what runs without asking, and what asks first?
4. How do you stop Claude mid-task, and how do you open the rewind menu?
5. You exit a session and want it back tomorrow. Which command do you run, and from where?

<details><summary>Answers</summary>

1. `claude doctor`. (`claude --version` only prints the version.)
2. Once approved, the API key takes precedence over the subscription, and that can cause failures.
   Run `unset ANTHROPIC_API_KEY`, restart Claude, and check `/status`.
3. Reads in your working directories run freely. Anything else, such as edits or shell commands,
   asks first.
4. Esc interrupts and keeps the work done so far. Esc Esc on an empty prompt opens the rewind menu.
5. `claude -c`, from the same directory. Or `claude -r` to pick from a list.

</details>

## Further reading

- [Overview](https://code.claude.com/docs/en/overview)
- [Quickstart](https://code.claude.com/docs/en/quickstart)
- [Set up Claude Code](https://code.claude.com/docs/en/setup)
- [Authentication](https://code.claude.com/docs/en/authentication)
- [Security](https://code.claude.com/docs/en/security)
- [Permissions](https://code.claude.com/docs/en/permissions)
- [Permission modes](https://code.claude.com/docs/en/permission-modes)
- [Interactive mode](https://code.claude.com/docs/en/interactive-mode)
- [Commands](https://code.claude.com/docs/en/commands)
- [CLI reference](https://code.claude.com/docs/en/cli-reference)
