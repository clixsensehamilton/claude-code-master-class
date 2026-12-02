# Module 0: Terms and a short history

Verified against Claude Code 2.1.334 on 2026-12-02

This module is for anyone starting the course with little or no AI background. Part 1 gives you
the words the rest of the course uses, so a lesson never stops to explain them. Part 2 tells how
we got here, from rule-based bots to agents that edit your code, so you can see why Claude Code
works the way it does. It takes about 30 minutes and needs no install.

## What you'll be able to do

- Explain what a model, a token and the context window are, and why the window runs out
- Tell a chatbot from an agent, and name the parts that make Claude Code an agent
- Name each way to extend Claude Code (CLAUDE.md, skills, hooks, MCP, subagents, plugins) and
  which module covers it
- Retell the path from rule-based AI to agentic engineering, and what each step changed for
  programmers

## Terms to know

You don't need to memorise these. Each one comes back in a later module, named in brackets.

### The model

- **AI (artificial intelligence):** software that does tasks we used to think needed a person.
  The term is from 1955 and has meant very different things since (Part 2).
- **LLM (large language model):** a neural network trained on a huge amount of text to predict
  what comes next. Claude is an LLM.
- **Model:** one trained version of an LLM. Claude comes in families: **Opus** (most capable),
  **Sonnet** (balanced) and **Haiku** (fastest, cheapest). You pick one with `/model` (Module 2).
- **Token:** the unit a model reads and writes, roughly three quarters of an English word. Limits,
  speed and cost are all counted in tokens.
- **Training cutoff:** the date the model's training data ends. Anything newer it only knows if you
  or a tool put it in front of it.
- **Hallucination:** a confident answer that is wrong, such as a function or flag that doesn't
  exist. The fix is evidence: make Claude read the file or run the test (Module 4).

### The conversation

- **Prompt:** what you type. Specific prompts with context and a way to check get better results
  (Module 2).
- **System prompt:** instructions Claude Code sends to the model before yours. You don't see it,
  but it uses tokens.
- **Context window:** everything the model can see at once: system prompt, `CLAUDE.md`, your
  messages, files it read, command output. When it fills, the oldest detail gets summarised away.
  `/context` shows what is in it (Module 2).
- **Session:** one conversation in one folder. It can be resumed later with `claude --continue`
  or `/resume` (Module 1).
- **`/clear` and `/compact`:** `/clear` starts fresh; `/compact` replaces the history with a
  summary so you keep going with more room (Module 2).
- **Effort and thinking:** how long the model reasons before it answers. Set with `/model` or
  `/effort`, not with magic words like "think hard" (Module 2).

### The agent

- **Chatbot:** answers in text. You copy the code, run it and paste back the errors.
- **Agent:** a model that can use tools in a loop until a goal is met. Claude Code is an agent.
- **Tool:** an action the model can ask for: read a file, edit a file, run a shell command, search
  the web. Claude Code runs the tool and hands the result back.
- **Agentic loop:** think, call a tool, read the result, decide the next step, repeat. Module 4
  turns it into a habit: explore, plan, implement, verify.
- **Permission mode:** how much Claude may do without asking. `default` asks for anything beyond
  reading; `acceptEdits` also edits files; `plan` only reads; `auto` lets a classifier decide.
  Switch with Shift+Tab (Module 1).
- **Plan mode:** Claude explores and writes a plan, and changes nothing until you approve it
  (Module 4).

### Memory and instructions

- **`CLAUDE.md`:** a markdown file of standing instructions loaded at the start of every session:
  build commands, conventions, things to avoid. `/init` writes a first draft (Module 3).
- **Auto memory:** notes Claude writes for itself between sessions (Module 3).
- **Settings:** JSON files that set permissions, models and hooks, at user, project and local
  scope (Module 5).

### Extending Claude Code

- **Slash command:** a command typed after `/`, such as `/help` or `/compact`.
- **Skill:** a folder with a `SKILL.md` that teaches Claude a task. Claude loads it when the task
  comes up, or you run it as `/skill-name` (Module 5).
