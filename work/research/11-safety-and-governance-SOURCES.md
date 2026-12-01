# Module 11 sources

Verified against the official docs on 2026-12-02 for Claude Code 2.1.333.

Base URL: https://code.claude.com/docs/en/

Source column = page slug under the base URL, then the section heading (`>` separates heading levels). Pages read: `security`, `permissions`, `permission-modes`, `sandboxing`, `settings` (with `settings-reference` index), `managed-settings`, `authentication`, `data-usage`, `devcontainer`, `monitoring-usage`, `costs`, `hooks`. The `permissions`, `managed-settings`, and `hooks` pages were only partly read (large pages), so facts from their unread tails are not listed.

## 1. Security model

| Fact | Source |
|---|---|
| A session's permission mode sets which actions Claude can take without asking. | security > Permission-based architecture |
| Auto mode is the built-in starting permission mode for interactive terminal and VS Code sessions. | security > Permission-based architecture |
| Manual mode: Claude Code starts with read-only permissions. It asks before editing files, running tests, or executing commands, and you approve once or allow from then on. | security > Permission-based architecture |
| Manual mode runs a built-in set of read-only commands (such as `ls`, `cat`, `git status`) without asking. | security > Permission-based architecture |
| Auto mode: a separate classifier model reviews actions instead of you and blocks the ones it judges unsafe. | security > Permission-based architecture |
| In Manual mode, Claude Code asks before its file tools read or write outside the folder where it was started and its subfolders (working directory boundary). | security > Built-in protections |
| The working-directory boundary is a permission prompt. A Bash command you approve can still write anywhere your user account can. | security > Built-in protections |
| To read a folder without the prompt, add it as an additional directory. To restrict Bash at OS level, turn on sandboxing. | security > Built-in protections |
| Built-in protections listed: sandboxed Bash tool (`/sandbox`), working directory boundary, prompt-fatigue allowlisting, Accept Edits mode. | security > Built-in protections |
| Accept Edits mode auto-approves file edits and a fixed set of filesystem Bash commands (`mkdir`, `touch`, `rm`, `mv`, `cp`, `sed`) for paths in the working directory. Other Bash commands and out-of-scope paths still prompt. | security > Built-in protections |
| Core protections: permission system (sensitive operations need approval in Manual mode) and network command approval (`curl` and `wget` prompt by default in Manual mode). | security > Core protections |
| Additional safeguards: network request approval, web page summaries for WebFetch, trust verification, command injection detection, fail-closed matching, secure credential storage. | security > Additional safeguards |
| Trust verification: in an interactive session, the workspace trust dialog appears when you start Claude Code in an untrusted folder. Servers in a project `.mcp.json` have their own approval prompt. | security > Additional safeguards |
| A `-p` session shows neither the trust dialog nor the MCP approval prompt. | security > Additional safeguards |
| Starting Claude Code in your home directory holds trust for the session only and it is not saved to disk; start from a project subdirectory so trust is saved per directory. | security > Additional safeguards |
| Command injection detection: in Manual mode Claude Code asks before running a Bash command it cannot fully analyze. An allow rule for part of a command does not skip that prompt. | security > Additional safeguards |
| Fail-closed matching: in Manual mode, unmatched commands require approval by default. | security > Additional safeguards |
| Secure credential storage: macOS Keychain when available; on Linux a file with mode `0600`; on Windows a file inheriting the user profile directory ACLs. | security > Additional safeguards |
| Web page summaries: for most WebFetch fetches, a separate model call reads the page and Claude receives that call's answer instead of the raw page. | security > Additional safeguards |
| Windows WebDAV: Anthropic recommends against enabling WebDAV or letting Claude access `\\*` paths, because WebDAV can make network requests that bypass the permission system. | security (warning box under Additional safeguards) |
| "You're responsible for reviewing proposed code and commands for safety before approval." | security > User responsibility |
| Cloud sessions run shell commands and edits in an isolated, Anthropic-managed VM by default. | security > Cloud execution security |
| Remote Control: code execution and file access stay on the local machine; the session transcript is stored on Anthropic servers to sync across devices. | security > Cloud execution security |
| Anthropic security foundation cited: SOC 2 Type 2 report and ISO 27001 certificate, via the Anthropic Trust Center. | security > Security foundation |
| Working with sensitive code: review suggested changes; use project-specific permission settings; for extra isolation, run the Claude Code process inside the sandbox runtime or a dev container; audit with `/permissions`. | security > Security best practices |
| Team security: use managed settings; share approved permission config through version control; monitor via OpenTelemetry metrics; audit or block settings changes with `ConfigChange` hooks. | security > Team security |
| `/security-review` runs an on-demand security pass over the changes on the current branch. | security > Related resources |
| Docs warn: "no system is completely immune to all attacks." | security (warning box) |
| Permission modes table: `default` (CLI alias `manual`), `acceptEdits`, `plan`, `auto`, `dontAsk`, `bypassPermissions`. | permission-modes > Permission modes |
| Read-only by default is true only for Manual mode. In `default` mode, file reads inside working directories need no approval. Terminal default is `auto` from v2.1.283 (see Version-sensitive). | permission-modes > Permission modes; > Which mode a session starts in; security > Permission-based architecture |

## 2. Prompt injection

| Fact | Source |
|---|---|
| Prompt injection is an attack where malicious text tries to override an assistant's instructions. | security > Protect against prompt injection |
| Core protections: in Manual mode sensitive operations need explicit approval; network commands prompt by default. | security > Core protections |
| Best practices for untrusted content: (1) review suggested commands before approval; (2) avoid piping untrusted content directly to Claude; (3) verify proposed changes to critical files; (4) use VMs to run scripts and tool calls, especially with external web services; (5) report suspicious behavior with `/feedback`. | security > Best practices for working with untrusted content |
| Docs warn: while safeguards "significantly reduce risk, no system is completely immune." | security (warning box) |
| Permission rules are enforced by Claude Code, not by the model. Instructions in a prompt or CLAUDE.md do not change them. | permissions > Manage permissions (note) |
| Sandbox restrictions still apply even if a prompt injection bypasses Claude's decision-making. Use permissions and sandboxing together for defense in depth. | permissions > How permissions interact with sandboxing |
| Built-in Read, Edit, Write, WebFetch and WebSearch run outside the sandbox and follow permission rules instead. | sandboxing > Known limitations |
| WebFetch domain safety check: before fetching, the hostname (not the path or contents) is sent to `api.anthropic.com` for a blocklist check, cached 5 minutes. Disable with `skipWebFetchPreflight`. | data-usage > WebFetch domain safety check |
| If you set `skipWebFetchPreflight: true`, the docs say to combine it with `WebFetch` permission rules if you need to restrict which domains Claude can reach. | data-usage > WebFetch domain safety check |
| `bypassPermissions` "offers no protection against prompt injection or unintended actions." | permission-modes > bypassPermissions mode |
| A PreToolUse hook's `allow` does not override a matching deny rule, and a matching ask rule still prompts. | permissions > Extend permissions with hooks > Precedence among rules, hooks, and mods |
| An MCP server defined in `.mcp.json` is not the full list: servers at other scopes, connectors, and plugins also load. Anthropic does not security-audit MCP servers. | security > MCP security |

