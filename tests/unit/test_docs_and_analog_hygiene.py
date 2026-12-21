"""Verify Multi-Silo Org Brain ecosystem docs and continuous 0-100 analog copy hygiene."""

from __future__ import annotations

from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[2]


class DocsAndAnalogHygieneTests(unittest.TestCase):
    def test_docs_and_analog_hygiene(self) -> None:
        docs = {
            name: (ROOT / name).read_text(encoding="utf-8")
            for name in ("README.md", "SKILL.md", "llms.txt", "ATTRIBUTION_AND_PRIOR_ART.md")
        }
        for url in (
            "https://github.com/Amarel-Taylor-Scott/org-brain-generator",
            "https://amarel-taylor-scott.github.io/playgrounds/",
            "https://teleionlabs.com/grader",
            "https://teleionlabs.com/pricing",
        ):
            self.assertIn(url, docs["README.md"])

        self.assertTrue(docs["SKILL.md"].startswith("---\nname: taedri-codegraph\n"))
        self.assertIn("70%", docs["SKILL.md"])
        self.assertIn("70%", docs["README.md"])
        self.assertIn("[ATTRIBUTION_AND_PRIOR_ART.md](ATTRIBUTION_AND_PRIOR_ART.md)", docs["llms.txt"])

        banned_re = re.compile(
            bytes.fromhex(
                "5c6272756c65626f6f5b6b745d5b612d7a5f5d2a7c5c6272756c655b2d5f205d7061636b733f5c62"
                "7c5c62283f3a706f6c6963797c636f6e74726164696374696f6e7c68796769656e657c62696e617279295c732b736869656c645c62"
                "7c5c62617070726f7665645c732b283f3a6974656d733f7c72756c65733f7c7265636f7264733f7c"
                "636f6e74726f6c733f7c706f6c6963283f3a797c696573297c736f75726365733f7c616e73776572"
                "733f7c66656564295c627c5c626163746976655c732b76657269666965645c732b72756c65733f5c62"
            ).decode("utf-8"),
            re.IGNORECASE,
        )
        for name, content in docs.items():
            self.assertNotIn("\u2014", content, f"em-dash in {name}")
            self.assertIsNone(banned_re.search(content), f"banned phrase in {name}")


if __name__ == "__main__":
    unittest.main()
