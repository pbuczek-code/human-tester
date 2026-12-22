"""Check the portable distribution and the scenario library."""

from pathlib import Path
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from export_chat import SKILL, render


class PortabilityTests(unittest.TestCase):
    def test_scenario_packs(self):
        ids, actions, observations, groups = set(), set(), set(), set()
        for pack in ("interactions", "transactions", "trust"):
            doc = (SKILL / "references" / (pack + ".md")).read_text(encoding="utf-8")
            categories = doc.split("\n## ")[1:]
            self.assertEqual(len(categories), 6)
            for section in categories:
                cases = re.findall(r"^\| ([A-Z0-9]+-\d+) \| ([^|]+) \| ([^|]+) \|$", section, re.M)
                self.assertEqual(len(cases), 4, section)
                for key, action, observation in cases:
                    groups.add(key.split("-")[0])
                    ids.add(key)
                    actions.add(action)
                    observations.add(observation)
        self.assertEqual(len(groups), 18)
        for items in (ids, actions, observations):
            self.assertEqual(len(items), 72)
        document = render()
        for key in ids:
            self.assertEqual(document.count("| " + key + " |"), 1, key)

    def test_portable_document(self):
        document = render()
        self.assertNotRegex(document, r"\]\((?:assets|references)/")
        self.assertNotIn("scripts/score.py", document)
        self.assertNotIn("$human-tester", document)
        for path in (SKILL / "references").glob("*.md"):
            self.assertIn(path.read_text(encoding="utf-8").splitlines()[0], document)
        self.assertIn((SKILL / "assets/report.md").read_text(encoding="utf-8").strip(), document)

    def test_entry_points(self):
        entry = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.assertTrue(entry.startswith("---\nname: human-tester\nlicense: MIT\ndescription: "))
        for path in SKILL.rglob("*.md"):
            if path.name != "SKILL.md":
                self.assertIn(path.relative_to(SKILL).as_posix(), entry)

    def test_license_in_all_distributions(self):
        notice = (ROOT / "LICENSE").read_text(encoding="utf-8").strip()
        self.assertTrue(notice.startswith("MIT License\n\nCopyright (c) 2026 pbuczek-code"))
        self.assertEqual(notice, (SKILL / "LICENSE").read_text(encoding="utf-8").strip())
        self.assertTrue(render().rstrip().endswith(notice))


if __name__ == "__main__":
    unittest.main()