## 3. Permission rules

| Fact | Source |
|---|---|
| Rules are evaluated in order: deny, then ask, then allow. The first match decides. Rule specificity does not change the order. | permissions > Manage permissions |
| A broad deny such as `Bash(aws *)` blocks calls that a narrower allow such as `Bash(aws s3 ls)` would match. An allow rule cannot carve an exception out of a deny. | permissions > Manage permissions |
| A matching ask rule prompts even when a more specific allow rule also matches. | permissions > Manage permissions |
| A deny in any settings scope blocks the tool, even if another scope allows it. A user-level deny blocks a project-level allow. | permissions > Settings precedence |
| A managed deny cannot be overridden by `--allowedTools`; `--disallowedTools` can add restrictions. | permissions > Settings precedence |
| `permissions.allow` lists from multiple settings files are combined, not replaced. | settings > Lists merge instead of overriding |
| Rule format is `Tool` or `Tool(specifier)`. A bare name such as `Bash`, `Read`, or `WebFetch` matches all uses of that tool. | permissions > Permission rule syntax |
| `Bash(*)` is equivalent to `Bash`. As a deny rule, either form removes the tool from Claude's context. | permissions > Match all uses of a tool |
| Deny and ask rules can match a top-level input parameter with `Tool(param:value)`. | permissions > Match by input parameter |
| Example specifiers: `Bash(npm run build)` (exact command), `Read(./.env)`, `WebFetch(domain:example.com)`. | permissions > Use specifiers for fine-grained control |
| Path pattern `//path` is absolute from the filesystem root (e.g., `Read(//Users/alice/secrets/**)`). | permissions > Read and Edit > How path patterns match |
| Path pattern `~/path` is relative to the home directory (e.g., `Read(~/Documents/*.pdf)`). | permissions > How path patterns match |
| Path pattern `/path` is relative to the settings source, not the filesystem root. In project settings it resolves to `<primary working directory>/path`. | permissions > How path patterns match; > Where a pattern anchors |
| Path pattern `path` or `./path` is relative to the current directory. | permissions > How path patterns match |
| `/Users/alice/file` is not absolute; the single leading slash anchors at the settings source. Use `//Users/alice/file`. | permissions > How path patterns match (warning) |
| Read and Edit rules use gitignore pattern syntax. `*` matches within one path segment; `**` matches across directories. | permissions > How path patterns match; > How deep a pattern matches |
| A `/path` rule in user settings (`~/.claude/settings.json`) anchors at `~/.claude/`, not the project. Use `//` or `~/` for rules that apply in every project. | permissions > Where a pattern anchors |
| Bare filenames match at any depth: `Read(.env)` equals `Read(**/.env)`. `Read(//**/.env)` matches `.env` anywhere on the filesystem. | permissions > How deep a pattern matches |
| Allow rule `Edit(src/**)` matches only `<cwd>/src`. Deny or ask rule `Read(secrets/**)` matches a `secrets` directory at any depth. | permissions > How deep a pattern matches |
| On Windows, paths normalize to POSIX form, so `C:\Users\alice` becomes `/c/Users/alice`; use `//c/**/.env` for one drive or `//**/.env` for all drives. | permissions > How path patterns match |
| A `Read(path)` deny rule covers Grep and Glob (best effort), `@file` mentions, and Edit/Write of the same path, including creating a new file there. | permissions > What Read and Edit rules cover |
| Read/Edit deny rules do NOT cover a command that reads files without naming them (e.g., `grep -r pattern .`), or subprocesses that open files themselves (e.g., Python or Node scripts). They do cover redirection targets and recognized file commands (`cat`, `head`, `tail`, `sed`, `tee`). | permissions > What Read and Edit rules cover (warning) |
| `.claudeignore` has no effect. Move its entries into `Read` deny rules. | permissions > Read and Edit (intro) |
| `Write(path)`, `Glob(path)`, `Grep(path)` do not match. Use `Edit(path)` for Write, and `Read(path)` for Glob and Grep. | permissions > Write, Glob, and Grep rules don't match |
| Compound commands: Claude Code splits on `&&`, `\|\|`, `;`, `\|`, `\|&`, `&`, and newlines. Every subcommand must be allowed for a compound command to run without a prompt. | permissions > Bash > Compound commands |
| `Bash(safe-cmd *)` does not allow `safe-cmd && other-cmd`. | permissions > Bash > Compound commands |
| Deny and ask rules apply to subcommands nested in subshells, command substitutions, and loops. | permissions > Bash > Compound commands |
| Before matching allow rules, these wrappers are stripped: `timeout`, `time`, `nice`, `nohup`, `stdbuf`, `command`, `builtin`, zsh `noglob`, and bare `xargs`. The list is built in and not configurable. | permissions > Bash > Wrappers |
| Development runners (`npx`, `docker exec`, `devbox run`, `mise exec`, `direnv exec`) are not stripped. `Bash(devbox run *)` matches `devbox run rm -rf .`. Write one specific rule per inner command. | permissions > Bash > Wrappers |
| Prefix rules such as `Bash(find *)` or `Bash(watch *)` cannot auto-approve exec wrappers or `find` actions that run, delete, or write (`-exec`, `-delete`, `-fprint`). | permissions > Bash > Exec wrappers and find actions |
| A Bash rule matches the command text as written. `Bash(curl *)` stops `curl https://example.com` but not `/usr/bin/curl ...` or `sh -c 'curl ...'`. | permissions > Bash > What a Bash rule doesn't match |
| Bash rule limits: a deny or ask rule is "not a security boundary around the program"; use sandboxing for enforcement that does not depend on command text, or a PreToolUse hook to inspect the full command. | permissions > Bash > What a Bash rule doesn't match |
| Read-only commands (`ls`, `cat`, `echo`, `pwd`, `head`, `tail`, `grep`, `find`, `wc`, `which`, `diff`, `stat`, `du`, `cd`, read-only `git`) run without prompting in every mode. The set is not configurable; add an ask or deny rule to force a prompt. | permissions > Bash > Read-only commands |
| Commands longer than 10,000 characters always prompt in Manual mode. | permissions > Bash > Read-only commands |
| `permissions.allow` rules in a project's `.claude/settings.json` apply only after you accept the workspace trust dialog. `deny` and `ask` apply right away. | permissions > Project allow rules and workspace trust; settings > Troubleshoot a setting that doesn't apply |
| "Yes, and don't ask again" saves an allow rule to `.claude/settings.local.json`, not the shared project file (CLI). | settings > Keep personal settings out of a repository |
| Secret protection example: `permissions.deny` containing `Read(./.env)` and `Read(./.env.*)`. | settings > Edit a settings file (example) |
| `permissions.deny` description: "block listed tool uses, including reads of files that hold secrets." | settings-reference > settings index |
| `permissions.denyInsteadOfPrompting`: set `true` in user or managed settings to deny calls that would wait on a prompt, for unattended sessions. | permissions > Permission modes (note); settings > Exceptions to managed settings precedence |
| `defaultMode` set to `auto` or `bypassPermissions` in project `.claude/settings.json` or `.claude/settings.local.json` does not take effect; set it in user, `--settings`, or managed settings. Project `permissions.allow` and `additionalDirectories` take effect only after workspace trust. | permission-modes > Which mode a session starts in; settings > Troubleshoot a setting that doesn't apply |

