# Skeleton + Module 1 Pilot: Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Stand up the master class repo (layout, templates, Marp theme, `build.sh` with `--check`)
and deliver Module 1, "Setup and first session", passing all four definition-of-done checks. Then
stop for the owner's review.

**Architecture:** Each module is a folder holding `README.md` (the lesson), `exercises.md` and
`slides.md` (a Marp deck). `build.sh` renders the decks to `dist/` with `npx @marp-team/marp-cli`.
`build.sh --check` runs `tools/check_modules.py`, which validates every module's structure,
version stamp and slide-to-lesson links. That checker is the only code, so it is the only thing
built test-first.

**Tech stack:** Markdown, Marp CLI (via npx, no global install), Python 3 stdlib (`unittest`) for
the checker, bash. Verified environment on 2026-12-01: node v24.13.1, npx 11.8.0, Claude Code 2.1.333.

**Design:** [2026-12-01-claude-code-masterclass-design.md](2026-12-01-claude-code-masterclass-design.md)

---

## Conventions the checker enforces

- Module folder: `modules/NN-slug/` (two digits, kebab-case slug).
- Required files: `README.md`, `exercises.md`, `slides.md`.
- `README.md` contains a line matching `Verified against Claude Code <x.y.z> on <YYYY-MM-DD>`.
- Every slide in `slides.md` (split on lines that are exactly `---`, after the front matter) has a
  speaker note `<!-- see: <heading text> -->`, and `<heading text>` equals a `##` or `###` heading
  in that module's `README.md`. This is the drift check: if a slide's source section is gone, the build fails.
  The title slide is exempt when it carries `<!-- _class: title -->`.
- Every exercise in `exercises.md` (each `### Exercise` heading) has the fields `Goal:`, `Setup:`,
  `Do:`, `Done when:`, `Stretch:` and `If stuck:`.

---

### Task 1: Repo skeleton

**Files:**
- Create: `README.md`, `.gitignore`, `modules/.gitkeep`, `templates/.gitkeep`, `theme/.gitkeep`, `tools/.gitkeep`

**Step 1:** Write `.gitignore`:
```
dist/
node_modules/
__pycache__/
```

**Step 2:** Write the top-level `README.md`: course title, who it's for (developers new to Claude
Code), the two tracks with the module list from the design doc (modules not yet written are marked
"planned"), how to use it as a learner (clone, pick a practice repo, start at Module 1) and as a
presenter (`./build.sh`, open `dist/`).

**Step 3: Commit**
```bash
git add -A && git commit -m "chore: repo skeleton"
```

---

### Task 2: Module checker, written test-first

**Files:**
- Create: `tools/check_modules.py`
- Test: `tools/test_check_modules.py`

**Step 1: Write the failing tests.** Each test builds a temporary `modules/` tree with `tempfile`
and calls `check(root) -> list[str]` (a list of error strings; empty means pass).

