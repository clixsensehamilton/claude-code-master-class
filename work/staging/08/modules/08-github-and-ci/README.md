# Module 8: GitHub and CI

Verified against Claude Code 2.1.333 on 2026-12-02

This module is for developers who already run Claude Code headless (Module 7) and now want it in
their pull requests and pipelines. You will connect a GitHub repo, answer `@claude` from issues and
PRs, run an automated review on every PR, and keep cost and access under control. About 90 minutes.

## What you'll be able to do

- Connect a GitHub repo to Claude with `/install-github-app` or by hand, and remove it again
- Write and tune a workflow that uses `anthropics/claude-code-action@v1`, in mention mode or
  automation mode, with `claude_args` and `CLAUDE.md`
- Scope secrets, permissions and triggers so a CI run costs what you expect and can't be started by
  the wrong person

## Concepts

### Which GitHub product is which

Several things share the Claude Code name on GitHub. Keep them apart:

| Product | What it is | You maintain |
|---------|------------|--------------|
| Claude Code GitHub Action (`anthropics/claude-code-action`) | Runs Claude Code inside your own GitHub workflows | The workflow YAML, the secret, the runner minutes |
| Code Review | A managed product: Claude reviews GitHub PRs on Anthropic infrastructure | No workflow file |
| Claude Code for GitLab CI/CD | A CI job that runs `claude -p`; in beta and maintained by GitLab | The `.gitlab-ci.yml` job |

The Claude GitHub App is shared by the Action, Code Review, and auto-fix for pull requests in cloud
sessions. Most of this module is about the Action, because it is the one you configure.

### Quick setup with /install-github-app

Run `claude` in the repository, then type `/install-github-app`. It sets up the authentication
secret and the workflow files for you. Before you start:

- You need **admin access** to the repository (true for the manual path too).
- The GitHub CLI must be installed and signed in with `gh auth login`. If setup reports missing
  GitHub CLI permissions, run the command it prints and start again.
- It works only with github.com repositories. On a gitlab.com or bitbucket.org remote it prints a
  notice and exits.
- It works with the Claude API and Claude subscriptions. Amazon Bedrock, Google Cloud's Agent
  Platform and Microsoft Foundry need the manual path (see "Cloud providers through OIDC").

What happens, in order:

1. It opens the Claude GitHub App page (github.com/apps/claude). Install the app, give it access to
   the repository, return to Claude Code and press Enter.
2. Select "Set up GitHub Actions workflows". You can deselect the `@claude` mentions workflow or the
   pull request review workflow. If `claude.yml` already exists, you get an update prompt instead;
   "Skip workflow update (configure secrets only)" keeps your file.
3. Choose a credential: a long-lived token from your Claude subscription, or a pasted API key. If
   Claude Code already has an API key, this question is skipped. By default the secret is saved as
   `ANTHROPIC_API_KEY` (API key) or `CLAUDE_CODE_OAUTH_TOKEN` (subscription token).
4. Claude Code pushes a branch with the workflow files, already wired to your secret, and opens
   GitHub with a pull request. **The workflows are not on until you create and merge that PR.**

Esc stops setup. Claude Code finishes the change it is writing and starts no new ones, and the
closing message lists what already happened, such as a pushed branch or a saved secret. Read that
message: a saved secret stays saved.

### Manual setup

Use the manual path when you don't run Claude Code locally, when the command fails, or when you
want full control. Three steps:

1. **Install the Claude GitHub App** on the repository.
2. **Add a secret.** Either `ANTHROPIC_API_KEY` (an API key from the Claude Console,
   platform.claude.com) or `CLAUDE_CODE_OAUTH_TOKEN`. Generate the token locally with
   `claude setup-token`: it opens the browser login, prints a one-year OAuth token and does not
   save it. Tokens are available on Pro, Max, Ultra, Team and Enterprise plans.
