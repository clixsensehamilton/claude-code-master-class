# Module 0 exercises

These are optional and short. Do them after Module 1 if you haven't installed Claude Code yet.

### Exercise 0.1: See the context window
**Goal:** connect "context window" and "token" to something you can see.
**Setup:** Claude Code installed (Module 1) and a session open in any repo.
**Do:**
1. Run `/context` and note the total and the biggest category.
2. Ask a question that makes Claude read a file:

   ```text
   Read the README and tell me in two sentences what this project does.
   ```

3. Run `/context` again and compare.

**Done when:** you can say which category grew and roughly by how many tokens.
**Stretch:** run `/compact`, then `/context` a third time, and explain the change.
**If stuck:** if `/context` isn't recognised, check your version with `claude --version` and update with `claude update`.

### Exercise 0.2: Agent, not chatbot
**Goal:** watch the agentic loop happen step by step.
**Setup:** a session in a repo with tests, in `default` permission mode.
**Do:**
1. Ask:

   ```text
   Find the test command for this repo, run it, and tell me how many tests pass.
   ```

2. As it works, write down each tool it calls (read, search, run) and each permission prompt.

**Done when:** you have a list of at least three tool calls and can point to where it read a result and decided the next step.
**Stretch:** ask the same thing in a chat app with no repo access and compare what you had to do yourself.
**If stuck:** if there are no tests, ask it to count the source files by language instead.
