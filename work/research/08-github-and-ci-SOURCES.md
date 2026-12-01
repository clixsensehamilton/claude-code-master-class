# Module 8 sources

Verified against the official docs on 2026-12-02 for Claude Code 2.1.333.

Base URL: https://code.claude.com/docs/en/

Method: each page was fetched on 2026-12-02 and the facts were read from the fetched text. The docs do not state a Claude Code version for most features, so 2.1.333 was not checked against each feature. Only the version numbers stated on a page are listed under "Version-sensitive". The YAML under "Examples" was extracted from the fetched markdown, so compare it with the live page once more before it goes into the lesson.

Short names used below: `github-actions` = https://code.claude.com/docs/en/github-actions.md, `cloud-providers` = https://code.claude.com/docs/en/github-actions-cloud-providers.md, `gitlab-ci-cd` = https://code.claude.com/docs/en/gitlab-ci-cd.md, `headless` = https://code.claude.com/docs/en/headless.md, `code-review` = https://code.claude.com/docs/en/code-review.md, `security` = https://code.claude.com/docs/en/security.md, `authentication` = https://code.claude.com/docs/en/authentication.md, `cloud-sessions` = https://code.claude.com/docs/en/claude-code-on-the-web.md

## 1. GitHub app and /install-github-app

| Fact | Source |
| --- | --- |
| Quick setup is run by typing `/install-github-app` at the Claude Code prompt, after running `claude` in the repository. It sets up the authentication secret and the workflow files for you. | https://code.claude.com/docs/en/github-actions.md § Quick setup |
| The GitHub CLI must be installed (cli.github.com) and you must be signed in with `gh auth login` before quick setup. | github-actions § Quick setup, step 1 |
| If setup reports missing GitHub CLI permissions, run the command it prints and start again. | github-actions § Quick setup, step 2 |
| Quick setup opens the Claude GitHub App page (github.com/apps/claude) in your browser. You install the app and give it access to the repository, then return to Claude Code and press Enter. | github-actions § Quick setup, step 3 |
| In the workflow list you select "Set up GitHub Actions workflows". You can deselect the `@claude` mentions workflow or the pull request review workflow. | github-actions § Quick setup, step 4 |
| If `claude.yml` already exists, an update prompt replaces the workflow list. "Skip workflow update (configure secrets only)" keeps the existing file. | github-actions § Quick setup, step 4 |
| You choose a credential: a long-lived token from your Claude subscription, or a pasted API key. If Claude Code already has an API key, that question is skipped. | github-actions § Quick setup, step 5 |
| By default the credential is saved as a repository secret named `ANTHROPIC_API_KEY` (API key) or `CLAUDE_CODE_OAUTH_TOKEN` (subscription token). | github-actions § Quick setup, step 5 |
| Claude Code pushes a branch with the workflow files, already wired to your secret, and opens GitHub with a pull request. You create and merge that PR to turn the workflows on. | github-actions § Quick setup, step 7 |
| Pressing Esc stops setup. Claude Code finishes the change it is writing and starts no new ones. The closing message lists what already happened (pushed branch, saved secret). | github-actions § Quick setup |
| `/install-github-app` works only with github.com repositories. On a gitlab.com or bitbucket.org remote it prints a notice and exits. | github-actions § Quick setup (intro paragraph) |
| Quick setup works with the Claude API and Claude subscriptions. Amazon Bedrock, Google Cloud's Agent Platform and Microsoft Foundry need the manual path described on the cloud-providers page. | github-actions § Quick setup, NOTE block |
| For either setup path (quick or manual) you need admin access to the repository. | github-actions § Setup (intro); cloud-providers § Prerequisites |
| Installing the app grants several permissions. The Action itself relies on three: Contents, Issues and Pull requests, each read and write. | github-actions § Manual setup step 1; § GitHub App permissions |
| The full permission set the official app requests: Actions RW, Administration R, Checks RW, Contents RW, Dependabot alerts R, Discussions RW, Issues RW, Members R, Merge queues R, Metadata R, Pull requests RW, Repository creation RW, Repository hooks RW, Statuses R, Workflows RW. | github-actions § GitHub App permissions (table) |
| GitHub does not let you accept a subset of the official app's permissions. For a narrower app, create a custom GitHub App with Contents, Issues and Pull requests. A custom app covers only the Action; Code Review and web auto-fix still need the official app. | github-actions § GitHub App permissions |
| The Claude GitHub App is shared by the Action, Code Review, and auto-fix for pull requests in cloud sessions. | github-actions § GitHub App permissions (intro) |
| For an organization, install the app once at org level (all repositories or a selected list) and store the secret as an organization-level Actions secret. | github-actions § Set up for an organization |
| Uninstall: delete the workflow files (`claude.yml`, and `claude-code-review.yml` if chosen), delete the secret, and uninstall the app only if no other Claude feature uses it. Deleting a secret does not revoke the credential; delete the key in the Claude Console too. | github-actions § Uninstall |

## 2. Manual setup