3. **Add a workflow.** The docs say to copy `examples/claude.yml` from the claude-code-action
   repository into `.github/workflows/`. As committed it responds to `@claude` mentions and
   authenticates with `ANTHROPIC_API_KEY`. The minimal workflow in "The action and its inputs" does
   the same job.

Pass the secret to the matching input: `anthropic_api_key` for an API key, or
`claude_code_oauth_token: ${{ secrets.CLAUDE_CODE_OAUTH_TOKEN }}` in place of the
`anthropic_api_key` line for a token. To test, tag `@claude` in an issue or PR comment.

**Organizations.** Install the app once at org level (all repositories or a selected list) and store
the secret as an organization-level Actions secret. Use an API key there, not an OAuth token: an
OAuth token is tied to the subscription of the person who ran `claude setup-token`. To avoid a
stored long-lived secret altogether, the action supports workload identity federation with the
inputs `anthropic_federation_rule_id`, `anthropic_organization_id` and, optionally,
`anthropic_service_account_id` and `anthropic_workspace_id`; the job then needs `id-token: write`.

**Removing it.** Delete the workflow files (`claude.yml`, and `claude-code-review.yml` if you chose
it), delete the secret, and uninstall the app only if no other Claude feature uses it. Deleting a
secret does not revoke the credential: delete the key in the Claude Console too.

### The action and its inputs

The action is `anthropics/claude-code-action`, and the docs reference it as `@v1`. This is the
minimal workflow from the docs. It answers `@claude` in issue comments and PR review comments:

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

Read it line by line. The job-level `if:` skips runs for comments without `@claude`. `id-token:
write` is needed for the default GitHub App auth, and `actions: read` lets Claude read CI results on
PRs. The checkout gives Claude a local copy to work in. (`actions/checkout@v6` is the version the
docs showed on 2026-12-02; pinned versions of other actions can change.)

The inputs you will use most:

| Input | What it does |
|-------|--------------|
| `prompt` | Instructions, as plain text or a skill invocation. Omit it and Claude responds to the trigger phrase instead |
| `claude_args` | Any Claude Code CLI arguments |
| `anthropic_api_key` / `claude_code_oauth_token` | The credential. Not used for Bedrock, Agent Platform or Foundry |
| `github_token` | Token for GitHub operations. Omit it and the action authenticates as the Claude GitHub App |
| `trigger_phrase` | Defaults to `@claude` |
| `settings` | A JSON string or file path |
| `plugin_marketplaces`, `plugins` | Newline-separated lists, installed before the run (`plugin-name@marketplace-name`) |
| `use_bedrock`, `use_vertex`, `use_foundry` | Use a cloud provider |

The full input list lives in the action repo's own docs, which this module does not cover.

**Upgrading from `@beta`.** Change the reference to `@v1`, remove the `mode` input (mode is now
detected automatically), rename `direct_prompt` to `prompt`, move `max_turns` and `model` into
`claude_args`, and turn `custom_instructions` into `--append-system-prompt`.

### Mention mode and automation mode

The `prompt` input decides how the action behaves:

- **Interactive (mention) mode, no `prompt`.** Claude waits for `@claude` in an issue or PR
  comment, a PR review, or the body or title of a newly opened issue, then replies.
- **Automation mode, with a `prompt`.** Claude runs on the workflow's own trigger (a PR event, a
  schedule) without waiting for a mention, subject to the actor checks. Results go to the workflow
  run log by default. It can post to the issue or PR when the prompt directs it to and it has a
  tool that can post.

The trade-off:

| | Mention mode | Automation mode |
|-|--------------|-----------------|
| Who starts a run | A person with write access, by typing `@claude` | The trigger: every matching PR event, or a schedule |
| Cost | Only when someone asks | Every matching event, whether anyone reads the result or not |
| Tools | Claude replies on the thread it was called from | A plain-text prompt gets no shell or GitHub API access until you grant tools |
| Good for | Questions, one-off fixes, "turn this issue into a PR" | Reviews on every PR, daily reports, recurring chores |

