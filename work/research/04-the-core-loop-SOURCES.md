# Module 4 sources

Verified against the official docs on 2026-12-02 for Claude Code 2.1.333.

Base URL: https://code.claude.com/docs/en/

Page names below match the docs pages: Best practices (best-practices.md), Common workflows (common-workflows.md), Permission modes (permission-modes.md), Checkpointing (checkpointing.md), Interactive mode (interactive-mode.md), How Claude Code works (how-claude-code-works.md), Commands (commands.md), Model configuration (model-config.md), Settings reference (settings-reference.md), Settings (settings.md).

## 1. Recommended workflow and why to plan first

| Fact | Source |
|---|---|
| Claude works through three phases, gather context, take action, and verify results. The phases blend together, and Claude decides what each step needs. | How Claude Code works, "The agentic loop" |
| You can interrupt at any point to steer Claude, give more context, or ask for a different approach. | How Claude Code works, "The agentic loop" |
| For changes you want to review before they touch disk, switch to plan mode. Claude reads files and proposes a plan but makes no edits until you approve. This is the only reason the docs give for planning first. | Common workflows, "Plan before editing" |
| Claude stops when the work looks done. If nothing it can run says whether the work is done, "looks done" is all it has to go on. | Best practices, "Give Claude a check to run" |
| Give Claude something that comes back pass or fail. It then makes the change, runs the check, and if something broke, reads the output and fixes it before running the check again. | Best practices, "Give Claude a check to run" |
| For a vague goal, ask Claude to interview you and write the spec to a file such as SPEC.md. Then start a fresh session to build from the spec, so the build starts with a clean context. | Best practices, "Brainstorm with Claude first" |
| For exploring rather than fixing something specific, a vague prompt such as "what would you improve in this file?" is "completely fine". | Best practices, "Write a specific prompt" |
| The docs present no single "explore, plan, code, commit" sequence. The closest matches are the agentic loop above and the plan-before-editing recipe. | Checked: Best practices, Common workflows, How Claude Code works (see UNVERIFIED) |

## 2. Plan mode

| Fact | Source |
|---|---|
| Start plan mode with `claude --permission-mode plan`. | Common workflows, "Plan before editing"; Permission modes, "Startup flag" |
| Press Shift+Tab mid-session until the status bar shows `⏸ plan mode on`. | Common workflows, "Plan before editing" |
| Shift+Tab cycles the modes in this order from `auto`: `default`, then `acceptEdits`, then `plan`. Optional modes come after `plan`. | Permission modes, "Switching modes" |
| `dontAsk` never appears in the Shift+Tab cycle and is set with `--permission-mode dontAsk`. | Permission modes, "Switching modes" |
| You can prefix one prompt with `/plan`, and `/plan [description]` enters plan mode and starts that task. | Permission modes, "Startup flag"; Commands, `/plan [description]` |
| Persistent default: `"permissions": {"defaultMode": "plan"}` in a project's `.claude/settings.json`. VS Code sessions do not read project settings for the starting mode and use `claudeCode.initialPermissionMode` instead. | Permission modes, "Default setting" |
| Plan mode: "Claude reads files, runs shell commands to explore, and writes a plan, but does not edit your source." | Permission modes, "Plan mode" |
| Edits stay blocked until you approve the plan, except in interactive terminal sessions with bypass permissions available. | Permission modes, "Plan mode" |
| Shell commands during planning depend on the session. With auto mode available and `useAutoModeDuringPlan` on (the default), a classifier reviews shell commands other than critical-path removals. Without auto mode, commands outside the built-in read-only set prompt for approval. | Permission modes, "Plan mode" |
| When the plan is ready, Claude presents it and asks how to proceed. Options: "Yes, and use auto mode", "Yes, manually approve edits", and "No, keep planning". | Permission modes, "Presenting the plan and approval options" |
| Approving exits plan mode and switches the session to the mode the chosen option describes, so Claude starts editing. | Permission modes, "Presenting the plan and approval options" |
| If `showClearContextOnPlanAccept` is enabled, the approval list gains a first option that approves the plan and clears the planning context. | Permission modes, "Presenting the plan and approval options" |
| At the plan approval prompt, Shift+Tab approves the plan. | Interactive mode, General controls table (Shift+Tab row); Permission modes, "Switching modes" |
| At the approval prompt, press Esc first, because pressing Shift+Tab there approves the plan. To leave plan mode with no approval prompt open, press Shift+Tab. | Permission modes, "Switching modes" |
| Press Ctrl+G to open the proposed plan in your default text editor and edit it before Claude proceeds. | Permission modes, "Editing the plan" |
| Plan files are stored in `~/.claude/plans`, or in the directory set by `plansDirectory`. The `plansDirectory` default is unset, and the path resolves relative to the project root. | Permission modes, "Plan file storage"; Settings reference, `plansDirectory` |
| Esc interrupts Claude mid-turn and keeps the work done so far. On a permission prompt, Esc declines the action. | Interactive mode, General controls table (Esc row) |
| The docs do not say that Esc exits plan mode. The documented exits are Shift+Tab, and approving the plan. | Checked: Permission modes, Interactive mode (see UNVERIFIED) |
| The `opusplan` alias: "Special mode that uses `opus` during plan mode, then switches to `sonnet` for execution." | Model configuration, Model aliases table; "opusplan model setting" section |
| The docs set `opusplan` through `/model opusplan[1m]`, `claude --model`, the `model` settings field, or `ANTHROPIC_MODEL`. | Model configuration, "Setting your model" |