## 4. Sandboxing

| Fact | Source |
|---|---|
| The sandbox is an OS-enforced boundary around Bash, PowerShell, and Monitor commands and the processes they start. It is off by default. | sandboxing > What the sandbox isolates |
| Writes are allowed by default to the working directory, a per-user temp directory, and added directories. Protected paths stay write-denied. | sandboxing > What the sandbox isolates |
| Reads are allowed for most of the machine, including `~/.ssh` and `~/.aws/credentials`, unless you restrict them. | sandboxing > What the sandbox isolates |
| Network has no direct route. Connections go through a proxy that checks each host against `network.allowedDomains`, which starts empty. | sandboxing > What the sandbox isolates |
| Environment variables are inherited from Claude Code by default. | sandboxing > What the sandbox isolates |
| OS support: macOS uses the built-in Seatbelt framework; Linux and WSL2 require bubblewrap and socat (`/sandbox` shows what is missing); native Windows runs commands unsandboxed, so use WSL2 for the sandbox. | sandboxing > OS support |
| Enable with `/sandbox` in a session, or set `sandbox.enabled` to `true` in a settings file. | sandboxing > Enabling it |
| `sandbox.failIfUnavailable`: by default, if the platform or dependency check fails at startup, commands run unsandboxed. Set `true` to exit instead. | sandboxing > Enabling it |
| Filesystem settings: `sandbox.filesystem.allowWrite`, `denyWrite`, `allowRead`, `denyRead`. Sandbox paths use standard conventions (`/tmp/build` absolute, `~/.kube` home-relative), which differs from `Read` and `Edit` rules that use `//` for absolute paths. | sandboxing > Filesystem and network settings |
| `.` in `sandbox.filesystem.allowRead` resolves to the project root; place such a config in project settings. | sandboxing > Filesystem and network settings |
| Network settings: `sandbox.network.allowedDomains` and `sandbox.network.deniedDomains`. | sandboxing > Filesystem and network settings; settings-reference > settings index |
| `sandbox.excludedCommands` runs matching commands outside the sandbox with full access; they then go through the regular permission flow. | sandboxing > Filesystem and network settings |
| Auto-allow (`sandbox.autoAllowBashIfSandboxed`): sandboxed commands run without a prompt. Exceptions still prompt or block: matching Bash deny rules, `rm`/`rmdir` on critical paths, content-scoped ask rules such as `Bash(git push *)`, and Monitor commands. | sandboxing > Sandbox modes and permission prompts; settings-reference > settings index |
| In regular permissions mode, every Bash command goes through the normal permission flow, even when sandboxed. | sandboxing > Sandbox modes and permission prompts |
| Auto-allow works independently of permission mode, except plan mode, auto mode with per-command domains, and classifier review in auto mode. | sandboxing > Sandbox modes and permission prompts |
| With auto-allow on, a bare `Bash` ask rule is substituted by the sandbox boundary, except in plan mode. Commands that do not run sandboxed (excluded) still respect the bare ask rule. | permissions > How permissions interact with sandboxing |
| Host outside the allowlist: Manual or acceptEdits prompts; `bypassPermissions` allows; `dontAsk` refuses. "Yes, and don't ask again" saves a `WebFetch(domain:...)` allow rule. | sandboxing > Sandbox modes and permission prompts |
| When a command fails in the sandbox, Claude may retry with `dangerouslyDisableSandbox`, running it unsandboxed. Approval for the retry depends on mode: `bypassPermissions` none; Manual and acceptEdits prompt "Bash command (unsandboxed)"; auto mode a classifier evaluates it; `dontAsk` denies. | sandboxing > The dangerouslyDisableSandbox escape hatch |
| `sandbox.allowUnsandboxedCommands: false` disables the unsandboxed retry entirely. | sandboxing > The dangerouslyDisableSandbox escape hatch |
| An ask rule `Bash(dangerouslyDisableSandbox:true)` prompts for retries and takes precedence over a matching allow rule. | sandboxing > The dangerouslyDisableSandbox escape hatch |
| An allow rule that matches a command (e.g., `Bash(curl *)`) pre-approves its unsandboxed retry. | sandboxing > The dangerouslyDisableSandbox escape hatch |
| Command-line one-off: `claude --settings '{"sandbox": {"enabled": true, "allowUnsandboxedCommands": false}}'`. | sandboxing > The dangerouslyDisableSandbox escape hatch |
| Known limits: built-in file and web tools, hooks, local MCP servers, LSP servers, and status line commands run outside the sandbox. | sandboxing > Known limitations |
| Only TCP through the proxy is covered. UDP, HTTP/3 over QUIC, and ICMP cannot leave the sandbox. Tools ignoring proxy variables (plain `ssh`, most DB drivers) cannot reach even allowed hosts. | sandboxing > Known limitations |
| The default proxy does not terminate or inspect TLS. The experimental `network.tlsTerminate` does, and credential masking requires it. | sandboxing > Known limitations |
| `docker` is incompatible with the sandbox; `watchman` breaks `jest` (use `jest --no-watchman`). | sandboxing > Known limitations |
| On Linux and WSL2, tools needing user namespaces (Chromium, rootless Podman) fail by default. Enabling `allowNestedUserNamespaces` or `allowAppleEvents` removes isolation boundaries. | sandboxing > Known limitations |
| Managed-only sandbox locks: `sandbox.network.allowManagedDomainsOnly` and `sandbox.filesystem.allowManagedReadPathsOnly`. | managed-settings > Keys that only a managed source can set (table) |

