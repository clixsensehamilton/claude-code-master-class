# Module 3 sources

Verified against the official docs on 2026-12-02 for Claude Code 2.1.333.

Base URL: https://code.claude.com/docs/en/

Page names: memory.md (How Claude remembers your project), best-practices.md, commands.md, settings-reference.md, env-vars.md, cli-reference.md, interactive-mode.md.

## 1. What CLAUDE.md is and when it loads

| Fact | Source |
| :- | :- |
| CLAUDE.md files are markdown files that give Claude persistent instructions for a project, your personal workflow, or your entire organization, and Claude reads them at the start of every session. | memory.md > CLAUDE.md files |
| Each Claude Code session begins with a fresh context window, and CLAUDE.md files and auto memory carry knowledge across sessions. | memory.md > intro |
| At launch Claude Code loads CLAUDE.md and CLAUDE.local.md from the current working directory and every directory above it. | memory.md > How CLAUDE.md files load |
| Files in subdirectories under the working directory are not loaded at launch; Claude Code loads each one once Claude reads, writes, or edits another file in that subdirectory. | memory.md > How CLAUDE.md files load |
| Reading a file in a subdirectory includes viewing it with a Bash command that counts as a read, such as cat or head on a single file. | memory.md > How CLAUDE.md files load |
| All discovered files are concatenated into context rather than overriding each other, ordered from the filesystem root down to the working directory, so instructions closer to the launch point are read last. | memory.md > How CLAUDE.md files load |
| Within each directory, CLAUDE.local.md is appended after CLAUDE.md. | memory.md > How CLAUDE.md files load |
| CLAUDE.md content is delivered as a user message after the system prompt, not as part of the system prompt itself. | memory.md > Troubleshoot memory issues > Claude isn't following my CLAUDE.md |
| Claude treats CLAUDE.md files and auto memory as context; they are not enforced configuration. | memory.md > CLAUDE.md vs auto memory |
| A project-root CLAUDE.md survives /compact: Claude re-reads it from disk and re-injects it, while nested CLAUDE.md files and path-scoped rules load again on demand. | memory.md > Instructions seem lost after /compact |
| A CLAUDE.md in a subdirectory does not appear under Memory files in /context; when it loads, a Loaded line with its path appears in the terminal. | memory.md > Claude isn't following my CLAUDE.md |
| Block-level HTML comments in CLAUDE.md are stripped before the content is injected into context, and comments inside code blocks are preserved. | memory.md > How CLAUDE.md files load |

## 2. Memory locations and scopes

| Fact | Source |
| :- | :- |
| The managed policy CLAUDE.md path is /Library/Application Support/ClaudeCode/CLAUDE.md on macOS, /etc/claude-code/CLAUDE.md on Linux and WSL, and C:\Program Files\ClaudeCode\CLAUDE.md on Windows. | memory.md > Choose where to put CLAUDE.md files |
| The user instructions file is ~/.claude/CLAUDE.md and applies to all of your projects, for you only. | memory.md > Choose where to put CLAUDE.md files |
| The project instructions file is ./CLAUDE.md or ./.claude/CLAUDE.md and is shared with the team through source control. | memory.md > Choose where to put CLAUDE.md files |
| The local instructions file is ./CLAUDE.local.md, is for personal project-specific preferences, and should be added to .gitignore. | memory.md > Choose where to put CLAUDE.md files |
| CLAUDE.local.md is documented as a current scope with no deprecation notice on the memory page. | memory.md > Choose where to put CLAUDE.md files |
| The scopes are listed in load order from broadest to most specific: managed policy, user, project, then local. | memory.md > Choose where to put CLAUDE.md files |
| Managed CLAUDE.md loads before user and project CLAUDE.md. | memory.md > Deploy organization-wide CLAUDE.md > Precedence |
| A managed CLAUDE.md applies to all users on a machine and developers cannot exclude it with claudeMdExcludes. | memory.md > Deploy organization-wide CLAUDE.md |
| A managed CLAUDE.md can be placed directly in managed settings under the claudeMd key, which is honored only in managed and policy settings. | memory.md > Deploy organization-wide CLAUDE.md |
| User-level rules in ~/.claude/rules/ load before project rules, and neither set overrides the other. | memory.md > User-level rules |
| Claude Code reads AGENTS.md only when no CLAUDE.md, .claude/CLAUDE.md, or CLAUDE.local.md exists in the working directory or above it. | memory.md > AGENTS.md > When Claude Code reads AGENTS.md |
| The Project instructions setting in /config chooses which instruction files load, with the default claude-md-or-agents-md. | memory.md > AGENTS.md > Choose which instruction files load |