## 3. Verification, screenshots, tests, TDD

| Fact | Source |
|---|---|
| Verification checks Claude can run include a test file, a build's exit code, a linter, a script that diffs output against a fixture, and a browser screenshot next to the mockup. | Best practices, "Give Claude a check to run" |
| If the repo has such a check, the most useful line in CLAUDE.md is the command that runs it. | Best practices, "Give Claude a check to run" |
| In the prompt, you can write: "run the auth tests after, and keep going until they pass". | Best practices, "Give Claude a check to run" |
| `/goal` sets a condition that a separate model checks after every turn, and Claude keeps going until it is met. | Best practices, "Give Claude a check to run"; Commands, `/goal` |
| Ask Claude for evidence: the command it ran and its output, or the screenshot. "All tests pass" alone tells you very little. | Best practices, "Give Claude a check to run" |
| `/verify` has Claude build and run the app and look at the result, which catches problems tests and typechecks miss. | Best practices, "Give Claude a check to run" (tip) |
| Example prompt: "write a failing test that reproduces it, then fix it." | Best practices, "Write a specific prompt" (table) |
| The docs' refactor recipe ends with "run tests for the refactored code", and the tests recipe ends with "run the new tests and fix any failures". | Common workflows, "Refactor code"; "Work with tests" |
| Test-driven flow (write tests, confirm they fail, then implement) is not stated in the fetched pages. | Checked: Best practices, Common workflows (see UNVERIFIED) |
| Guidance not to let Claude change or weaken tests is not stated in the fetched pages. | Checked: Best practices, Common workflows (see UNVERIFIED) |

## 4. Checkpoints and rewind

| Fact | Source |
|---|---|
| Claude Code automatically tracks changes made by its file editing tools. Every prompt that starts a turn creates a new checkpoint. | Checkpointing, "Automatic tracking" |
| Claude Code keeps file snapshots for the 100 most recent checkpoints in a session. | Checkpointing, "Automatic tracking" |
| Snapshots are swept by a retention sweep, by default about 30 days after the session last saved one. `cleanupPeriodDays` extends this. | Checkpointing, "Automatic tracking" |
| Open the rewind menu with `/rewind`, or press Esc twice when the prompt input is empty. Aliases are `/undo` and `/checkpoint`. | Checkpointing, "Rewind and summarize"; Commands, `/rewind` |
| Outside vim mode, if the prompt has text, double Esc clears it instead of opening the menu. The cleared text is saved to history, so Up recalls it. | Checkpointing, note under "Rewind and summarize"; Interactive mode, Esc + Esc row |
| The rewind menu lists your prompts. The actions are: "Restore code and conversation", "Restore conversation", "Restore code", "Summarize from here", "Summarize up to here", and "Never mind". | Checkpointing, "Rewind and summarize" |
| The two code restore options appear only when the selected checkpoint has tracked file changes to revert. | Checkpointing, "Rewind and summarize" |
| Summarizing does not change files on disk. The original messages stay in the transcript. | Checkpointing, "Guide a summary" |
| Limit: a file changed only by a Bash command is not tracked. Rewind undoes Bash changes only to files Claude had already edited with its file tools. Use version control such as Git to revert those. | Checkpointing, "Bash command changes not tracked" |
| Limit: subagent edits are usually not restored. The exception is a foreground forked skill. | Checkpointing, "Subagent edits not restored" |
| Limit: restoring code can discard external changes to a file Claude edited after the selected checkpoint. Commit or copy the file first. | Checkpointing, "External changes can be lost" |
| Limit: symlinked and hard-linked paths are skipped, with a "Restored the code, but skipped N files" warning. | Checkpointing, "Symlinked and hard-linked paths not restored" |
| "Not a replacement for version control": checkpoints are for quick session-level recovery. Keep using Git for commits, branches and long-term history. | Checkpointing, "Not a replacement for version control"; How Claude Code works, "Undo changes with checkpoints" |
| Esc twice is the rewind shortcut, and the docs say bolder approaches are low-risk to try because you can rewind. | Best practices, "Steer the session" |

