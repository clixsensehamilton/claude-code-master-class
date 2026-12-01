# Module 6 sources

Verified against the official docs on 2026-12-02 for Claude Code 2.1.333.

Base URL: https://code.claude.com/docs/en/

Page names below are the docs pages (for example `mcp.md` = `https://code.claude.com/docs/en/mcp.md`). Section names are the page headings or anchors as they appeared in the fetched text.

## 1. What MCP is and what it gives Claude

| Fact | Source |
| :- | :- |
| Claude Code can connect to hundreds of external tools and data sources through the Model Context Protocol (MCP), an open source standard for AI-tool integrations. MCP servers give Claude Code access to your tools, databases, and APIs. | mcp.md, intro |
| MCP servers can expose resources that you can reference using @ mentions, similar to how you reference files. | mcp.md, "Use MCP resources" |
| MCP servers can expose prompts that become available as commands in Claude Code. | mcp.md, "Use MCP prompts as commands" |
| MCP tools are the third kind of thing a server gives Claude: they are covered by permission rules named `mcp__<server>__<tool>`. The page does not state a single one-line "tools, resources, prompts" list; the three are documented in separate sections. | permissions.md, "### MCP" |
| Claude Code automatically provides tools to list and read MCP resources when servers support them. | mcp.md, "Use MCP resources" tips |
| Resources can contain any type of content that the MCP server provides (text, JSON, structured data, etc.). | mcp.md, "Use MCP resources" tips |

## 2. Adding servers (`claude mcp add`)

| Fact | Source |
| :- | :- |
| Syntax for HTTP: `claude mcp add --transport http <name> <url>`. | mcp.md, "Option 1: Add a remote HTTP server" |
| Syntax for SSE: `claude mcp add --transport sse <name> <url>`. | mcp.md, "Option 2: Add a remote SSE server" |
| Syntax for stdio: `claude mcp add [options] <name> -- <command> [args...]`. | mcp.md, stdio option |
| The SSE transport is deprecated. The page says: "Use HTTP servers instead, where available." | mcp.md, SSE option |
| For stdio servers, the `--` (double dash) separates Claude's own options, such as `--transport`, `--env`, and `--scope`, from the command and arguments that run the server. Everything after `--` is passed to the server untouched. | mcp.md, stdio option |
| Without `--`, Claude Code would try to parse the server's flags, like `--port`, as its own options. | mcp.md, stdio option |
| `--env` accepts multiple `KEY=value` pairs. If the server name comes directly after `--env`, the CLI reads the name as another pair and rejects it, so place at least one other option, such as `--transport stdio`, between `--env` and the server name. | mcp.md, stdio option |
| Headers are passed with `--header "Name: value"` on the add command (HTTP and SSE examples). | mcp.md, HTTP and SSE options |
| The `--scope` flag (short form `-s`) sets where the configuration is stored: "Use the `-s` or `--scope` flag to specify where the configuration is stored." | mcp.md, scope section |
| `claude mcp add-json <name> '<json>'` adds a server from a JSON configuration. | mcp.md, "Add MCP servers from JSON configuration" |
| `add-json` accepts `-` in place of the JSON to read it from stdin (`cat server.json \| claude mcp add-json <name> -`). The page says to run it outside a Claude Code session and that it requires v2.1.327 or later. | mcp.md, "Add MCP servers from JSON configuration" |
| `claude mcp add-from-claude-desktop` opens an interactive dialog to select which Claude Desktop servers to import. | mcp.md, "Import MCP servers from Claude Desktop" |
| Server names added through `claude mcp` commands can contain only letters, numbers, hyphens, and underscores. | mcp.md, "Import MCP servers from Claude Desktop" |
| A server can also be defined in a project `.mcp.json` file under a top-level `mcpServers` object. | mcp.md, OAuth metadata section (`.mcp.json` example) |
| `claude mcp add --transport http` supports a fixed OAuth callback port with `--callback-port`. | mcp.md, "Use pre-configured OAuth credentials" |