## 3. Imports

| Fact | Source |
| :- | :- |
| CLAUDE.md can import files with the @path/to/import syntax, and imported files are expanded and loaded into context alongside the CLAUDE.md that references them. | memory.md > Import additional files |
| Both relative and absolute import paths are allowed, and relative paths resolve against the file containing the import, not the working directory. | memory.md > Import additional files |
| Imported files can recursively import other files, with a maximum depth of four hops. | memory.md > Import additional files |
| To import a path containing spaces, put a backslash before each space; a path wrapped in quotes is not imported at all. | memory.md > Import additional files |
| Import parsing skips Markdown code spans and fenced code blocks, so writing `@README` in backticks keeps the text literal. | memory.md > Import additional files |
| A home-directory import such as @~/.claude/my-project-instructions.md can share personal instructions across git worktrees. | memory.md > Import additional files |
| An import is external when its path resolves outside the working directory, and the first time Claude Code meets external imports in a project it shows an approval dialog listing the files. | memory.md > Import additional files (warning block) |
| If you decline the external-import approval, the imports stay disabled and the dialog does not appear again. | memory.md > Import additional files (warning block) |
| Imports from user-scope files such as ~/.claude/CLAUDE.md and ~/.claude/rules/ load without the approval dialog, except in Cowork sessions on desktop. | memory.md > Import additional files (warning block) |
| Imports do not reduce context cost, because imported files load together with the CLAUDE.md that imports them. | memory.md > Write effective instructions |

## 4. Rules files (.claude/rules/)

