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

    def test_bold_fields_accepted(self):
        bold = GOOD_EX
        for f in ("Goal:", "Setup:", "Do:", "Done when:", "Stretch:", "If stuck:"):
            bold = bold.replace(f"\n{f}", f"\n**{f}**")
        self.assertIn("**Done when:**", bold)
        self.assertEqual(self.run_check(ex=bold), [])

    def test_fenced_dashes_do_not_split_slides(self):
        # A '---' inside a code fence must not start a new (note-less) slide.
        slides = GOOD_SLIDES.replace(
            "<!-- see: Install -->\n",
            "<!-- see: Install -->\n```yaml\n---\nkey: value\n```\n")
        self.assertEqual(self.run_check(slides=slides), [])

    def test_fenced_heading_is_not_a_readme_heading(self):
        # '## Fake' inside a code fence in the README is not a real heading.
        readme = GOOD_README + "```markdown\n## Fake\n```\n"
        slides = GOOD_SLIDES.replace("see: Install", "see: Fake")
        errs = self.run_check(readme=readme, slides=slides)
        self.assertTrue(any("Fake" in e for e in errs))

    def test_fenced_exercise_heading_does_not_split(self):
        # A '### Exercise' line inside a code fence is content, not a new block.
        ex = GOOD_EX.replace("Do: d\n", "Do: d\n```markdown\n### Exercise 9.9: Fake\n```\n")
        self.assertEqual(self.run_check(ex=ex), [])

    def test_fence_closes_only_on_same_marker(self):
        # Inside a ``` fence, a ~~~ line is content; the fence stays open.
        readme = GOOD_README + "```markdown\n~~~\n## Fake\n~~~\n```\n"
        slides = GOOD_SLIDES.replace("see: Install", "see: Fake")
        errs = self.run_check(readme=readme, slides=slides)
        self.assertTrue(any("Fake" in e for e in errs))

    def test_title_exemption_is_exact(self):
        # '_class: titleless' is not the title class; the slide still needs a note.
        slides = GOOD_SLIDES.replace("<!-- see: Install -->", "<!-- _class: titleless -->")
        errs = self.run_check(slides=slides)
        self.assertTrue(any("slide 2 has no" in e for e in errs))

    def test_unclosed_fence_reported(self):
        readme = GOOD_README.replace("## Install", "```bash\necho hi\n## Install")
        errs = self.run_check(readme=readme)
        self.assertTrue(any("README.md: code fence opened at line 3 is never closed" in e for e in errs), errs)

    def test_unclosed_fence_in_slides_and_exercises(self):
        errs = self.run_check(slides=GOOD_SLIDES + "```\n", ex=GOOD_EX + "~~~\n")
        self.assertTrue(any("slides.md: code fence opened at line" in e for e in errs), errs)
        self.assertTrue(any("exercises.md: code fence opened at line" in e for e in errs), errs)

    def test_info_string_line_does_not_close_fence(self):
        # Inside a ``` fence, a "```bash" line is content: closers carry no info string.
        readme = GOOD_README + "```\n```bash\n## Fake\n```\n"
        slides = GOOD_SLIDES.replace("see: Install", "see: Fake")
        errs = self.run_check(readme=readme, slides=slides)
        self.assertTrue(any("missing README heading 'Fake'" in e for e in errs), errs)

    def test_missing_heading_message_explains_exact_match(self):
        errs = self.run_check(slides=GOOD_SLIDES.replace("see: Install", "see: Uninstall"))
        self.assertTrue(any("must match a ## or ### heading exactly" in e for e in errs), errs)

    def test_no_modules_dir(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(check(Path(d)), [])

    def test_modules_with_only_gitkeep(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "modules").mkdir()
            (Path(d) / "modules" / ".gitkeep").touch()
            self.assertEqual(check(Path(d)), [])

if __name__ == "__main__":
    unittest.main()