```python
import tempfile, textwrap, unittest
from pathlib import Path
from check_modules import check

GOOD_README = textwrap.dedent("""\
    # Module 1: Setup
    Verified against Claude Code 2.1.333 on 2026-12-01
    ## Install
    text
    ### Permission modes
    text
    """)
GOOD_SLIDES = textwrap.dedent("""\
    ---
    marp: true
    ---
    <!-- _class: title -->
    # Setup
    ---
    ## Install
    <!-- see: Install -->
    ---
    ## Modes
    <!-- see: Permission modes -->
    """)
GOOD_EX = textwrap.dedent("""\
    ### Exercise 1.1: First run
    Goal: g
    Setup: s
    Do: d
    Done when: x
    Stretch: y
    If stuck: z
    """)

def make(root, name="01-setup", readme=GOOD_README, slides=GOOD_SLIDES, ex=GOOD_EX):
    m = Path(root) / "modules" / name
    m.mkdir(parents=True)
    for fn, body in (("README.md", readme), ("slides.md", slides), ("exercises.md", ex)):
        if body is not None:
            (m / fn).write_text(body)
    return root

class CheckModules(unittest.TestCase):
    def run_check(self, **kw):
        with tempfile.TemporaryDirectory() as d:
            return check(Path(make(d, **kw)))

    def test_good_module_passes(self):
        self.assertEqual(self.run_check(), [])

    def test_missing_file(self):
        errs = self.run_check(ex=None)
        self.assertTrue(any("exercises.md" in e for e in errs))

    def test_bad_folder_name(self):
        errs = self.run_check(name="setup")
        self.assertTrue(any("folder name" in e for e in errs))

    def test_missing_version_stamp(self):
        errs = self.run_check(readme=GOOD_README.replace("Verified against", "Checked"))
        self.assertTrue(any("version stamp" in e for e in errs))

    def test_slide_without_note(self):
        errs = self.run_check(slides=GOOD_SLIDES.replace("<!-- see: Install -->\n", ""))
        self.assertTrue(any("no '<!-- see:" in e for e in errs))

    def test_slide_points_to_missing_heading(self):
        errs = self.run_check(slides=GOOD_SLIDES.replace("see: Install", "see: Uninstall"))
        self.assertTrue(any("Uninstall" in e for e in errs))

    def test_exercise_missing_field(self):
        errs = self.run_check(ex=GOOD_EX.replace("Done when: x\n", ""))
        self.assertTrue(any("Done when" in e for e in errs))

if __name__ == "__main__":
    unittest.main()
```

**Step 2: Run the tests and confirm they fail**
Run: `cd tools && python3 -m unittest test_check_modules -v`
Expected: `ModuleNotFoundError: No module named 'check_modules'`

**Step 3: Write the minimal implementation**

```python
#!/usr/bin/env python3
"""Validate master class modules. Usage: check_modules.py [repo_root]. Exit 1 on any error."""
import re, sys
from pathlib import Path

FOLDER = re.compile(r"^\d{2}-[a-z0-9]+(-[a-z0-9]+)*$")
STAMP = re.compile(r"Verified against Claude Code \d+\.\d+\.\d+ on \d{4}-\d{2}-\d{2}")
HEADING = re.compile(r"^#{2,3}\s+(.+?)\s*$", re.M)
SEE = re.compile(r"<!--\s*see:\s*(.+?)\s*-->")
FIELDS = ["Goal:", "Setup:", "Do:", "Done when:", "Stretch:", "If stuck:"]
REQUIRED = ["README.md", "exercises.md", "slides.md"]

def slides_of(text):
    parts = re.split(r"^---\s*$", text, flags=re.M)
    # parts[0] is empty and parts[1] is the front matter when the file starts with '---'
    return [p for p in parts[2:] if p.strip()] if text.startswith("---") else [p for p in parts if p.strip()]

def check_module(m):
    errs, name = [], m.name
    if not FOLDER.match(name):
        errs.append(f"{name}: bad folder name (want NN-kebab-slug)")
    missing = [f for f in REQUIRED if not (m / f).is_file()]
    errs += [f"{name}: missing {f}" for f in missing]
    if missing:
        return errs
    readme = (m / "README.md").read_text()
    if not STAMP.search(readme):
        errs.append(f"{name}: README.md has no version stamp 'Verified against Claude Code x.y.z on YYYY-MM-DD'")
    headings = set(HEADING.findall(readme))
    for i, s in enumerate(slides_of((m / "slides.md").read_text()), 1):
        if "_class: title" in s:
            continue
        see = SEE.search(s)
        if not see:
            errs.append(f"{name}: slide {i} has no '<!-- see: <README heading> -->' note")
        elif see.group(1) not in headings:
            errs.append(f"{name}: slide {i} points to missing README heading '{see.group(1)}'")
    ex = (m / "exercises.md").read_text()
    for block in re.split(r"^(?=### Exercise)", ex, flags=re.M):
        if not block.startswith("### Exercise"):
            continue
        title = block.splitlines()[0]
        for f in FIELDS:
            if not re.search(rf"^\**{re.escape(f)}", block, re.M):
                errs.append(f"{name}: '{title}' missing field {f}")
    return errs

def check(root):
    mods = sorted(p for p in (Path(root) / "modules").iterdir() if p.is_dir())
    return [e for m in mods for e in check_module(m)]

if __name__ == "__main__":
    errors = check(Path(sys.argv[1] if len(sys.argv) > 1 else "."))
    for e in errors:
        print("FAIL", e)
    print("OK" if not errors else f"{len(errors)} error(s)")
    sys.exit(1 if errors else 0)
```