| Fact | Source |
| --- | --- |
| Manual setup has three steps: install the Claude GitHub App, add an authentication secret, copy the workflow file. Use it when you don't run Claude Code locally, when the command fails, or when you want full control. | github-actions § Setup > Manual setup |
| Step 2 secret options: `ANTHROPIC_API_KEY` (API key from the Claude Console, platform.claude.com) or `CLAUDE_CODE_OAUTH_TOKEN` (OAuth token for a subscription). | github-actions § Manual setup step 2 |
| `CLAUDE_CODE_OAUTH_TOKEN` is generated by running `claude setup-token` locally. It is available on Pro, Max, Ultra, Team and Enterprise plans. | github-actions § Manual setup step 2; authentication § Generate a long-lived token |
| In the workflow, pass the secret to the matching input: `anthropic_api_key` for an API key, or `claude_code_oauth_token` for an OAuth token. | github-actions § Manual setup step 2 |
| The OAuth alternative line is `claude_code_oauth_token: ${{ secrets.CLAUDE_CODE_OAUTH_TOKEN }}`, replacing the `anthropic_api_key` line. | github-actions § Manual setup step 3 |
| Step 3: copy `examples/claude.yml` from the claude-code-action repository into `.github/workflows/` in your repo. As committed it responds to `@claude` mentions and authenticates with `ANTHROPIC_API_KEY`. | github-actions § Manual setup step 3 |
| To test, tag `@claude` in an issue or PR comment. | github-actions § Manual setup, TIP block |
| Never commit API keys or OAuth tokens to the repository. Store them as GitHub Secrets and reference them, for example `anthropic_api_key: ${{ secrets.ANTHROPIC_API_KEY }}`. | github-actions § Best practices > Protect your credentials (WARNING) |
| A shared org secret should use an API key, not an OAuth token, because an OAuth token is tied to the subscription of the person who ran `claude setup-token`. | github-actions § Set up for an organization |
| To avoid a stored long-lived secret, use workload identity federation. Its inputs are `anthropic_federation_rule_id` (fdrl_...), `anthropic_organization_id`, optional `anthropic_service_account_id` (svac_...) and optional `anthropic_workspace_id` (wrkspc_...). The job needs `id-token: write`. | github-actions § Set up for an organization |
| Precedence: `ANTHROPIC_API_KEY` (position 3) ranks above `CLAUDE_CODE_OAUTH_TOKEN` (position 5). In interactive mode an API key is used only after you approve it, but in `-p` mode the key is always used when present. | authentication § Authentication precedence (items 3 and 5) |
| `apiKeyHelper`, `ANTHROPIC_API_KEY` and `ANTHROPIC_AUTH_TOKEN` apply to the CLI and to the surfaces that wrap it, including GitHub Actions. | authentication § Credential management (last paragraph) |
| `claude setup-token` opens the browser login, prints a one-year OAuth token, and does not save it. You set it as `CLAUDE_CODE_OAUTH_TOKEN`. | authentication § Generate a long-lived token |

## 3. The action: name, version, inputs, triggers

| Fact | Source |
| --- | --- |
| The action is `anthropics/claude-code-action`, called "Claude Code GitHub Action" on the docs page. It runs Claude Code inside GitHub workflows. | github-actions (intro) |
| The current major version reference in the docs is `anthropics/claude-code-action@v1`. | github-actions § Respond to @claude mentions; § Upgrade from beta |
| Old `@beta` references should change to `@v1`. Remove the `mode` input, since mode is now detected automatically. Replace `direct_prompt` with `prompt`. Move `max_turns` and `model` into `claude_args`. `custom_instructions` becomes `--append-system-prompt`. | github-actions § Upgrade from beta |
| Input `prompt`: instructions for Claude, as plain text or a skill invocation. When omitted, Claude responds to the trigger phrase instead. | github-actions § Action parameters |
| Input `claude_args`: CLI arguments passed to Claude Code. | github-actions § Action parameters |
| Input `anthropic_api_key`: Claude API key. Required for the Claude API unless you use `claude_code_oauth_token` or workload identity federation. Not used for Bedrock, Agent Platform or Foundry. | github-actions § Action parameters |
| Input `claude_code_oauth_token`: OAuth token from `claude setup-token`. | github-actions § Action parameters |
| Input `github_token`: token for GitHub operations. When omitted, the action authenticates as the Claude GitHub App. | github-actions § Action parameters |
| Inputs `plugin_marketplaces` and `plugins`: newline-separated lists, installed before execution. `plugins` takes `plugin-name@marketplace-name`. | github-actions § Action parameters; § Run a skill |
| Inputs `settings` (JSON string or file path), `trigger_phrase` (default `@claude`), and `use_bedrock`, `use_vertex`, `use_foundry`. | github-actions § Action parameters |
| Interactive mode: with no `prompt` input, Claude waits for `@claude` in an issue or PR comment, a PR review, or the body or title of a newly opened issue, then replies. | github-actions § Interactive and automation modes |
| Automation mode: with a `prompt` input, Claude runs without waiting for a mention, subject to the actor checks. Results go to the workflow run log by default. | github-actions § Interactive and automation modes |
| Who can trigger a run: on issue and PR events the user needs write access. `allowed_non_write_users` (with your own `github_token`) lets specific users without write access trigger it. Events with no user author, such as `schedule`, skip this check. | github-actions § Who can trigger runs |
| On every event the action rejects bot actors unless listed in `allowed_bots`. This also applies to scheduled runs, which GitHub attributes to the user who last changed the cron. | github-actions § Who can trigger runs |
| The minimal interactive workflow triggers on `issue_comment` (types: created) and `pull_request_review_comment` (types: created), with a job-level `if: contains(github.event.comment.body, '@claude')`. | github-actions § Respond to @claude mentions (YAML below) |
| That workflow's permissions: contents write, pull-requests write, issues write, id-token write, actions read. `id-token: write` is needed for default GitHub App auth; `actions: read` lets Claude read CI results on PRs. | github-actions § Respond to @claude mentions |
| The same workflow checks out code with `actions/checkout@v6` (`fetch-depth: 1`) so Claude has a local copy to work in. | github-actions § Respond to @claude mentions |
| Scheduled automation: `on: schedule` with a cron (the example is `"0 9 * * *"`). GitHub runs scheduled workflows only from the default branch. In public repos the schedule is disabled after 60 days without repository activity. | github-actions § Run on a schedule |
| A plain-text prompt gives Claude no shell or GitHub API access until you grant tools with `--allowedTools` in `claude_args` or a `permissions.allow` rule in the `settings` input. | github-actions § Run on a schedule |
| The `prompt` input accepts a skill: `/skill-name` for a skill in `.claude/skills/` (run `actions/checkout` first), or `/plugin-name:skill-name` for a plugin. | github-actions § Run a skill |
| `claude_args` accepts any Claude Code CLI argument. Common ones: `--max-turns`, `--model` (without it, the Claude Code default model is used), `--mcp-config`, `--allowedTools` (alias `--allowed-tools`), `--debug`. | github-actions § Pass CLI arguments |
| If the workflow passes `github_token: ${{ secrets.GITHUB_TOKEN }}`, GitHub will not trigger CI workflows on Claude's commits. Remove that line so the action authenticates as the app, or pass a custom app token. | github-actions § Troubleshooting > CI not running on Claude's commits |
| A trigger phrase must be a whole word. `/claude` or `@claude-bot` does not trigger it. The commenter must have write access. | github-actions § Troubleshooting |
| The trigger phrase defaults to `@claude` and can be changed with the `trigger_phrase` input. | github-actions § Action parameters |