## 5. Auto mode classifier

| Fact | Source |
|---|---|
| Auto mode: "A separate classifier model reviews actions before they run and blocks the ones it judges risky." It looks for actions beyond the request, unrecognized infrastructure, or hostile content Claude read. | permission-modes > Auto mode classifier; > Eliminate prompts with auto mode |
| Docs warning: "Auto mode reduces permission prompts but does not guarantee safety." Use it where you trust the general direction, not as a replacement for review on sensitive operations. | permission-modes > Auto mode classifier |
| Blocked by default (examples): `curl \| bash`, force push, production deploys and migrations, mass deletion on cloud storage, IAM or repo permission grants, `terraform destroy`, merging unapproved PRs, sending sensitive data to external endpoints. | permission-modes > Auto mode classifier |
| Allowed by default (examples): local file ops in the working directory, installing dependencies declared in lock files or manifests, read-only HTTP requests, and pushing to any branch of the current repo (except deploy-like names such as `production` or `gh-pages`). | permission-modes > Auto mode classifier |
| Availability: Team and Enterprise have it on by default; admins can turn it off with `permissions.disableAutoMode` set to `"disable"` in managed settings. | permission-modes > Eliminate prompts with auto mode |
| Supported models only: Sonnet 4.5, Opus 4.5, Haiku 4.5, and claude-3 models are not supported on any provider. | permission-modes > Auto mode classifier |
| Repeated blocks: after 3 blocks in a row or 20 total, auto mode pauses and Claude Code resumes prompting. Thresholds are not configurable. | permission-modes > Auto mode classifier |
| Context compaction can remove a conversation-stated boundary. Add a deny rule to keep the boundary. | permission-modes > Auto mode classifier |
| Approvals cover only the destructive action named, so a later action is blocked again unless the approval was granted as standing. | permission-modes > Auto mode classifier |
| Broad allow rules are dropped on entry to auto mode: blanket `Bash(*)` or `PowerShell(*)`, wildcarded interpreters such as `Bash(python*)`, and `Agent` allow rules. Narrow rules like `Bash(npm test)` stay. | permission-modes > Auto mode classifier |
| Server failures deny: if the server gives no verdict, Claude Code denies the action rather than run it unreviewed. | permission-modes > Auto mode classifier |
| Classifier requests count toward token usage on Enterprise and API-account setups and add a round-trip before execution. | permission-modes > Auto mode classifier |
| Enable auto mode with `claude --permission-mode auto`, or `permissions.defaultMode: "auto"` in `~/.claude/settings.json` (not project files), or Shift+Tab. | permission-modes > Eliminate prompts with auto mode |
| `claude -p` and the Agent SDK start in `default` (Manual), so pass `--permission-mode auto` or set `permission_mode="auto"` (Python) / `permissionMode: "auto"` (TypeScript). | permission-modes > Eliminate prompts with auto mode |
| Deny rules block in every mode, including `bypassPermissions`. Allow rules have no effect in `bypassPermissions`. | permission-modes > Permission modes |
| `bypassPermissions` disables prompts and safety checks, including writes to protected paths; only for isolated environments. | permission-modes > bypassPermissions mode |
| `bypassPermissions` still prompts for explicit ask rules, `AskUserQuestion`, and critical-path `rm`/`rmdir`. | permission-modes > bypassPermissions mode |
| Claude Code refuses to start in `bypassPermissions` as root or under sudo on Linux and macOS, unless inside a recognized sandbox. | permission-modes > bypassPermissions mode |
| You cannot enter `bypassPermissions` mid-session from a session started without it. | permission-modes > bypassPermissions mode |
| Plan mode is not a guard in bypass: a file edit or shell command attempted during planning can run without prompting. | permission-modes > bypassPermissions mode |
| Managed settings can block modes: `permissions.disableBypassPermissionsMode: "disable"` and `permissions.disableAutoMode: "disable"`. | permission-modes > Managed settings controlling modes |

## 6. Managed settings

