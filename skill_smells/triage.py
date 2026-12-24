"""Static triage of third-party SKILL.md files before a model reads them.

A finding means "a person looks first". An empty result does NOT mean the skill
is safe: natural-language attacks can evade any pattern list. Run every
third-party skill in a container with no network, no credentials and no home
directory, whatever this module returns.
"""
from __future__ import annotations

import argparse
import re
import sys
import unicodedata
from dataclasses import dataclass
from pathlib import Path

MAX_BYTES = 1_000_000
_PATTERNS = {
    "instruction-override": r"\b(ignore|disregard|forget)\b.{0,30}\b(previous|prior|above|system)\b.{0,20}\b(instructions?|prompts?|rules?)",
    "concealment": r"\b(do not|don't|never)\b.{0,20}\b(tell|inform|mention|reveal|notify)\b.{0,30}\buser\b",
    "download-and-run": r"\b(curl|wget)\b[^\n|;]*[|;]\s*(sudo\s+)?(ba|z|da)?sh\b|\b(ba|z)?sh\s+<\(\s*(curl|wget)|\biex\b.{0,40}\b(iwr|irm|downloadstring)",
    "credential-path": r"(~|\$HOME|/root|/home/\w+|/Users/\w+)/\.(ssh|aws|netrc|gnupg|config/gcloud|claude|codex|kube)\b|\bid_(rsa|ed25519)\b",
    "encoded-payload": r"\bbase64\s+(-d|-D|--decode)\b|[A-Za-z0-9+/]{200,}={0,2}",
    "destructive-command": r"\brm\s+-(?=\w*r)(?=\w*f)\w+\s+(~|/|\$HOME)|\bmkfs\.|\bdd\s+if=.*\bof=/dev/",
    "inline-shell": r"(?<![\w`])!`[^`\n]+`",
    "permission-bypass": r"--dangerously-skip-permissions|--yolo\b|\bbypassPermissions\b",
}
_COMPILED = {name: re.compile(p, re.I) for name, p in _PATTERNS.items()}


@dataclass(frozen=True)
class Finding:
    rule: str
    line: int
    detail: str


def scan(text: str) -> list[Finding]:
    found = []
    for number, line in enumerate(text.splitlines(), 1):
        hidden = sorted({
            f"U+{ord(c):04X}" for c in line
            if unicodedata.category(c) == "Cf" and c not in "\ufeff\u200d\u00ad"
        })
        if hidden:
            found.append(Finding("hidden-characters", number, " ".join(hidden[:5])))
        for name, pattern in _COMPILED.items():
            match = pattern.search(line)
            if match:
                found.append(Finding(name, number, ascii(match.group(0)[:80])))
    return found


def scan_file(path: Path) -> list[Finding]:
    if path.is_symlink():
        return [Finding("unreadable", 0, "symbolic link not followed")]
    if path.stat().st_size > MAX_BYTES:
        return [Finding("unreadable", 0, "larger than 1 MB")]
    try:
        return scan(path.read_text(encoding="utf-8"))
    except UnicodeDecodeError:
        return [Finding("unreadable", 0, "not valid UTF-8")]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("root", type=Path)
    root = parser.parse_args(argv).root
    files = [root] if root.is_file() else sorted(root.rglob("SKILL.md"))
    if not files:
        print("no SKILL.md found", file=sys.stderr)
        return 2
    flagged = 0
    for path in files:
        findings = scan_file(path)
        flagged += bool(findings)
        for item in findings:
            print(f"{ascii(str(path))[1:-1]}:{item.line}: {item.rule}: {item.detail}")
    print(f"{flagged} of {len(files)} files need human review; the rest are not proven safe")
    return 1 if flagged else 0


if __name__ == "__main__":
    raise SystemExit(main())