## 4. What @claude can do in a PR or issue

| Fact | Source |
| --- | --- |
| The docs list these example requests: "@claude implement this feature based on the issue description"; "@claude how should I implement user authentication for this endpoint?"; "@claude fix the TypeError in the user dashboard component". | github-actions § Respond to @claude mentions |
| The docs say the action can "analyze code, implement changes, and push commits", "turn issues into pull requests, fix bugs from a comment, or automate recurring tasks". | github-actions (intro) |
| Claude replies in a comment on the same issue or PR and updates that comment as it works. | github-actions § Respond to @claude mentions |
| On GitLab, the documented `@claude` uses are: create and update MRs from issue text; implement features in a branch and open an MR; fix bugs found by tests or comments; answer follow-up comments. | gitlab-ci-cd § What can Claude do? |
| The docs describe a review by `@claude` only for the managed Code Review product: "@claude review" in a PR comment starts a review. | code-review § How reviews work (paragraph after the stage list) |
| In a workflow with a `prompt` (automation mode), Claude can post to the issue or PR when the prompt directs it to and it has a tool that can post. | github-actions § Interactive and automation modes |
| A review can also come from a workflow you write: a `prompt` that calls a plugin skill (`/code-review:code-review`), which is not the built-in `@claude review` comment. | github-actions § Run a skill |

## 5. Code review

| Fact | Source |
| --- | --- |
| Code Review is a managed product: Claude reviews GitHub pull requests on Anthropic infrastructure, with no workflow file to maintain. | code-review (intro); github-actions (intro, "Several products share the Claude Code name") |
| Review runs in four stages: Find (several agents in parallel), Verify (filters false positives), Rank (dedupe and sort by severity), Post. | code-review § How reviews work |
| Each review leaves inline comments on the relevant lines, a summary in the review body, and a check run named "Claude Code Review". The check run does not conclude as a failure. | code-review § How reviews work |
| A review by itself does not approve or block a PR. Its result counts toward approvals in a repo whose Claude Approvals policy file uses it. | code-review (intro) |
| Plans: Team and Enterprise. Repositories must be on GitHub, including GitHub Enterprise Server and GitHub Enterprise Cloud with data residency. | code-review § Availability |
| Not available for organizations with Zero Data Retention or the HIPAA configuration enabled, and not covered under the BAA. Not yet available for customer-managed encryption keys (CMEK). | code-review § Availability |
| Turning it on: an Owner of the Claude organization follows the Set up Code Review page (code-review-setup.md). | code-review § Set up and use Code Review |
| Review levels: Quick (lightest, cheapest), Standard (default), Deep (most thorough, costliest). An Owner sets a default for the org and can set a level per repo. | code-review § Review levels |
| Reviews run read-only on the repo. A review does not push commits. It may post comments, the check run, resolve its own earlier threads, and react with an eyes emoji to a comment command. | code-review § What a review can access |
| Reviews do not run in self-hosted environments, and do not build or run your code; they read the diff and surrounding code. | code-review § What a review can access |
| Who can start a review: where reviews run automatically, opening or pushing to a PR can start one, except on drafts and forks. A person with write access can comment `@claude review`. | code-review § Who controls a review |
| REVIEW.md (and CLAUDE.md) customize what is flagged. REVIEW.md is read from the base or default branch, never from the PR's own changes. | code-review § How reviews work; § Who controls a review |
| By default Code Review focuses on correctness: bugs that would break production. | code-review § How reviews work |
| Other ways to get a review: `/code-review` in a Claude Code session (any plan); Ultrareview (cloud sandbox, claude.ai sign-in); your own CI with GitHub Actions or GitLab CI/CD (any Claude API or cloud provider credential); a custom reviewer subagent or skill. | code-review § Compare ways to get a review |
| Reviews on a repo can also be produced by a workflow that installs the `code-review` plugin and runs `/code-review:code-review --comment <repo>/pull/<n>`. The `--comment` flag posts to the PR. | github-actions § Run a skill |
| Costs of each review depend on level and other factors. The docs point to code-review-costs.md for detail. | code-review § How reviews work; § Review levels |

