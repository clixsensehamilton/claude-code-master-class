# Module 6: Reaching out

Verified against Claude Code 2.1.333 on 2026-12-02

Until now Claude has worked with your files and your shell. This module adds two ways to reach
further. MCP servers connect Claude to tools and data outside the repo. Subagents hand a piece of
work to a separate assistant with its own context, tools and permissions. Both cost something, so
the module ends with when each one pays off.

## What you'll be able to do

- Add an MCP server at the right scope, check it with `claude mcp list` and `/mcp`, and limit its
  tools with permission rules
- Write a custom subagent in `.claude/agents/` with only the tools it needs, and call it by name
- Decide when to delegate to a subagent and when to do the work in the main session

## Concepts

### What MCP gives Claude

The Model Context Protocol (MCP) is an open standard for connecting AI tools to external systems.
An MCP server gives Claude Code access to your tools, databases and APIs. A server can offer three
kinds of thing:

- **Tools** Claude can call. Each is named `mcp__<server>__<tool>`, which is also how permission
  rules refer to it.
- **Resources** you reference with `@`, like files: `@github:issue://123`.
- **Prompts** that become commands: `/mcp__github__pr_review 456`.

Start with the servers for the systems you already use for this project, such as an issue tracker
or a database. "Verify you trust each server before connecting it," the docs warn: servers that
fetch outside content can expose you to prompt injection. Use servers you wrote or from providers
you trust.

### Adding a server

Three transports, each with its own `add` form:

```bash
# Remote HTTP server (the usual choice for hosted services)
claude mcp add --transport http notion https://mcp.notion.com/mcp

# Local stdio server: everything after -- is the command that starts it
claude mcp add --transport stdio <name> -- <command> [args...]

# SSE: deprecated; use HTTP where the server offers it
claude mcp add --transport sse asana https://mcp.asana.com/sse
```

The `--` matters for stdio servers. It separates Claude Code's own options (`--transport`, `--env`,
`--scope`) from the server's command, which is passed on untouched. Without it, Claude Code would
try to read a server flag such as `--port` as its own.

Other details:

- `--header "Name: value"` adds a header to an HTTP or SSE server.
- `--env KEY=value` sets an environment variable for a stdio server. Put another option, such as
  `--transport stdio`, between `--env` and the server name, or the CLI reads the name as another
  pair.
- `claude mcp add-json <name> '<json>'` adds a server from a JSON definition.
- Names may contain only letters, numbers, hyphens and underscores.

### Scopes: who gets the server

| Scope | Flag | Who gets it | Stored |
|-------|------|-------------|--------|
| local (default) | `--scope local` | You, in this project | Claude Code's own config |
| project | `--scope project` | Everyone in the project | `.mcp.json` in the repo, committed |
| user | `--scope user` | You, in every project | Claude Code's own config |

`-s` is the short form of `--scope`. A project server looks like this in `.mcp.json`:

```json
{
  "mcpServers": {
    "my-server": {
      "type": "http",
      "url": "https://mcp.example.com/mcp"
    }
  }
}
```

If the same server is defined in more than one place, Claude Code connects once, using the whole
entry from the highest scope: local, then project, then user, then plugin servers, then claude.ai
connectors. Fields are not merged.

**Project servers need approval.** In an interactive session, Claude Code asks before it uses a
server from a project's `.mcp.json`. To ask again, run `claude mcp reset-project-choices`. A `-p`
session shows neither this prompt nor the workspace trust prompt.

Reviewing `.mcp.json` doesn't show every server a session can load: user-scope servers, plugins and
claude.ai connectors live outside the repo.

### Managing and authenticating

```bash
claude mcp list          # every configured server
claude mcp get notion    # one server: scope, status, command or URL
claude mcp remove notion # take it out
```

Inside a session, `/mcp` is where you sign in to a remote server that needs OAuth 2.0: run it and
follow the steps in your browser. Tokens are stored and refreshed for you, and
"Clear authentication" in the same menu revokes access. From the shell, `claude mcp login <name>`
and `claude mcp logout <name>` do the same. `/mcp` can also switch a claude.ai connector off for the
current project.

### Using MCP tools safely

**Permission rules** (Module 5) name MCP tools by their full name:

| Rule | Matches |
|------|---------|
| `mcp__github` or `mcp__github__*` | Every tool from the `github` server |
| `mcp__github__create_issue` | One tool |
| `mcp__*` (deny or ask only) | Every MCP tool from every server |