## 5. Git with Claude

| Fact | Source |
|---|---|
| Claude can run git and commit: "it ... runs tests to verify the fix, and commits the changes if you ask." | How Claude Code works, "What Claude can access" |
| The "Create pull requests" recipe: ask "create a pr" after summarizing changes, then refine with "enhance the PR description...". | Common workflows, "Create pull requests" |
| Review Claude's generated PR before submitting, and ask it to highlight potential risks. | Common workflows, "Create pull requests" (tip) |
| Claude Code links a session to a PR when Claude creates it with `gh pr create` or `glab mr create`. Find it later with `claude --from-pr <number>`. | Common workflows, "Create pull requests" |
| With `gh` installed and signed in, Claude opens pull requests and reads review comments. | Best practices, "Connect the tools Claude needs" |
| Commit attribution: the `attribution` setting customizes commit and PR attribution. Commits get a `Co-Authored-By` trailer by default. Default PR text is "🤖 Generated with Claude Code". | Settings reference, `attribution`, `attribution.commit`, `attribution.pr`; How Claude Code works, "Context Claude Code adds on its own" |
| `attribution.commit` set to an empty string hides commit attribution. `attribution.pr` set to an empty string hides PR attribution. `attribution: false` hides all attribution. | Settings reference, `attribution` |
| `includeCoAuthoredBy` is deprecated since v2.0.62, replaced by `attribution`. Claude Code ignores it once `attribution.commit` or `attribution.pr` is set. | Settings reference, `includeCoAuthoredBy` |
| `includeGitInstructions: false` removes Claude Code's built-in commit and PR instructions. | How Claude Code works, "Context Claude Code adds on its own" |
| The docs do not give a step-by-step "ask Claude to commit" recipe. | Checked: Common workflows, Best practices, How Claude Code works (see UNVERIFIED) |

## 6. Course-correcting

| Fact | Source |
|---|---|
| Esc stops Claude immediately. The running tool call is canceled, and Claude keeps the work done so far and waits for your next instruction. | How Claude Code works, "Interrupt and steer"; Interactive mode, Esc row |
| You can type a correction and press Enter without stopping Claude. It is queued, and Claude reads it as soon as the current tool calls finish, within the same turn. | How Claude Code works, "Interrupt and steer"; Interactive mode, "Queue messages while Claude works" |
| "Watch the first minute, press Esc the moment Claude drifts, and after two failed corrections run /clear and write a better prompt instead of a third." | Best practices, "Steer the session" (tip) |
| `/clear` starts a new conversation with empty context, and project memory is kept. Aliases are `/reset` and `/new`. | Commands, `/clear [name]`; Commands, "Between sessions" |
| `/clear` between unrelated tasks costs nothing and stops the next task paying for the previous one's history. | Best practices, "Keep cost and context down" |
| "Delegate, don't dictate": give context and direction, then let Claude work out which files and commands to use. | How Claude Code works, "Delegate, don't dictate" |
| `/btw` answers a quick side question without adding it to the conversation history. | Best practices, "Steer the session" |

## 7. Understanding a new codebase