## 6. Configuration, cost and security (action)

| Fact | Source |
| --- | --- |
| Put project standards in `CLAUDE.md` at the repository root (code style, review criteria, rules). Claude follows it when creating PRs and responding to requests. | github-actions § Best practices > Define project standards in CLAUDE.md |
| Keep `CLAUDE.md` concise, since Claude reads it on every run. | github-actions § Manage costs |
| Passing `--max-turns` through `claude_args` limits iterations. Example: `claude_args: "--max-turns 5 --model claude-sonnet-5 --mcp-config /path/to/config.json"`. | github-actions § Pass CLI arguments |
| Passing `--model` through `claude_args` selects the model. Without it the Claude Code default model is used. | github-actions § Pass CLI arguments |
| Passing `--allowedTools` through `claude_args` lists the allowed tools as a comma-separated list. Example: `'--allowedTools "mcp__github__list_commits,mcp__github__list_issues"'`. | github-actions § Pass CLI arguments; § Run on a schedule |
| Each run consumes two resources: GitHub Actions minutes (GitHub-hosted runners) and API tokens. With an OAuth token, runs use the subscription instead of API billing. | github-actions § Manage costs |
| Cost levers the docs list: specific `@claude` requests, issue templates, a concise CLAUDE.md, `--max-turns`, workflow-level timeouts, and GitHub concurrency controls. | github-actions § Manage costs |
| For usage tracking: the analytics dashboard and monitoring pages are linked from the Manage costs section. | github-actions § Manage costs |
| Grant the workflow only the permissions it needs, and review Claude's changes before merging. | github-actions § Protect your credentials |
| The action runs its own write-access check and actor check. The `if:` on the job and the action's check both gate runs. | github-actions § Who can trigger runs; § Respond to @claude mentions |
| On public repositories GitHub withholds secrets from runs triggered by fork pull requests, so a review workflow runs only on same-repo branches. | github-actions § Run a skill |

## 7. Cloud providers in CI (Bedrock, Vertex, Foundry)

| Fact | Source |
| --- | --- |
| Set the provider input in the action's `with:` block: `use_bedrock: "true"` (Amazon Bedrock), `use_vertex: "true"` (Google Cloud's Agent Platform), `use_foundry: "true"` (Microsoft Foundry). | cloud-providers § Choose your provider; github-actions § Use a cloud provider |
| All three providers authenticate with OIDC identity federation, so no static cloud credentials are stored in the repo. | github-actions § Use a cloud provider; cloud-providers (intro) |
| Prerequisites: admin access to the repo; permission to create IAM roles and OIDC providers (AWS), Workload Identity Federation resources and service accounts (Google Cloud), or Microsoft Entra applications (Azure); model access on the provider. | cloud-providers § Prerequisites |
| Step 1 GitHub identity choice: the official Claude GitHub App, a custom GitHub App with Contents, Issues and Pull requests (RW), or GitHub's automatic GITHUB_TOKEN (which doesn't trigger CI on its commits). | cloud-providers § Set up the integration, step 1 |
| Bedrock: add a GitHub OIDC identity provider with URL `https://token.actions.githubusercontent.com` and audience `sts.amazonaws.com`, then an IAM role for web identity, limited by a subject condition such as `repo:your-org/your-repo:*`. | cloud-providers § Set up the integration, step 2 (Amazon Bedrock tab) |
| Bedrock role policy actions: `bedrock:InvokeModel`, `bedrock:InvokeModelWithResponseStream`, `bedrock:ListInferenceProfiles`, `bedrock:GetInferenceProfile`, plus two `aws-marketplace` subscription actions. | cloud-providers § Step 2 (Amazon Bedrock tab) |
| Bedrock secret: `AWS_ROLE_TO_ASSUME` (the role ARN). The example uses `aws-actions/configure-aws-credentials@v4` with `aws-region`. | cloud-providers § Step 3 table; § Step 4 (Bedrock example) |
| Bedrock model IDs use a cross-region prefix such as `us.` (example `us.anthropic.claude-sonnet-4-6`). Model access must be granted in every region of the group. | cloud-providers § Step 4 TIP; § Prerequisites |
| Vertex (Agent Platform): enable IAM Credentials, STS and `aiplatform.googleapis.com`. Create a Workload Identity Pool with a GitHub OIDC provider (issuer `https://token.actions.githubusercontent.com`) and an attribute condition limited to the repo. Create a service account with `roles/aiplatform.user` (Vertex AI User). | cloud-providers § Step 2 (Agent Platform tab) |
| Vertex secrets: `GCP_WORKLOAD_IDENTITY_PROVIDER` (full resource name) and `GCP_SERVICE_ACCOUNT` (email). The example uses `google-github-actions/auth@v2`, and `CLOUD_ML_REGION` is set in the job env. | cloud-providers § Step 3 table; § Step 4 (Agent Platform example) |
| Foundry: register a Microsoft Entra application with a federated credential for the repo (or use a user-assigned managed identity). Assign the `Foundry User` role on the Foundry resource. | cloud-providers § Step 2 (Microsoft Foundry tab) |
| Foundry secrets: `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`. The example uses `azure/login@v2`, and `ANTHROPIC_FOUNDRY_RESOURCE` is set to your resource name. | cloud-providers § Step 3 table; § Step 4 (Foundry example) |
| The `id-token: write` permission is required on all three provider workflows, so GitHub issues the OIDC token that the cloud exchanges for credentials. | cloud-providers § Step 4; § Troubleshooting |
| Custom GitHub App secrets: `APP_ID` and `APP_PRIVATE_KEY`, used with `actions/create-github-app-token@v2`. | cloud-providers § Step 3 table; § Step 4 |
| The Anthropic API key input (`anthropic_api_key`) is not used for Bedrock, Agent Platform or Foundry. | github-actions § Action parameters (anthropic_api_key row) |
| Troubleshooting OIDC: check that `id-token: write` is set, that the trust condition's repo matches exactly, and that the secret names match. | cloud-providers § Troubleshooting |
| Quick setup does not cover cloud providers. Use the manual path on the cloud-providers page. | github-actions § Quick setup, NOTE block |
| On public repos, any user's comment with the trigger phrase starts the cloud-provider workflow. The credential steps run before the action checks write access, which creates audit-log entries and uses minutes. Add a step that checks the commenter's write access before the credential steps. | cloud-providers § Step 4 WARNING |