Two gotchas for automation mode. GitHub runs scheduled workflows only from the default branch, and
in public repos a schedule is disabled after 60 days without repository activity. And to grant
tools you either list them with `--allowedTools` in `claude_args` or add a `permissions.allow` rule
in the `settings` input.

The `prompt` can also be a skill: `/skill-name` for one in `.claude/skills/` (run
`actions/checkout` first, so the skill is on disk), or `/plugin-name:skill-name` for a plugin.

### What @claude can do

The docs say the action can analyze code, implement changes and push commits, turn issues into pull
requests, fix bugs from a comment, or automate recurring tasks. Their example requests:

```text
@claude implement this feature based on the issue description
@claude how should I implement user authentication for this endpoint?
@claude fix the TypeError in the user dashboard component
```

Claude replies in a comment on the same issue or PR and updates that comment as it works.

Rules for the trigger:

- The phrase must be a whole word. `/claude` or `@claude-bot` does not trigger it.
- On issue and PR events the commenter needs write access. `allowed_non_write_users` (together
  with your own `github_token`) lets named users without write access trigger it.
- On every event the action rejects bot actors unless they are listed in `allowed_bots`. That
  includes scheduled runs, which GitHub attributes to the user who last changed the cron.

Both the job's `if:` and the action's own write-access and actor checks gate a run.

### Automated PR review

You have two routes to a review on every PR.

**Your own workflow, in automation mode.** The docs' example installs the `code-review` plugin and
runs its skill on each PR event:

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

The `--comment` flag posts the review to the PR, and `--allowedTools` grants exactly one tool, the
one that creates inline comments. Compare the `permissions:` block with the mention workflow: read
only, plus `id-token: write`. On public repositories GitHub withholds secrets from runs triggered by
fork pull requests, so this workflow runs only on same-repo branches.

The review workflow that quick setup writes changed behaviour by version: before v2.1.229 Claude's
review went only to the workflow run log; from v2.1.229 it posts on the PR.

**Code Review, the managed product.** No workflow to maintain. What the docs say about it:

- It runs in four stages: Find (several agents in parallel), Verify (filters false positives),
  Rank (dedupe and sort by severity), Post. By default it focuses on correctness: bugs that would
  break production.
- Each review leaves inline comments, a summary in the review body, and a check run named "Claude
  Code Review" that does not conclude as a failure. A review by itself does not approve or block a
  PR.
- It is read-only on the repo and does not push commits. It does not build or run your code; it
  reads the diff and the surrounding code.
- Where reviews run automatically, opening or pushing to a PR can start one, except on drafts and
  forks. A person with write access can comment `@claude review`.
- `REVIEW.md` (and `CLAUDE.md`) customize what it flags. `REVIEW.md` is read from the base or
  default branch, never from the PR's own changes.
- Levels: Quick (lightest, cheapest), Standard (default), Deep (most thorough, costliest).
- Plans: Team and Enterprise, on GitHub (including GitHub Enterprise Server). Not available for
  organizations with Zero Data Retention or the HIPAA configuration, and not yet for customer-managed
  encryption keys. An Owner of the Claude organization turns it on from the Set up Code Review page.

Pricing and setup details are on pages this module does not cover. Other routes to a review: run
`/code-review` in a session (any plan), or write a reviewer subagent or skill (Module 5).

### Configuring with claude_args and CLAUDE.md

`claude_args` accepts any Claude Code CLI argument. The ones the docs call common: `--max-turns`,
`--model`, `--mcp-config`, `--allowedTools` (alias `--allowed-tools`) and `--debug`. Module 7
covers what each one does. The docs' example:

```yaml
claude_args: "--max-turns 5 --model claude-sonnet-5 --mcp-config /path/to/config.json"
```

For several arguments, a YAML block keeps them readable, as in the docs' scheduled-report example:

```yaml
claude_args: |
  --model claude-opus-5-5
  --allowedTools "mcp__github__list_commits,mcp__github__list_issues"
```