**Step 4: Run the tests and confirm they pass**
Run: `cd tools && python3 -m unittest test_check_modules -v`
Expected: 7 tests, `OK`

**Step 5: Commit**
```bash
git add tools && git commit -m "feat: module checker with tests"
```

---

### Task 3: Templates

**Files:**
- Create: `templates/module-README.md`, `templates/exercises.md`, `templates/slides.md`

**Step 1:** `templates/module-README.md` sections, in this order: `# Module N: <Title>`, the version
stamp line, `## What you'll be able to do` (3 bullets), `## Concepts` (one `###` per concept),
`## Demo script` (verbatim prompts, expected outcome), `## Common mistakes`, `## Checkpoint` (3–5
questions, answers in `<details>`), `## Further reading` (official docs links only).

**Step 2:** `templates/exercises.md` holds one exercise in the format from the design doc, with all
six fields bolded (for example `**Goal:**`). The checker's `^\**` prefix allows the bold markers.

**Step 3:** `templates/slides.md` holds Marp front matter (`marp: true`, `theme: masterclass`,
`paginate: true`), a title slide with `<!-- _class: title -->`, and one example content slide with
a `<!-- see: ... -->` note.

**Step 4:** Copy all three into a scratch `modules/00-template-check/`, fill in a stamp, run
`python3 tools/check_modules.py`, expect `OK`, then delete the scratch folder.

**Step 5: Commit**
```bash
git add templates && git commit -m "feat: module, exercise and slide templates"
```

---

### Task 4: Marp theme and build.sh

**Files:**
- Create: `theme/masterclass.css`, `build.sh`

**Step 1:** `theme/masterclass.css` starts with `/* @theme masterclass */` and `@import 'default';`
and defines: a readable code font at ≥ 22px for code blocks (demo prompts must be legible from the
back of a room), a `section.title` layout, and a `.prompt` style for a "type this" box. It uses
plain CSS only, with no webfonts (decks have to work offline in a training room).

**Step 2:** `build.sh`:
```bash
#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 tools/check_modules.py .
[[ "${1:-}" == "--check" ]] && exit 0
mkdir -p dist
for m in modules/*/; do
  n=$(basename "$m")
  for fmt in html pdf pptx; do
    npx --yes @marp-team/marp-cli@4 --theme-set theme/masterclass.css \
      --allow-local-files "$m/slides.md" --"$fmt" -o "dist/$n.$fmt"
  done
done
echo "Built $(ls dist | wc -l) files in dist/"
```
Run `chmod +x build.sh`. The plain build also runs the check first, so a module that has drifted
can never ship.

**Step 3: Commit**
```bash
git add theme build.sh && git commit -m "feat: marp theme and build script"
```

---

### Task 5: Module 1 research (facts check, part 1)

**Files:**
- Create: `modules/01-setup/SOURCES.md` (kept in the repo so later re-verification is quick)

**Step 1:** Use the `claude-code-guide` agent to confirm against the current docs, for this exact
version (`claude --version` → 2.1.333): the install methods and system requirements; the auth
options; the permission modes and how to switch them (Shift+Tab, `--permission-mode`); the first-run
trust prompt; essential commands for a first session (`/help`, `/clear`, `/compact`, `/init`,
`/model`, `/config`, `/permissions`, `/resume`, `Esc` / `Esc Esc`); and exiting and resuming
(`claude -c`, `claude -r`).