## 8. GitLab CI/CD

| Fact | Source |
| --- | --- |
| Status: "Claude Code for GitLab CI/CD is currently in beta." Features may change. | gitlab-ci-cd (NOTE block at top) |
| The integration is maintained by GitLab. Support is through GitLab issue gitlab.com/gitlab-org/gitlab/-/issues/573776. | gitlab-ci-cd (NOTE block at top) |
| It is built on the Claude Code CLI and Agent SDK, for programmatic use in CI jobs. | gitlab-ci-cd (second NOTE block) |
| Quick setup: add `ANTHROPIC_API_KEY` as a masked CI/CD variable (Settings > CI/CD > Variables), then add a Claude job to `.gitlab-ci.yml`. | gitlab-ci-cd § Quick setup |
| The quick-setup job is `stage: ai`, uses `image: node:24-alpine3.21`, and runs on pipeline sources `web` and `merge_request_event`. The YAML is in the Examples section. | gitlab-ci-cd § Quick setup |
| The job installs Claude with `curl -fsSL https://claude.ai/install.sh \| bash`, then adds `~/.local/bin` to PATH. | gitlab-ci-cd § Quick setup (before_script) |
| The job's command is `claude -p "${AI_FLOW_INPUT:-...}" --permission-mode acceptEdits --allowedTools "Bash Read Edit Write mcp__gitlab" --debug`. | gitlab-ci-cd § Quick setup (script) |
| Manual setup for production uses CI/CD variables; `CI_JOB_TOKEN` is the default API credential, or a Project Access Token with `api` scope stored as `GITLAB_ACCESS_TOKEN` (masked). | gitlab-ci-cd § Manual setup step 2 |
| Mention-driven triggers: add a project webhook for "Comments (notes)", and have your listener call the pipeline trigger API with `AI_FLOW_INPUT` and `AI_FLOW_CONTEXT` when a comment contains `@claude`. | gitlab-ci-cd § Manual setup step 4 |
| Providers: Claude API, Amazon Bedrock (IAM via OIDC), and Google Cloud's Agent Platform (Workload Identity Federation). | gitlab-ci-cd § How it works, step 2 |
| Bedrock variables: `AWS_ROLE_TO_ASSUME`, `AWS_REGION`. The job uses `id_tokens: GITLAB_OIDC_TOKEN` with `aud`, then `aws sts assume-role-with-web-identity`. | gitlab-ci-cd § Using with Bedrock and Google Cloud; § Amazon Bedrock job example |
| Agent Platform variables: `GCP_WORKLOAD_IDENTITY_PROVIDER`, `GCP_SERVICE_ACCOUNT`, `GCP_PROJECT_ID`, `CLOUD_ML_REGION`. The job writes an external_account credential file and sets `GOOGLE_APPLICATION_CREDENTIALS`. | gitlab-ci-cd § Agent Platform job example |
| Costs: GitLab Runner compute minutes, plus API tokens. Set `--max-turns` and a job `timeout` (for example `timeout: 30m`). | gitlab-ci-cd § CI costs; § Advanced configuration |
| The docs warn that flags may vary by `@anthropic-ai/claude-code` version and say to run `claude --help` in the job. | gitlab-ci-cd § Advanced configuration (NOTE block) |
| Keep credentials out of the repo. Use masked CI/CD variables (and protected ones where needed), and provider OIDC where possible. | gitlab-ci-cd § Security considerations |

## 9. Running claude -p directly in CI