Without `--model`, the Claude Code default model is used. The model IDs above are the docs'
examples; check which models your account or provider offers before you pin one.

**CLAUDE.md in CI.** Put project standards in `CLAUDE.md` at the repository root: code style, review
criteria, rules. Claude follows it when creating PRs and responding to requests (Module 3 covers
writing one). Keep it concise, because Claude reads it on every run, and every run is billed.

**Rehearse locally.** A CI step is Claude Code with arguments. Before you commit a `claude_args`
change, run the same flags headless in your checkout (Module 7):

```bash
claude -p "Read calc/ops.py and suggest one missing test. Don't change any files." \
  --max-turns 5 --allowedTools "Read"
```

It reads your local `CLAUDE.md` the same way, so you see the effect of a rule before CI pays for it.
It is not an exact copy of the CI run: the action adds its own GitHub tools and trigger context.

### Cost controls

Each run consumes two things: GitHub Actions minutes (on GitHub-hosted runners) and API tokens.
With an OAuth token, runs use your subscription instead of API billing. The levers the docs list:

- **Specific `@claude` requests** and **issue templates**, so Claude doesn't explore.
- **A concise `CLAUDE.md`**, read on every run.
- **`--max-turns`** in `claude_args`, which limits iterations. Set it too low and Claude stops before
  the job is done; rehearse locally to find a number that fits.
- **`--model`**, so routine work doesn't run on your most expensive model.
- **Workflow-level timeouts** and **GitHub concurrency controls** (both GitHub settings).

The biggest lever is the trigger. A review on `synchronize` runs on every push to a PR. A mention
runs only when asked. For tracking, the docs link the analytics dashboard and monitoring pages from
their Manage costs section.

### Permissions and secrets

Least privilege, step by step:

- **Secrets, never files.** Never commit API keys or OAuth tokens. Store them as GitHub Secrets
  and reference them, as in `anthropic_api_key: ${{ secrets.ANTHROPIC_API_KEY }}`.
- **Workflow permissions.** Grant only what the job needs. The review example needs read only (plus
  `id-token: write`); the mention example asks for write because Claude may push and comment.
- **App permissions.** The action relies on three app permissions: Contents, Issues and Pull
  requests, each read and write. The official app requests many more (Actions, Workflows,
  Administration read, and others), and GitHub won't let you accept a subset. For a narrower app,
  create a custom GitHub App with just those three. A custom app covers only the Action; Code Review
  and web auto-fix still need the official app.
- **Review before merge.** The docs say to review Claude's changes before merging.

One trap: if the workflow passes `github_token: ${{ secrets.GITHUB_TOKEN }}`, GitHub will not
trigger CI workflows on Claude's commits. Remove that line so the action authenticates as the app,
or pass a custom app token.

### Untrusted input and what can go wrong

A public repo means strangers can write issues, comments and PRs that Claude may read. What the docs
give you:

- **Who can trigger.** Write access is required on issue and PR events, and bots are rejected
  unless listed in `allowed_bots`, which also prevents reply loops. Widen either list deliberately.
- **Fork PRs.** On public repos GitHub withholds secrets from fork-PR runs.
- **General guidance.** The security page says "Avoid piping untrusted content directly to Claude",
  to review suggested commands before approval, and to verify changes to critical files. For
  untrusted content it advises running scripts and tool calls in a VM.
- **Other automation.** If your repo has comment-triggered workflows on `issue_comment`, Claude's
  replies (for example from auto-fix in cloud sessions) can trigger them. Review that automation
  first.

The action's own security guide is linked from the GitHub Actions page; this module did not verify
it, so read it before you open the action to untrusted contributors.

If you run `claude -p` yourself in CI instead of the action, two rules from the headless docs
matter. Without `--bare`, a `-p` session runs the hooks in the project's `.claude/settings.json` and
connects the servers in `.mcp.json`, even in a folder you haven't trusted, with no trust dialog. On
a checkout of someone else's PR, that is their config. And `--bare` does not read
`CLAUDE_CODE_OAUTH_TOKEN`, so authenticate with `ANTHROPIC_API_KEY` or `apiKeyHelper`.