| Fact | Source |
|---|---|
| Steps: `cd` to the project root, run `claude`, then ask "give me an overview of this codebase". | Common workflows, "Understand new codebases", "Get a quick codebase overview" |
| Follow-up questions in the docs: "explain the main architecture patterns used here", "what are the key data models?", "how is authentication handled?" | Common workflows, "Get a quick codebase overview" |
| Tips: start broad then narrow, ask about coding conventions and patterns, and request a glossary of project-specific terms. | Common workflows, "Get a quick codebase overview" (tip) |
| "Find relevant code" questions: "find the files that handle user authentication", "how do these authentication files work together?", "trace the login process from front-end to database". | Common workflows, "Find relevant code" |
| For a big exploration, delegate it to a subagent: "use a subagent to investigate how our auth system handles token refresh". | Common workflows, "Delegate research to subagents"; Best practices, "Know what subagents cost" |
| Broad codebase searches go to the built-in Explore agent. | Best practices, "Know what subagents cost" |

## 8. Fixing bugs and refactoring

| Fact | Source |
|---|---|
| Fix bugs: share the error, ask for fix suggestions, then apply the fix. Tips: give the reproduce command and stack trace, the steps, and whether the error is intermittent. | Common workflows, "Fix bugs efficiently" |
| Best-practices example of a specific bug prompt: "users report login fails after the session times out. look at token refresh in src/auth/, write a failing test that reproduces it, then fix it". | Best practices, "Write a specific prompt" |
| Refactor: find legacy code, get recommendations, apply in steps, then verify by running tests. Tip: do refactoring in small, testable increments and keep behavior the same. | Common workflows, "Refactor code" |

## UNVERIFIED (kept out of the lesson)

- The explicit "explore, plan, code, commit" sequence. No fetched page states it as a sequence.
- Reasons for planning first beyond "review before they touch disk", and any explicit "when to skip planning" guidance.
- Test-driven development as a three-step flow: write tests, confirm they fail, then implement.
- Guidance that Claude must not change or weaken tests.
- Esc as a way to leave plan mode. The documented exits are Shift+Tab and approving the plan.
- Which subscription plans include `opusplan`. The docs give only the `/model` version requirement.
- The exact `"model": "opusplan"` settings example. The docs list the settings field as a method but show no such example.
- A step-by-step "ask Claude to commit" recipe.
- The empty-string behavior for the deprecated `includeCoAuthoredBy`. The page does not mention it.
- The commit attribution default text in full. Settings reference says it is `Co-Authored-By: <name> <noreply@anthropic.com>`, and the name depends on the model in use. Verify the exact model-name rule before printing it in a slide.
- The default plan directory as a fixed path in the permission-modes page. Only settings reference states `~/.claude/plans`.

## Version-sensitive (flag in the lesson)

- Claude Code 2.1.333 is above every version gate cited below, so these features are available on the course's installed version. Re-check if the course is taught on an older build.
- `auto` mode: the built-in starting mode for interactive terminal and VS Code sessions from v2.1.283. It appears in the Shift+Tab cycle only when available.
- `default` mode: the CLI alias is `manual`, and the mode indicator labels it "Manual". Terminology may differ in the course.
- `showClearContextOnPlanAccept` option in the plan approval list: version-gated, not confirmed for each release.
- `/model opusplan[1m]`: requires v2.1.265 or later. `opusplan` resolves to a specific model per provider (the docs show Opus 5.5 and Sonnet 5.5 on the Anthropic API). Model names in these docs change.
- `Ctrl+Enter` to send queued messages now: requires v2.1.275 or later.
- Esc Esc rewind: the docs call out that double Esc clears the draft instead of opening the menu outside vim mode. Vim-mode behavior differs.
- Commit attribution: `attribution` replaced `includeCoAuthoredBy` (deprecated since v2.0.62). Settings written for older builds may read differently.
- `permissions.defaultMode` set to `auto` or `bypassPermissions` in a project file does not apply. Use user or managed settings, or `--permission-mode`.
- Checkpoint retention: 100 checkpoints and about 30 days are the current documented values. They may change, and `cleanupPeriodDays` can extend the window.
- `/verify`, `/goal`, `/btw` and `/code-review` are cited in the docs as current commands. Check each exists in the course's build with `/help`.