| Fact | Source |
| --- | --- |
| Non-interactive form: `claude -p "Find and fix the bug in auth.py" --allowedTools "Read,Edit,Bash"`. | headless (intro, code block) |
| Claude Code exits with 0 on success and non-zero on failure, so scripts can branch on exit status. An invalid flag is reported on stderr before the run starts. A failure inside the run, such as missing auth, is printed as the result on stdout. | headless § Basic usage |
| The docs say to add `--bare` in CI or other scripted environments. Bare mode skips auto-discovery of hooks, skills, plugins, MCP servers, auto memory, and CLAUDE.md. | headless § Examples (intro); § Start faster with bare mode |
| In bare mode Claude Code never reads OAuth credentials or the system keychain. Set `ANTHROPIC_API_KEY` in the environment, or supply `apiKeyHelper` in `--settings` JSON. Bedrock, Agent Platform and Foundry still read their own credentials. | headless § Start faster with bare mode |
| Bare mode does not read `CLAUDE_CODE_OAUTH_TOKEN`. If your script passes `--bare`, authenticate with `ANTHROPIC_API_KEY` or `apiKeyHelper`. | authentication § Generate a long-lived token (last paragraph) |
| Without `--bare`, a `-p` session runs the hooks in the project's `.claude/settings.json` and connects servers in `.mcp.json`, even in a folder you have not trusted. A `-p` session shows no workspace trust dialog. | headless § Start faster with bare mode |
| `--allowedTools` auto-approves listed tools. In a Manual-mode `-p` run, a call that needs approval is denied unless something approves it, such as a `PermissionRequest` hook or `--permission-prompt-tool`. | headless § Auto-approve tools |
| `--permission-mode` sets a baseline: `auto` (classifier), `dontAsk` (denies anything that would prompt, "useful for locked-down CI runs"), `acceptEdits`. | headless § Auto-approve tools |
| `--permission-prompts none` denies anything that would wait on a prompt, so unattended runs don't hang. It requires Claude Code v2.1.259 or later. | headless § Turn off permission prompts in unattended runs; NOTE block |
| Output: `--output-format json` returns the text in the `result` field with session metadata; `stream-json` returns newline-delimited events. Structured output uses `--json-schema` and the `structured_output` field. | headless § Get structured output |
| JSON output includes `total_cost_usd` and per-model cost breakdown. The docs say these are client-side estimates that can differ from the actual bill. | headless § Pipe data through Claude |
| Piped stdin is capped at 10 MB. Larger input should be written to a file and referenced by path. | headless § Pipe data through Claude (NOTE block) |
| Example pipeline from the docs: `gh pr diff "$1" \| claude -p --append-system-prompt "..." --output-format json`. | headless § Customize the system prompt |
| Session continuity: `--continue`, or `--resume <session_id>` with the ID read from `--output-format json`. | headless § Continue conversations |
| SIGTERM exits with code 143 and leaves the in-progress turn unfinished. Send SIGINT first to end the turn. | headless § Stop a run with SIGTERM |
| After Claude's turn, a `-p` run can wait for background work (up to a 10-minute idle cap by default, set with `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS`). `--max-budget-usd` stops remaining background work. | headless § Background tasks at exit |
| Auth env vars for CI named by the docs: `ANTHROPIC_API_KEY` (direct API), `CLAUDE_CODE_OAUTH_TOKEN` (subscription, "for CI pipelines and scripts where browser login isn't available"), and cloud-provider variables such as `CLAUDE_CODE_USE_BEDROCK` or `CLAUDE_CODE_USE_VERTEX` (with their credentials). | authentication § Authentication precedence; headless § Start faster with bare mode |
| A complete generic shell step in a CI file that runs `claude -p` with `ANTHROPIC_API_KEY` is not shown on the headless page. The only verbatim CI shell job is the GitLab example. | headless (checked: no CI YAML shown); gitlab-ci-cd § Quick setup |

## 10. Security guidance for CI

| Fact | Source |
| --- | --- |
| Action input and actor checks: write access is required on issue and PR events, and bot actors are rejected unless listed in `allowed_bots` (this prevents loops). | github-actions § Who can trigger runs |
| Least privilege: grant only the permissions the workflow needs, and review Claude's changes before merge. | github-actions § Protect your credentials |
| Never commit API keys or OAuth tokens. Use GitHub Secrets. | github-actions § Protect your credentials (WARNING) |
| The action links a security doc at github.com/anthropics/claude-code-action/blob/main/docs/security.md for permissions and authentication. It is not on code.claude.com and was not fetched. | github-actions § Protect your credentials |
| Permission modes: Manual mode starts read-only. Auto mode uses a classifier. `dontAsk` denies calls that would prompt, which the docs call useful for locked-down CI. | security § Permission-based architecture; headless § Auto-approve tools |
| Prompt injection: the security page says "Avoid piping untrusted content directly to Claude." It also says to review suggested commands before approval and to verify changes to critical files. | security § Protect against prompt injection (best practices list) |
| For untrusted content, the docs advise running scripts and tool calls in a VM, especially when they touch external web services. | security § Best practices for working with untrusted content |
| Network commands like `curl` and `wget` prompt by default in Manual mode. Add `permissions.deny` rules, or sandbox network isolation, to stop them. | security § Protect against prompt injection (core protections) |
| Sandbox: Bash commands can be isolated with filesystem and network isolation (`/sandbox`). The docs say a Bash command you approve can still write anywhere your user can, unless sandboxing is on. | security § Built-in protections |
| For isolation, run the Claude Code process inside the sandbox runtime or a dev container. Use managed settings for team standards. | security § Security best practices |
| Credential storage: on Linux, credentials are in `~/.claude/.credentials.json` with mode 0600. On macOS they are in the Keychain. | security § Additional safeguards; authentication § Credential management |
| The `-p` mode does not show the trust dialog or the per-server MCP approval, so the hooks and MCP servers in the project's own files run. Use `--bare` to skip them. | headless § Start faster with bare mode; security § Additional safeguards |
| Public repos: GitHub withholds secrets from fork-PR runs, so a review workflow runs only on same-repo branches. Scheduled workflows run only from the default branch. | github-actions § Run a skill; § Run on a schedule |
| Auto-fix warning (cloud sessions): if your repo has comment-triggered automation such as custom GitHub Actions on `issue_comment`, Claude's replies can trigger those workflows. Review that automation first. | cloud-sessions § Auto-fix pull requests (WARNING block) |
| Code Review cannot push commits. Its REVIEW.md is read from the base or default branch, never from the PR's own changes. | code-review § What a review can access; § Who controls a review |
| Cloud sessions: git credentials stay outside the session VM, GitHub proxy rejects branch deletions and non-branch pushes, and sessions are logged for audit. | security § Cloud execution security |

