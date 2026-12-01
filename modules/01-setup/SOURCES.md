# Module 1 sources

Verified against the official docs (code.claude.com/docs/en/…) on 2026-12-01, for Claude Code 2.1.333.
The lesson may only state what is listed here. `UNVERIFIED` items stay out of the lesson until they're checked.

Base URL: `https://code.claude.com/docs/en/`

## Install and requirements

| Fact | Source |
|------|--------|
| The native installer is the recommended method. macOS/Linux/WSL: `curl -fsSL https://claude.ai/install.sh \| bash` | setup.md |
| Windows PowerShell: `irm https://claude.ai/install.ps1 \| iex` (no admin needed). CMD: `curl -fsSL https://claude.ai/install.cmd -o install.cmd && install.cmd && del install.cmd` | setup.md |
| Homebrew `brew install --cask claude-code` (stable channel, about a week behind; `claude-code@latest` tracks latest). WinGet `winget install Anthropic.ClaudeCode`. apt/dnf/apk packages exist | setup.md |
| npm `npm install -g @anthropic-ai/claude-code@latest` needs Node.js 22+ and installs the same native binary. It is **not** marked deprecated. Don't use `sudo` | setup.md |
| OS: macOS 13+, Windows 10 1809+ / Server 2019+, Ubuntu 20.04+, Debian 10+, Alpine 3.19+ (needs `apk add bash curl`). Hardware: 4 GB+ RAM, x64 or ARM64, internet | setup.md |
| Shells: Bash, Zsh, PowerShell, CMD. The native install needs no Node | setup.md |
| Native Windows: Git for Windows is recommended for the Bash tool, with PowerShell as the fallback. WSL 2 supports sandboxing; WSL 1 does not | setup.md, quickstart.md |

## Verify and update

| Fact | Source |
|------|--------|
| `claude --version` prints `<version> (Claude Code)` | quickstart.md |
| `claude doctor` gives read-only install/settings diagnostics without starting a session. `/doctor` (alias `/checkup`) runs inside a session and proposes fixes | cli-reference.md, commands.md |
| Native installs auto-update in the background, and the update takes effect on the next start. `claude update` updates now | setup.md |
| Package-manager installs don't auto-update by default (Homebrew/WinGet can opt in with `CLAUDE_CODE_PACKAGE_MANAGER_AUTO_UPDATE=1`) | setup.md |
| `autoUpdatesChannel`: `latest` (default) or `stable`. Turn checks off with `DISABLE_AUTOUPDATER=1` in settings `env` | setup.md |

## Sign in