A server name with `.` or spaces turns them into `_` in the rule (`my.server` becomes
`mcp__my_server__*`). Allow rules for MCP tools take no specifier in parentheses; one with a
specifier matches nothing. An allow glob must start with a literal `mcp__<server>__`, so
`"allow": ["mcp__*"]` approves nothing.

**Output size.** Claude Code warns when an MCP tool's output passes 10,000 tokens, and the default
limit is 25,000 tokens. A successful text result over the limit is saved to a file, and the
conversation gets the path instead. Raise the limit with `MAX_MCP_OUTPUT_TOKENS` in your shell
before you start Claude Code.

**Tool search.** By default, MCP tools are deferred: only tool names and server instructions load at
session start, and Claude finds the full tool when it needs it. So adding servers doesn't fill your
context up front.

**Prompt injection.** Text that an MCP tool fetches can try to give Claude instructions. The docs'
practices: review suggested commands before you approve them, don't pipe untrusted content straight
to Claude, and check proposed changes to critical files. Module 11 goes deeper.

### Subagents

A subagent is a separate assistant with its own context window, its own system prompt, its own
tools and its own permissions. It does the work, and only its summary comes back to your
conversation. Its requests count toward the same usage limits as your main session.

**Built-in subagents** you'll see:

| Subagent | What it's for |
|----------|---------------|
| Explore | Read-only file discovery and code search (quick, medium or very thorough) |
| Plan | Read-only research during plan mode |
| General-purpose | Multi-step tasks that need to explore and act |

Claude starts these itself. Broad codebase searches go to Explore. You can also ask:

```text
use a subagent to investigate how our auth system handles token refresh
```

Subagents that Claude starts run in the background by default, so your conversation keeps going.
Permission prompts from a background subagent show up in your session, labelled with its name;
Esc denies that one call without stopping the subagent.

### Custom subagents

A custom subagent is a markdown file with frontmatter. This one is from the docs:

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

Save it as `.claude/agents/code-reviewer.md` (this project, commit it for the team) or
`~/.claude/agents/code-reviewer.md` (you, every project). When names clash, project beats user.

| Field | Meaning |
|-------|---------|
| `name` | Required. Unique; no `:` |
| `description` | Required. When Claude should delegate to it; "use proactively" encourages that |
| `tools` | Allowlist. Omit it and the subagent gets every tool |
| `disallowedTools` | Denylist, applied before `tools` |
| `model` | `sonnet`, `opus`, `haiku`, `fable`, a full model ID, or `inherit` |
| `permissionMode` | Starting mode, such as `plan` or `acceptEdits` |

Field names are camelCase, and unknown fields are ignored without a warning, so a typo silently
does nothing.

**Calling it.** Claude delegates on its own from the task and the description. To pick it yourself,
name it or @-mention it:

```text
Use the code-reviewer subagent to review calc/ops.py
```

```text
@"code-reviewer (agent)" look at the auth changes
```

`/agents` shows where to create and edit subagent files. `claude --agent code-reviewer` runs a whole
session as that subagent. `--agents '<json>'` defines subagents for one session only.

**Tools are a hard limit.** Give a reviewer `tools: Read, Grep, Glob` and it cannot edit; Claude
Code enforces that, not the prompt. The flip side: without Bash it can't run `git diff` or your
tests either, so tell it which files to read.

To turn off one subagent, add `Agent(name)` to `permissions.deny`, for example `Agent(Explore)`. To
stop all delegation, deny `Agent`.

### When to delegate

The docs list four cases where a subagent pays off:

- **Independent pieces of work at the same time**, so the whole task finishes sooner.
- **Long output kept out of your conversation**, such as a full test run or a wide search.
- **A reviewer that hasn't seen how the code was written.**
- **Fewer tools than the main session**, like a reviewer that can read but not edit.

And what it doesn't do. "By default it's the same model (or a smaller one) on the same task. You
get parallelism or a fresh pair of eyes out of it, but not a smarter answer." A fresh subagent first
has to gather context your conversation already had, so it can be slower than doing the work where
you are. Every subagent costs tokens.

Habits that follow:

- Ask for short summaries back, so many results don't fill your context anyway.
- Set `model: haiku` on a subagent whose work is simple.
- Check `/usage`: it breaks usage down by skill, subagent, plugin and MCP server.
- For a review, give the subagent the spec, not your reasoning:

  ```text
  use a subagent to review the rate limiter diff against SPEC.md, check every requirement is implemented and the listed edge cases have tests, report gaps that affect correctness and skip style
  ```