## 3. Scopes: local, project, user

| Fact | Source |
| :- | :- |
| Three scopes exist: `local` ("available only to you in the current project"), `project` ("shared with everyone in the project via the `.mcp.json` file"), and `user` ("available to you across all projects"). | mcp.md, scope table (anchors `#local-scope`, `#project-scope`, `#user-scope`) |
| Local scope is the default. | mcp.md, scope section |
| Precedence, highest first: local, project, user, plugin-provided servers, claude.ai connectors. | mcp.md, "Scope hierarchy and precedence" |
| When the same server is defined in more than one place, Claude Code connects to it once, using the definition from the highest-precedence source. The entire server entry from that source is used; fields are not merged across scopes. | mcp.md, "Scope hierarchy and precedence" |
| For security reasons, Claude Code prompts for approval in interactive sessions before using project-scoped servers from `.mcp.json` files. | mcp.md, project scope / "Project server approvals and workspace trust" |
| To reset project approval choices, run `claude mcp reset-project-choices`. | mcp.md, project scope |
| A `-p` session shows neither the workspace trust prompt nor the `.mcp.json` server approval prompt. | security.md, "Trust verification" |
| User-scope servers and managed or claude.ai connector servers are configured outside the repository; the security page notes reviewing `.mcp.json` does not show every server a session can load. | security.md, "MCP security" |
| `~/.claude.json` holds "MCP server configurations" among other things that Claude Code writes for itself. | settings.md, "Settings files and who they affect" (paragraph after the table) |
| Project-scope servers are defined in `.mcp.json`, which you can check into source control. | security.md, "MCP security" |
| A server you added in Claude Code takes precedence over a claude.ai connector that points at the same URL. | mcp.md, claude.ai connectors section |
| Shared project settings (`.claude/settings.json`) are committed; user settings (`~/.claude/settings.json`) are for you in every project. | settings.md, settings files table |

## 4. Managing servers (`list`, `get`, `remove`, `/mcp`)

| Fact | Source |
| :- | :- |
| `claude mcp list` lists configured servers. | mcp.md, "Import MCP servers from Claude Desktop" step 3 and management examples |
| `claude mcp get <name>` shows one server; the page uses it to verify OAuth credentials are configured. | mcp.md, OAuth credentials section |
| `claude mcp remove <name>` removes a server. | mcp.md, OAuth credentials section and connectors section |
| `claude mcp remove` cannot remove a claude.ai connector; to remove one from your account, go to claude.ai/customize/connectors. | mcp.md, "Add a connector from your terminal" |
| `/mcp` in a session lets you authenticate with remote servers that require OAuth 2.0 authentication. | mcp.md, "Authenticate with remote servers" section (OAuth) |
| `/mcp` lists connectors and marks one `managed` when your organization manages its authentication in claude.ai. | mcp.md, claude.ai connectors section |
| `/mcp` lets you toggle any connector Claude Code fetches on or off for the current project only. | mcp.md, "Disable claude.ai connectors" |
| `claude mcp serve` starts Claude as a stdio MCP server (Claude Code acting as a server). | mcp.md, "Use Claude Code as an MCP server" |

## 5. Authentication (OAuth via `/mcp`)

| Fact | Source |
| :- | :- |
| Use `/mcp` to authenticate with remote servers that require OAuth 2.0 authentication. | mcp.md, OAuth section |
| Steps: run `/mcp`, then follow the steps in your browser to log in. | mcp.md, OAuth section |
| Authentication tokens are stored securely and refreshed automatically. | mcp.md, OAuth section tips |
| "Clear authentication" in the `/mcp` menu revokes access. | mcp.md, OAuth section tips |
| `claude mcp login <name>` and `claude mcp logout <name>` provide command-line authentication. | mcp.md, OAuth section tips |
| For a server behind an authenticating proxy, keep `Authorization` out of the configured headers and sign in with `claude mcp login <name>`. If you configure an `Authorization` header, Claude Code uses it and does not fall back to OAuth for that server. | mcp.md, "Use OAuth with a server behind an authenticating proxy" |
| `--client-secret` prompts for the secret with masked input when you add a server with pre-configured OAuth credentials. | mcp.md, "Use pre-configured OAuth credentials" |
| `oauth.scopes` pins the scopes Claude Code requests during authorization. | mcp.md, "Restrict OAuth scopes" |