| Fact | Source |
|------|--------|
| Needs a Pro, Max, Ultra, Team, Enterprise or Console account. The free claude.ai plan has no Claude Code access | setup.md, authentication.md |
| Cloud providers: Amazon Bedrock, Google Cloud's Agent Platform (formerly Vertex AI), Microsoft Foundry, via env vars or "3rd-party platform" at login | authentication.md |
| First launch opens the browser (press `c` to copy the URL if it doesn't open). The terminal then shows `Login successful` and asks you to press Enter | authentication.md |
| `/login` signs in or switches accounts. `/logout` signs out and resets first-launch setup. CLI: `claude auth login \| logout \| status` | authentication.md, cli-reference.md |
| If `ANTHROPIC_API_KEY` is set it takes precedence over a subscription once approved, which can cause failures. Fix: `unset ANTHROPIC_API_KEY`, then check `/status` | authentication.md |
| Credentials live in the macOS Keychain, or `~/.claude/.credentials.json` (mode 0600) on Linux, or `%USERPROFILE%\.claude\.credentials.json` on Windows | authentication.md |

## Workspace trust

| Fact | Source |
|------|--------|
| The docs name it the **workspace trust dialog**. It appears in interactive sessions when you start in a folder you haven't trusted | security.md |
| Trusting unlocks the project's `.claude/settings.json` allow rules and `additionalDirectories`; the dialog lists them for review | permissions.md |
| In a git repo, trust is keyed to the repo root. Outside git, it's keyed to the start directory and its subdirectories | permissions.md |
| Started from your home directory, trust lasts for that session only and the dialog returns every launch | security.md, permissions.md |
| No trust dialog appears in `claude -p` or SDK sessions | permissions.md |

## Permission modes

| Fact | Source |
|------|--------|
| Modes: `default` (shown as "Manual"; alias `manual`), `acceptEdits`, `plan`, `auto`, `dontAsk`, `bypassPermissions` | permission-modes.md |
| `default`: reads in the working dirs run freely; anything else asks | permission-modes.md |
| `acceptEdits`: reads, file edits and `mkdir`/`touch`/`mv`/`cp` run without asking | permission-modes.md |
| `plan`: read-only exploration before changing anything | permission-modes.md |
| `auto`: a background classifier reviews actions instead of you. It is the starting mode for interactive sessions on v2.1.283+ **when the model/provider is eligible**; otherwise the session starts in Manual. It falls back to prompting after 3 consecutive or 20 total blocks | permission-modes.md, security.md |
| `dontAsk`: only pre-approved tools run and everything else is denied (for CI). It isn't in the Shift+Tab cycle | permission-modes.md |
| `bypassPermissions`: runs everything; for isolated containers/VMs only, with no protection against prompt injection. It must be enabled at launch, is refused as root/sudo, and deny rules still apply | permission-modes.md |
| Shift+Tab cycles `default` → `acceptEdits` → `plan` (then any enabled optional modes) | permission-modes.md, interactive-mode.md |
| `--permission-mode <mode>` sets the starting mode (also works with `-p`). `--dangerously-skip-permissions` = bypass | cli-reference.md |

## Commands and keys for a first session

| Fact | Source |
|------|--------|
| `/help`; `/clear` (aliases `/reset`, `/new`; the old conversation stays resumable); `/compact [instructions]`; `/init` writes a CLAUDE.md | commands.md |
| `/model` switches model (saved as default; `s` in the picker = this session only); `/config` (alias `/settings`); `/permissions`; `/status`; `/usage` (aliases `/cost`, `/stats`); `/memory`; `/exit` (alias `/quit`) | commands.md |
| Esc interrupts Claude and keeps the work done so far. Esc Esc on an empty prompt opens the **rewind** menu (aliases `/checkpoint`, `/undo`) | interactive-mode.md, commands.md |
| `@` autocompletes file paths. `!` at the start runs a shell command and adds its output to the session. `/` opens the command/skill menu | interactive-mode.md |
| Paste an image: Ctrl+V, Cmd+V (iTerm2) or Alt+V (Windows/WSL) gives an `[Image #N]` chip | interactive-mode.md |
| Multiline: `\` + Enter (any terminal), Ctrl+J (any terminal), Shift+Enter (some), Option+Enter (macOS with Meta) | interactive-mode.md |
| Ctrl+C interrupts; when idle, it clears the prompt and a second press exits. Ctrl+D twice exits | interactive-mode.md |

## Ending, resuming, one-shot

| Fact | Source |
|------|--------|
| `claude -c` / `--continue` resumes the most recent conversation in this directory (it skips `-p`/SDK sessions) | cli-reference.md |
| `claude -r` / `--resume` opens a picker, or resumes by ID/name. `/resume` (alias `/continue`) works inside a session. `/rename` names the session | cli-reference.md, commands.md |
| `claude -p "query"` runs one query and exits. More in Module 7 | quickstart.md, cli-reference.md |

## Where it runs

| Fact | Source |
|------|--------|
| Terminal CLI, VS Code extension (also Cursor), JetBrains plugin (needs the CLI), Desktop app (bundled; Linux in beta), web at claude.ai/code and in the mobile app | overview.md |

## UNVERIFIED (kept out of the lesson)

- The exact wording and option labels of the terminal trust dialog (only the VS Code title is quoted in the docs).
- Whether hooks run in an interactive session in a never-trusted folder.
- The `#` memory shortcut (not in the current docs; teach `/memory`).
- Esc Esc as "edit previous message" (the docs say rewind only).
- Image-paste key on native Linux terminals and macOS Terminal.app.
- Whether 2.1.333 is the latest release (changelog not fetched).

## Version-sensitive (flag in the lesson)

- Auto as the starting mode: v2.1.283+, with eligible models only.
- `manual` alias: v2.1.200+.
- `--enable-auto-mode` removed in v2.1.111 (use `--permission-mode auto`).
- Vertex AI renamed to Google Cloud's Agent Platform.