- **Hook:** a script that runs every time an event happens, such as before a file edit. Use it
  for rules that must never be skipped (Module 5).
- **MCP (Model Context Protocol):** an open standard for connecting tools and data, such as a
  database, a browser or an issue tracker (Module 6).
- **Subagent:** a helper agent with its own context window. It does one job and returns a short
  report, so your main context stays clean (Module 6).
- **Plugin:** a package of skills, hooks, subagents and MCP servers you can share with a team
  (Module 10).

### Safety nets and git

- **Checkpoint and rewind:** Claude Code saves file state before edits. Esc Esc or `/rewind` goes
  back (Module 4).
- **Repository (repo), branch, commit, diff:** git basics. Work on a branch, read the diff, commit
  small steps. Git is your undo button for anything a checkpoint misses.
- **Pull request (PR):** a proposed change other people review before it is merged (Modules 4
  and 8).
- **Worktree:** a second checkout of the same repo, so two agents can work at once without
  colliding (Module 9).

### Running without you

- **Headless mode:** `claude -p "..."` runs one task and prints the result, for scripts and CI
  (Module 7).
- **Agent SDK:** a library for building your own agents on the same loop that powers Claude Code
  (Module 7).
- **Background agent:** an agent that keeps working while you do something else (Module 9).

## A short history of AI in programming

Every step below changed what a programmer does to get a computer to help. Dates are the year
the idea became public.

### Timeline at a glance

Each era has a year it started. None of them ended: each one still runs underneath the next.

| Started | Era | The big idea |
|---------|-----|--------------|
| 1956 | Rule-based AI and chatbots | Write every rule by hand (ELIZA, 1966) |
| 1958 | Neural networks | A neuron that learns from examples (perceptron) |
| 1980 | Expert systems | Thousands of if-then rules from human experts |
| 1986 | Machine learning | Networks learn from mistakes (backpropagation) |
| 2012 | Deep learning | Big networks, big data, GPUs (AlexNet) |
| 2017 | Transformers | Every word attends to every other word |
| 2018 | GPT and LLMs | Pre-train once on lots of text, then reuse |
| 2020 | Prompt engineering | Few-shot prompts instead of training (GPT-3) |
| 2021 | AI pair programming | Completions in your editor (Copilot) |
| 2022 | Chat assistants | ChatGPT; Claude follows in 2023 |
| 2023 | Tool use and agents | Models call functions and take steps |
| 2024 | MCP | An open standard for connecting tools |
| 2025 | Vibe coding and terminal agents | Claude Code edits your repo |
| 2025 | Context engineering | Choose everything the model sees |
| 2026 | Agentic engineering | Engineers direct and verify agents |

### Rules and symbols (1943 to the 1960s)

- **1943:** McCulloch and Pitts describe an artificial neuron as simple logic.
- **1950:** Alan Turing asks "Can machines think?" and proposes the imitation game, later called
  the Turing test.
- **1956:** the Dartmouth workshop. John McCarthy's 1955 proposal coined "artificial
  intelligence".
- **1958:** Frank Rosenblatt's perceptron, a neuron that learns from examples. McCarthy creates
  LISP, the language of AI research for decades.
- **1966:** ELIZA, Joseph Weizenbaum's chatbot at MIT. It matched keywords and echoed them back
  as questions. People confided in it anyway.

How you programmed AI: you wrote every rule by hand.

### Winters and expert systems (1970s to early 1990s)

- **1969:** Minsky and Papert's book *Perceptrons* shows the limits of one-layer networks.
  Interest in neural networks fades.
- **1972:** Prolog: you state facts and rules, and the computer searches for answers.
- **1973 to 1980:** the first **AI winter**. Promises outran results (the UK's Lighthill report,
  1973) and funding was cut.
- **1970s to 1980s:** **expert systems** such as MYCIN (medical diagnosis) and XCON (DEC's
  computer configuration tool) hold thousands of if-then rules written with human experts.
