---
marp: true
theme: masterclass
paginate: true
---

<!-- _class: title -->

# Module 6: Reaching out

Claude Code Master Class

---

## What MCP gives Claude

<!-- see: What MCP gives Claude -->

- **Tools**: `mcp__<server>__<tool>`
- **Resources**: `@github:issue://123`
- **Prompts**: `/mcp__github__pr_review 456`
- Trust each server first: fetched content can inject

---

## Adding a server

<!-- see: Adding a server -->

```bash
claude mcp add --transport http notion https://mcp.notion.com/mcp
claude mcp add --transport stdio <name> -- <command> [args]
```

- `--` separates Claude Code's options from the server's
- SSE is deprecated: use HTTP

---

## Scopes

<!-- see: Scopes: who gets the server -->

- **local** (default): you, this project
- **project**: everyone, via `.mcp.json` in git
- **user**: you, every project
- Highest scope wins, whole entry, no merging

---

## Project servers need approval

<!-- see: Scopes: who gets the server -->

- Interactive sessions ask before using `.mcp.json` servers
- `claude mcp reset-project-choices` to be asked again
- `.mcp.json` isn't the full list: user scope, plugins, connectors

---

## Managing and signing in

<!-- see: Managing and authenticating -->

- `claude mcp list` · `get <name>` · `remove <name>`
- `/mcp`: OAuth sign-in in the browser
- Tokens stored and refreshed; "Clear authentication" revokes

---

## Rules for MCP tools

<!-- see: Using MCP tools safely -->

- `mcp__github` or `mcp__github__*`: the whole server
- `mcp__github__create_issue`: one tool
- `mcp__*` works in deny and ask, **not** in allow
- Output over 25,000 tokens goes to a file

---

## Subagents

<!-- see: Subagents -->

- Own context, prompt, tools and permissions
- Only the summary comes back
- Built-in: **Explore**, **Plan**, **General-purpose**
- Same usage limits as your session

---

## Demo: delegate a search

<!-- see: Subagents -->

<div class="prompt">

```text
use a subagent to investigate how the tests in this repo are organised and run. Ask it to report back in at most 5 bullet points, including the exact test command.
```

</div>

---

## A custom subagent

<!-- see: Custom subagents -->

```markdown
---
name: code-reviewer
description: Reviews code for quality and best practices
tools: Read, Glob, Grep
---
```

`.claude/agents/` for the project · `~/.claude/agents/` for you

---

## Tools are a hard limit

<!-- see: Custom subagents -->

- `tools: Read, Glob, Grep`: it cannot edit
- Enforced by Claude Code, not the prompt
- No Bash: no `git diff`, no tests. Name the files
- Unknown frontmatter fields are silently ignored

---

## Calling a subagent

<!-- see: Custom subagents -->

<div class="prompt">

```text
@"code-reviewer (agent)" look at the auth changes
```

</div>

- Or by name: "Use the code-reviewer subagent to …"
- `Agent(Explore)` in deny turns one off

---

## When to delegate

<!-- see: When to delegate -->

- Independent work in parallel
- Long output kept out of your context
- A reviewer that didn't see the code written
- Fewer tools than the main session

---

## What delegation doesn't give you

<!-- see: When to delegate -->

- Not a smarter answer: same model or smaller
- It re-gathers context you already had
- Every subagent costs tokens: check `/usage`
- Ask for short summaries back

---

## Common mistakes

<!-- see: Common mistakes -->

- Connecting servers you haven't checked
- No `--` on a stdio server
- Team server added at local scope
- `"allow": ["mcp__*"]` approves nothing

---

## Your turn

<!-- see: Checkpoint -->

- Exercises 6.1 to 6.4, on `claude-reach-practice`
- Practice server: `claude mcp serve`, nothing downloaded
- Then answer the checkpoint without notes