## 6. Using MCP in a session

| Fact | Source |
| :- | :- |
| Reference a resource with `@server:protocol://resource/path`, for example `@github:issue://123`. | mcp.md, "Reference MCP resources" |
| Type `@` to see resources from all connected MCP servers; they appear alongside files in the autocomplete menu. | mcp.md, "Reference MCP resources" |
| Resources referenced with `@` are automatically fetched and included as attachments. | mcp.md, "Reference MCP resources" tips |
| With `claude -p`, a resource mention stays plain text. | mcp.md, "Use MCP resources" intro |
| MCP prompts are listed as `/servername:promptname (MCP)`; typing `/mcp__servername__promptname` also runs them. | mcp.md, "Execute MCP prompts" |
| Prompts take arguments, passed space-separated after the command, for example `/mcp__github__pr_review 456`. | mcp.md, "Execute MCP prompts" |
| Prompts from a server named `anthropic-skills` do not appear, because Claude Code reserves that name. | mcp.md, "Use MCP prompts as commands" |
| An MCP tool's full name is `mcp__<server>__<tool>`. | permissions.md, "### MCP" |
| `mcp__<server>__*` matches every tool from a server; `mcp__<server>__<tool>` matches one tool. | permissions.md, "### MCP" |
| `mcp__puppeteer` matches any tool provided by the `puppeteer` server. | permissions.md, "### MCP" |
| Characters such as `.` or spaces in a server name become `_` in the rule (for example `my.server` becomes `mcp__my_server__*`). | permissions.md, "### MCP" |
| Plugin-provided servers use the form `mcp__plugin_<plugin>_<server>__<tool>`. | permissions.md, "### MCP"; mcp.md, "Tool search" section |
| Allow rules for MCP tools are written without a specifier. If you add one to allow only some of a tool's calls, the rule does not match any call. | permissions.md, "### MCP" |
| Deny and ask rules accept globs in the tool-name position; `"mcp__*"` matches every MCP tool across all servers. | permissions.md, glob note |
| Allow rules accept tool-name globs only after a literal `mcp__<server>__` prefix. `mcp__puppeteer__*` matches every tool from the `puppeteer` server. An unanchored allow glob such as `"mcp__*"` is skipped and does not auto-approve anything. | permissions.md, glob note |
| `Agent(AgentName)` rules control which subagents Claude can use; `Agent(Explore)` matches the Explore subagent. | permissions.md, "### Agent (subagents)" |
| To match a parameter on an MCP tool, use a deny rule with `--disallowedTools`; a settings-file `mcp__` rule with parentheses is skipped. | permissions.md, MCP parameter note |
| Tool names longer than 128 characters are left out of the tools sent to Claude. | mcp.md, "Tools with names longer than 128 characters" |

## 7. Output limits and tool search

