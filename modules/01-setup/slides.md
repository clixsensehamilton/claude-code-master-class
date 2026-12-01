---
marp: true
theme: masterclass
paginate: true
---

<!-- _class: title -->

# Module 1: Setup and first session

Claude Code Master Class

---

## What Claude Code does

<!-- see: What Claude Code is -->

- You give it a task; it reads, runs and edits to get it done
- It asks before anything your mode doesn't allow
- Also in VS Code, JetBrains, Desktop, web and mobile

---

## Install and verify

<!-- see: Install and sign in -->

```bash
curl -fsSL https://claude.ai/install.sh | bash   # macOS, Linux, WSL
irm https://claude.ai/install.ps1 | iex          # Windows PowerShell
claude --version    # <version> (Claude Code)
claude doctor       # diagnostics, no session
```

Native installer recommended.

---

## Sign in

<!-- see: Install and sign in -->

- Pro, Max, Ultra, Team, Enterprise or Console. Not the free plan
- First `claude` opens the browser; press Enter at `Login successful`
- `ANTHROPIC_API_KEY` set? It wins over your subscription once approved: `unset` it, check `/status`

---

## Pick your practice repo

<!-- see: Pick your practice repo -->

- Has tests you can run with one command
- Small enough to read
- Under git, on a new branch
- None fits? Clone a small open-source project with tests

---

## Workspace trust

<!-- see: Workspace trust -->

- Shown the first time you start in an untrusted folder
- Trusting turns on the project's `.claude/settings.json` allow rules: read the list
- Keyed to the git repo root
- Home directory: trust lasts one session only

---

## Six permission modes

<!-- see: Permission modes -->

- **default** (Manual): reads free, everything else asks
- **acceptEdits**: plus file edits and `mkdir` `touch` `mv` `cp`
- **plan**: read-only exploration
- **auto**: a classifier reviews actions for you
- **dontAsk**: pre-approved only (CI) · **bypassPermissions**: isolated VMs only

---

## Check your mode, then switch it

<!-- see: Permission modes -->

- v2.1.283+: may start in **auto** if model and provider are eligible. Read the indicator
- **Shift+Tab**: default → acceptEdits → plan → optional modes
- `claude --permission-mode default` to start in Manual
- Never bypass on your own machine

---

## Keys you'll use every session

<!-- see: Your first session -->

- **Esc** interrupts, keeps the work so far
- **Esc Esc** on an empty prompt: rewind menu
- **@** file path · **!** shell command · **/** command menu
- **\\ + Enter** or **Ctrl+J**: new line

---

## First commands

<!-- see: Your first session -->

- `/help` · `/status` · `/usage`
- `/clear` fresh start (old one stays resumable)
- `/compact` · `/model`
- `/exit`

---

## Demo: ask, don't change

<!-- see: Demo script -->

<div class="prompt">

```text
Explain what this repository does in three sentences, then tell me how to run its tests. Don't change any files.
```

</div>

Watch for: reads without asking; a prompt if it wants to run a command

---

## Demo: point and run

<!-- see: Demo script -->

<div class="prompt">

```text
What does @README.md say about setup that you didn't mention?
```

</div>

Then, as its own prompt: `!git status`

Watch for: `@` completes the path; `!` output lands in the session

---

## Ending and resuming

<!-- see: Ending and resuming -->

- `claude -c`: most recent conversation in this directory
- `claude -r`: pick from a list, or by ID or name
- `/rename` a session so you can find it
- `claude -p "query"`: runs one query and exits (Module 7)

---

## Common mistakes

<!-- see: Common mistakes -->

- API key overriding your subscription
- Starting in your home directory
- Assuming Manual when you're in auto
- Bypass "to stop the prompts"

---

## Your turn

<!-- see: Checkpoint -->

- Exercises 1.1 to 1.4 in `exercises.md`
- Then answer the checkpoint without notes