- **1987 to early 1990s:** the second AI winter. Expert systems were costly to maintain and
  brittle, and the Lisp machine market collapsed.

How you programmed AI: you interviewed experts and typed their knowledge in as rules.

### Learning from data (1986 to 2011)

- **1986:** Rumelhart, Hinton and Williams popularise **backpropagation**, the way multi-layer
  neural networks learn from their mistakes.
- **1989:** Yann LeCun's convolutional network reads handwritten zip codes.
- **1997:** IBM's Deep Blue beats Kasparov at chess with search and hand-tuned rules, not
  learning. The same year, LSTM networks give models a longer memory for sequences.
- **Late 1990s to 2000s:** statistical **machine learning** goes to work quietly: spam filters,
  search ranking, recommendations. Programmers get IDE autocomplete, built from the type system
  rather than learned.
- **2006:** Hinton's group revives deep networks; "deep learning" catches on.

How you programmed AI: you collected labelled examples and picked features; the model learned the
rules.

### Deep learning (2012 to 2016)

- **2009:** ImageNet, a dataset of millions of labelled images.
- **2012:** AlexNet wins the ImageNet contest by a wide margin, trained on GPUs. Deep learning
  takes over.
- **2013:** word2vec turns words into vectors, so meaning becomes maths ("king − man + woman ≈
  queen").
- **2014:** sequence-to-sequence models and **attention** improve machine translation.
- **2016:** DeepMind's AlphaGo beats Lee Sedol at Go.

How you programmed AI: you designed network architectures and trained them on GPUs.

### The transformer (2017)

- **2017:** Google researchers publish "Attention Is All You Need". The **transformer** drops
  step-by-step reading: every word looks at every other word at once, so training runs in
  parallel and scales to huge datasets. Almost every modern LLM, Claude included, is a
  transformer.

### GPT and scale (2018 to 2020)

- **2018:** OpenAI's **GPT** (generative pre-trained transformer) and Google's BERT. Pre-train on
  lots of text once, then adapt to many tasks.
- **2019:** GPT-2 writes convincing paragraphs. Tools such as TabNine use GPT-2 to complete code.
- **2020:** **scaling laws** show models improve predictably with more data, parameters and
  compute. **GPT-3** (175 billion parameters) does new tasks from a few examples in the prompt.

How you programmed AI: you stopped training. You wrote text that set up the task.

### Prompt engineering (2020 to 2022)

- **Few-shot prompting:** show the model two or three examples, and it continues the pattern.
- **2022:** chain-of-thought prompting: asking the model to show its working improves reasoning.
- **2022:** InstructGPT shows **RLHF** (training on human feedback) makes models follow
  instructions. Anthropic's Constitutional AI trains with a written set of principles.
- **Prompt engineering** becomes a job title: the craft of wording a request for the best answer.

### Copilot and ChatGPT (2021 to 2023)

- **2021:** OpenAI's Codex, a GPT model trained on code, and the **GitHub Copilot** preview.
  AI completes whole functions in your editor. Anthropic is founded.
- **2022 (November):** **ChatGPT**. Chatting with a model goes mainstream.
- **2023 (March):** GPT-4 and the first **Claude** model ship. Developers paste code into chat,
  copy answers back and run them. The human is the loop.

### Tools and agents (2022 to 2024)

- **2022:** the ReAct paper: models that alternate reasoning and actions (tool calls) solve more
  tasks.
- **2023:** **tool use** (function calling) arrives in model APIs. AutoGPT and similar projects
  try fully autonomous agents; they wander and loop. SWE-bench starts measuring whether models can
  fix real GitHub issues. Retrieval-augmented generation (**RAG**), fetching documents into the
  prompt, becomes standard.
- **2024:** reasoning models that think before answering. Devin is pitched as an "AI software
  engineer". Anthropic ships computer use (Claude operates a screen) and, in November, the **Model
  Context Protocol (MCP)** as an open standard for connecting tools.

How you programmed with AI: you gave the model tools and let it take steps, but the results were
uneven.

### The terminal agent (2025)

- **February 2025:** Andrej Karpathy names **vibe coding**: describe what you want, accept what
  comes back, don't read the code. Fine for throwaway projects, risky for real ones.
- **February 2025:** **Claude Code** launches as a research preview, alongside Claude 3.7 Sonnet:
  an agent in your terminal that reads the repo, runs commands and edits files.
- **May 2025:** Claude Code is generally available with the Claude 4 models.
- **Later in 2025:** hooks, subagents, the Agent SDK, skills and plugins turn it from a tool into
  a platform you shape (Modules 5 to 10).

### Context engineering (2025)

- **June 2025:** Shopify's Tobi Lütke and Andrej Karpathy argue **context engineering** describes
  the skill better than prompt engineering: filling the context window with just the right
  information for the next step.
- In Claude Code that means `CLAUDE.md`, `@` file mentions, skills that load on demand, subagents
  that keep noise out, and `/clear` between tasks (Modules 2, 3, 5 and 6).

### Agentic engineering (2026)

- **February 2026:** a year after coining vibe coding, Karpathy suggests **agentic engineering**
  as the name for the serious version: agents write most of the code, and engineers direct,
  constrain and verify them.
- The work shifts to: writing clear goals and plans, giving agents checks they can run (tests,
  linters, hooks), running several agents in parallel, wiring them into CI, and reviewing what
  they produce (Modules 4 and 7 to 12).

### What comes next

No one knows, so treat this as a guess. The trends to watch:

- Agents that run longer, on bigger tasks, with less supervision
- Verification as the bottleneck: tests, reviews and guardrails decide how much you can trust
- Teams of agents with roles, coordinated by people
- Shared standards (such as MCP) for how agents reach tools, data and each other

### What each era leaves you

| Started | Era | You told the computer | Still true today |
|---------|-----|-----------------------|------------------|
| 1956 | Rules | every rule | Hooks and permissions are hard rules |
| 1986 | Machine learning | examples | Show Claude an example of what you want |
| 2020 | Prompting | a well-worded request | Specific prompts still win |
| 2025 | Context | the right information | `CLAUDE.md`, `@` files, `/clear` |
| 2025 | Agents | a goal and a way to check it | Tests and plans keep agents honest |

## Common mistakes

- Treating Claude Code like a chatbot and pasting code into it. Let it read the files itself.
- Thinking more context is always better. A focused window beats a full one.
- Trusting an answer because it sounds sure. Ask for evidence: a test run, a file and line.
- Vibe coding on code you have to maintain. Read the diff before you accept it.

## Checkpoint

1. What is a token, and why does it matter for a long session?
2. What makes Claude Code an agent rather than a chatbot?
3. Which would you use for a rule that must run before every file edit: a line in `CLAUDE.md` or a
   hook?
4. What did the 2017 transformer paper change?
5. How is context engineering different from prompt engineering?

<details><summary>Answers</summary>

1. The unit a model reads and writes, about three quarters of a word. The context window,
   usage limits and cost are counted in tokens, so long sessions fill up and need `/compact` or
   `/clear`.
2. It uses tools in a loop: it reads files, runs commands and edits code, checks the result and
   decides the next step, instead of only replying with text.
3. A hook. `CLAUDE.md` is guidance the model may not follow every time; a hook always runs.
4. It let every word attend to every other word at once, so training could run in parallel and
   scale to the huge models behind today's LLMs.
5. Prompt engineering is wording one request well. Context engineering is choosing everything the
   model sees: instructions, files, tool results and history.

</details>

## Further reading

- [Claude Code overview](https://code.claude.com/docs/en/overview)
- [How Claude Code works](https://code.claude.com/docs/en/how-claude-code-works)
- [Glossary of AI terms (Anthropic docs)](https://docs.claude.com/en/docs/about-claude/glossary)
- [Attention Is All You Need (2017)](https://arxiv.org/abs/1706.03762)
- [Model Context Protocol announcement (2024)](https://www.anthropic.com/news/model-context-protocol)