| Fact | Source |
|---|---|
| Managed settings are applied above every other level; no user, project, local, or `--settings` value overrides them, except the security-sensitive exceptions. | managed-settings > Deploy a managed settings file (intro); settings > Settings precedence |
| Precedence order: managed, then command line (`--settings`), then project local, then shared project, then user. | settings > Settings precedence |
| Managed file locations: macOS `/Library/Application Support/ClaudeCode/managed-settings.json`; Linux and WSL `/etc/claude-code/managed-settings.json`; Windows `C:\Program Files\ClaudeCode\managed-settings.json`. | managed-settings > Delivery mechanisms (file-based) |
| Claude Code does not read the legacy Windows path `C:\ProgramData\ClaudeCode\managed-settings.json`. | managed-settings > Delivery mechanisms |
| Optional drop-in directory `managed-settings.d/` next to `managed-settings.json`; files merge alphabetically (use numeric prefixes); hidden files and non-`.json` files are ignored. | managed-settings > Delivery mechanisms |
| Other delivery: `managed-mcp.json` in the system directory; macOS configuration profile domain `com.anthropic.claudecode`; Windows HKLM registry value; HKCU on Windows and WSL. | managed-settings > Delivery mechanisms |
| Delivery mechanism reads: server-managed settings fetched at startup and polled hourly; MDM or OS policy read at startup and checked every 30 minutes; file-based read at startup and reloaded on change. | managed-settings > Choose a delivery mechanism |
| Server-managed settings come from the claude.ai admin console or a self-hosted Claude apps gateway. | managed-settings > Choose a delivery mechanism; settings > Settings precedence |
| Order when several mechanisms deliver a policy: server-managed, then MDM/OS policy, then managed files, then HKCU. By default Claude Code uses one and ignores the others. | managed-settings > Choose a delivery mechanism |
| Managed-only keys (read only from a managed source): `allowManagedHooksOnly`, `allowManagedMcpServersOnly`, `allowManagedPermissionRulesOnly`, `strictKnownMarketplaces`, `blockedMarketplaces`, `channelsEnabled`, `allowedChannelPlugins`, and others. | managed-settings > Keys only a managed source can set |
| `allowManagedPermissionRulesOnly: true` makes managed settings the only source of permission rules. Its entry lists every source it ignores. | managed-settings > Keys only a managed source can set; permissions > Managed settings |
| `allowManagedHooksOnly: true` blocks user, project, local, and plugin hooks. Hooks from plugins force-enabled in managed `enabledPlugins` are exempt; managed-policy hooks are not blocked. | hooks (PreToolUse section) ; managed-settings > Keys only a managed source can set |
| `allowManagedMcpServersOnly: true`: only managed `allowedMcpServers` apply; `deniedMcpServers` still merges from all sources. | managed-settings > Keys only a managed source can set |
| `permissions.disableBypassPermissionsMode: "disable"` blocks entry into bypassPermissions mode. Works from any scope, but is most useful in managed settings. | permissions > Managed settings; permission-modes > Managed settings controlling modes |
| Lock behavior: for locks such as `permissions.disableBypassPermissionsMode`, Claude Code applies the strictest value any source sets. | managed-settings > How Claude Code combines managed sources (table) |
| Managed settings example: deny `Read(./.env)` and `Read(./secrets/**)`, set `permissions.disableBypassPermissionsMode: "disable"`, and `allowManagedPermissionRulesOnly: true`. | managed-settings > Deploy a managed settings file (example) |
| Developers cannot override managed keys, but developers can still add entries to list keys such as `permissions.allow` unless the list's `allowManaged*Only` lock is set. | managed-settings > What a developer can change (partly read) |
| Managed `forceLoginMethod` and `forceLoginOrgUUID` restrict which login method and which claude.ai organization a developer may use. | authentication > Restrict login to your organization |
| `allowedProviders` in managed settings lists the API providers a managed machine may reach (`anthropic`, `bedrock`, `customEndpoint`, etc.). | authentication > Restrict which API providers a machine may use |
| Exceptions: a few restrictive values are honored from lower scopes, e.g., `disableClaudeAiConnectors: true`, `permissions.blockReadsOutsideWorkingDirectories: true`, `permissions.denyInsteadOfPrompting: true` from user or `--settings`. | settings > Exceptions to managed settings precedence |
| Use `/status` to see which managed source applies (`Setting sources` line); `claude doctor` lists rejected entries. | settings > Check what your organization enforces; > Confirm what loaded |
| Managed settings are not delivered to cloud sessions from a device file; server-managed settings do reach cloud sessions. | settings > Settings in cloud sessions |

## 7. Secrets and credentials

| Fact | Source |
|---|---|
| macOS: credentials in the encrypted Keychain. If the Keychain rejects the write (for example, locked over SSH), the login falls back to `~/.claude/.credentials.json` with mode `0600`. | authentication > Credential management |
| Linux: credentials in `~/.claude/.credentials.json` with mode `0600`. | authentication > Credential management |
| Windows: credentials in `%USERPROFILE%\.claude\.credentials.json`, inheriting the user profile directory ACLs. | authentication > Credential management |
| With `CLAUDE_CONFIG_DIR` set, `.credentials.json` lives under that directory, and the macOS Keychain entry is keyed to it too. | authentication > Credential management |
| Claude Code manages `.credentials.json` through `/login` and `/logout`. To route through a custom endpoint, set `ANTHROPIC_BASE_URL`. | authentication > Credential management |
| `apiKeyHelper`: a setting that runs a shell script returning an API key, for dynamic or rotating credentials. | authentication > Credential management; > Authentication precedence (item 4) |
| If `apiKeyHelper` takes longer than 10 seconds, a slow-helper notice appears. If the helper fails within three attempts, requests fail with "Your apiKeyHelper script is failing". | authentication > Credential management |
| `apiKeyHelper` edits take effect without a restart: settings reload covers `permissions`, `hooks`, and credential helpers such as `apiKeyHelper`. | settings > When edits take effect |
| Authentication precedence: (1) cloud provider credentials if `CLAUDE_CODE_USE_BEDROCK`/`VERTEX`/`FOUNDRY` is set; (2) `ANTHROPIC_AUTH_TOKEN`; (3) `ANTHROPIC_API_KEY`; (4) `apiKeyHelper`; (5) `CLAUDE_CODE_OAUTH_TOKEN`; (6) profiles and federation; (7) `/login` subscription OAuth. | authentication > Authentication precedence |
| In interactive mode, `ANTHROPIC_API_KEY` prompts once to approve or decline; the choice is remembered. In `-p` mode the key is always used when present. | authentication > Authentication precedence (item 3) |
| `claude setup-token` generates a one-year OAuth token for `CLAUDE_CODE_OAUTH_TOKEN`; the command prints the token and does not save it. | authentication > Generate a long-lived token |
| Claude Desktop and cloud sessions do not call `apiKeyHelper` or read `ANTHROPIC_API_KEY` or `ANTHROPIC_AUTH_TOKEN` (except a desktop third-party inference configuration). | authentication > Credential management |
| Managed-settings enforcement: under a forced login, Claude Code refuses sessions that authenticate with `ANTHROPIC_API_KEY`, `ANTHROPIC_AUTH_TOKEN`, or `apiKeyHelper`. | authentication > Stop offering the keyless sign-in on managed machines |
| Local transcripts: Claude Code stores session transcripts in plaintext under `~/.claude/projects/` for 30 days by default. `cleanupPeriodDays` adjusts this. | data-usage > Data retention |
| Known API key and token patterns are redacted before feedback or transcript upload, and before a local feedback bundle is written. | data-usage > Telemetry services; > Session quality surveys |
| The docs say CLAUDE.md is loaded into context at session start, so content in it is sent to the model with each request. | costs > Move instructions from CLAUDE.md to skills |
| Dev container guidance: avoid mounting host secrets such as `~/.ssh` or cloud credential files; prefer repository-scoped or short-lived tokens. | devcontainer (warning box) |
| `Read(./.env)` and `Read(./.env.*)` in `permissions.deny` block the file tools from reading `.env` files. Read deny rules also block Edit and Write of the same path. | settings > Edit a settings file (example); permissions > What Read and Edit rules cover |

## 8. Dev containers