| Fact | Source |
| :- | :- |
| Rules live as markdown files in the project's .claude/rules/ directory, and all .md files there are discovered recursively, including in subdirectories. | memory.md > Organize rules with .claude/rules/ > Set up rules |
| Rules without paths frontmatter load at launch with the same priority as .claude/CLAUDE.md. | memory.md > Set up rules |
| A path-scoped rule uses YAML frontmatter with a paths field holding glob patterns, such as "src/api/**/*.ts". | memory.md > Path-specific rules |
| A path-scoped rule loads when Claude uses the Read, Write, or Edit tool on a matching file, or views a matching file with a single-file Bash read such as cat or head. | memory.md > Path-specific rules |
| Path patterns are relative to the rule's base directory: for project rules, the directory containing the .claude folder; for user-level rules, the session's primary working directory. | memory.md > Path-specific rules |
| Glob examples on the memory page are **/*.ts, src/**/*, *.md (anywhere), /*.md (base directory only), and src/components/*.tsx (not subfolders). | memory.md > Path-specific rules |
| Brace expansion is allowed in paths, and a rule's whole paths list shares a budget of 1,000 expanded patterns and 4 MiB. | memory.md > Path-specific rules |
| paths is the only field Claude Code reads from a rule, and any other frontmatter field is ignored without an error. | memory.md > Rule frontmatter reference |
| If a rule's frontmatter YAML does not parse, Claude Code loads the rule as if it had no paths, and claude --debug shows the parse error. | memory.md > Rule frontmatter reference |
| Personal rules in ~/.claude/rules/ apply to every project on your machine. | memory.md > User-level rules |
| A symlink in .claude/rules/ whose target is outside the working directory is treated like an external import and needs approval before its rules load. | memory.md > Share rules across projects with symlinks |
| The memory page says skills are for task-specific instructions that do not need to be in context all the time, and that rules load into context every session or when matching files are opened. | memory.md > Organize rules with .claude/rules/ (note) |
| Project rules are skipped if project is excluded from --setting-sources. | memory.md > Set up rules |

## 5. Auto memory

| Fact | Source |
| :- | :- |
| Auto memory lets Claude save notes for itself as it works, recorded by a type field of user, feedback, project, or reference. | memory.md > Auto memory |
| Claude skips anything it can derive from the codebase or that your CLAUDE.md files already say. | memory.md > Auto memory |
| Auto memory is on by default in local sessions. | memory.md > Enable or disable auto memory |
| To toggle auto memory, open /memory in a session and use the auto memory toggle, which saves autoMemoryEnabled to ~/.claude/settings.json. | memory.md > Enable or disable auto memory |
| To turn auto memory off for one project, set "autoMemoryEnabled": false in that project's settings. | memory.md > Enable or disable auto memory |
| Setting CLAUDE_CODE_DISABLE_AUTO_MEMORY=1 disables auto memory; setting it to 0 forces auto memory on even under --bare or autoMemoryEnabled false. | env-vars.md > CLAUDE_CODE_DISABLE_AUTO_MEMORY |
| Each project's auto memory lives at ~/.claude/projects/<project>/memory/, where the project path is derived from the git repository so worktrees and subdirectories share one directory. | memory.md > Storage location |
| Outside a git repository the project root is used for the auto memory project path. | memory.md > Storage location |
| The memory directory contains a MEMORY.md index with one line per memory, plus topic files such as user_role.md. | memory.md > Storage location |
| autoMemoryDirectory in any settings scope sets a custom location, which must be an absolute path or start with ~/. | memory.md > Storage location |
| Auto memory is machine-local and is not shared across machines or cloud environments. | memory.md > Storage location |
| While auto memory is on, the first 200 lines or 25KB of MEMORY.md, whichever comes first, load at session start. | memory.md > How it works |
| When MEMORY.md is over the read limit, the write still succeeds but Claude Code returns an error telling Claude to rewrite the index, because everything past the limit is dropped on the next load. | memory.md > How it works |
| The 200-line and 25KB limit applies only to MEMORY.md; a CLAUDE.md that loads at launch is loaded whole if it is 4 MiB or smaller. | memory.md > How it works (note) |
| Topic files are not loaded at startup and Claude reads them on demand with its standard file tools. | memory.md > How it works |
| The main conversation's auto memory is not loaded into subagents, except in a fork. | memory.md > How it works |
| Asking Claude to "remember" something saves it to auto memory, while asking Claude to add something to CLAUDE.md, or editing it through /memory, writes to CLAUDE.md. | memory.md > View and edit with /memory |
| Background sessions, and sessions started by another Claude Code session such as one run through Claude's Bash tool, cannot turn auto memory back on. | memory.md > Enable or disable auto memory |

## 6. /init

| Fact | Source |
| :- | :- |
| The /init command is documented as "Initialize project with a CLAUDE.md guide." | commands.md > All commands |
| /init makes Claude analyze the codebase and create a file with build commands, test instructions, and project conventions it discovers. | memory.md > Set up a project CLAUDE.md (tip) |
| If a CLAUDE.md already exists, /init suggests improvements rather than overwriting it. | memory.md > Set up a project CLAUDE.md (tip) |
| Setting CLAUDE_CODE_NEW_INIT=1 before running /init gives an interactive flow that asks which artifacts to set up: CLAUDE.md files, skills, and hooks. | memory.md > Set up a project CLAUDE.md (tip); commands.md > All commands |
| In the interactive flow, /init explores the codebase with a subagent, fills gaps with follow-up questions, and presents a reviewable proposal before writing any files. | memory.md > Set up a project CLAUDE.md (tip) |
| The variable can be set in the shell or in the env block of a settings file, and it only changes how /init runs, so it can stay set. | memory.md > Set up a project CLAUDE.md (tip) |
| /init reads Cursor rules, Copilot rules, and with CLAUDE_CODE_NEW_INIT=1 also AGENTS.md and other tools' rules, and folds the relevant parts into the generated CLAUDE.md. | memory.md > Migrate instructions from other tools |
| If /init finds OpenAI Codex or Google Gemini CLI configuration, it offers to carry it over with /import. | commands.md > All commands |
| The best-practices page says /init generates a starting version and that "From there the work is mostly removing lines." | best-practices.md > Keep CLAUDE.md short |

## 7. What to put in CLAUDE.md, length, emphasis, and upkeep

| Fact | Source |
| :- | :- |
| The docs say to treat CLAUDE.md as "the place you write down what you'd otherwise re-explain." | memory.md > When to add to CLAUDE.md |
| The memory page lists adding to CLAUDE.md when Claude makes the same mistake a second time, when a code review catches something Claude should have known, when you type the same correction again, and when a new teammate would need the same context. | memory.md > When to add to CLAUDE.md |
| The memory page says to keep facts Claude should hold in every session, such as build commands, conventions, project layout, and always-do-X rules. | memory.md > When to add to CLAUDE.md |
| A multi-step procedure, or an entry that matters for only one part of the codebase, should move to a skill or a path-scoped rule. | memory.md > When to add to CLAUDE.md |
| The best-practices page says CLAUDE.md "works best when it only holds what Claude couldn't work out from the code itself." | best-practices.md > Keep CLAUDE.md short |
| The best-practices page lists what belongs: the exact test, typecheck, and lint commands; places where the code is misleading; decisions not in the repo; and anything you have had to correct twice. | best-practices.md > Keep CLAUDE.md short |
| The best-practices page says to "Describe your architecture and file layout in CLAUDE.md" is outdated advice because "Claude reads the repo itself. Only write down what isn't in there." | best-practices.md > What you can stop doing (old-advice table) |
| The memory page says to write concrete, verifiable instructions, for example "Use 2-space indentation" instead of "Format code properly." | memory.md > Write effective instructions |
| The memory page says to target under 200 lines per CLAUDE.md file, because longer files consume more context and reduce adherence. | memory.md > Write effective instructions > Size |
| The best-practices page says the memory guide "recommends staying under 200" lines. | best-practices.md > Keep CLAUDE.md short |
| The memory page says to group related instructions under markdown headers and bullets. | memory.md > Write effective instructions > Structure |
| Conflicting instructions across CLAUDE.md files may be resolved arbitrarily, so review them periodically to remove outdated or conflicting instructions. | memory.md > Write effective instructions > Consistency |
| Running /doctor prompt-audit checks instruction files for outdated content, missing files or commands, and contradictions, and changes nothing until you ask Claude to apply the edits. | memory.md > Audit your instruction files |
| The best-practices page says that adding IMPORTANT to a line probably will not fix it, and that a line still ignored means the file is too long or the rule belongs in a hook. | best-practices.md > Keep CLAUDE.md short (note) |
| The best-practices old-advice table says "Add IMPORTANT or ALL CAPS to instructions Claude keeps missing" is outdated because "Current ones follow a plainly worded line, and piling on emphasis mostly makes Claude over-apply the rule." | best-practices.md > What you can stop doing (old-advice table) |
| The best-practices page says that if a rule must happen every time, it should be a hook, a deny rule, or a managed setting, because CLAUDE.md is for guidelines. | best-practices.md > Enforce the rules that can't have exceptions |
| The memory page says CLAUDE.md files over 200 lines consume more context and may reduce adherence, and that Claude Code shows a startup warning and a /status warning when an instruction file is over the recommended length. | memory.md > My CLAUDE.md is too large |
| The memory page says /doctor proposes trims for a checked-in CLAUDE.md, cutting content Claude can derive from the codebase and keeping pitfalls, rationale, and conventions. | memory.md > My CLAUDE.md is too large |
| A subdirectory CLAUDE.md or on-demand rules file over its per-file limit gets only its start loaded, with 40,000 characters as the limit for a 200K context window. | memory.md > Claude ignores the end of my subdirectory CLAUDE.md |

## 8. Seeing what is loaded

| Fact | Source |
| :- | :- |
| /context is documented as "Visualize current context usage as a colored grid" and shows suggestions for "memory bloat." | commands.md > All commands |
| /context all expands the per-item breakdown, and in fullscreen mode /context alone collapses it. | commands.md > All commands; memory.md > Set up a project CLAUDE.md |
| To confirm a project CLAUDE.md loaded, run /context all in a session and check the list under Memory files. | memory.md > Set up a project CLAUDE.md |
| The /memory command is documented as "Edit CLAUDE.md files, enable or disable auto memory, and view auto memory entries." | commands.md > All commands |
| The /memory list shows CLAUDE.md, CLAUDE.local.md, and other memory locations across user and project scopes, including files that do not exist yet, and selecting one that does not exist creates it. | memory.md > View and edit with /memory |
| The InstructionsLoaded hook can log which CLAUDE.md and rules files load, when, and why. | memory.md > Claude isn't following my CLAUDE.md (tip) |
| Running claude --debug shows the parse error when a rule's frontmatter does not parse. | memory.md > Rule frontmatter reference |
| The /status command shows warnings for oversized instruction files. | memory.md > My CLAUDE.md is too large |
| The includeGitInstructions setting removes the built-in commit and PR instructions from context, which may conflict with CLAUDE.md git rules. | memory.md > Claude isn't following my CLAUDE.md; settings-reference.md (index) |

## 9. Additional directories (--add-dir, /add-dir)

| Fact | Source |
| :- | :- |
| The --add-dir flag gives Claude access to additional directories outside the main working directory, and by default CLAUDE.md files from those directories are not loaded. | memory.md > Load from additional directories |
| Setting CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD=1 loads memory files from --add-dir directories, namely CLAUDE.md, .claude/CLAUDE.md, .claude/rules/*.md, and CLAUDE.local.md. | memory.md > Load from additional directories; env-vars.md > CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD |
| The example command is CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD=1 claude --add-dir ../shared-config. | memory.md > Load from additional directories |
| With the variable set, path-scoped rules in an additional directory are not loaded. | memory.md > Load from additional directories |
| To keep the variable on for every session, add it to the env block of ~/.claude/settings.json. | memory.md > Load from additional directories |
| CLAUDE.local.md from an additional directory is skipped if local is excluded from --setting-sources. | memory.md > Load from additional directories |
| Most .claude/ configuration is not discovered from directories added with --add-dir or /add-dir. | cli-reference.md > CLI flags (--add-dir); commands.md > All commands (/add-dir) |
| The --add-dir flag grants file access and does not discover most .claude/ configuration, and persisting directories across sessions uses permissions.additionalDirectories. | cli-reference.md > CLI flags (--add-dir) |
| An AGENTS.md in an added directory does not load when the variable is set, because only CLAUDE.md files load from there. | memory.md > AGENTS.md > Where AGENTS.md differs from CLAUDE.md |

## 10. Excluding CLAUDE.md files

| Fact | Source |
| :- | :- |
| The claudeMdExcludes setting skips specific CLAUDE.md files by path or glob, and its settings-index description is "Skip specific CLAUDE.md files when memory loads." | memory.md > Exclude specific CLAUDE.md files; settings-reference.md (index) |
| Patterns for claudeMdExcludes are matched against absolute file paths using glob syntax. | memory.md > Exclude specific CLAUDE.md files |
| The docs example puts claudeMdExcludes in .claude/settings.local.json so the exclusion stays local, listing "**/monorepo/CLAUDE.md" and a rules directory path. | memory.md > Exclude specific CLAUDE.md files |
| claudeMdExcludes can be set at user, project, local, or managed policy scope, and arrays merge across layers. | memory.md > Exclude specific CLAUDE.md files |
| A managed CLAUDE.md cannot be excluded with claudeMdExcludes. | memory.md > Exclude specific CLAUDE.md files |
| For a rules file reached through a symlink, a pattern matching either the .claude/rules/ path or the link target excludes it, and before v2.1.239 only the link-target pattern worked. | memory.md > Exclude specific CLAUDE.md files |
| The CLAUDE_CODE_DISABLE_CLAUDE_MDS=1 variable prevents loading any CLAUDE.md memory files, including user, project, and auto memory files. | env-vars.md > CLAUDE_CODE_DISABLE_CLAUDE_MDS (seen in a summarized fetch; re-check the wording) |
| The --bare flag skips auto-discovery of CLAUDE.md and auto memory. | cli-reference.md > CLI flags (--bare) |
| The --safe-mode flag starts with CLAUDE.md, skills, hooks, and auto memory disabled, while authentication, model selection, built-in tools, and permissions still work. | cli-reference.md > CLI flags (--safe-mode) |

