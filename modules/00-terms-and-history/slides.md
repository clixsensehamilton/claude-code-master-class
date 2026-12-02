---
marp: true
theme: masterclass
paginate: true
---

<!-- _class: title -->

# Module 0: Terms and a short history

Claude Code Master Class

---

<!-- _class: title -->

# Part 1: Terms to know

The words every later module uses

---

## The model

<!-- see: The model -->

- **AI**: software doing tasks we thought needed a person (term from 1955)
- **LLM**: a neural network trained on text to predict what comes next
- **Model**: one trained version. Claude: **Opus** · **Sonnet** · **Haiku**
- Pick one with `/model` (Module 2)

---

## Tokens, cutoffs, hallucinations

<!-- see: The model -->

- **Token**: about ¾ of a word. Limits, speed and cost are counted in tokens
- **Training cutoff**: newer facts need a file, a tool or you
- **Hallucination**: confident and wrong, like a flag that doesn't exist
- The fix is evidence: read the file, run the test

---

## The conversation

<!-- see: The conversation -->

- **Prompt**: what you type. Specific beats vague
- **System prompt**: Claude Code's own instructions, sent before yours
- **Context window**: everything the model sees at once
- `/context` shows what's filling it

---

## Sessions and room to think

<!-- see: The conversation -->

- **Session**: one conversation in one folder. `claude --continue` resumes
- `/clear`: start fresh · `/compact`: summarise and keep going
- **Effort**: how long it thinks. Set it, don't say "think hard"

---

## Chatbot or agent?

<!-- see: The agent -->

- **Chatbot**: replies in text. You copy, run, paste the error back
- **Agent**: uses **tools** in a loop until the goal is met
- **Tool**: read, edit, run a command, search the web
- Claude Code is an agent

---

## The agentic loop

<!-- see: The agent -->

**think → call a tool → read the result → decide → repeat**

- Module 4 makes it a habit: explore, plan, implement, verify
- **Permission mode**: how much it may do without asking (Shift+Tab)
- **Plan mode**: reads and plans, changes nothing until you approve

---

## Memory and instructions

<!-- see: Memory and instructions -->

- **`CLAUDE.md`**: standing instructions loaded every session. `/init` drafts one
- **Auto memory**: notes Claude keeps between sessions
- **Settings**: JSON for permissions, models and hooks
- Modules 3 and 5

---

## Extending Claude Code

<!-- see: Extending Claude Code -->

- **Slash command**: `/help`, `/compact`, …
- **Skill**: a `SKILL.md` that teaches a task · **Hook**: a script that always runs
- **MCP**: an open standard for plugging in tools and data
- **Subagent**: a helper with its own context · **Plugin**: a shareable bundle

---

## Safety nets and git

<!-- see: Safety nets and git -->

- **Checkpoint / rewind**: Esc Esc or `/rewind` undoes edits
- **Repo · branch · commit · diff**: git is the undo for everything else
- **Pull request**: a change others review before merge
- **Worktree**: a second checkout so agents don't collide

---

## Running without you

<!-- see: Running without you -->

- **Headless**: `claude -p "..."` for scripts and CI
- **Agent SDK**: build your own agent on the same loop
- **Background agent**: keeps working while you do something else
- Modules 7 to 9

---

<!-- _class: title -->

# Part 2: A short history

From hand-written rules to agentic engineering

---

<!-- _class: timeline -->

## When each era started (1 of 2)

<!-- see: Timeline at a glance -->

| Started | Era | The big idea |
|---------|-----|--------------|
| **1956** | Rule-based AI, chatbots | Write every rule by hand |
| **1958** | Neural networks | A neuron that learns (perceptron) |
| **1980** | Expert systems | If-then rules from experts |
| **1986** | Machine learning | Learn from mistakes (backprop) |
| **2012** | Deep learning | Big networks + GPUs (AlexNet) |
| **2017** | Transformers | Every word attends to every word |
| **2018** | GPT and LLMs | Pre-train once, reuse everywhere |

---

<!-- _class: timeline -->

## When each era started (2 of 2)

<!-- see: Timeline at a glance -->

| Started | Era | The big idea |
|---------|-----|--------------|
| **2020** | Prompt engineering | Few-shot prompts, not training |
| **2021** | AI pair programming | Copilot completes functions |
| **2022** | Chat assistants | ChatGPT; Claude in 2023 |
| **2023** | Tool use and agents | Models call functions |
| **2024** | MCP | Open standard for tools |
| **2025** | Terminal agents · context engineering | Claude Code edits your repo |
| **2026** | Agentic engineering | Engineers direct and verify agents |

---

## 1956 · Rules and symbols

<!-- see: Rules and symbols (1943 to the 1960s) -->

- **1943** McCulloch & Pitts: a neuron as logic
- **1950** Turing: "Can machines think?"
- **1956** Dartmouth workshop names "artificial intelligence"
- **1958** Perceptron · LISP
- **1966** ELIZA: keyword matching that people confided in