| Fact | Source |
| :- | :- |
| The transcript viewer displays a warning when any MCP tool output exceeds a fixed 10,000 tokens. | mcp.md, "MCP output limits and warnings" |
| The default maximum MCP output is 25,000 tokens. | mcp.md, "MCP output limits and warnings" |
| Set `MAX_MCP_OUTPUT_TOKENS` in your shell before starting Claude Code to change the token limit. The example is `export MAX_MCP_OUTPUT_TOKENS=50000`. | mcp.md, "MCP output limits and warnings" |
| When a successful text result over the limit is returned, Claude Code saves it to a file and replaces it in the conversation with a message naming the file path. | mcp.md, "MCP output limits and warnings" |
| For a tool that does not declare a limit, a successful text result longer than 50,000 characters is saved to a file, whatever its token count; setting `MAX_MCP_OUTPUT_TOKENS` does not change this. | mcp.md, "Character limit for text results" |
| A tool can declare its own limit with `anthropic/maxResultSizeChars`. | mcp.md, "Raise the limit for a specific tool" |
| Response size limit for HTTP and SSE servers: a response over 16 MiB makes Claude Code stop reading it and the request fails. | mcp.md, "Response size from HTTP and SSE servers" |
| Tool search is enabled by default: "MCP tools are deferred and discovered on demand." | mcp.md, "Configure tool search" |
| With tool search, only tool names and server instructions load at session start. | mcp.md, "Scale with MCP tool search" |
| `ENABLE_TOOL_SEARCH` values: unset or `true` (MCP tools deferred), `auto` (threshold mode, tools load upfront while their definitions total under 10% of the context window), `auto:N` (custom threshold), `false` (disable tool search). | mcp.md, "Configure tool search" |
| Tool search is supported on Claude Opus 4, Claude Sonnet 4, Claude Haiku 4.5, and later models; earlier models load all MCP tools upfront. | mcp.md, "Configure tool search" |
| `alwaysLoad: true` in a server's configuration keeps that server's tools visible without a search step. | mcp.md, "Exempt a server from deferral" |
| `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS` keeps tool search off. | mcp.md, "Configure tool search" |
| `CLAUDE_CODE_MAX_MCP_DESCRIPTION_LENGTH` changes the description length limits; the defaults are 4,096 characters (server instructions and upfront tool descriptions) and 16,384 characters (tools loaded through tool search). | mcp.md, "Change the description length limits" |

## 8. Security

| Fact | Source |
| :- | :- |
| "Verify you trust each server before connecting it. Servers that fetch external content can expose you to prompt injection risk." | mcp.md, security warning in the intro section |
| "We encourage either writing your own MCP servers or using MCP servers from providers that you trust." | security.md, "MCP security" |
| Anthropic reviews connectors against its listing criteria before adding them to the Anthropic Directory, "but does not security-audit or manage any MCP server." | security.md, "MCP security" |
| Plugins can add MCP servers too, so reviewing `.mcp.json` does not show every server a session can load. | security.md, "MCP security" |
| Prompt injection is "a technique where an attacker attempts to override or manipulate an AI assistant's instructions by inserting malicious text." | security.md, "Protect against prompt injection" |
| Best practice for untrusted content: "Review suggested commands before approval"; "Avoid piping untrusted content directly to Claude"; "Verify proposed changes to critical files". | security.md, "Best practices for working with untrusted content" |
| Servers in a project's `.mcp.json` have their own approval prompt. | security.md, "Trust verification" |
| "While these protections significantly reduce risk, no system is completely immune to all attacks." | security.md, warning after untrusted-content list |
| You can configure Claude Code permissions for MCP servers. | security.md, "MCP security" |
| To block a specific MCP tool from running, add a `permissions.deny` entry such as `mcp__<server>__<tool>`. | permissions.md, "### MCP" (rule syntax) |
| "Regularly audit your permission settings with `/permissions`." | security.md, "Security best practices" |

## 9. Subagents: what they are and the built-in ones

| Fact | Source |
| :- | :- |
| Subagents are "specialized AI assistants that run in their own context window with a custom system prompt, specific tool access, and independent permissions." | sub-agents.md, intro |
| Subagents keep verbose output (search results, logs, file contents) out of the main conversation. Only their summary returns. | sub-agents.md, intro |
| Subagent requests count toward the same usage limits as the main conversation. | sub-agents.md, intro |
| Built-in subagent **Explore**: read-only (Write and Edit denied); fast file discovery and codebase search; thoroughness levels quick, medium, or very thorough. | sub-agents.md, "Built-in subagents" table |
| Built-in subagent **Plan**: read-only; research during plan mode. | sub-agents.md, "Built-in subagents" table |
| Built-in subagent **General-purpose**: all subagent-available tools; complex multi-step tasks needing exploration and action. | sub-agents.md, "Built-in subagents" table |
| Built-in subagent **claude**: catch-all when no specialized agent fits. | sub-agents.md, "Built-in subagents" table |
| Built-in subagents **statusline-setup** (runs `/statusline`), **claude-code-guide** (answers questions about Claude Code features), and **web-fetch** (reads web pages). | sub-agents.md, "Built-in subagents" table |
| To disable specific subagents, add `Agent(name)` to `permissions.deny`. To block all delegation, deny the `Agent` tool. | sub-agents.md, "Built-in subagents" section |
| Claude Code's `/code-review` reviews the diff in a fresh subagent that never saw your conversation. | best-practices.md, "Give Claude a check to run" |
| Broad codebase searches go to the built-in Explore agent. | best-practices.md, "Know what subagents cost" |
| The subagents Claude starts run in the background by default, so your main conversation keeps moving. | best-practices.md, "Know what subagents cost" |

