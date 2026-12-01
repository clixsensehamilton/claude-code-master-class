# Module 10 sources

Verified against the official docs on 2026-12-02 for Claude Code 2.1.333.
Base URL: https://code.claude.com/docs/en/

Pages named in the brief that do not exist under that name: `discover-plugins` (its content is in `plugins/install`, Discover tab) and `plugin-marketplaces` (fetched content is "Create a marketplace"; the marketplace fields are in `plugins/marketplace-reference`). `plugins-reference` returned the "Plugin manifest reference" page (`plugins/manifest-reference`). Those URLs are cited below by the page content they returned.

## 1. What a plugin is

| Fact | Source |
| :- | :- |
| A plugin is a directory of skills, agents, hooks, MCP servers, or other components that Claude Code installs and loads as one unit. Most plugins come from a marketplace. | https://code.claude.com/docs/en/plugins |
| The overview lists four core components: Skills, Agents, Hooks, MCP servers. A hooks module (JavaScript, "mods") is also listed. | https://code.claude.com/docs/en/plugins |
| The components page lists the component types a plugin can hold: skills, commands, agents, hooks, MCP servers, LSP servers, output styles, color themes, workflows, monitors, `bin/` executables, and channels. | https://code.claude.com/docs/en/plugins/components |
| Use a plugin when you want several skills, subagents, hooks, or MCP servers packaged as one unit. Install one to get a setup someone else built; make one to share your own setup, install it in many projects, or publish versioned releases. | https://code.claude.com/docs/en/plugins |
| Skills, subagents, hooks, and MCP servers all work without a plugin. A skill saved in `~/.claude/skills/` is available in every project on the machine. | https://code.claude.com/docs/en/plugins |
| Keep standalone setup while it serves one project or only you. Make a plugin when you want to share it with others, install it in several projects, or publish versioned releases. | https://code.claude.com/docs/en/plugins/create |
| An enabled plugin is part of every session. For each skill, agent, and command Claude can invoke on its own, the name and description are in context on every turn. Full text loads only when used. | https://code.claude.com/docs/en/plugins |
| MCP servers a plugin defines run alongside each session where it is enabled, and its hooks fire at their events. | https://code.claude.com/docs/en/plugins |
| What a plugin runs, it runs as you (your user's permissions). | https://code.claude.com/docs/en/plugins |
| A marketplace is a repository or directory with `.claude-plugin/marketplace.json` that lists plugins and where to fetch each one. It is a catalog, not a hosted store. | https://code.claude.com/docs/en/plugins |
| Claude Marketplace (claude.com/marketplace) is a website for browsing; it is not a marketplace you add with `/plugin marketplace add`. | https://code.claude.com/docs/en/plugins |
| Claude Code adds Anthropic's official marketplace the first time you start an interactive terminal session, unless a managed policy blocks it. It does not add the community marketplace on its own. | https://code.claude.com/docs/en/plugins |
| VS Code and JetBrains integrations are not Claude Code plugins. | https://code.claude.com/docs/en/plugins |
| The same plugin format also installs on claude.ai and in Cowork, where a different set of components loads. | https://code.claude.com/docs/en/plugins |
| A `.claude/` skill, agent, or hook is used in one project; a plugin is installed and loaded as one unit with its own versioned directory. | https://code.claude.com/docs/en/plugins/create |
| When you move standalone skills, agents, hooks, and MCP config into a plugin, files go under the plugin root (`skills/`, `agents/`, `hooks/hooks.json`, `.mcp.json`) and names gain the plugin prefix. | https://code.claude.com/docs/en/plugins/create |
| Plugin commands are loaded from a `commands/` directory and are the older form; the docs say to prefer `skills/` for new plugins. | https://code.claude.com/docs/en/plugins/manifest-reference |
| A plugin-root `CLAUDE.md` is not loaded as context; put instructions that must load into a skill. | https://code.claude.com/docs/en/plugins/manifest-reference |

## 2. Plugin structure (manifest, fields, layout, variables)

| Fact | Source |
| :- | :- |
| The manifest is `plugin.json` in the plugin's `.claude-plugin/` directory. It is optional. | https://code.claude.com/docs/en/plugins/manifest-reference |
| Without a manifest, Claude Code loads components from the standard layout. The plugin name then comes from the marketplace entry, or from the directory name when loaded with `--plugin-dir`. | https://code.claude.com/docs/en/plugins/manifest-reference |
| Save the manifest at `.claude-plugin/plugin.json`. Every other plugin file goes at the plugin root, not inside `.claude-plugin/`. | https://code.claude.com/docs/en/plugins/manifest-reference |
| `name` is the only required manifest key. It is a kebab-case identifier and every component is namespaced under it. | https://code.claude.com/docs/en/plugins/manifest-reference |
| `name` must be non-empty, with no spaces, `@`, `:`, path separators, control characters, or bidirectional-formatting characters. | https://code.claude.com/docs/en/plugins/manifest-reference |
| Names starting with `claude-`, `anthropic-`, `anthropics-`, or `cc-plugin-` are an error; so are `claude`, `anthropic`, `anthropics`, `claude-code`, `claude-mods`. `claude plugin init` refuses such names. | https://code.claude.com/docs/en/plugins/manifest-reference |
| `version` is a version string, not checked against semver. Setting it pins the plugin to that version until you change it. | https://code.claude.com/docs/en/plugins/manifest-reference |
| Other optional top-level keys include `displayName`, `description`, `author` (object; `name` required inside it), `homepage`, `repository`, `license`, `keywords`, `metadata`, `defaultEnabled`, `dependencies`, `userConfig`, `channels`, `skills`, `commands`, `agents`, `hooks`, `mcpServers`, `lspServers`, `outputStyles`, `workflows`, and `experimental`. | https://code.claude.com/docs/en/plugins/manifest-reference |
| `defaultEnabled` defaults to `true`; a user's `enabledPlugins` entry, once written, persists across plugin updates. | https://code.claude.com/docs/en/plugins/manifest-reference |
| Every component path in the manifest is relative to the plugin root and must start with `./`. Paths must resolve inside the plugin root and must exist. | https://code.claude.com/docs/en/plugins/manifest-reference |
| `commands`, `agents`, `outputStyles`, `workflows`, `experimental.themes`, and `experimental.monitors` replace their default folder scan when set. `skills` adds to the default `skills/` scan. `hooks`, `mcpServers`, and `lspServers` merge with their default file. | https://code.claude.com/docs/en/plugins/manifest-reference |
| `claude plugin validate <path>` is the authoritative manifest check; `--strict` turns warnings into failures for CI. | https://code.claude.com/docs/en/plugins/manifest-reference |
| The docs' standard layout: manifest `.claude-plugin/plugin.json` (optional); skills `skills/` (one `<name>/SKILL.md` per skill); commands `commands/`; agents `agents/`; hooks `hooks/hooks.json`; MCP `.mcp.json`; LSP `.lsp.json`; output styles `output-styles/`; workflows `workflows/`; themes `themes/`; monitors `monitors/monitors.json`; executables `bin/`. | https://code.claude.com/docs/en/plugins/manifest-reference |
| The `bin/` directory is put on the Bash tool's `PATH` while the plugin is enabled. | https://code.claude.com/docs/en/plugins/manifest-reference |
| A plugin skill is a directory under `skills/` containing `SKILL.md`. Supporting files may sit beside it. | https://code.claude.com/docs/en/plugins/components |
| Hooks in `hooks/hooks.json` use a top-level `"hooks"` key whose value has the same shape as `hooks` in a settings file. A file with only the event map, without that wrapper, fails to load when named in the manifest. | https://code.claude.com/docs/en/plugins/manifest-reference |
| `${CLAUDE_PLUGIN_ROOT}` resolves to the absolute path of the plugin's installed version. It changes when the plugin updates, so do not write state there. | https://code.claude.com/docs/en/plugins/manifest-reference |
| `${CLAUDE_PLUGIN_DATA}` resolves to `~/.claude/plugins/data/<id>/`, is created on first reference, and is kept across plugin updates. Use it for `node_modules`, generated code, and caches. | https://code.claude.com/docs/en/plugins/manifest-reference |
| `${CLAUDE_PROJECT_DIR}` resolves to the project root. | https://code.claude.com/docs/en/plugins/manifest-reference |
| `${CLAUDE_PLUGIN_ROOT}` is substituted in hook commands, monitor commands, MCP stdio server `command`/`args`/`env`, LSP server fields, and skill, command, and agent Markdown bodies. | https://code.claude.com/docs/en/plugins/manifest-reference |
| The variables are not in the environment of commands Claude runs through the Bash tool. In skill, command, or agent content, write the `${...}` reference in the Markdown body; Claude Code substitutes it when loading the content. | https://code.claude.com/docs/en/plugins/manifest-reference |
| In a shell-form hook command, wrap `${CLAUDE_PLUGIN_ROOT}` in double quotes so a path with spaces stays one word; exec form (`args`) needs no quoting. | https://code.claude.com/docs/en/plugins/manifest-reference |
| Hook processes receive `CLAUDE_PLUGIN_ROOT`, `CLAUDE_PLUGIN_DATA`, `CLAUDE_PROJECT_DIR`, and `CLAUDE_PLUGIN_OPTION_<KEY>` for each `userConfig` value. | https://code.claude.com/docs/en/plugins/manifest-reference |
| `${user_config.KEY}` substitutes saved `userConfig` values in MCP and LSP config, exec-form hook `args`, and skill and agent content. Sensitive values are not substituted into skill or agent content. | https://code.claude.com/docs/en/plugins/manifest-reference |
| `userConfig` option `type` is one of `string`, `number`, `boolean`, `directory`, `file`. `sensitive: true` masks input and stores the value in secure storage. | https://code.claude.com/docs/en/plugins/manifest-reference |
| A minimal `.mcp.json` declares servers under `mcpServers`; the docs' example uses `${CLAUDE_PLUGIN_ROOT}/server.js` as an argument. | https://code.claude.com/docs/en/plugins/components |
| An LSP server is declared in `.lsp.json`, mapping server name directly to config with `command` and `extensionToLanguage`. | https://code.claude.com/docs/en/plugins/components |
| Plugin monitors are declared in `monitors/monitors.json` and run as background shell commands for the session. | https://code.claude.com/docs/en/plugins/components |
| `engines` (`"claude-code": ">=..."`) requires Claude Code v2.1.323 or later. | https://code.claude.com/docs/en/plugins/manifest-reference |
| A `network` manifest key listing hosts requires Claude Code v2.1.328 or later. | https://code.claude.com/docs/en/plugins/manifest-reference |

## 3. Namespacing

| Fact | Source |
| :- | :- |
| A plugin skill is invoked as `/<plugin>:<directory>`. `skills/review/SKILL.md` in `my-plugin` is `/my-plugin:review`. | https://code.claude.com/docs/en/plugins/components |
| If the skill's frontmatter sets `name`, it replaces the last segment; the plugin prefix stays (`name: fancy` gives `/my-plugin:fancy`). | https://code.claude.com/docs/en/plugins/components |
| Plugin skills appear as `/plugin-name:skill-name` wherever the plugin is enabled. The bare `/fancy` also invokes the skill unless another command already uses that name. | https://code.claude.com/docs/en/skills |
| A plugin-root `SKILL.md` with no `skills/` directory and no `skills` key loads as one skill; set `name` in its frontmatter. | https://code.claude.com/docs/en/plugins/components |
| A command at `commands/<file>.md` is `/<plugin>:<file>`. A subdirectory adds a segment: `commands/db/migrate.md` is `/my-plugin:db:migrate`. | https://code.claude.com/docs/en/plugins/components |
| The manifest `commands` object key sets the command name after the plugin prefix: `"about"` in `deploy-tools` runs as `/deploy-tools:about`. | https://code.claude.com/docs/en/plugins/manifest-reference |
| A subagent is named `<plugin>:<name>` (name from frontmatter `name`, else the file name). It is invoked with `@agent-<plugin>:<name>`. | https://code.claude.com/docs/en/plugins/components |
| Agents in subfolders are joined with colons: `agents/review/security.md` in `my-plugin` loads as `my-plugin:review:security`. | https://code.claude.com/docs/en/plugins/components |
| A plugin MCP server is named `plugin:<plugin>:<server>` in `/mcp`. Its tools are named `mcp__plugin_<plugin>_<server>__<tool>`, which is the form used in permission rules and hook matchers. | https://code.claude.com/docs/en/plugins/components |
| A plugin output style appears in `/output-style` as `<plugin>:<name>`. | https://code.claude.com/docs/en/plugins/components |
| Two enabled plugins with the same manifest name conflict; order decides which loads. A `--plugin-dir` plugin replaces an installed marketplace plugin with the same manifest name. | https://code.claude.com/docs/en/plugins/loading |
| Hooks have no plugin prefix, so a hook in both a settings file and `hooks/hooks.json` runs twice. | https://code.claude.com/docs/en/plugins/create |

## 4. Developing locally, reloading, testing, validation

| Fact | Source |
| :- | :- |
| Load a plugin for one session with `claude --plugin-dir ./my-first-plugin`. The flag takes a directory or a `.zip` archive, and can be repeated. | https://code.claude.com/docs/en/plugins/create |
| `--plugin-dir` can point at a folder of plugins (each immediate subfolder with `.claude-plugin/plugin.json` loads). Requires Claude Code v2.1.265 or later. | https://code.claude.com/docs/en/plugins/create |
| `--plugin-url <url>` fetches a plugin `.zip` at startup for one session. | https://code.claude.com/docs/en/plugins/cli-reference |
| `CLAUDE_CODE_PLUGIN_DIRS` lists absolute plugin paths to load like `--plugin-dir`. Requires Claude Code v2.1.280 or later. | https://code.claude.com/docs/en/plugins/create |
| `/reload-plugins` reloads every active plugin and prints one `Reloaded:` summary line. Run it after edits on disk. | https://code.claude.com/docs/en/plugins/cli-reference |
| `/reload-plugins --force` applies a reload that would otherwise be held because it invalidates the prompt cache. | https://code.claude.com/docs/en/plugins/cli-reference |
| To check a change: run `claude plugin validate <path>`, then `/reload-plugins`, then check the `/plugin` Installed and Errors tabs, then `claude plugin list`. | https://code.claude.com/docs/en/plugins/create |
| `claude plugin validate <path>` checks the manifest and the frontmatter of every skill, agent, and command file. Exit `0` on `Validation passed`. `--strict` treats warnings as errors. | https://code.claude.com/docs/en/plugins/create |
| `claude plugin validate` exit codes: `0` passed (or passed with warnings), `1` validation failed (an error, or a warning under `--strict`), `2` unexpected error in the validator. `--json` is available (v2.1.259+). | https://code.claude.com/docs/en/plugins/cli-reference |
| `/plugin validate <path>` in a session prints the same report as `claude plugin validate`, inline. | https://code.claude.com/docs/en/plugins/cli-reference |
| `validate` checks each MCP server entry in `.mcp.json`, and reports an entry Claude Code would drop as an error (requires v2.1.281 or later). | https://code.claude.com/docs/en/plugins/manifest-reference |
| `claude plugin details <name>` prints the `Component inventory` of a loaded or installed plugin. | https://code.claude.com/docs/en/plugins/security |
| `claude plugin list` lists installed plugins with Version, Scope, and Status. Passing `--plugin-dir` before `plugin list` shows session-only plugins too. | https://code.claude.com/docs/en/plugins/install |
| A plugin whose files change is picked up at the next session start or `/reload-plugins` for a relative-path plugin in a marketplace added from a local path; no version bump is needed for that source. | https://code.claude.com/docs/en/plugins/create-marketplace |
| `claude plugin test [directory]` runs the tests for a mod (a plugin whose code registers event handlers). It needs no session, sign-in, or network. It is not the plugin behavior eval. | https://code.claude.com/docs/en/plugins/cli-reference |
| `claude plugin eval [target]` runs each eval case as a fresh isolated non-interactive session with only the plugin loaded, several times, and scores it. Its docs page is "Test plugins with evals". | https://code.claude.com/docs/en/plugin-evals |
| `claude plugin eval` requires Claude Code v2.1.269 or later and Git 2.31 or later (if git is installed). | https://code.claude.com/docs/en/plugin-evals |
| `claude plugin eval init` opens an interactive authoring interview in a terminal. `claude plugin eval init --bare <name>` writes a blank single-case template (needed in CI). | https://code.claude.com/docs/en/plugins/cli-reference |
| An eval suite lives in `evals/` inside the plugin by default. Each case is a subdirectory with `prompt.md` and `graders/*.md`, and optionally `case.yaml`. A case needs at least one grader. | https://code.claude.com/docs/en/plugin-evals |
| `--eval-dir` (or the manifest key `experimental.evals`) changes the eval directory. | https://code.claude.com/docs/en/plugin-evals |
| Defaults: `runs` is 3 per case per arm; `--threshold` is 1.0; `--max-cost-usd` has no limit by default. | https://code.claude.com/docs/en/plugins/cli-reference |
| `claude plugin eval` exit codes: `0` suite passed; `1` a failing case, load error, untrusted directory, or API-error run; `2` partial run (cost ceiling or rejected credential); `130` interrupted; `143` terminated. | https://code.claude.com/docs/en/plugins/cli-reference |
| Each run writes `results/<timestamp>/aggregate-result.json` and `report.html` in the eval directory. The JSON has `schemaVersion: 1`. | https://code.claude.com/docs/en/plugin-evals |
| The no-plugin baseline runs the same cases with no plugin loaded; the difference is `Δ` (with-arm score minus without-arm score). | https://code.claude.com/docs/en/plugin-evals |
| Read-only tools are pre-approved in an eval. Other tools, such as Bash, need `--allow-tools` grants, and a Bash grant runs every command under the OS-level sandbox. | https://code.claude.com/docs/en/plugin-evals |
| Eval runs do not load your user settings, hooks, CLAUDE.md, MCP servers, other plugins, or project `.claude/` directory. | https://code.claude.com/docs/en/plugin-evals |
| Pointing `claude plugin eval` at a plugin is the same trust decision as `claude --plugin-dir`. An untrusted directory is refused without a terminal unless `--trust-plugin` is passed. | https://code.claude.com/docs/en/plugin-evals |
| An eval exit message "plugin eval is currently in early access" means an old build: run `claude update`. "plugin eval is currently unavailable" means a server-side switch is off; nothing local turns it back on. | https://code.claude.com/docs/en/plugin-evals |
| `/skill-doctor` reports each skill's context cost and usage, flags skills never invoked, and lists plugins not used recently. Interactively it opens the `/plugin` Stats tab; with `-p` it prints as text. Requires Claude Code v2.1.252 or later. | https://code.claude.com/docs/en/skills |
| `/plugin stats` opens the Stats tab where `/skill-doctor` is available. | https://code.claude.com/docs/en/plugins/cli-reference |
| The skill frontmatter field `description` is recommended; the combined `description` and `when_to_use` text is truncated at 1,536 characters in the listing. | https://code.claude.com/docs/en/skills |

## 5. Installing and managing

| Fact | Source |
| :- | :- |
| `/plugin` opens the plugin manager; with no arguments it opens on the Discover tab, which lists plugins from your marketplaces. Type to search; press Enter to open details. | https://code.claude.com/docs/en/plugins/install |
| In a session, `/plugin install commit-commands@claude-plugins-official` opens the plugin's details so you can choose a scope; it does not install right away. | https://code.claude.com/docs/en/plugins/install |
| The shell form is `claude plugin install <plugin>@<marketplace>`. The default scope is user; `--scope project` or `--scope local` changes it. | https://code.claude.com/docs/en/plugins/install |
| `claude plugin install <name> --marketplace <source>` adds an unregistered marketplace and installs in one command. Shell form requires v2.1.292 or later; session form requires v2.1.275 or later. | https://code.claude.com/docs/en/plugins/install |
| Three install scopes: user (every project on this machine), project (everyone in the repository, via committed `.claude/settings.json`), local (this repository only, `.claude/settings.local.json`). | https://code.claude.com/docs/en/plugins/install |
| User scope writes `enabledPlugins` in `~/.claude/settings.json`; project scope writes `.claude/settings.json`; local scope writes `.claude/settings.local.json`. | https://code.claude.com/docs/en/plugins/install |
| When the same plugin is set at several scopes: local overrides project, and project overrides user. | https://code.claude.com/docs/en/plugins/install |
| A plugin whose author sets `defaultEnabled: false` stays off until you run `claude plugin enable <name>` or enable it on the Installed tab. | https://code.claude.com/docs/en/plugins/install |
| Enable, disable, uninstall: `claude plugin enable\|disable <name>` and `claude plugin uninstall <name> --scope <scope>`; or the `/plugin` Installed tab (`/plugin enable`, `/plugin disable`, `/plugin uninstall` open that panel). | https://code.claude.com/docs/en/plugins/install |
| Example shell sequence: `claude plugin disable formatter@your-org`, `claude plugin enable formatter@your-org`, `claude plugin uninstall formatter@your-org --scope project`. | https://code.claude.com/docs/en/plugins/install |
| `claude plugin uninstall` deletes the persistent data directory by default when it was the last scope; `--keep-data` keeps it. | https://code.claude.com/docs/en/plugins/cli-reference |
| Update one plugin with `claude plugin update <plugin>@<marketplace>` or "Update now" on the Installed tab. There is no command that updates every plugin at once. | https://code.claude.com/docs/en/plugins/install |
| Marketplace sources accepted by `/plugin marketplace add`: GitHub `owner/repo` (add `#ref` to pin), a git URL on any host, a local directory or file path (start with `./` or `../`), or a hosted `marketplace.json` URL. | https://code.claude.com/docs/en/plugins/install |
| `claude plugin marketplace add`, `list`, `update <name>`, and `remove <name>` are the shell commands for marketplaces; `/plugin marketplace ...` is the session form. | https://code.claude.com/docs/en/plugins/install |
| Removing a marketplace uninstalls every plugin installed from it and removes their `enabledPlugins` entries from settings. | https://code.claude.com/docs/en/plugins/install |
| The `enabledPlugins` key takes entries of the form `"<name>@<marketplace>": true` or `false`, and sits in a settings file at the scope the plugin was installed in. | https://code.claude.com/docs/en/plugins/loading |
| The settings reference lists `enabledPlugins` with scope "Any file" and the description "Turn individual plugins on or off per scope". | https://code.claude.com/docs/en/settings-reference |
| Plugin ID suffixes: `@<marketplace>` for marketplace installs, `@inline` for `--plugin-dir` or `--plugin-url` session plugins, `@skills-dir` for skills-directory plugins, `@synced` for plugins synced from claude.ai. | https://code.claude.com/docs/en/plugins/loading |
| Installing from a marketplace enables the plugin unless its manifest or entry sets `defaultEnabled: false`. | https://code.claude.com/docs/en/plugins/security |
| A `command`-source plugin prompts you to accept its command before it runs. A script can pass `--yes`. | https://code.claude.com/docs/en/plugins/install |
| Plugins a user synced from claude.ai appear as `<name>@synced` and can be disabled one at a time. | https://code.claude.com/docs/en/plugins/install |
| Install steps in the desktop app are under the + button; VS Code uses `/plugins` to open Manage plugins. | https://code.claude.com/docs/en/plugins/install |
| `claude plugin install`, `enable`, `disable`, and `uninstall` run in the shell without starting a session and change the same settings the `/plugin` panel does. | https://code.claude.com/docs/en/plugins/install |

## 6. Marketplaces

| Fact | Source |
| :- | :- |
| The marketplace file is `.claude-plugin/marketplace.json`. The directory that contains `.claude-plugin/` is the marketplace root; relative plugin sources resolve from it. | https://code.claude.com/docs/en/plugins/marketplace-reference |
| Required top-level fields are `name`, `owner`, and `plugins`. `owner` is an object whose `name` is required; `email` and `url` are optional. | https://code.claude.com/docs/en/plugin-marketplaces |
| Top-level optional fields include `description` (validate warns when missing), `version`, `$schema`, `metadata` (with `pluginRoot`), `forceRemoveDeletedPlugins`, `allowCrossMarketplaceDependenciesOn`, and `renames`. | https://code.claude.com/docs/en/plugins/marketplace-reference |
| Marketplace `name` uses letters, digits, `.`, `_`, `-`, starts with a letter or digit, and has no `..`. | https://code.claude.com/docs/en/plugins/marketplace-reference |
| Each user can register one marketplace per `name`. | https://code.claude.com/docs/en/plugins/marketplace-reference |
| Each plugin entry requires `name` and `source`. The entry's `name` is the identifier users type before `@` when installing. | https://code.claude.com/docs/en/plugins/marketplace-reference |
| Entry fields include `description`, `version`, `category`, `tags`, `strict` (default `true`), `relevance`, `dependencies`, `engines`, `defaultEnabled`, `displayName`, `metadata`, `headers`, `headersHelper`. | https://code.claude.com/docs/en/plugins/marketplace-reference |
| Plugin source types: relative path string (`"./plugins/my-first-plugin"`), `github` (`repo`, `ref`, `sha`), `url` (`url`, `ref`, `sha`), `git-subdir` (`url`, `path`, `ref`, `sha`), `npm` (`package`, `version`, `registry`), `archive` (`url`, `sha256`), `command` (`command`, `timeout`, `mode`). | https://code.claude.com/docs/en/plugins/marketplace-reference |
| A `github` entry source: `{ "source": "github", "repo": "your-org/formatter" }`. | https://code.claude.com/docs/en/plugin-marketplaces |
| A `git-subdir` entry source: `{ "source": "git-subdir", "url": "your-org/monorepo", "path": "tools/my-first-plugin" }` (the create-marketplace table uses the shorthand; the reference page shows the full-URL form). | https://code.claude.com/docs/en/plugin-marketplaces |
| A relative path source must start with `./` and must not contain `..`. | https://code.claude.com/docs/en/plugins/marketplace-reference |
| The name `claude-plugins-official` is reserved for Anthropic's official marketplace; it is accepted only when the marketplace comes from a `github.com/anthropics/` repository. | https://code.claude.com/docs/en/plugins/marketplace-reference |
| The official marketplace name `claude-plugins-official` is one of many reserved official names, including `claude-code-plugins`, `anthropic-marketplace`, `anthropic-plugins`, and `knowledge-work-plugins`. | https://code.claude.com/docs/en/plugins/marketplace-reference |
| Names starting with `claudeai-` are reserved for marketplaces hosted on claude.ai. | https://code.claude.com/docs/en/plugins/marketplace-reference |
| `claude plugin validate ./my-marketplace` checks the marketplace JSON, required fields, and each relative-path plugin's `plugin.json`. Last line reads `✔ Validation passed` for a valid file. | https://code.claude.com/docs/en/plugin-marketplaces |
| Create a marketplace: `mkdir -p my-marketplace/.claude-plugin my-marketplace/plugins`, copy the plugin into `plugins/`, write `.claude-plugin/marketplace.json`, then `claude plugin marketplace add ./my-marketplace` and `claude plugin install my-first-plugin@my-marketplace`. | https://code.claude.com/docs/en/plugin-marketplaces |
| Teammates register a hosted marketplace with `claude plugin marketplace add <owner>/<repo>`, then install a plugin by name. | https://code.claude.com/docs/en/plugin-marketplaces |
| A marketplace `name` that another author is unlikely to pick is recommended before publishing. | https://code.claude.com/docs/en/plugin-marketplaces |
| Keep the entry `name` and the plugin's manifest `name` identical. A mismatch makes installs by manifest name fail with `Plugin "<manifest-name>" not found in marketplace`. | https://code.claude.com/docs/en/plugin-marketplaces |
| Auto-update is on by default for `claude-plugins-official` and other official names (except `knowledge-work-plugins` and `first-party-plugins`), and for marketplaces added from claude.ai. It is off by default for community, third-party, and local development marketplaces. | https://code.claude.com/docs/en/plugins/install |
| In a marketplace entry, `hooks` must be an inline object; a file path or array there never runs and reports a not-yet-supported error. | https://code.claude.com/docs/en/plugins/marketplace-reference |
| With `strict: true` (default) and a `plugin.json` present, the entry's component fields are appended to the manifest. With `strict: false` and a `plugin.json` present, any entry component field is a conflict and the plugin fails to load. | https://code.claude.com/docs/en/plugins/marketplace-reference |
| A relative-path `source` resolves only when Claude Code has the marketplace's files (`github`, `git`, `file`, `directory` marketplace sources). | https://code.claude.com/docs/en/plugins/marketplace-reference |
| The `command` plugin source runs a command on the user's machine that prints an absolute plugin-directory path; `mode` is `copy` (default) or `link`. | https://code.claude.com/docs/en/plugins/marketplace-reference |

## 7. Team distribution and managed restrictions

| Fact | Source |
| :- | :- |
| Shared project settings live in `.claude/settings.json` (commit it). Local project settings live in `.claude/settings.local.json` (Claude Code keeps it out of git when it creates the file). | https://code.claude.com/docs/en/settings |
| Settings precedence, highest first: managed settings, command line (`--settings`), project local, shared project, user. | https://code.claude.com/docs/en/settings |
| `extraKnownMarketplaces` and `permissions.allow` apply only after each teammate trusts the folder; `deny` and `ask` apply right away. | https://code.claude.com/docs/en/settings |
| In a project's `.claude/settings.json`, `extraKnownMarketplaces` registers a marketplace only after the contributor accepts the workspace trust dialog for that folder. | https://code.claude.com/docs/en/plugins/org |
| Setting `enabledPlugins` in the repository does not install the plugin. Each contributor runs `claude plugin install <name>@<marketplace> --scope project` once per clone. | https://code.claude.com/docs/en/plugins/org |
| Claude Code fetches an externally sourced plugin only when user settings, an untracked `.claude/settings.local.json`, the `--settings` flag, or managed settings sets it to `true`. A project-only `enabledPlugins` entry does not trigger a fetch. | https://code.claude.com/docs/en/plugins/loading |
| An enabled-in-project plugin not installed on the machine shows a line ending `isn't installed here` in the `/plugin` Errors tab. | https://code.claude.com/docs/en/plugins/loading |
| Plugin components that run code are restricted in a repository plugin: MCP bundles and out-of-directory MCP files are skipped; background monitors do not load; MCP servers need per-server approval. | https://code.claude.com/docs/en/plugins/loading |
| Managed settings deliver plugin policy through server-managed settings (claude.ai admin console, Owner role), MDM policies, or a `managed-settings.json` file. | https://code.claude.com/docs/en/plugins/org |
| In managed settings, `extraKnownMarketplaces` plus `enabledPlugins` installs and enables plugins at the start of the user's next session. Example: `"enabledPlugins": { "code-formatter@your-marketplace": true }`. | https://code.claude.com/docs/en/plugins/org |
| Managed `enabledPlugins` set to `true` force-enables a plugin; set to `false` it blocks the plugin at every scope and hides it. | https://code.claude.com/docs/en/plugins/org |
| `strictKnownMarketplaces` is the managed allowlist of marketplace sources. `[]` blocks every source, including the official marketplace. Its alias is `allowedMarketplaces`. | https://code.claude.com/docs/en/plugins/org |
| `strictKnownMarketplaces` entries are source objects such as `{ "source": "github", "repo": "your-org/*" }` (owner wildcard, v2.1.223+), `{ "source": "hostPattern", "hostPattern": "^git\\.example\\.com$" }`, `{ "source": "git", "url": "..." }`, and `{ "source": "skills-dir" }`. | https://code.claude.com/docs/en/plugins/org |
| An allowlist without a `{ "source": "skills-dir" }` entry stops skills-directory plugins from loading. | https://code.claude.com/docs/en/plugins/org |
| `blockedMarketplaces` is a managed blocklist with the same source objects; it is checked first, so a source on both lists is blocked. | https://code.claude.com/docs/en/plugins/org |
| The allowlist does not register a marketplace; an `extraKnownMarketplaces` entry does, and it must pass the allowlist. | https://code.claude.com/docs/en/plugins/org |
| `disableSideloadFlags` rejects `--plugin-dir`, `--plugin-url`, `--agents`, the Agent SDK `plugins` option, and folders in `CLAUDE_CODE_PLUGIN_DIRS`. | https://code.claude.com/docs/en/plugins/org |
| `strictPluginOnlyCustomization` blocks skills, agents, hooks, and MCP servers from user and project sources. `true` covers all four; an array such as `["skills", "hooks"]` covers some. | https://code.claude.com/docs/en/plugins/org |
| `pluginTrustMessage` (managed) appends your text to the plugin trust warning. | https://code.claude.com/docs/en/plugins/org |
| `syncClaudeAiPlugins` set to `false` stops claude.ai-synced plugins from loading in Claude Code (v2.1.273+). | https://code.claude.com/docs/en/plugins/org |
| `CLAUDE_CODE_SYNC_PLUGIN_INSTALL=1` makes a `-p` or CI run wait for plugin installs before its first query. | https://code.claude.com/docs/en/plugins/org |
| `CLAUDE_CODE_PLUGIN_SEED_DIR` points a container or CI runner at a pre-populated plugins directory built with `CLAUDE_CODE_PLUGIN_CACHE_DIR`. Plugins in a seed are not enabled until `enabledPlugins` names them. | https://code.claude.com/docs/en/plugins/org |
| The `strictKnownMarketplaces` / `enabledPlugins` / `disableSideloadFlags` combination is the documented lockdown; the official marketplace and your own can be allowed together. | https://code.claude.com/docs/en/plugins/org |

## 8. Versioning and updates

| Fact | Source |
| :- | :- |
| Setting `version` pins the plugin to that version until the author changes it. | https://code.claude.com/docs/en/plugins/manifest-reference |
| If `version` is set in both `plugin.json` and the marketplace entry, `plugin.json` wins, and `claude plugin validate` warns when they differ. | https://code.claude.com/docs/en/plugins/marketplace-reference |
| With no `version` field, a `github`, `url`, or `git-subdir` source uses the commit SHA (12 characters). An `archive` uses the SHA-256 (12 characters). A local directory that is not a git repository, or an `npm` source, uses `unknown`. | https://code.claude.com/docs/en/plugins/loading |
| Leaving `version` out of both the manifest and the entry lets users track commits. A pinned `"version": "1.0.0"` keeps users on the cached copy until the author changes the string, however many commits are pushed. | https://code.claude.com/docs/en/plugins/loading |
| `claude plugin update` prints `<name> is already at the latest version (<version>).` when the computed version is unchanged; the files on disk do not change. | https://code.claude.com/docs/en/plugins/loading |
| Installed marketplace plugins are copied to `cache/<marketplace>/<plugin>/<version>/` and loaded from that copy. Version directories are removed 14 days after they are orphaned. | https://code.claude.com/docs/en/plugins/loading |
| Auto-update runs in an interactive session after the first message, after a random delay of up to ten minutes. It refreshes marketplaces with auto-update on and updates their installed plugins on disk. | https://code.claude.com/docs/en/plugins/loading |
| After an update, `Plugin updated: <name> · Run /reload-plugins to apply` appears. New versions load on the next launch whether or not you reload. | https://code.claude.com/docs/en/plugins/install |
| Turn auto-update on or off per marketplace in `/plugin`, Marketplaces tab. | https://code.claude.com/docs/en/plugins/install |
| Environment variables that turn off plugin auto-update include `DISABLE_AUTOUPDATER=1`, `DISABLE_UPDATES=1`, and `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1`. `FORCE_AUTOUPDATE_PLUGINS=1` keeps plugin auto-update on when the others are set. | https://code.claude.com/docs/en/plugins/loading |
| When a plugin updates mid-session, hooks, MCP servers, and LSP servers keep the previous path until `/reload-plugins`; monitors need a session restart. | https://code.claude.com/docs/en/plugins/loading |
| `command`-source plugins re-run their command at install and update, once per session in the background, and at startup or reload when the installed version is missing from the cache. | https://code.claude.com/docs/en/plugins/loading |
| Relative-path plugins from a marketplace added from a local path load their source files at every session start, whatever the version string says. | https://code.claude.com/docs/en/plugins/loading |
| `/plugin install <name>@<marketplace>` and `claude plugin install <name>@<marketplace>` refresh that marketplace's catalog before the lookup; a bare name in the shell does not refresh. | https://code.claude.com/docs/en/plugins/loading |
| `claude plugin update` with no `--scope` updates the plugin at the most specific scope it is installed at. Before v2.1.281 it defaulted to user scope. | https://code.claude.com/docs/en/plugins/cli-reference |
| To update the plugins from one marketplace at once, use the Marketplaces tab's "Update marketplace". `claude plugin marketplace update` with no name refreshes listings but leaves installed plugins at their current versions. | https://code.claude.com/docs/en/plugins/install |

## 9. Security

| Fact | Source |
| :- | :- |
| Verbatim warning: "Plugins can run code on your computer, with access to your files and shell. Make sure you trust a plugin before installing, updating, or using it. Anthropic does not control what MCP servers, files, or other software are included in plugins and cannot verify that they will work as intended or that they won't change. See each plugin's homepage for more information." | https://code.claude.com/docs/en/plugins/security |
| A Claude Code plugin you install can execute arbitrary code on your machine with your user privileges. | https://code.claude.com/docs/en/plugins/security |
| Hooks, monitors, and MCP or LSP server processes run outside the sandbox. Command hooks and monitors run as shell commands with full user permissions. | https://code.claude.com/docs/en/plugins/security |
| Skills, commands, and agents enter Claude's context as instructions, so they influence what Claude does with the tools it already has. | https://code.claude.com/docs/en/plugins/security |
| Claude's permission rules apply to a plugin's MCP tool calls and to Bash commands that run a `bin/` executable, because those are tool calls. | https://code.claude.com/docs/en/plugins/security |
| Before installing, review: the marketplace source (`claude plugin marketplace list`), the details pane's Will install section, the plugin's `hooks/hooks.json`, `.mcp.json`, and `bin/` in its repository, and `claude --plugin-dir <dir> plugin details <name>` on a clone. | https://code.claude.com/docs/en/plugins/security |
| Official-tier marketplace names include `claude-plugins-official`, `claude-code-plugins`, `anthropic-marketplace`, `anthropic-plugins`, and `knowledge-work-plugins`. Community tier includes `claude-community`. Every other marketplace is third-party. | https://code.claude.com/docs/en/plugins/security |
| Claude Code refuses to load a marketplace that uses an official or community name but a source outside `github.com/anthropics/`. | https://code.claude.com/docs/en/plugins/security |
| Uninstall a plugin you no longer trust with `claude plugin uninstall <plugin>` and the matching `--scope`. Cached files stay under `~/.claude/plugins/cache/` for 14 days before removal. | https://code.claude.com/docs/en/plugins/security |
| A project-scope plugin loads only after the same workspace trust check as project allow rules. Running with `-p` or trusting a parent folder is not enough. | https://code.claude.com/docs/en/plugins/loading |
| Eval runs load the target plugin's code on your machine as you; only evaluate plugins you trust. | https://code.claude.com/docs/en/plugin-evals |

## Examples (verbatim from docs)

### plugin.json (minimal, from the first-plugin walkthrough)

Source: https://code.claude.com/docs/en/plugins/create (step 2, "Write the manifest")

```json
{
  "name": "my-first-plugin",
  "description": "A greeting plugin to learn the basics",
  "version": "1.0.0",
  "author": {
    "name": "Your Name"
  }
}
```

### Skill file (from the first-plugin walkthrough)

Source: https://code.claude.com/docs/en/plugins/create (step 3, "Add a skill")

```markdown
---
name: hello
description: Greet the user with a friendly message
disable-model-invocation: true
---

Greet the user warmly and ask how you can help them today.
```

### Plugin layout tree

Source: https://code.claude.com/docs/en/plugins/manifest-reference ("Standard layout"). The docs state: "A plugin that uses default locations, plus a `scripts/` folder that its hooks call, is laid out like this:"

```text
deploy-tools/
├── .claude-plugin/
│   └── plugin.json
├── skills/
│   └── deploy/
│       └── SKILL.md
├── commands/
│   └── status.md
├── agents/
│   └── reviewer.md
├── hooks/
│   └── hooks.json
├── monitors/
│   └── monitors.json
├── output-styles/
│   └── terse.md
├── themes/
│   └── dracula.json
├── workflows/
│   └── release-audit.js
├── bin/
│   └── deploy-tool
├── scripts/
│   └── format.sh
├── .mcp.json
└── .lsp.json
```

### hooks/hooks.json

Source: https://code.claude.com/docs/en/plugins/components ("Hooks")

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Write|Edit",
        "hooks": [
          {
            "type": "command",
            "command": "\"${CLAUDE_PLUGIN_ROOT}/scripts/format.sh\""
          }
        ]
      }
    ]
  }
}
```

### marketplace.json

Source: https://code.claude.com/docs/en/plugin-marketplaces (step 2, "Create the marketplace file")

```json
{
  "name": "my-marketplace",
  "description": "Plugins for my team",
  "owner": {
    "name": "Your Name"
  },
  "plugins": [
    {
      "name": "my-first-plugin",
      "source": "./plugins/my-first-plugin",
      "description": "A greeting plugin to learn the basics"
    }
  ]
}
```

### Project settings for team distribution (shape from the managed-settings example)

Source: https://code.claude.com/docs/en/plugins/org ("Require a marketplace and its plugins"). This is the managed-settings form; the same two keys are the documented shape for a project's `.claude/settings.json` (https://code.claude.com/docs/en/plugins/org, "Require plugins per repository").

```json
{
  "extraKnownMarketplaces": {
    "your-marketplace": {
      "source": { "source": "github", "repo": "your-org/your-marketplace" },
      "autoUpdate": true
    }
  },
  "enabledPlugins": {
    "code-formatter@your-marketplace": true,
    "deploy-helper@your-marketplace": true
  }
}
```

## UNVERIFIED (kept out of the lesson)

- `discover-plugins` as a page: not in the docs map. The Discover tab is documented at https://code.claude.com/docs/en/plugins/install.
- `plugin-marketplaces` as the marketplace page name: it returns "Create a marketplace". The `marketplace.json` field table is on https://code.claude.com/docs/en/plugins/marketplace-reference.
- `plugins-reference` as a URL: it returned the manifest reference. Cited as https://code.claude.com/docs/en/plugins/manifest-reference. Whether the old URL is a redirect was not confirmed.
- Full `settings-reference` entries for `enabledPlugins`, `extraKnownMarketplaces`, `strictKnownMarketplaces`, `pluginConfigs`, and `prependPlugins`: the extraction returned only the index rows. Their value types come from the examples on https://code.claude.com/docs/en/plugins/org, not from the settings reference entries.
- Claim that teammates are "prompted" to install a plugin enabled in project settings: not documented. The docs say a marketplace registers after the trust dialog, and each contributor must run `claude plugin install ... --scope project`.
- Official marketplace contents (which plugins `claude-plugins-official` lists): the anthropic-marketplaces page was not fetched. The only plugin example in the docs is `commit-commands`.
- `claude plugin init` minimum Claude Code version: the create page documents the command and its `--with` values, but no version.
- `--plugin-url` minimum Claude Code version: documented, but no version given.
- `plugin-dev` plugin contents: create page mentions it as an install option; its contents were not fetched.
- The `skill-creator` eval comparison described on the plugin-evals page: the skills page was truncated before this section, so it was not verified.
- Whether the course's build currently shows `plugin eval` as generally available (versus "currently unavailable" or "early access"): not run here. Run `claude plugin eval` in an empty directory in the build to check. The plugin-evals troubleshooting section defines the messages.
- `claude plugin eval` default `--threshold`, `runs`, and `max_turns` match the command-options table and frontmatter table; the `max_turns` default (10) was read from the frontmatter table and not checked against a run.

## Version-sensitive (flag in the lesson)

- `claude plugin eval`: requires Claude Code v2.1.269 or later (https://code.claude.com/docs/en/plugin-evals). 2.1.333 meets this. Requires Git 2.31 or later if git is installed.
- `claude plugin validate --json`: v2.1.259 or later. MCP checks inside validate: v2.1.281 or later. Advice block: v2.1.295. Mod `provides` and `modules` output: v2.1.326 (https://code.claude.com/docs/en/plugins/cli-reference, https://code.claude.com/docs/en/plugins/manifest-reference).
- `--plugin-dir` folder of plugins: v2.1.265 (https://code.claude.com/docs/en/plugins/create).
- `CLAUDE_CODE_PLUGIN_DIRS`: v2.1.280 (https://code.claude.com/docs/en/plugins/create).
- `claude plugin install --marketplace`: shell v2.1.292; in session v2.1.275 (https://code.claude.com/docs/en/plugins/install).
- `claude plugin update` default scope: before v2.1.281 it used user scope (https://code.claude.com/docs/en/plugins/cli-reference).
- `claude plugin install --accept-command` and `userConfig` `options`: v2.1.271 (https://code.claude.com/docs/en/plugins/cli-reference, https://code.claude.com/docs/en/plugins/manifest-reference).
- `/reload-plugins` in `-p` and non-interactive sessions: v2.1.260 (https://code.claude.com/docs/en/plugins/cli-reference).
- `engines` manifest key: v2.1.323. `network` manifest key: v2.1.328 (https://code.claude.com/docs/en/plugins/manifest-reference).
- `strictKnownMarketplaces` aliases: v2.1.232; owner wildcard `owner/*`: v2.1.223 (https://code.claude.com/docs/en/plugins/org).
- `/skill-doctor`: v2.1.252 (https://code.claude.com/docs/en/skills).
- Marketplace `ref` pinned to a full commit SHA: v2.1.324 (https://code.claude.com/docs/en/plugins/marketplace-reference).
- `syncClaudeAiPlugins`: v2.1.273 (https://code.claude.com/docs/en/plugins/org).
- `CLAUDE_CODE_PLUGIN_SEED_DIR` and `CLAUDE_CODE_PLUGIN_CACHE_DIR`: no version given in the org page; the seed behavior is described there.
- `mcpb` bundle directory under plugins: v2.1.324 (https://code.claude.com/docs/en/plugins/loading).
- Plugin `$schema` and directory listing fields: validate stops reporting them as unknown in v2.1.281 (https://code.claude.com/docs/en/plugins/manifest-reference).
- Eval availability: the docs list "early access" and "currently unavailable" messages. Availability depends on the build and on a server-side switch, so verify in the course build before the lesson runs (https://code.claude.com/docs/en/plugin-evals).
- Plugin name `claude-plugin-test` and `inline` / `skills-dir` / `synced` / `builtin` are reserved marketplace names (https://code.claude.com/docs/en/plugins/marketplace-reference).
- Official marketplace auto-install happens only on the first interactive terminal session, and it does not happen under `CLAUDE_CODE_DISABLE_OFFICIAL_MARKETPLACE_AUTOINSTALL=1` or a managed block (https://code.claude.com/docs/en/plugins/org).