## Demo script

About 12 minutes, on any repo with tests, on a branch with a clean `git status`. The MCP server in
the demo is Claude Code itself (`claude mcp serve` starts Claude as a stdio MCP server), so nothing
is downloaded. It exposes Claude Code's own tools, including file edits and shell, which is a good
reason to read the approval prompt.

1. Add a project-scope server from the shell, then look at what was written.

   ```bash
   claude mcp add --scope project --transport stdio cc -- claude mcp serve
   cat .mcp.json
   claude mcp list
   ```

   Expected: `.mcp.json` has an `mcpServers` entry named `cc`, and `claude mcp list` shows it
   pending approval.

2. Start `claude`. Read the project-server approval prompt aloud, then approve it.

   Expected: the session starts; step 3 shows whether the server's tools arrived.

3. Show the tool names.

   ```text
   List the names of the tools you have from the cc MCP server, names only.
   ```

   Expected: names starting with `mcp__cc__`. Point out that this is the name rules use.

4. Deny one tool. Add `{"permissions": {"deny": ["mcp__cc__Read"]}}` to
   `.claude/settings.local.json`, then ask the same question again.

   Expected: `mcp__cc__Read` is gone from the list.

5. Add the docs' `code-reviewer` subagent as `.claude/agents/code-reviewer.md`. Make a small change
   to a source file, then:

   ```text
   Use the code-reviewer subagent to review <the file you changed>. Ask it for at most 5 bullet points.
   ```

   Expected: a short review comes back; `!git status` shows Claude changed nothing.

6. Clean up: `claude mcp remove cc -s project` (from the shell), delete `.claude/agents/` and the
   `.claude/settings.local.json` entry, and revert your change.

## Common mistakes

- **Connecting a server you haven't checked.** It runs with your access, and anything it fetches can
  carry instructions. Use servers you wrote or from providers you trust.
- **Forgetting `--` on a stdio server.** Claude Code reads the server's flags as its own.
- **Adding a team server at local scope.** Local is the default; use `--scope project` so it lands
  in `.mcp.json` for everyone.
- **`"allow": ["mcp__*"]`.** An unanchored allow glob approves nothing. Allow per server:
  `mcp__github__*`.
- **A typo in subagent frontmatter.** Unknown fields are ignored silently; `allowed_tools` is not
  `tools`.
- **Delegating to get a smarter answer.** You get parallelism or fresh eyes, not a better model, and
  you pay in tokens.

## Checkpoint

1. You want the whole team to get the `sentry` MCP server when they clone the repo. Which scope, and
   which file ends up in git?
2. Which rule blocks every tool from the `github` server, and why does
   `"allow": ["mcp__*"]` not approve everything?
3. Your reviewer subagent has `tools: Read, Grep, Glob`. Can it fix the bug it finds? Can it run
   your tests?
4. Name two cases where a subagent pays off, and one thing it doesn't give you.
5. A teammate adds a server to `.mcp.json`. What happens the first time you start an interactive
   session, and how do you see the approval prompt again later?

<details><summary>Answers</summary>

1. Project scope (`--scope project`). The server goes into `.mcp.json`, which you commit.
2. `mcp__github` (or `mcp__github__*`) in `deny`. Allow globs must start with a literal
   `mcp__<server>__`; an unanchored one such as `mcp__*` is skipped.
3. No and no. It has no Edit, Write or Bash tool, and Claude Code enforces the list.
4. Any two of: independent work in parallel, keeping long output out of your conversation, a
   reviewer that hasn't seen how the code was written, a task with fewer tools. It doesn't give you
   a smarter answer: by default it's the same model or a smaller one.
5. Claude Code asks you to approve the project server before using it. Run
   `claude mcp reset-project-choices` to be asked again.

</details>

## Further reading

- [Connect Claude Code to tools via MCP](https://code.claude.com/docs/en/mcp)
- [Subagents](https://code.claude.com/docs/en/sub-agents)
- [Configure permissions](https://code.claude.com/docs/en/permissions)
- [Security](https://code.claude.com/docs/en/security)
- [Best practices](https://code.claude.com/docs/en/best-practices)
- [Settings](https://code.claude.com/docs/en/settings)