## 10. Custom subagents: locations, frontmatter, commands, priority

| Fact | Source |
| :- | :- |
| Priority when names collide, highest first: managed settings, `--agents` CLI flag, `.claude/agents/` (current project), `~/.claude/agents/` (all projects), plugin `agents/` directory. | sub-agents.md, "File locations and priority" |
| Subfolders of agents directories are scanned recursively, but identity comes only from the `name` field. Names must be unique. | sub-agents.md, "File locations and priority" |
| Only `name` and `description` are required in frontmatter. | sub-agents.md, "Frontmatter fields" |
| Field names are camelCase, and unrecognized fields are silently ignored. | sub-agents.md, "Frontmatter fields" |
| `name`: unique identifier, up to 256 characters, no `:`. | sub-agents.md, "Frontmatter fields" |
| `description`: when Claude should delegate to this subagent. | sub-agents.md, "Frontmatter fields" |
| `tools`: allowlist, comma-separated or YAML list. Inherits all if omitted. | sub-agents.md, "Frontmatter fields" |
| `disallowedTools`: denylist, applied before `tools`. | sub-agents.md, "Frontmatter fields" |
| `model`: `sonnet`, `opus`, `haiku`, `fable`, a full model ID, or `inherit`. | sub-agents.md, "Frontmatter fields" |
| `permissionMode`: `default`, `acceptEdits`, `auto`, `dontAsk`, `bypassPermissions`, `plan` (`manual` is an alias for `default`). | sub-agents.md, "Frontmatter fields" |
| Other frontmatter fields: `mcpServers`, `hooks`, `maxTurns`, `skills`, `memory`, `background`, `isolation`, `effort`, `initialPrompt`, `color`, `omitClaudeMd`, `autoCompactWindow`, `experimental`. | sub-agents.md, "Frontmatter fields" |
| `isolation: worktree` runs the subagent in a temporary git worktree. | sub-agents.md, "Frontmatter fields" |
| `/agents` shows a reminder about where to create and edit subagent files. | sub-agents.md, "Commands and invocation" |
| The `--agents` CLI flag defines session-only subagents as JSON; each key is the agent name. | sub-agents.md, "The --agents CLI flag" |
| In non-interactive mode, `--agents` also accepts a path to a JSON file. | sub-agents.md, "The --agents CLI flag" |
| `claude --agent <name>` runs the whole session as that subagent; `"agent": "code-reviewer"` in `.claude/settings.json` does the same. | sub-agents.md, "Commands and invocation" |
| The `Agent` permission rule matches a subagent by name, for example `Agent(my-custom-agent)`. | permissions.md, "### Agent (subagents)" |
| Frontmatter `hooks` in a project subagent is skipped unless the folder is trusted. | permissions.md, untrusted-folder table |

## 11. Using subagents

