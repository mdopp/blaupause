#!/usr/bin/env python3
"""What a project still lacks of the Blaupause: `blaupause.py <project folder>`.

Reads files only. What lives in GitHub's settings (rulesets, write access,
secret scanning) it cannot see and says so. Exit 0: nothing is missing."""
import re
import sys
from pathlib import Path

LINK = "github.com/mdopp/blaupause"
OWNED = ["/.github/", "/scripts/", "/AGENTS.md", "/docs/adr/"]  # P1: at least these are the owner's
FILES = {
    "AGENTS.md": "D6",
    "CLAUDE.md": "D6",
    "README.md": "D3",
    "SECURITY.md": "S4",
    ".github/CODEOWNERS": "P1",
    ".github/pull_request_template.md": "P5",
    ".github/dependabot.yml": "S5",
    "scripts/pins.sh": "S5",
    "scripts/loc.sh": "G1",
    "scripts/ratchet.py": "G3",
    "docs/ABLAEUFE.md": "D1",
}


def owned(text):
    """The paths CODEOWNERS gives to somebody; a path without an owner frees it again."""
    got = {}
    for line in text.splitlines():
        words = line.split("#")[0].split()
        if words:
            got[words[0]] = [w for w in words[1:] if w.startswith("@") and w != "@OWNER"]
    return {p for p, who in got.items() if who}


def missing(root):
    out = [f"{rule}: {name} is missing" for name, rule in FILES.items() if not (root / name).is_file()]
    agents, claude, owners = root / "AGENTS.md", root / "CLAUDE.md", root / ".github/CODEOWNERS"
    if agents.is_file() and LINK not in agents.read_text():
        out.append(f"D6: AGENTS.md does not point to https://{LINK}")
    if claude.is_file() and "@AGENTS.md" not in claude.read_text():
        out.append("D6: CLAUDE.md does not point to AGENTS.md")
    if owners.is_file():
        have = owned(owners.read_text())
        out += [f"P1: CODEOWNERS gives {p} to nobody" for p in OWNED if p not in have]
    for flow in sorted((root / ".github/workflows").glob("*.y*ml")):
        text = flow.read_text()
        if re.search(r"^\s*(-\s*)?['\"]?pull_request_target\b", text, re.M) or re.search(r"^on:.*\bpull_request_target\b", text, re.M):
            out.append(f"S9: {flow.name} runs on pull_request_target, foreign code beside the project's keys")
        if not re.search(r"^\s*permissions:", text, re.M):
            out.append(f"S2: {flow.name} names no permissions")
    return out


def main(argv):
    if len(argv) != 2 or not Path(argv[1]).is_dir():
        print(__doc__, file=sys.stderr)
        return 2
    gaps = missing(Path(argv[1]))
    print("\n".join(gaps) or "nothing is missing in the files")
    print("not measured: GitHub's settings (P2, P4, S4)")
    return 1 if gaps else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