## UNVERIFIED (kept out of the lesson)

| Item | Why it is unverified |
| :- | :- |
| The # shortcut for adding a note to memory | Not documented. The memory, commands, best-practices, and interactive-mode pages do not describe it; interactive-mode lists the prefixes /, !, and @ only, and # appears only as comment markup for the Ctrl+G external editor. Teach /memory or "add this to CLAUDE.md" instead. |
| Whether both ./CLAUDE.md and ./.claude/CLAUDE.md load when both exist | The docs say the project file "can be stored in either" location and do not say what happens when both exist. |
| Which location /init writes its generated CLAUDE.md to | The docs do not state the default output path. |
| Whether the default /init asks questions before writing | The docs describe only the CLAUDE_CODE_NEW_INIT=1 flow as asking follow-up questions. |
| Whether CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD applies to directories added mid-session with /add-dir | The docs describe the variable only alongside the --add-dir launch flag. |
| Whether CLAUDE_CODE_NEW_INIT appears in the environment-variable reference | The memory and commands pages document it; I could not read the full env-vars reference because the fetch was truncated. |
| Whether a CLAUDE.md loads when Claude only lists a directory (for example with ls) | The docs trigger on Read, Write, Edit, or a single-file Bash read; directory listing is not addressed. |
| Whether auto memory is on by default in non-interactive (-p) or SDK sessions | The docs say on by default "in local sessions" and describe self-hosted environments; -p is not addressed. |
| Whether the settings-reference entries for claudeMdExcludes, autoMemoryEnabled, and autoMemoryDirectory contain more detail than the index line | The settings-reference fetch returned only the index; the full entries were truncated. The detail above comes from memory.md. |