| Fact | Source |
| :- | :- |
| Claude delegates "based on the task, each subagent's `description`, and current context." | sub-agents.md, "Automatic delegation" |
| Adding phrases like "use proactively" to the description encourages delegation. | sub-agents.md, "Automatic delegation" |
| Combined descriptions over 15,000 tokens trigger a startup warning. | sub-agents.md, "Automatic delegation" |
| Explicit invocation by natural language: "Use the test-runner subagent to fix failing tests". | sub-agents.md, "Commands and invocation" |
| Explicit invocation by @-mention: `@"code-reviewer (agent)" look at the auth changes`. | sub-agents.md, "Commands and invocation" |
| Foreground subagents block the main conversation; permission prompts pass through to you. | sub-agents.md, "Foreground vs. background" |
| Background subagents run concurrently; permission prompts appear in your main session, labeled with the subagent's name. Press Esc to deny one tool call without stopping the subagent. | sub-agents.md, "Foreground vs. background" |
| Custom subagents Claude spawns from the main conversation start in the background by default, except `web-fetch`. | sub-agents.md, "Foreground vs. background" |
| Parallel research: ask Claude to investigate several areas with separate subagents, then synthesize; "keep the number reasonable." | sub-agents.md, "Parallelism and nesting" |
| Up to 20 subagents can run at once by default; `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` changes this. | sub-agents.md, "Parallelism and nesting" |
| Subagents can spawn their own subagents, up to three layers by default; `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH` changes this. | sub-agents.md, "Parallelism and nesting" |
| Each invocation creates a new instance. To continue previous work, ask Claude to resume the subagent. | sub-agents.md, "Resuming subagents" |
| Resumed subagents keep their full conversation history. | sub-agents.md, "Resuming subagents" |
| Transcripts are stored at `~/.claude/projects/{project}/{sessionId}/subagents/agent-{agentId}.jsonl`. | sub-agents.md, "Resuming subagents" |
| Subagents cost mostly tokens: "every subagent sends its own requests and they count against the same usage as your main conversation." | best-practices.md, "Know what subagents cost" |
| Set `model: haiku` in a subagent definition if its work is simple. | best-practices.md, "Know what subagents cost" |
| `/usage` breaks usage down by skill, subagent, plugin, and MCP server. | best-practices.md, "Know what subagents cost" and cost section |

## 12. When to delegate

| Fact | Source |
| :- | :- |
| Subagents pay off when "Running independent pieces of work at the same time, so the whole task finishes sooner." | best-practices.md, "Know what subagents cost" |
| Subagents pay off when "Keeping long output, like a full test run or a wide search, out of your main conversation." | best-practices.md, "Know what subagents cost" |
| Subagents pay off when "Getting a reviewer that hasn't seen how the code was written." | best-practices.md, "Know what subagents cost" |
| Subagents pay off when "Giving a task fewer tools than the main session has, like a reviewer that can read but not edit." | best-practices.md, "Know what subagents cost" |
| "By default it's the same model (or a smaller one) on the same task. You get parallelism or a fresh pair of eyes out of it, but not a smarter answer." | best-practices.md, "Know what subagents cost" |
| "a fresh subagent first has to gather context your conversation already had, so it can end up slower than doing the task where you are." | best-practices.md, "Know what subagents cost" |
| Give a custom subagent in `.claude/agents/` only `tools: Read, Grep, Glob` to make a reviewer that cannot edit; "that limit is enforced by Claude Code rather than requested in a prompt." | best-practices.md, "Know what subagents cost" |
| Ask for short summaries back, so twenty results do not fill your context anyway. | best-practices.md, "Know what subagents cost" |
| Old advice table: "Use subagents to protect your context window" is now "Running out of context is rarely the problem anymore. Subagents are still great for parallel work, keeping noisy output out of your way, and independent review, but each of those costs extra tokens." | best-practices.md, table near end of page |
| Old advice table: "Delegate to a subagent for a better answer" is now "Handing the same task to a subagent doesn't make the answer any better. A fresh reviewer does help, because it hasn't seen your reasoning, which is a different thing from delegating." | best-practices.md, table near end of page |
| "ask Claude for *evidence*: the command it ran and its output, or the screenshot." | best-practices.md, "Give Claude a check to run" |
| Use `/verify` in the session once Claude says it is done; it has Claude build and run the app and look at the result. | best-practices.md, "Give Claude a check to run" tip |
| Example of a review prompt delegating to a subagent: "use a subagent to review the rate limiter diff against SPEC.md, check every requirement is implemented and the listed edge cases have tests, report gaps that affect correctness and skip style". | best-practices.md, "Review against your spec" |

