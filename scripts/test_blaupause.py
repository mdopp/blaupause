import json
import re
import tempfile
import unittest
from pathlib import Path

import blaupause

ROOT = Path(__file__).resolve().parent.parent


def project(d, **change):
    files = {name: "x" for name in blaupause.FILES}
    files["AGENTS.md"] = f"see https://{blaupause.LINK}"
    files["CLAUDE.md"] = "@AGENTS.md"
    files[".github/CODEOWNERS"] = "\n".join(f"{p} @anna" for p in blaupause.OWNED)
    files[".github/workflows/ci.yml"] = "on:\n  pull_request:\npermissions:\n  contents: read\n"
    files.update(change)
    for name, text in files.items():
        if text is not None:
            p = Path(d, name)
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text)
    return Path(d)


class Blaupause(unittest.TestCase):
    def gaps(self, **change):
        with tempfile.TemporaryDirectory() as d:
            return blaupause.missing(project(d, **change))

    def test_a_project_that_follows_lacks_nothing(self):
        self.assertEqual(self.gaps(), [])

    def test_every_file_is_asked_for(self):
        for name, rule in blaupause.FILES.items():
            self.assertIn(f"{rule}: {name} is missing", self.gaps(**{name: None}))

    def test_owners(self):
        full = "\n".join(f"{p} @anna" for p in blaupause.OWNED)
        for text in (full.replace("/scripts/ @anna", ""), full.replace("/scripts/ @anna", "/scripts/ @OWNER"),
                     full.replace("/scripts/ @anna", "# /scripts/ @anna"), full + "\n/scripts/"):
            self.assertEqual(self.gaps(**{".github/CODEOWNERS": text}), ["P1: CODEOWNERS gives /scripts/ to nobody"])

    def test_workflows(self):
        ci = ".github/workflows/ci.yml"
        for text in ("on:\n  pull_request_target:\npermissions: {}\n", "on: [push, pull_request_target]\npermissions: {}\n"):
            self.assertEqual(len(self.gaps(**{ci: text})), 1)
        self.assertEqual(self.gaps(**{ci: "on: push\n"}), ["S2: ci.yml names no permissions"])

    def test_the_pointers(self):
        self.assertEqual(len(self.gaps(**{"AGENTS.md": "own rules"})), 1)
        self.assertEqual(len(self.gaps(**{"CLAUDE.md": "own rules"})), 1)


class Rules(unittest.TestCase):
    def rules(self):
        return [m for f in sorted((ROOT / "regeln").glob("*.md"))
                for m in re.findall(r"^\| ([SADGZP]\d+) \| (.+) \| (.+) \|$", f.read_text(), re.M)]

    def test_each_number_once_and_each_rule_held(self):
        rules = self.rules()
        self.assertGreater(len(rules), 30)
        self.assertEqual(len({r[0] for r in rules}), len(rules))
        for number, _, held in rules:
            self.assertRegex(held, r"check|reviewer|owner|agent", number)

    def test_what_the_script_names_is_a_rule(self):
        known = {r[0] for r in self.rules()}
        self.assertLessEqual(set(blaupause.FILES.values()), known)
        self.assertLessEqual(set(re.findall(r'"([SADGZP]\d+): ', (ROOT / "scripts/blaupause.py").read_text())), known)

    def test_the_answer_schema_is_json(self):
        json.loads((ROOT / "pruefer/antwort.schema.json").read_text())


if __name__ == "__main__":
    unittest.main()
