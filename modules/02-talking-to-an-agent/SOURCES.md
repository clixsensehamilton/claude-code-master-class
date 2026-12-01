# Module 2 sources

Verified against the official docs on 2026-12-02 for Claude Code 2.1.333.
Base URL: https://code.claude.com/docs/en/

Method: best-practices.md, interactive-mode.md and context-window.md were read as full page text. commands.md was read through its command table. common-workflows.md, model-config.md and costs.md were read through page extraction, so re-check their exact wording against the live page before the lesson quotes it. The docs map was truncated before the interactive-mode and commands entries, so those pages were fetched by direct URL.

## 1. Writing effective prompts

| Fact | Source |
| :- | :- |
| The best-practices page says a plain first prompt in a fresh session usually already does the right thing, and setup is for project knowledge Claude cannot get from the code alone. | best-practices.md |
| Before writing something into CLAUDE.md, ask whether Claude could find it by reading the code and whether it would actually go and look; if both are yes, leave it out. | best-practices.md |
| A specific prompt names the file, describes the symptom, and says what "fixed" looks like, which usually saves a round of corrections. | best-practices.md |
| The docs contrast the vague prompt "fix the login bug" with "users report login fails after the session times out. look at token refresh in src/auth/, write a failing test that reproduces it, then fix it". | best-practices.md |
| The docs contrast the vague prompt "add a calendar widget" with a version that says to follow the pattern in HotDogWidget.php and to use no new libraries. | best-practices.md |
| If you care which of two reasonable approaches Claude picks, say so up front, because Claude cannot read that preference from the code. | best-practices.md |
| To hand Claude material you already have, type @ and a path to include a file, paste a screenshot, or pipe command output into claude -p. | best-practices.md |
| Phrases such as "think step by step" and "be thorough" are ordinary prompt text and not keywords; the effort level is the main control for how hard Claude thinks. | best-practices.md |
| The phrase "be ambitious" still helps because Claude tends to build the smallest thing that satisfies a request. | best-practices.md |
| A vague prompt such as "what would you improve in this file?" is fine when you are exploring, at the cost of more correction along the way. | best-practices.md |
| To shape a vague idea, ask Claude to "interview me until you could write the spec, then write it to SPEC.md", then start a fresh session to build from that file. | best-practices.md |
| Give Claude something it can run that returns pass or fail, such as a test file, a build exit code, a linter, or a browser screenshot next to the mockup. | best-practices.md |
| Ask Claude for evidence, meaning the command it ran and its output, because "all tests pass" on its own tells you very little. | best-practices.md |
| Once Claude says it is done, you can run /verify in the session, which has Claude build and run the app and look at the result. | best-practices.md |
| The common-workflows recipes advise being specific about what you are looking for and using the project's domain language. | common-workflows.md |
| For bugs, the common-workflows recipes advise telling Claude the command that reproduces the issue and giving it the stack trace. | common-workflows.md |

## 2. Referencing files and folders with @

| Fact | Source |
| :- | :- |
| Typing @ opens file path autocomplete in the prompt. | interactive-mode.md |
| Referencing a single file with @ includes its content in the conversation when it fits the Read tool limit of 25,000 tokens by default. | common-workflows.md |
| A text file larger than 256KB is not included when you reference it with @. | common-workflows.md |
| Referencing a directory with @ shows a file listing and not the contents of the files. | common-workflows.md |
| In the path menu, Enter or Tab accepts the highlighted path, and a second Enter sends the message. | common-workflows.md |
| An @ file reference adds the CLAUDE.md files from the file's directory and its parent directories to context. | common-workflows.md |
| You can reference several files in one message, and paths can be relative or absolute. | common-workflows.md |
| Referencing an MCP resource uses the form @server:resource path, shown in the docs as @github:repos/owner/repo/issues. | common-workflows.md |
| Setting CLAUDE_CODE_DISABLE_FILE_MENTIONS to 1 stops @ references from including file contents, and this requires Claude Code v2.1.299 or later. | common-workflows.md |
| PreToolUse hooks do not run for files included by @, because no tool call is made. | common-workflows.md |