### Cloud providers through OIDC

To bill through Amazon Bedrock, Google Cloud's Agent Platform (formerly Vertex AI) or Microsoft
Foundry, use the manual path; quick setup doesn't cover them. All three authenticate with OIDC
identity federation, so no static cloud credentials are stored in the repo.

| Provider | Action input | Secrets | Auth step in the example |
|----------|--------------|---------|--------------------------|
| Bedrock | `use_bedrock: "true"` | `AWS_ROLE_TO_ASSUME` | `aws-actions/configure-aws-credentials@v4` |
| Agent Platform | `use_vertex: "true"` | `GCP_WORKLOAD_IDENTITY_PROVIDER`, `GCP_SERVICE_ACCOUNT` | `google-github-actions/auth@v2` |
| Foundry | `use_foundry: "true"` | `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID` | `azure/login@v2` |

All three workflows need `id-token: write`. You also need permission to create the cloud side
(IAM roles and an OIDC provider, Workload Identity Federation resources, or a Microsoft Entra app),
model access on the provider, and a trust condition limited to your repo. `anthropic_api_key` is
not used. When OIDC fails, check `id-token: write`, that the repo in the trust condition matches
exactly, and that the secret names match.

**Public repos:** any user's comment with the trigger phrase starts the workflow, and the credential
steps run before the action checks write access. That creates audit-log entries and uses minutes.
Add a step that checks the commenter's write access before the credential steps.

### GitLab CI/CD (beta)

"Claude Code for GitLab CI/CD is currently in beta", and features may change. GitLab maintains it.
The quick setup: add `ANTHROPIC_API_KEY` as a masked CI/CD variable (Settings > CI/CD > Variables),
then add a Claude job to `.gitlab-ci.yml`. The job installs Claude Code and runs it headless; its
core is:

```yaml
    - >
      claude
      -p "${AI_FLOW_INPUT:-'Review this MR and implement the requested changes'}"
      --permission-mode acceptEdits
      --allowedTools "Bash Read Edit Write mcp__gitlab"
      --debug
```

Mention-driven runs need a project webhook for "Comments (notes)" and a listener that calls the
pipeline trigger API when a comment contains `@claude`. It supports the Claude API, Bedrock (OIDC)
and Agent Platform (Workload Identity Federation). Costs are runner minutes plus API tokens; set
`--max-turns` and a job `timeout`. The docs warn that flags may vary by version and suggest running
`claude --help` in the job.

## Demo script

About 15 minutes, on a throwaway GitHub repo you control (never a production repo), with admin
access, `gh` signed in, and the Claude GitHub App not yet installed. Prepare an issue titled
"Divide by zero message" in the repo beforehand.

1. Start Claude in the repo and run quick setup.

   ```bash
   cd path/to/test-repo
   claude
   ```

   ```text
   /install-github-app
   ```

   Expected: the browser opens the Claude GitHub App page. Install it on this repo only, return and
   press Enter. Select "Set up GitHub Actions workflows" and keep both workflows. Pick a credential
   and say which secret name it creates. Claude Code pushes a branch and opens a PR.

2. Open the PR it created and read `claude.yml` aloud: the triggers, the `if:`, the `permissions:`
   block, and the `@v1` reference. Then merge it.

   Expected: two files under `.github/workflows/`. Point out that nothing runs until the merge.

3. On the prepared issue, comment:

   ```text
   @claude how should I make the error message for dividing by zero clearer? Don't change any files yet.
   ```

   Expected: a run starts under the Actions tab. Claude posts a comment on the issue and updates it
   as it works. Open the run log and show the Claude step.

4. Show a trigger that does not fire. Comment:

   ```text
   /claude what does this repo do?
   ```

   Expected: no run, or the job is skipped. The phrase must be a whole word, `@claude`.