## Examples (verbatim from docs)

Extracted from the fetched markdown of each page. Each block gives its source. Check the live page before publishing. The Vertex (Agent Platform) and Foundry workflows on the cloud-providers page are not copied here; the Bedrock block shows the pattern.

### A. Respond to @claude mentions (minimal workflow)

Source: https://code.claude.com/docs/en/github-actions.md § Example use cases > Respond to @claude mentions

```yaml
name: Claude Code
on:
  issue_comment:
    types: [created]
  pull_request_review_comment:
    types: [created]
jobs:
  claude:
    if: contains(github.event.comment.body, '@claude')
    runs-on: ubuntu-latest
    permissions:
      contents: write
      pull-requests: write
      issues: write
      id-token: write
      actions: read
    steps:
      - uses: actions/checkout@v6
        with:
          fetch-depth: 1
      - uses: anthropics/claude-code-action@v1
        with:
          anthropic_api_key: ${{ secrets.ANTHROPIC_API_KEY }}
```

### B. Automated code review with a plugin skill (automation mode)

Source: https://code.claude.com/docs/en/github-actions.md § Example use cases > Run a skill

```yaml
name: Code Review
on:
  pull_request:
    types: [opened, synchronize, ready_for_review, reopened]
jobs:
  review:
    runs-on: ubuntu-latest
    permissions:
      contents: read
      pull-requests: read
      issues: read
      id-token: write
    steps:
      - uses: actions/checkout@v6
        with:
          fetch-depth: 1
      - uses: anthropics/claude-code-action@v1
        with:
          anthropic_api_key: ${{ secrets.ANTHROPIC_API_KEY }}
          plugin_marketplaces: "https://github.com/anthropics/claude-plugins-official.git"
          plugins: "code-review@claude-plugins-official"
          prompt: "/code-review:code-review --comment ${{ github.repository }}/pull/${{ github.event.pull_request.number }}"
          claude_args: '--allowedTools "mcp__github_inline_comment__create_inline_comment"'
```

### C. Scheduled report with claude_args (model and allowed tools)

Source: https://code.claude.com/docs/en/github-actions.md § Example use cases > Run on a schedule

```yaml
name: Daily Report
on:
  schedule:
    - cron: "0 9 * * *"
jobs:
  report:
    runs-on: ubuntu-latest
    permissions:
      contents: read
      issues: read
      id-token: write
    steps:
      - uses: anthropics/claude-code-action@v1
        with:
          anthropic_api_key: ${{ secrets.ANTHROPIC_API_KEY }}
          prompt: "Generate a summary of yesterday's commits and open issues"
          claude_args: |
            --model claude-opus-5-5
            --allowedTools "mcp__github__list_commits,mcp__github__list_issues"
```

### D. Amazon Bedrock over OIDC (@claude mentions)

Source: https://code.claude.com/docs/en/github-actions-cloud-providers.md § Step 4 (Amazon Bedrock tab)

```yaml
name: Claude PR Action

permissions:
  contents: write
  pull-requests: write
  issues: write
  id-token: write

on:
  issue_comment:
    types: [created]
  pull_request_review_comment:
    types: [created]
  issues:
    types: [opened]

jobs:
  claude-pr:
    if: |
      (github.event_name == 'issue_comment' && contains(github.event.comment.body, '@claude')) ||
      (github.event_name == 'pull_request_review_comment' && contains(github.event.comment.body, '@claude')) ||
      (github.event_name == 'issues' && (contains(github.event.issue.body, '@claude') || contains(github.event.issue.title, '@claude')))
    runs-on: ubuntu-latest
    steps:
      - name: Checkout repository
        uses: actions/checkout@v6

      - name: Generate GitHub App token
        id: app-token
        uses: actions/create-github-app-token@v2
        with:
          app-id: ${{ secrets.APP_ID }}
          private-key: ${{ secrets.APP_PRIVATE_KEY }}

      - name: Configure AWS Credentials (OIDC)
        uses: aws-actions/configure-aws-credentials@v4
        with:
          role-to-assume: ${{ secrets.AWS_ROLE_TO_ASSUME }}
          aws-region: us-west-2

      - uses: anthropics/claude-code-action@v1
        with:
          github_token: ${{ steps.app-token.outputs.token }}
          use_bedrock: "true"
          claude_args: '--model us.anthropic.claude-sonnet-4-6'
```

### E. GitLab CI/CD quick setup (.gitlab-ci.yml)

Source: https://code.claude.com/docs/en/gitlab-ci-cd.md § Setup > Quick setup, step 2 (beta; see the NOTE at the top of the page)