## 3. Images

| Fact | Source |
| :- | :- |
| Ctrl+V, or Cmd+V in iTerm2, or Alt+V on Windows and WSL, pastes an image from the clipboard and inserts an [Image #N] chip at the cursor. | interactive-mode.md |
| On WSL both Ctrl+V and Alt+V are bound, and the docs say to use Alt+V if your terminal intercepts Ctrl+V. | interactive-mode.md |
| You can add an image by dragging and dropping it into the Claude Code window. | common-workflows.md |
| You can give Claude an image file path in the prompt, with the docs' example "Analyze this image: /path/to/your/image.png". | common-workflows.md |
| You can work with several images in one conversation. | common-workflows.md |
| Cmd+Click on Mac or Ctrl+Click on Windows and Linux on an [Image #N] reference opens the image in your default viewer. | common-workflows.md |

## 4. Steering a running task

| Fact | Source |
| :- | :- |
| Esc interrupts Claude mid-turn, stopping the current response or tool call, and Claude keeps the work done so far. | interactive-mode.md |
| Ctrl+C interrupts a running operation, and when nothing is running the first press clears the prompt and a second press exits Claude Code. | interactive-mode.md |
| Pressing Esc on a permission prompt declines the action. | interactive-mode.md |
| Typing a message and pressing Enter while Claude works queues the message instead of interrupting the turn. | interactive-mode.md |
| A message queued while Claude runs tool calls is passed to Claude as soon as those tool calls finish, within the same turn. | interactive-mode.md |
| If the turn ends with messages still queued, they go out in the order you typed them without another key press. | interactive-mode.md |
| Queued commands and shell commands are held until the turn ends and then run one at a time. | interactive-mode.md |
| Ctrl+Enter or Ctrl+X Ctrl+S sends queued messages immediately, and Ctrl+Enter needs Claude Code v2.1.275 or later. | interactive-mode.md |
| Pressing Esc to interrupt the turn without submitting your draft keeps the queued messages and sends them right away. | interactive-mode.md |
| Pressing Up from the first line of the input box takes queued messages back into the box to edit them. | interactive-mode.md |
| Slash commands typed while Claude responds are queued and run after the turn, except commands such as /status, /tasks and /usage, which run immediately. | commands.md |
| The commands /model, /effort and /fast run as soon as you send them and change a setting, and a /effort change applies to your next message. | interactive-mode.md |
| The best-practices page says to press Esc the moment Claude drifts, and after two failed corrections to run /clear and write a better prompt instead of a third correction. | best-practices.md |
| The best-practices page says /clear plus one new prompt that folds in what you learned works better almost every time. | best-practices.md |
| Checkpoints cover only files that Claude edited with its own file tools, so a file that only a Bash command touched is not restored by rewind. | best-practices.md |
| The /btw command answers a quick side question without adding it to the conversation history, and it can run while Claude is working without interrupting the turn. | interactive-mode.md |

## 5. The context window

| Fact | Source |
| :- | :- |
| The context window holds your instructions, the files Claude reads, its own responses, and content that never appears in your terminal. | context-window.md |
| Before you type, CLAUDE.md, auto memory, MCP tool names and skill descriptions are loaded into context. | context-window.md |
| Each file read adds to context, and path-scoped rules load automatically alongside matching files. | context-window.md |
| The /context command shows a live breakdown of context usage by category with optimization suggestions. | commands.md |
| The /clear command starts a new conversation with empty context, and its aliases are /reset and /new. | commands.md |
| Passing a name to /clear, as in /clear oauth-migration, labels the previous conversation in the /resume picker. | commands.md |
| The /compact command with optional instructions frees up context by summarizing the conversation so far. | commands.md |
| The docs give the example /compact focus on the auth bug fix, and say the summary keeps what you choose instead of what the automatic pass guesses is important. | context-window.md |
| The docs say Claude Code compacts automatically as you approach the limit, so a full context window does not end the session. | context-window.md |
| After compaction, system prompt, project-root CLAUDE.md, unscoped rules and auto memory are re-injected from disk, and up to five recently modified files that Claude read or edited are re-read. | context-window.md |
| The /autocompact command sets how full the context window gets before automatic compaction, for example /autocompact 500k. | commands.md |
| The auto-compact window can also be set with the autoCompactWindow settings key, the --autocompact launch flag, or the CLAUDE_CODE_AUTO_COMPACT_WINDOW environment variable. | model-config.md |
| The window is capped at the model's context window, and the command and flag accept sizes of 100K tokens or more. | model-config.md |
| With no window set, Claude Code compacts when the conversation reaches the model's context limit, and models with a native 1M window compact at about 967K tokens by default. | model-config.md |
| Sonnet 4.6 and Opus 4.6 without extended context compact at the 200K boundary. | model-config.md |
| Run /clear when switching to unrelated work, because old conversation crowds out the files you need next and costs tokens on every message. | context-window.md |
| Run /compact with a focus before starting a long new task, so the summary keeps what you choose. | context-window.md |
| The best-practices page says /clear between unrelated tasks costs nothing and stops the next task from paying for the previous one's history. | best-practices.md |
| The best-practices page says /clear NAME is useful because it names the session you are leaving so you can come back to it later. | best-practices.md |
| The best-practices page says running out of context is rarely the problem anymore, but /clear between tasks is still worth doing because a focused context gives better answers and costs less. | best-practices.md |
| Running /rewind and selecting a message offers Summarize from here or Summarize up to here to compact part of the conversation. | context-window.md |
| The /compact command is itself a large request, since it reads the whole conversation to summarize it. | costs.md |

## 6. Thinking and effort

| Fact | Source |
| :- | :- |
| The best-practices page says effort is the main control for how long Claude thinks and replaces most of what people used to do with prompt wording. | best-practices.md |
| Running /effort with no argument opens an interactive slider, /effort with a level sets it directly, and /effort auto clears the saved level for the active model. | model-config.md |
| The effort levels are low, medium, high, xhigh and max for Opus 5.5, Sonnet 5.5 and Haiku 5.5, and Opus 4.6 and Sonnet 4.6 have no xhigh level. | model-config.md |
| Fable 5.2, Opus 5.5, Sonnet 5.5 and Haiku 5.5 default to medium effort, Opus 4.7 defaults to xhigh, and other models default to high. | model-config.md |
| The best-practices page says a new session runs Opus 5.5 at medium effort on most plans and providers. | best-practices.md |
| The best-practices page suggests raising effort with /effort high or /effort xhigh when edge cases are easy to miss, and lowering it with /effort low for quick back-and-forth work. | best-practices.md |
| The best-practices page says to save max for a hard problem, because on ordinary tasks it tends to overthink. | best-practices.md |
| The --effort launch flag sets the level for one session, and CLAUDE_CODE_EFFORT_LEVEL overrides every other source. | model-config.md |
| The effortLevel setting accepts low, medium, high or xhigh as a default, and max is not accepted in that key. | model-config.md |
| A new effort level set with /effort applies to your next message, and you can queue a message during tool calls to start the new level in the turn already running. | model-config.md |
| Extended thinking is the reasoning Claude emits before it responds. | model-config.md |
| Option+T on macOS or Alt+T on Windows and Linux toggles extended thinking for the current session. | interactive-mode.md |
| The thinking toggle has no effect on Opus 5.5, Sonnet 5.5, Haiku 5.5 or the Fable models, which always use extended thinking. | interactive-mode.md |
| Setting the global thinking default uses /config, which saves alwaysThinkingEnabled to ~/.claude/settings.json. | model-config.md |
| Claude Code collapses thinking output by default, and Ctrl+O toggles verbose mode to show the reasoning. | model-config.md |
| Setting MAX_THINKING_TOKENS to 0 disables extended thinking through an environment variable. | model-config.md |
| Including the word ultrathink anywhere in a prompt requests deeper reasoning for that turn without changing the session effort setting. | model-config.md |
| The docs say phrases such as "think", "think hard" and "think more" are passed through as ordinary prompt text and are not keywords. | model-config.md |
| Typing ultrathink in the terminal prompt also raises that turn to xhigh effort, and this needs Claude Code v2.1.311 or later. | model-config.md |
| Setting CLAUDE_CODE_DISABLE_ULTRATHINK to 1 turns the ultrathink keyword off, and this needs Claude Code v2.1.316 or later. | model-config.md |

## 7. Models

| Fact | Source |
| :- | :- |
| Running /model with no argument opens a model picker, and /model sonnet switches immediately. | model-config.md |
| In the /model picker, Enter switches and saves the model as your default, and s switches for the current session only. | model-config.md |
| The model aliases in the docs are default, best, fable, sonnet, opus, haiku, sonnet[1m], opus[1m] and opusplan. | model-config.md |
| The best alias is the same model as opus. | model-config.md |
| The sonnet alias uses the latest Sonnet for daily coding tasks, opus uses the latest Opus for complex reasoning, and haiku uses the fast and efficient Haiku for simple tasks. | model-config.md |
| The opusplan alias uses opus in plan mode and switches to sonnet for execution. | model-config.md |
| The model priority order is /model during a session, then claude --model at startup, then ANTHROPIC_MODEL, then the model settings key, then ANTHROPIC_DEFAULT_MODEL for new sessions. | model-config.md |
| The docs give the launch example claude --model opus. | model-config.md |
| The settings key "model": "opus" in a settings file sets the model. | model-config.md |
| Option+P on macOS or Alt+P on Windows and Linux switches models without clearing your prompt. | interactive-mode.md |
| The best-practices page says to run /model fable to use Claude Fable 5.2, and says Haiku fits subagents doing simple jobs. | best-practices.md |
| The costs page says Sonnet handles most coding tasks well at lower cost than Opus, and that Opus should be reserved for complex architectural decisions or multi-step reasoning. | costs.md |
| The /model command with no argument opens a picker, and pressing the left and right arrows in the picker adjusts the effort level for models that support it. | commands.md |

## 8. Cost and usage visibility

| Fact | Source |
| :- | :- |
| The /usage command shows session cost, plan usage limits and activity stats, and /cost and /stats are aliases for it. | commands.md |
| The /stats alias opens /usage on its Stats tab. | commands.md |
| The Session block of /usage shows API token usage and is intended for API users, while Pro, Max, Ultra, Team and Enterprise subscribers see plan usage bars and activity stats on the same screen. | costs.md |
| The dollar figure in /usage is computed locally from token counts at list price, unless an administrator sets a modelPricing table. | costs.md |
| The /usage totals reset when /clear starts a new session. | costs.md |
| The best-practices page says /usage is the first place to look, and on Pro, Max, Ultra, Team and Enterprise it breaks usage down by skill, subagent, plugin and MCP server. | best-practices.md |
| The best-practices page says a session that has collected several unrelated tasks re-reads all of them on every turn, and that the prompt cache lasts about an hour on a subscription and five minutes on an API key. | best-practices.md |
| The costs page says a one-line question in a session open all day still draws usage for the whole conversation. | costs.md |
| The costs page advises clearing between unrelated tasks, compacting with a focus, and keeping background work such as /loop, goal checks and subagents in check. | costs.md |
| The costs page advises using /context to see what is using space and running /mcp to disable MCP servers you are not using. | costs.md |
| The costs page says lowering effort with /effort, changing the model in /model, or disabling thinking in /config can reduce cost for simpler tasks. | costs.md |
| The costs page says vague requests such as "improve this codebase" trigger broad scanning, while specific requests let Claude work with minimal file reads. | costs.md |
| The costs page says subagent requests still draw on your usage, and suggests a smaller model for simple subagent tasks. | costs.md |
| The costs page says to keep CLAUDE.md under about 200 lines and move specialized workflow instructions into skills, which load only when invoked. | costs.md |
| The costs page suggests using plan mode for complex tasks and pressing Escape to stop early when Claude heads the wrong way. | costs.md |
| The /status command shows version, model, account and connectivity, and it runs while Claude is responding. | commands.md |

## 9. Prompt history and going back

| Fact | Source |
| :- | :- |
| The Up and Down arrows navigate command history once the cursor is on the first or last visual row of the input. | interactive-mode.md |
| Input history is stored per working directory, and Up-arrow recall reaches prompts from past sessions of the same project. | interactive-mode.md |
| Pressing Ctrl+R starts an interactive reverse search through command history, and pressing Ctrl+R again cycles to older matches. | interactive-mode.md |
| In fullscreen rendering, Ctrl+R opens a search dialog instead, where Enter places the match in the prompt and Esc cancels. | interactive-mode.md |
| When the input has text, Esc then Esc clears it and saves the draft to history so Up recalls it. | interactive-mode.md |
| When the input is empty, Esc then Esc opens the rewind menu to restore or summarize code and conversation from an earlier point. | interactive-mode.md |
| The /rewind command rewinds the conversation and or code to a previous point, and its aliases are /checkpoint and /undo. | commands.md |
| Right after clearing a draft with Ctrl+C, pressing Up once while the prompt is empty brings it back, and this needs Claude Code v2.1.288 or later. | interactive-mode.md |

## UNVERIFIED (kept out of the lesson)

- DISABLE_COMPACT: model-config.md says it disables all compaction, but I did not read the env-vars page, so the lesson should not present it as a setting until it is checked there.
- Which model the user's account gets by default, and whether their model has the native 1M window with a roughly 967K auto-compact point: the docs describe these per model and per plan, but the user's plan and model were not checked.
- Fable availability: the docs say Fable access depends on plan and provider, and I did not confirm it for the user's account.
- Drag and drop on WSL, and how a Windows-side image path should be written in a WSL session: the docs give a Linux-style example path only.
- Ctrl+V on native Linux: the table lists Ctrl+V without a platform note, and the docs name Alt+V only for Windows and WSL. The user is on WSL, so the WSL rule applies.
- The exact wording of quotes from common-workflows.md, model-config.md and costs.md: these came through page extraction, so they need a re-check against the live pages before publishing.
- Whether a rewind restores files changed by a Bash command: the best-practices page says it does not, and the checkpointing page was not fetched to confirm the details.

## Version-sensitive (flag in the lesson)

- Ctrl+Enter sending queued messages now needs Claude Code v2.1.275 or later; before v2.1.281, the key interrupted the turn in both cases. The user's 2.1.333 is above both.
- The ultrathink keyword raising a turn to xhigh (terminal prompt) needs v2.1.311 or later, and CLAUDE_CODE_DISABLE_ULTRATHINK needs v2.1.316 or later.
- Ctrl+R search of pasted content needs v2.1.314 or later.
- Up to recall a cleared draft needs v2.1.288 or later, and keeping ten cleared drafts needs v2.1.292 or later.
- Session cost totals reset on /clear only from v2.1.211; before that they kept accumulating across /clear.
- /autocompact needs v2.1.221 or later, and saving a window per model in modelSettings starts at v2.1.288; before that it was a single top-level autoCompactWindow.
- Accepting k and M suffixes in CLAUDE_CODE_AUTO_COMPACT_WINDOW needs v2.1.304 or later.
- Skill descriptions are rebuilt after compaction only from v2.1.304 or later.
- The aliases change by release. The model-config version table lists these changes, and they apply to 2.1.333: best and opus both resolve to Opus 5.5 (opus from v2.1.280, best from v2.1.321), sonnet resolves to Sonnet 5.5 on the Anthropic API from v2.1.284, haiku resolves to Haiku 5.5 from v2.1.293, and fable resolves to Fable 5.2 from v2.1.321. The Agent Platform and Foundry rows changed at v2.1.332.
- Default effort varies by model, so the default shown in a session can differ from the lesson's example if the default model changes.
- Before v2.1.242, the /model picker could wait for the turn to finish before switching, and /fast was queued until the turn finished in sessions that do not fetch feature flags.
- /usage shows the f fix shortcut only from v2.1.305, and the per-row attribution for MCP servers changed at v2.1.222.
