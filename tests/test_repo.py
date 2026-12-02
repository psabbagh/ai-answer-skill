"""The repo as a whole: one skill in the shape the plugin hosts load, nothing private in it, and
the manifests pointing at it. Run from the repo root: python3 -m unittest discover -s tests"""
import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "ai-answer"
PRIVATE = re.compile(r"pierre|/Users/|content-hub|ownhealth|roof\.ai|roofai|obsidian|repos/hq|op://|"
                     r"1password|claude-501|scratchpad|champmack|(?<!p)sabbagh", re.I)


class Skill(unittest.TestCase):
    def test_only_the_ai_answer_skill(self):
        self.assertEqual([p.name for p in (ROOT / "skills").iterdir() if p.is_dir()], ["ai-answer"])

    def test_frontmatter_and_openai_yaml(self):
        text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.assertTrue(text.startswith("---\nname: ai-answer\n"))
        self.assertIn("$ai-answer", (SKILL / "agents" / "openai.yaml").read_text(encoding="utf-8"))

    def test_nothing_private_anywhere(self):
        for p in ROOT.rglob("*"):
            if p.is_file() and ".git" not in p.parts and "__pycache__" not in p.parts \
                    and p.name not in ("test_repo.py", "LICENSE"):
                for line in p.read_text(encoding="utf-8").splitlines():
                    self.assertIsNone(PRIVATE.search(line), f"{p.relative_to(ROOT)}: {line.strip()}")

    def test_skill_suite_passes(self):
        out = subprocess.run([sys.executable, "-B", "-W", "ignore", "-m", "unittest", "discover", "-s",
                              str(SKILL / "tests")], capture_output=True, text=True)
        self.assertEqual(out.returncode, 0, out.stderr[-2000:])

    def test_no_dash_characters_in_reader_facing_docs(self):
        dashes = re.compile("[" + chr(0x2013) + chr(0x2014) + "]")
        for p in [ROOT / "README.md", SKILL / "SKILL.md"] + list((SKILL / "references").glob("*.md")):
            self.assertIsNone(dashes.search(p.read_text(encoding="utf-8")), p.name)


class Manifests(unittest.TestCase):
    def load(self, rel):
        return json.loads((ROOT / rel).read_text(encoding="utf-8"))

    def test_claude_and_codex_agree(self):
        c, x = self.load(".claude-plugin/plugin.json"), self.load(".codex-plugin/plugin.json")
        for k in ("name", "version", "description", "license", "homepage", "repository"):
            self.assertEqual(c[k], x[k], k)
        self.assertEqual(c["name"], "ai-answer")
        self.assertEqual(x["skills"], "./skills/")

    def test_marketplaces_point_at_this_plugin(self):
        cm = self.load(".claude-plugin/marketplace.json")
        self.assertEqual(cm["name"], "ai-answer-skill")
        self.assertEqual([(p["name"], p["source"]) for p in cm["plugins"]], [("ai-answer", "./")])
        am = self.load(".agents/plugins/marketplace.json")
        self.assertEqual([(p["name"], p["source"]["path"]) for p in am["plugins"]], [("ai-answer", "./")])

    def test_readme_install_commands_match_the_manifests(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for cmd in ("claude plugin marketplace add psabbagh/ai-answer-skill",
                    "claude plugin install ai-answer@ai-answer-skill",
                    "claude plugin uninstall ai-answer@ai-answer-skill",
                    "codex plugin marketplace add psabbagh/ai-answer-skill",
                    "codex plugin add ai-answer@ai-answer-skill",
                    "codex plugin remove ai-answer@ai-answer-skill"):
            self.assertIn(cmd, readme)
        self.assertIn("not made, reviewed or endorsed by", readme)


if __name__ == "__main__":
    unittest.main()