```yaml
stages:
  - ai

claude:
  stage: ai
  image: node:24-alpine3.21
  # Adjust rules to fit how you want to trigger the job:
  # - manual runs
  # - merge request events
  # - web/API triggers when a comment contains '@claude'
  rules:
    - if: '$CI_PIPELINE_SOURCE == "web"'
    - if: '$CI_PIPELINE_SOURCE == "merge_request_event"'
  variables:
    GIT_STRATEGY: fetch
  before_script:
    - apk update
    - apk add --no-cache git curl bash
    - curl -fsSL https://claude.ai/install.sh | bash
    # The installer places claude in ~/.local/bin, which isn't on PATH in this image
    - export PATH="$HOME/.local/bin:$PATH"
  script:
    # Optional: start a GitLab MCP server if your setup provides one
    - /bin/gitlab-mcp-server || true
    # Use AI_FLOW_* variables when invoking via web/API triggers with context payloads
    - echo "$AI_FLOW_INPUT for $AI_FLOW_CONTEXT on $AI_FLOW_EVENT"
    - >
      claude
      -p "${AI_FLOW_INPUT:-'Review this MR and implement the requested changes'}"
      --permission-mode acceptEdits
      --allowedTools "Bash Read Edit Write mcp__gitlab"
      --debug
```

## UNVERIFIED (kept out of the lesson)

- Code Review pricing and per-review cost. The Code Review costs page (code-review-costs.md) was not fetched, and the pages read gave no dollar figures.
- Code Review setup details, such as repo selection and when reviews run. The setup page (code-review-setup.md) was not fetched.
- Code Review general-availability status. The fetched page gives plan availability (Team and Enterprise) but no GA or beta label, so GA is not confirmed.
- The full action input list. The docs link to the action repo's docs/usage.md#inputs, which was not fetched.
- Prompt-injection defence for untrusted PR text inside the action. The action's own security doc (github.com/anthropics/claude-code-action/blob/main/docs/security.md) was not fetched. The code.claude.com security page has general prompt-injection guidance but no CI-specific rule for PR text.
- Whether passing `--bare` through `claude_args` changes CLAUDE.md loading inside the action. The headless page documents `--bare` for `claude -p`; the action page does not say how it interacts with `claude_args`.
- A generic CI YAML that runs `claude -p` directly with `ANTHROPIC_API_KEY`. No such example appears on the headless page. The GitLab job is the only verbatim shell-level CI example.
- Whether `/install-github-app` needs a specific Claude Code version. The github-actions page does not state one. Confirm on 2.1.333 with `/install-github-app` in a test repo before claiming it works.
- Actual GitHub Actions minute rates and API token prices. The pages link out to GitHub billing and Anthropic pricing and give no numbers.
- Model IDs in the examples (`claude-sonnet-5`, `claude-opus-5-5`, `us.anthropic.claude-sonnet-4-6`). They appear only as examples. Availability on your account, provider, or region is not confirmed.
- Pinned action versions (`actions/checkout@v6`, `actions/create-github-app-token@v2`, `aws-actions/configure-aws-credentials@v4`, `google-github-actions/auth@v2`, `azure/login@v2`). They are as written on 2026-12-02 and may change.
- Whether the GitLab `claude.ai/install.sh` installer path is the current recommended install. It appears in the docs' example only; it was not run.
- Whether the GitLab integration has left beta. The fetched page says it is beta.

## Version-sensitive (flag in the lesson)

- Review workflow comments: before v2.1.229, Claude's review went only to the workflow run log; from v2.1.229 it posts on the PR (github-actions § Quick setup).
- `--permission-prompts none` needs Claude Code v2.1.259 or later (headless § Turn off permission prompts, NOTE block).
- `claude -p` runs start in Manual mode when nothing sets a permission mode, from v2.1.302 (headless § Auto-approve tools).
- Bare mode behaviour changed before v2.1.286: earlier, interactive `--bare` connected MCP servers and sent system reminders. The docs say `--bare` "will become the default for `-p` in a future release" (headless § Start faster with bare mode).
- Keyless Console sign-in (`/login` > Anthropic Console account) needs v2.1.242 or later (authentication § Sign in without an API key).
- Before v2.1.290 the login prompt appeared during setup even when signed in (authentication § Login prompt still appears).
- Action version: `anthropics/claude-code-action@beta` is the old reference; the current one is `@v1`. Changing `@beta` to `@v1` also needs the input renames listed in github-actions § Upgrade from beta.
- Code Review is documented for Team and Enterprise plans only (code-review § Availability). Cloud sessions and auto-fix need Pro, Max, Ultra, Team, or Enterprise with premium or Chat + Claude Code seats (claude-code-on-the-web § intro NOTE).
- `CLAUDE_CODE_OAUTH_TOKEN` is a one-year token from `claude setup-token`, valid for Pro, Max, Ultra, Team and Enterprise plans (authentication § Generate a long-lived token).
- The `auth status --text` "Sign-in ends" line needs v2.1.318 or later (authentication § Check when a stored login ends). Not needed for CI, but relevant to long unattended runs.
- Scheduled workflows: GitHub runs them only from the default branch, and public-repo schedules are disabled after 60 days without activity (github-actions § Run on a schedule). This is a GitHub rule, not a Claude Code version.
- The GitLab integration is beta (gitlab-ci-cd NOTE at the top). Flags may vary by `@anthropic-ai/claude-code` version (gitlab-ci-cd § Advanced configuration).