**Step 2:** Write each confirmed fact into `SOURCES.md` as `fact | doc URL`. Mark anything that
could not be confirmed `UNVERIFIED`, and leave it out of the lesson.

**Step 3: Commit**
```bash
git add modules/01-setup/SOURCES.md && git commit -m "docs(m1): verified sources"
```

---

### Task 6: Module 1 lesson, exercises and slides

**Files:**
- Create: `modules/01-setup/README.md`, `modules/01-setup/exercises.md`, `modules/01-setup/slides.md`

**Step 1:** Write `README.md` from the template, using only facts in `SOURCES.md`. Concepts:
*What Claude Code is (an agent in your terminal, not autocomplete)*, *Install and sign in*,
*Pick your practice repo*, *Permission modes*, *Your first session*, *Ending and resuming*.
Stamp: `Verified against Claude Code 2.1.333 on <date>`.

**Step 2:** Write `exercises.md` with four exercises, each "Done when" observable on any repo:
- 1.1 Install and verify: `claude --version` prints a version, and `/help` lists commands.
- 1.2 Pick a practice repo: a repo under git with a runnable test command noted in a scratch file.
- 1.3 First read-only task: ask Claude to explain the repo's structure in default mode; done when
  you have answered at least one permission prompt and can name what it asked for.
- 1.4 Resume: exit, then `claude -c`; done when the previous conversation is visible.

**Step 3:** Write `slides.md`, about 12–15 slides, one idea each, every slide with `<!-- see: -->`.

**Step 4:** Run `./build.sh --check`. Expected: `OK`.

**Step 5: Commit**
```bash
git add modules/01-setup && git commit -m "feat(m1): lesson, exercises, slides"
```

---

### Task 7: Dry run (done check 2)

**Step 1:** Clone a small public repo that has tests into the scratchpad (not into this repo).
Perform exercises 1.2–1.4 exactly as written, using `claude -p` (headless mode) where an
interactive step can't be scripted, and record what happened step by step.
Exercise 1.1 is checked by running `claude --version`.

**Step 2:** For every step that didn't match its "Done when", or whose wording was ambiguous, fix
the exercise. Write the log to `modules/01-setup/DRYRUN.md` (date, version, repo used, result per
exercise).

**Step 3: Commit**
```bash
git add modules/01-setup && git commit -m "test(m1): dry run log and fixes"
```

---

### Task 8: Fresh-reader review (done check 3)

**Step 1:** Run the `gauntlet-loop` skill with this goal: *"A developer who has never used Claude
Code can complete Module 1 from README.md and exercises.md alone, every claim matches SOURCES.md,
and every Done when is observable."* The reviewer is read-only and only the reviewer ends the loop.

**Step 2:** Apply its fixes, re-run `./build.sh --check`, and commit:
```bash
git add modules/01-setup && git commit -m "fix(m1): fresh-reader review fixes"
```

---

### Task 9: Render and look (done check 4)

**Step 1:** Run `./build.sh`. Expected: `dist/01-setup.html`, `.pdf` and `.pptx`.

**Step 2:** Screenshot `dist/01-setup.html` with the shared install from the `playwright` skill
(never install Playwright in this repo). Check that code is legible and nothing overflows a slide.
Fix the theme or slides if needed, then rebuild.

**Step 3: Commit**
```bash
git add -A && git commit -m "polish(m1): slide rendering fixes"
```

---

### Task 10: Stop for owner review

Report to the owner: what Module 1 contains, the links to `dist/01-setup.html` and the PDF, a
summary of the dry run and the review, and any `UNVERIFIED` items. **Do not start Module 2** until
the owner approves the pattern.