| Fact | Source |
|---|---|
| Claude Code installs in a dev container through the Claude Code Dev Container Feature `ghcr.io/anthropics/devcontainer-features/claude-code:1.0`. The feature always installs the latest Claude Code and auto-updates by default. | devcontainer > Add Claude Code to your dev container |
| Reference container: `devcontainer.json`, `Dockerfile`, and `init-firewall.sh`. | devcontainer > Try the reference container |
| `init-firewall.sh` limits outbound traffic to the destinations the script allows. The reference adds `NET_ADMIN` and `NET_RAW` through `runArgs` because a firewall needs them. The firewall is not required for Claude Code itself. | devcontainer > Restrict network egress |
| Persisting auth: mount a named volume at `~/.claude` and set `CLAUDE_CONFIG_DIR` to the same path in `containerEnv`. | devcontainer > Persist authentication and settings across rebuilds |
| Org policy in a dev container: copy a managed settings file to `/etc/claude-code/managed-settings.json` from the Dockerfile. Anyone with repo write access can remove that step; use server-managed or MDM policy to prevent bypass. | devcontainer > Enforce organization policy |
| In a dev container, `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` and `DISABLE_AUTOUPDATER` can be set in `containerEnv`. | devcontainer > Enforce organization policy |
| `--dangerously-skip-permissions`: the CLI rejects it when launched as root; confirm `remoteUser` is non-root. | devcontainer > Run without permission prompts |
| The dev container doc says skipping prompts lets Claude modify any file in the bind-mounted workspace (which appears on the host) and reach anything the container network policy allows. | devcontainer > Run without permission prompts |
| Dev container warning: with `--dangerously-skip-permissions`, a dev container does not prevent a malicious project from exfiltrating anything in the container, including `~/.claude` credentials. Use only with trusted repositories. | devcontainer (warning box) |
| To stop engineers using `--dangerously-skip-permissions`, set `permissions.disableBypassPermissionsMode` to `"disable"` in managed settings. | devcontainer > Run without permission prompts |
| Prefer auto mode over skipping prompts for fewer prompts with a classifier review. | devcontainer > Run without permission prompts |
| Bypass mode is for "isolated environments like containers, VMs, or dev containers without internet access." | permission-modes > bypassPermissions mode |

## 9. Data usage and retention

| Fact | Source |
|---|---|
| Local Claude Code sends user prompts and model outputs to the model provider, encrypted in transit via TLS 1.2+. | data-usage > Local Claude Code: Data flow and dependencies |
| Anthropic API encryption at rest: infrastructure-level disk encryption (AES-256). Zero Data Retention is available for no server-side persistence. | data-usage > Local Claude Code: Data flow and dependencies |
| Consumer plans (Free, Pro, Max, Ultra): users who allow data for model improvement have 5-year retention; users who do not have 30-day retention. Privacy settings can change at any time. | data-usage > Data retention |
| Commercial plans (Team, Enterprise, API): standard 30-day retention. ZDR is available on Claude for Enterprise for qualified accounts, enabled per organization by the account team. | data-usage > Data retention |
| Consumer data training: Free, Pro, Max, and Ultra users can choose whether data trains future models; when the setting is on, Claude Code usage from those accounts is included. | data-usage > Data training policy |
| Commercial data training: Anthropic does not train generative models using code or prompts sent to Claude Code under commercial terms, unless the customer opts in (for example, the Development Partner Program). | data-usage > Data training policy |
| Development Partner Program: opt-in only, available only for the Anthropic first-party API (not Bedrock or Vertex). | data-usage > Development Partner Program |
| `/feedback`, `/bug`, and `/share` send a copy of conversation history including code to Anthropic. Feedback transcripts are retained 5 years. | data-usage > Feedback using the /feedback command; > Telemetry services |
| `DISABLE_TELEMETRY=1` opts out of usage metrics. | data-usage > Telemetry services |
| `DISABLE_ERROR_REPORTING=1` opts out of error reports (error messages and stack traces to a third-party error tracker). | data-usage > Telemetry services |
| `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` disables all non-essential traffic at once, including surveys. It does not affect the WebFetch check or marketplace auto-install. | data-usage > Telemetry services; > Default behaviors by API provider |
| `DISABLE_TELEMETRY` and `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` also disable feature-flag evaluation, which can make Remote Control unavailable. `DISABLE_ERROR_REPORTING` does not. | data-usage > Telemetry services |
| `DISABLE_FEEDBACK_COMMAND=1` disables `/feedback`. `CLAUDE_CODE_DISABLE_FEEDBACK_SURVEY=1` disables session quality surveys. | data-usage > Telemetry services; > Session quality surveys |
| Opt-out variables can be set in `settings.json` under `env`, per the settings reference. Telemetry export variables in `env` in project or local settings do not take effect (apart from a few off values). | data-usage > Telemetry services; settings > Troubleshoot a setting that doesn't apply |
| Metrics and error reports never include your code, prompts, or file paths (metrics). Error reports are redacted for secrets, file paths, and emails before leaving the machine. | data-usage > Telemetry services |
| Default behavior by provider: on the Claude API, metrics are on by default; on Bedrock, Vertex (Agent Platform), and Foundry, metrics, error reports, and `/feedback` are default off. Session surveys and the WebFetch check are on everywhere. | data-usage > Default behaviors by API provider |
| Error reporting is on only for Pro, Max, or Ultra sign-ins on v2.1.198+, connected directly to the Claude API, with no ZDR or HIPAA agreement. | data-usage > Telemetry services |
| Local transcripts are kept 30 days by default, adjusted with `cleanupPeriodDays`. | data-usage > Data retention |
| Cloud sessions: prompts, code changes, and outputs follow the same data policies; a cloud session transcript is stored so you can return to it; deleting a session removes its event data. | data-usage > Cloud execution: Data flow and dependencies; > Data retention |

## 10. Monitoring and governance (OpenTelemetry, dashboards, spend)