## Examples (verbatim from docs)

Stdio, HTTP, and SSE add commands (mcp.md):

```bash
claude mcp add --transport http notion https://mcp.notion.com/mcp
claude mcp add --transport http secure-api https://api.example.com/mcp \
  --header "Authorization: Bearer your-token"
claude mcp add --transport sse asana https://mcp.asana.com/sse
claude mcp add --transport sse private-api https://api.company.com/sse \
  --header "X-API-Key: your-key-here"
claude mcp add [options] <name> -- <command> [args...]
claude mcp add --env AIRTABLE_API_KEY=YOUR_KEY --transport stdio airtable \
  -- npx -y airtable-mcp-server
```

Scope flag and callback port (mcp.md):

```bash
claude mcp add --transport http shared-server --scope project https://example.com/mcp
```

```bash
# Fixed callback port with dynamic client registration
claude mcp add --transport http \
  --callback-port 8080 \
  my-server https://mcp.example.com/mcp
```

JSON configuration (mcp.md):

```bash
# Basic syntax
claude mcp add-json <name> '<json>'

# Example: Adding an HTTP server with JSON configuration
claude mcp add-json weather-api '{"type":"http","url":"https://api.weather.com/mcp","headers":{"Authorization":"Bearer token"}}'

# Example: Adding a stdio server with JSON configuration
claude mcp add-json local-weather '{"type":"stdio","command":"/path/to/weather-cli","args":["--api-key","abc123"],"env":{"CACHE_DIR":"/tmp"}}'

# Example: Adding an HTTP server with pre-configured OAuth credentials
claude mcp add-json my-server '{"type":"http","url":"https://mcp.example.com/mcp","oauth":{"clientId":"your-client-id","callbackPort":8080}}' --client-secret
```

```bash
claude mcp add-json events-server '{"type":"ws","url":"wss://mcp.example.com/socket"}'
```

Management and import (mcp.md):

```bash
claude mcp list
claude mcp get notion
claude mcp remove notion
```

```bash
# Basic syntax
claude mcp add-from-claude-desktop
```

```bash
claude mcp reset-project-choices
```

```bash
# Start Claude as a stdio MCP server
claude mcp serve
```

OAuth metadata in `.mcp.json` (mcp.md):

```json
{
  "mcpServers": {
    "my-server": {
      "type": "http",
      "url": "https://mcp.example.com/mcp",
      "oauth": {
        "authServerMetadataUrl": "https://auth.example.com/.well-known/openid-configuration"
      }
    }
  }
}
```

In-session commands (mcp.md):

```text
/mcp
Can you analyze @github:issue://123 and suggest a fix?
Please review the API documentation at @docs:file://api/authentication
Compare @postgres:schema://users with @docs:file://database/user-model
/mcp__github__list_prs
/mcp__github__pr_review 456
/mcp__jira__create_issue login-bug high
```

Subagent definition file, `.claude/agents/code-reviewer.md` (sub-agents.md):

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

Subagent definition file, saved to `~/.claude/agents/code-improver.md` (sub-agents.md):

```markdown
---
name: code-improver
description: Scans files and suggests improvements for readability, performance, and best practices. Use after writing or modifying code.
tools: Read, Grep, Glob
model: sonnet
---

You are a code improvement specialist. For each issue you find, explain
the problem, show the current code, and provide an improved version.
```

Session-only subagents with `--agents` (sub-agents.md):

```bash
claude --agents '{
  "code-reviewer": {
    "description": "Expert code reviewer. Use proactively after code changes.",
    "prompt": "You are a senior code reviewer. Focus on code quality, security, and best practices.",
    "tools": ["Read", "Grep", "Glob", "Bash"],
    "model": "sonnet"
  },
  "debugger": {
    "description": "Debugging specialist for errors and test failures.",
    "prompt": "You are an expert debugger. Analyze errors, identify root causes, and provide fixes."
  }
}'
```