5. Open a PR from a branch in the same repo with a one-line change, for example removing the
   divide-by-zero check.

   Expected: the review workflow starts on `opened`. On v2.1.229+ the review posts on the PR; the
   run log shows it either way.

6. Tighten the mention workflow. Edit `claude.yml` on a branch:

   ```yaml
          claude_args: "--max-turns 5"
   ```

   Then rehearse the same cap locally:

   ```bash
   claude -p "Read the code and suggest one missing test. Don't change any files." --max-turns 5 --allowedTools "Read"
   echo $?
   ```

   Expected: a suggestion, then `0`. Explain that CI pays for every turn, and that the cap stops a
   runaway job.

7. Clean up in front of the room: delete the workflow files, delete the secret, delete the API key
   in the Claude Console, and uninstall the app if nothing else uses it.

## Common mistakes

- **Expecting the workflows to run before the setup PR is merged.** Quick setup opens a PR; create
  and merge it to turn the workflows on.
- **Typing `/claude` or `@claude-bot`.** The trigger phrase must be the whole word `@claude` (or
  your `trigger_phrase`), from a user with write access.
- **Passing `github_token: ${{ secrets.GITHUB_TOKEN }}`.** GitHub then won't trigger CI on
  Claude's commits. Remove the line so the action authenticates as the app.
- **Keeping `@beta` inputs.** On `@v1`, `direct_prompt` is `prompt`, and `max_turns` and `model`
  go into `claude_args`. Remove `mode`.
- **A plain-text `prompt` that can't do anything.** In automation mode Claude gets no shell or
  GitHub API access until you grant tools with `--allowedTools` or `permissions.allow`.
- **An OAuth token as an org secret.** It is tied to one person's subscription. Use an API key.
- **Deleting the secret and calling it revoked.** It isn't. Delete the key in the Claude Console.
- **Testing on a production repo.** Use a throwaway repo, and remove the workflows, secret and app
  afterwards.

## Checkpoint

1. You ran `/install-github-app`, but `@claude` comments do nothing. Name two likely causes.
2. What decides whether the action runs in mention mode or automation mode, and where do
   automation-mode results go by default?
3. Name three ways to cap what a CI run costs.
4. Your review workflow works on PRs from teammates' branches but not from forks of your public
   repo. Why?
5. Why use an API key, not an OAuth token, for an organization-level secret, and what must you do
   besides deleting a secret to retire a key?

<details><summary>Answers</summary>

1. Any two of: the setup PR wasn't merged, so the workflows aren't on; the comment didn't use the
   whole word `@claude`; the commenter lacks write access; the secret is missing or misnamed.
2. The `prompt` input. Without it, Claude waits for the trigger phrase; with it, Claude runs on the
   workflow's trigger. Results go to the workflow run log by default.
3. Any three of: `--max-turns` and `--model` in `claude_args`, a concise `CLAUDE.md`, specific
   requests and issue templates, workflow-level timeouts, concurrency controls, and narrower
   triggers.
4. On public repos GitHub withholds secrets from runs triggered by fork PRs, so the workflow runs
   only on same-repo branches.
5. An OAuth token is tied to the subscription of the person who ran `claude setup-token`. Deleting
   a secret does not revoke the credential, so delete the key in the Claude Console too.

</details>

## Further reading

- [Claude Code GitHub Actions](https://code.claude.com/docs/en/github-actions)
- [GitHub Actions with cloud providers](https://code.claude.com/docs/en/github-actions-cloud-providers)
- [Code Review](https://code.claude.com/docs/en/code-review)
- [Claude Code GitLab CI/CD](https://code.claude.com/docs/en/gitlab-ci-cd)
- [Run Claude Code programmatically (headless)](https://code.claude.com/docs/en/headless)
- [Authentication](https://code.claude.com/docs/en/authentication)
- [Security](https://code.claude.com/docs/en/security)
- [Claude Code on the web](https://code.claude.com/docs/en/claude-code-on-the-web)