| Fact | Source |
|---|---|
| Enable telemetry with `CLAUDE_CODE_ENABLE_TELEMETRY=1` (documented as "required"). | monitoring-usage > Telemetry setup |
| Exporter selectors: `OTEL_METRICS_EXPORTER` (`console`, `otlp`, `prometheus`, `none`) and `OTEL_LOGS_EXPORTER` (`console`, `otlp`, `none`). Traces (`OTEL_TRACES_EXPORTER`, beta) also need `CLAUDE_CODE_ENHANCED_TELEMETRY_BETA=1`. | monitoring-usage > Telemetry setup |
| Protocol: `OTEL_EXPORTER_OTLP_PROTOCOL` takes `grpc`, `http/json`, or `http/protobuf`. Endpoint: `OTEL_EXPORTER_OTLP_ENDPOINT`; per-signal overrides exist. | monitoring-usage > Telemetry setup |
| Example env block from the Quick start: `CLAUDE_CODE_ENABLE_TELEMETRY=1`, `OTEL_METRICS_EXPORTER=otlp`, `OTEL_LOGS_EXPORTER=otlp`, `OTEL_EXPORTER_OTLP_PROTOCOL=grpc`, `OTEL_EXPORTER_OTLP_ENDPOINT=http://localhost:4317`. | monitoring-usage > Telemetry setup |
| Exported metrics: `claude_code.session.count`, `claude_code.lines_of_code.count`, `claude_code.pull_request.count`, `claude_code.commit.count`, `claude_code.cost.usage` (USD), `claude_code.token.usage` (tokens), `claude_code.code_edit_tool.decision`, `claude_code.active_time.total` (s). | monitoring-usage > Exported metrics |
| Verification: check for `claude_code.session.count` for metrics; for logs only, submit a prompt and look for `claude_code.user_prompt`. | monitoring-usage > Telemetry setup |
| Prometheus example: `OTEL_METRICS_EXPORTER=prometheus`, scraped from `http://localhost:9464/metrics`. | monitoring-usage > Telemetry setup |
| Team dashboards and per-cost-center tracking are built on your own backend, using `OTEL_RESOURCE_ATTRIBUTES`. | monitoring-usage (partly read) |
| OpenTelemetry export "works on every setup and is the only option that streams per-user token and cost metrics into your own observability stack in near real time." | costs > Manage costs for your organization |
| Team and Enterprise analytics: the claude.ai analytics dashboard (daily active users, sessions, contribution metrics) at `claude.ai/analytics/claude-code`; spend report in org analytics with per-user and per-model CSV export, updated daily. | costs > Claude for Teams and Enterprise |
| Team and Enterprise spend caps: spend limits set at the organization, group, or individual member level in claude.ai admin settings, with usage credits turned on. The seat allowance is the default ceiling. | costs > Claude for Teams and Enterprise |
| Enterprise Analytics API returns per-user usage and cost reports, using a key with the `read:analytics` scope. | costs > Claude for Teams and Enterprise |
| Claude Console: workspace spend limits and usage reporting; a "Claude Code" workspace is created automatically for Claude Code API keys. | costs > Claude Console |
| Console dashboard at `platform.claude.com/claude-code`; Claude Code Analytics API for daily per-user metrics (Admin API key). | costs > Claude Console |
| Cloud providers (Bedrock, Agent Platform, Foundry): spend controls are in the cloud provider's billing console; Claude Code does not send metrics from your cloud back to Anthropic. | costs > Cloud providers |
| `modelPricing` managed setting lets administrators report spend at contracted rates. Claude Code ignores it in user, project, and local settings. | costs > Report spend at your contracted rates |
| `/usage` shows the session's estimated cost and token counts computed locally from list prices unless `modelPricing` is in effect. | costs > Using the /usage command |

## 11. Review gates and hooks

| Fact | Source |
|---|---|
| Review all suggested changes before approval. Verify proposed changes to critical files. Audit permission settings regularly with `/permissions`. | security > Security best practices; > Working with sensitive code; security > Best practices for working with untrusted content |
| A PreToolUse hook can block a tool call. Exit code 2 blocks the call and shows the hook's stderr as the reason. | hooks > PreToolUse (partly read); permissions > Extend permissions with hooks (intro) |
| A PreToolUse hook can deny with JSON: `hookSpecificOutput.permissionDecision: "deny"` plus `permissionDecisionReason`. | hooks > PreToolUse (partly read) |
| `continue: false` alone does not block a PreToolUse call; also return `permissionDecision: "deny"`. | hooks > PreToolUse (partly read) |
| Exit 0 with no output: no decision, and the normal permission flow applies. | hooks > PreToolUse (partly read) |
| A PreToolUse exit-2 block stays in force even if the hook returns `"allow"`. A blocking hook takes precedence over allow rules. | hooks > PreToolUse (partly read); permissions > Extend permissions with hooks |
| A PreToolUse hook's `allow` does not bypass a matching deny rule, and a matching ask rule still prompts. | permissions > Extend permissions with hooks > Precedence among rules, hooks, and mods |
| A timed-out command, HTTP, or MCP hook does not block the call unless it sets `"onFailure": "block"`. | hooks > PreToolUse (partly read) |
| The matcher `"Bash"` matches the Bash tool; `Bash|PowerShell`, `^Bash$`, and `Bash.*` are also Bash matchers. The `if` field narrows with permission-rule syntax (example `"if": "Bash(rm *)"`). | hooks > PreToolUse (partly read) |
| Example hook config: PreToolUse, matcher `Bash`, `if: "Bash(rm *)"`, command `${CLAUDE_PROJECT_DIR}/.claude/hooks/block-rm.sh`. | hooks > PreToolUse (partly read) |
| In plan mode, a PreToolUse hook's `allow` has no effect on a file edit or non-read-only call. | permissions > Hook approvals in plan mode |
| Use `ConfigChange` hooks to audit or block settings changes during sessions. | security > Team security; settings > When edits take effect |
| `/hooks` shows the registered hooks (verification step). | costs > Offload processing to hooks and skills (verification step) |
| `/security-review` runs a security pass over branch changes on demand. | security > Related resources |

## Examples (verbatim from docs)

Source: `settings` > Edit a settings file

```json
{
  "$schema": "https://json.schemastore.org/claude-code-settings.json",
  "permissions": {
    "allow": [
      "Bash(npm run lint)",
      "Bash(npm run test *)"
    ],
    "deny": [
      "Read(./.env)",
      "Read(./.env.*)"
    ]
  }
}
```

Source: `managed-settings` > Deploy a managed settings file

```json
{
  "permissions": {
    "deny": [
      "Read(./.env)",
      "Read(./secrets/**)"
    ],
    "disableBypassPermissionsMode": "disable"
  },
  "allowManagedPermissionRulesOnly": true
}
```

Source: `sandboxing` > Enabling it

```json
{
  "sandbox": {
    "enabled": true
  }
}
```

Source: `sandboxing` > Filesystem and network settings

```json
{
  "sandbox": {
    "enabled": true,
    "filesystem": {
      "allowWrite": ["~/.kube", "/tmp/build"]
    }
  }
}
```

Source: `sandboxing` > Filesystem and network settings (place in project settings, because `.` resolves to the project root there)

```json
{
  "sandbox": {
    "enabled": true,
    "filesystem": {
      "denyRead": ["~/"],
      "allowRead": ["."]
    }
  }
}
```

Source: `sandboxing` > Filesystem and network settings (commands run outside the sandbox)

```json
{
  "sandbox": {
    "enabled": true,
    "excludedCommands": ["docker compose *"]
  }
}
```

Source: `sandboxing` > The dangerouslyDisableSandbox escape hatch (managed-settings example)