Subagent invocation and whole-session agent (sub-agents.md):

```text
Use the test-runner subagent to fix failing tests
@"code-reviewer (agent)" look at the auth changes
```

```bash
claude --agent code-reviewer
```

Permission rules (permissions.md):

```text
Agent(Explore)
Agent(Plan)
Agent(my-custom-agent)
mcp__<server>__*
mcp__<server>__<tool>
mcp__puppeteer__puppeteer_navigate
```

Review prompt (best-practices.md):

```text
use a subagent to review the rate limiter diff against SPEC.md, check every requirement is implemented and the listed edge cases have tests, report gaps that affect correctness and skip style
```

## UNVERIFIED (kept out of the lesson)

- `enableAllProjectMcpServers` and `enabledMcpjsonServers` settings keys: not found in the fetched settings page text. Not verified.
- Default transport when `--transport` is omitted from `claude mcp add`: every documented example passes `--transport`. Not verified.
- Specific `/mcp` status labels beyond authentication (connected, failed, and so on): the fetched text named only authentication and "Clear authentication". Not verified.
- Exact output format of `claude mcp list`: only the command is documented in the fetched text. Not verified.
- Whether `--agents` accepts every frontmatter field (for example `tools` as a list, `skills`, `isolation`): the documented example uses only `description`, `prompt`, `tools`, and `model`. Not verified beyond that.
- Platform restrictions on `claude mcp add-from-claude-desktop`: the fetched text does not state any. Not verified.
- The remainder of the sub-agents page after the `autoCompactWindow` row (context management and auto-compaction) was truncated and not read.
- The remainder of the MCP page's connector section beyond what was read was not checked for further `claude mcp` subcommands.
- Exact section headings for some best-practices passages (the table near the end of the page, "Review against your spec") were read from the text but their heading text is inferred from the page structure, not confirmed.

## Version-sensitive (flag in the lesson)

- `sse` transport: documented as deprecated ("Use HTTP servers instead, where available"). Check `claude mcp add --help` in your build before teaching it as a live option.
- `/agents` behavior: the docs say that on v2.1.197 and earlier it opened an interactive wizard; in current builds it shows a reminder about where to create and edit files.
- Explore subagent model: the table says "Parent's model (Opus on most setups)". Model defaults change with releases.
- Tool search defaults and model gating: enabled by default on Opus 4, Sonnet 4, Haiku 4.5 and later; `ENABLE_TOOL_SEARCH` behavior has changed across versions, and gateway behavior changed at v2.1.304 and v2.1.305.
- MCP output limits: the 25,000-token default, the 10,000-token transcript warning, and the 50,000-character text threshold are documented values that may change.
- Subagent background and fork defaults: the docs say Claude-spawned custom subagents start in the background by default and that fork mode is on by default, with `CLAUDE_CODE_FORK_SUBAGENT=0` to turn it off. Both can change.
- Concurrency and nesting defaults: 20 concurrent subagents and three nesting layers, with environment variable overrides. These are documented defaults that may change.
- Resuming subagents: the docs say Claude uses `SendMessage` with the agent ID or name in the `to` field. Tool names are version-sensitive.
- `add-json` stdin form (`-`): requires Claude Code v2.1.327 or later; 2.1.333 meets this.
- `Skill(mcp__docs__*)` permission rules: require v2.1.331 or later.
- Permission-prompt behavior for MCP tools: in `-p` runs with nothing to answer the prompt, the call is denied. Project `.mcp.json` approval prompts appear only in interactive sessions.
- Tool names longer than 128 characters are dropped from the tool list. This is a documented limit that the API may change.
- Subagent frontmatter field list (`effort`, `initialPrompt`, `autoCompactWindow`, `experimental`, `color`, `omitClaudeMd`): the list is the current page's list and newer than the older docs. Teach only the fields you verified in your build.