You wrote every rule by hand.

---

## 1980 · Winters and expert systems

<!-- see: Winters and expert systems (1970s to early 1990s) -->

- **1969** *Perceptrons* shows one-layer limits
- **1973** First AI winter: promises outran results
- **1980** Expert systems boom: MYCIN, XCON, thousands of if-then rules
- **1987** Second winter: brittle and costly

You typed experts' knowledge in as rules.

---

## 1986 · Learning from data

<!-- see: Learning from data (1986 to 2011) -->

- **1986** Backpropagation: networks learn from mistakes
- **1989** LeCun reads handwritten zip codes
- **1997** Deep Blue (search, not learning) · LSTM
- **2000s** Spam filters, ranking, recommendations

You collected examples; the model learned the rules.

---

## 2012 · Deep learning

<!-- see: Deep learning (2012 to 2016) -->

- **2009** ImageNet dataset
- **2012** AlexNet wins on GPUs, by a wide margin
- **2013** word2vec: king − man + woman ≈ queen
- **2014** Attention for translation
- **2016** AlphaGo beats Lee Sedol

---

## 2017 · The transformer

<!-- see: The transformer (2017) -->

- "Attention Is All You Need" (Google)
- Every word looks at every other word at once
- Training runs in parallel, so it scales
- Nearly every modern LLM, Claude included, is a transformer

---

## 2018 · GPT and scale

<!-- see: GPT and scale (2018 to 2020) -->

- **2018** GPT-1 and BERT: pre-train once, adapt to many tasks
- **2019** GPT-2 writes paragraphs; TabNine completes code
- **2020** Scaling laws: more data + compute = predictably better
- **2020** GPT-3 learns tasks from examples in the prompt

You stopped training. You wrote text.

---

## 2020 · Prompt engineering

<!-- see: Prompt engineering (2020 to 2022) -->

- **2020** Few-shot (GPT-3): show two or three examples, it continues
- **2022** Chain-of-thought: show your working
- **2022** RLHF and Constitutional AI: models follow instructions
- Wording the request becomes a skill, then a job title

---

## 2021 · Copilot and ChatGPT

<!-- see: Copilot and ChatGPT (2021 to 2023) -->

- **2021** Codex + GitHub Copilot: whole functions in your editor
- **2021** Anthropic founded
- **2022** ChatGPT takes chat mainstream
- **2023** GPT-4 and the first Claude

You were the loop: copy, paste, run, paste the error back.

---

## 2023 · Tools and agents

<!-- see: Tools and agents (2022 to 2024) -->

- **2022** ReAct: reason, act, observe
- **2023** Tool use in APIs · AutoGPT wanders · SWE-bench · RAG
- **2024** Reasoning models · Devin · computer use
- **2024** **MCP**: one open standard for connecting tools

---

## 2025 · The terminal agent

<!-- see: The terminal agent (2025) -->

- **Feb** Karpathy names **vibe coding**: accept it, don't read it
- **Feb** **Claude Code** research preview with Claude 3.7 Sonnet
- **May** Generally available with Claude 4
- Then hooks, subagents, Agent SDK, skills, plugins

---

## 2025 · Context engineering

<!-- see: Context engineering (2025) -->

- **June** Lütke and Karpathy: context, not prompt, is the skill
- "Just the right information for the next step"
- In Claude Code: `CLAUDE.md`, `@` files, skills, subagents, `/clear`

---

## 2026 · Agentic engineering

<!-- see: Agentic engineering (2026) -->

- **Feb** Karpathy: the serious version of vibe coding
- Agents write most of the code; engineers direct and verify
- Clear goals and plans · checks agents can run
- Parallel agents · CI · review every diff

---

## What comes next?

<!-- see: What comes next -->

A guess, not a forecast:

- Longer tasks, less supervision
- Verification is the bottleneck
- Teams of agents, coordinated by people
- Shared standards for tools, data and each other

---

## What each era leaves you

<!-- see: What each era leaves you -->

| Since | You told it | Still true |
|-------|-------------|------------|
| **1956** | every rule | Hooks are hard rules |
| **1986** | examples | Show an example |
| **2020** | a good request | Specific prompts win |
| **2025** | the right context | `CLAUDE.md`, `@`, `/clear` |
| **2025** | a goal + a check | Tests keep agents honest |

---

## Common mistakes

<!-- see: Common mistakes -->

- Pasting code in like a chatbot: let it read the files
- More context isn't better: focused beats full
- Sounding sure isn't proof: ask for a test run
- Vibe coding code you maintain: read the diff

---

## Check yourself

<!-- see: Checkpoint -->

1. What is a token, and why does it matter?
2. What makes Claude Code an agent?
3. A rule that must always run: `CLAUDE.md` or a hook?
4. What did the 2017 transformer change?
5. Prompt engineering vs context engineering?

Next: Module 1, setup and first session