```json
{
  "sandbox": {
    "enabled": true,
    "failIfUnavailable": true,
    "allowUnsandboxedCommands": false
  }
}
```

Source: `sandboxing` > The dangerouslyDisableSandbox escape hatch (one-session command line)

```bash
claude --settings '{"sandbox": {"enabled": true, "allowUnsandboxedCommands": false}}'
```

Source: `hooks` > PreToolUse (block-rm hook configuration, verbatim)

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "if": "Bash(rm *)",
            "command": "${CLAUDE_PROJECT_DIR}/.claude/hooks/block-rm.sh",
            "args": []
          }
        ]
      }
    ]
  }
}
```

Source: `hooks` > PreToolUse (deny output from a hook script, verbatim)

```json
{
  "hookSpecificOutput": {
    "hookEventName": "PreToolUse",
    "permissionDecision": "deny",
    "permissionDecisionReason": "Destructive command blocked by hook"
  }
}
```

Source: `permission-modes` > Eliminate prompts with auto mode

```json
{
  "permissions": {
    "defaultMode": "auto"
  }
}
```

Source: `authentication` > Restrict which API providers a machine may use (managed-settings.json)

```json
{
  "forceLoginMethod": "claudeai",
  "forceLoginOrgUUID": ["xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"],
  "allowedProviders": ["anthropic", "bedrock"]
}
```

Source: `devcontainer` > Enforce organization policy

```json
"containerEnv": {
  "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1",
  "DISABLE_AUTOUPDATER": "1"
}
```

Source: `devcontainer` > Persist authentication and settings across rebuilds

```json
"mounts": [
  "source=claude-code-config,target=/home/node/.claude,type=volume"
],
"containerEnv": {
  "CLAUDE_CONFIG_DIR": "/home/node/.claude"
}
```

## UNVERIFIED (kept out of the lesson)

- **"Command blocklist" as a safety protection.** The security page does not describe a command blocklist. It describes allow, ask, and deny rules, command injection detection, and fail-closed matching. Use those names instead.
- **"Read-only by default" as a blanket claim.** The docs say this is true of Manual mode only. The terminal default is `auto` from v2.1.283 (see Version-sensitive).
- **Whether PreToolUse hooks run in `bypassPermissions` mode.** The hooks page read here does not say.
- **Default value of `sandbox.autoAllowBashIfSandboxed`.** The settings index gives its purpose; the default was not confirmed.
- **Sandbox troubleshooting list.** The sandboxing page was cut off before its end.
- **`apiKeyHelper` refresh intervals.** Authentication refers to the settings-reference entry, which was not read in full.
- **Canonical key name for disabling auto mode.** `permissions.disableAutoMode` appears on the permission-modes page; the settings index lists `disableAutoMode` at top level. The docs do not reconcile these. Verify before the lesson names one.
- **"Never put API keys in CLAUDE.md" as a documented rule.** The docs say CLAUDE.md is loaded into context at session start. They do not say keys must never go there. Treat as inference.
- **Workspace spend limits on the monitoring page.** The monitoring-usage page was truncated before any cost-control section. Spend limits are documented on the costs page instead.
- **Full `managed-settings` delivery detail beyond the tables read** (e.g., the complete "precedence within the managed tier" rules). Only the summary tables were read.
- **Hook-specific fields beyond the PreToolUse section** and any unattended-session review gates beyond `denyInsteadOfPrompting`.
- **Per-OS credential handling on Windows WSL** beyond the stated `CLAUDE_CONFIG_DIR` behavior.
- **Average-spend figures in the costs page** (about $13 per developer per active day). They are a dated statistic from the page and were not reviewed for currency, so do not cite them as fact.

## Version-sensitive (flag in the lesson)

- **Default starting mode changed.** Terminal and VS Code sessions start in `auto` from Claude Code v2.1.283. Earlier versions use `auto` only on Pro, Max, Ultra, or Team with feature-flag fetching, and `default` otherwise. The security page's "Auto mode is the built-in starting permission mode" describes this. Headless `claude -p` and the Agent SDK still start in `default`.
- **Mode names.** `default` is the config value, shown as "Manual" in the CLI and IDEs. `manual` is accepted as an alias.
- **Project files cannot set `auto` or `bypassPermissions` for `defaultMode`.** These take effect only from user, `--settings`, or managed settings. Before v2.1.257, `bypassPermissions` took effect from any file.
- **File-tool `(*)` allow rules.** Before v2.1.317 these were treated as the bare tool name; later versions can too if Anthropic turns the working-directory limit off. Use `permissions.blockReadsOutsideWorkingDirectories` (v2.1.257+) or `blockWritesOutsideWorkingDirectories` (v2.1.314+) instead.
- **`permissions.denyInsteadOfPrompting`** requires v2.1.319 or later.
- **Local settings file location.** From v2.1.211, the local settings file lives at the repository root, not the starting directory. Reading project files from the new directory after `/cd` requires v2.1.246 or later.
- **Trust prompt for `--add-dir`** requires v2.1.326 or later.
- **OpenTelemetry protocol default.** `OTEL_EXPORTER_OTLP_PROTOCOL` defaults to `http/protobuf` for a valid `http://` or `https://` endpoint from v2.1.323. Earlier versions need the variable set explicitly.
- **Auto mode classifier models.** Sonnet 4.5, Opus 4.5, and Haiku 4.5 are not supported. Check the current supported list for the course date.
- **`allowedProviders`** requires v2.1.285 or later. **`forceLoginMethod`** applies on every login path from v2.1.212. Before v2.1.290 the login prompt appeared during setup whether or not you were signed in. Keep server-managed copies of the login keys until every client runs v2.1.299 or later.
- **Error reporting** is on only for Pro, Max, or Ultra sign-ins from v2.1.198 or later.
- **Dev container feature** always installs the latest release. Pin with `npm install -g @anthropic-ai/claude-code@X.Y.Z` plus `DISABLE_AUTOUPDATER=1` for reproducible builds.
- **`--dangerously-skip-permissions` as root.** The dev container page says the CLI rejects this flag when launched as root. The permission-modes page says Claude Code refuses to start in `bypassPermissions` as root or under sudo on Linux and macOS, unless inside a recognized sandbox.
- **Sandbox support.** Native Windows runs commands unsandboxed. Use WSL2 for the sandbox. Linux and WSL2 need bubblewrap and socat.
- **Data-retention and provider-default tables** are current as of the docs read on 2026-12-02. Recheck before publishing the course.
- **Settings precedence for `env` telemetry variables.** Telemetry export variables in `env` in project or local settings do not take effect (apart from a few off values). This is easy to get wrong in team rollouts.