## Version-sensitive (flag in the lesson)

| Item | Version note |
| :- | :- |
| Reading AGENTS.md directly | Needs Claude Code v2.1.277 or later. Before v2.1.281, some sessions (Amazon Bedrock, telemetry disabled) read CLAUDE.md files only. The installed 2.1.333 is past all of these. |
| /doctor prompt-audit | Requires v2.1.283 or later. |
| Per-file size limit for subdirectory and on-demand rules files | Applies from v2.1.309; before that the limit did not apply to on-demand files. |
| Project rules when project is excluded via --setting-sources | Before v2.1.211, on-demand rules (path-scoped and nested) loaded even when project was excluded. |
| claudeMdExcludes symlink matching | Before v2.1.239, only a pattern matching the link target excluded the file. |
| /memory and /context listing a directly-read AGENTS.md | Before v2.1.280, neither listed it. |
| CLAUDE_CODE_PROJECT_DIR_NAME | Requires v2.1.234 or later, and works beside CLAUDE_CONFIG_DIR. |
| CLAUDE_CODE_NEW_INIT | No minimum version is stated on the pages read. |
| Context sizes for the per-file limit | 40,000 characters for a 200K window; 200,000 characters on Opus 4.6 and Sonnet 4.6 and 150,000 on later models for a 1M window. Model names change, so quote the page's wording. |
| Auto memory limit wording | The 200-line / 25KB limit and the 4 MiB CLAUDE.md limit are current-page statements; re-check if the course pins an older release. |
| Claude Code 2.1.333 check | 2.1.333 is at or above every minimum version listed above, so no version-gated item is unavailable on the installed build. |
