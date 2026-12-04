#!/usr/bin/env python3
"""独立分发包发布前确定性检查：结构、版本、内部链接、边界文案与敏感/本机路径扫描。"""

from __future__ import annotations

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
PKG = ROOT / "skills" / "cwf-content-intent"

REQUIRED_FILES = [
    ROOT / "README.md",
    ROOT / "VERSION",
    ROOT / "CHANGELOG.md",
    ROOT / "LICENSE",
    ROOT / "docs" / "INSTALL.md",
    ROOT / "docs" / "RELEASE-CHECKLIST.md",
    PKG / "SKILL.md",
    PKG / "CHANGELOG.md",
    PKG / "skill.contract.yaml",
    PKG / "references" / "decision-guide.md",
    PKG / "references" / "handoff.md",
    PKG / "examples" / "one-card.md",
    PKG / "scripts" / "score_strategy_card.py",
    PKG / "tests" / "test_score_strategy_card.py",
]


def main() -> int:
    missing = [str(p.relative_to(ROOT)) for p in REQUIRED_FILES if not p.is_file()]
    if missing:
        print("FAIL missing:", ", ".join(missing))
        return 1

    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    skill_text = (PKG / "SKILL.md").read_text(encoding="utf-8")
    contract_text = (PKG / "skill.contract.yaml").read_text(encoding="utf-8")

    if f"version: {version}" not in skill_text:
        print(f"FAIL version mismatch in SKILL.md (expected {version})")
        return 1
    if f"version: {version}" not in contract_text:
        print(f"FAIL version mismatch in skill.contract.yaml (expected {version})")
        return 1

    for term in (
        "账号价值",
        "核心观点 & 真实证据",
        "写给谁 & 站哪边",
        "用户认知",
        "用户情绪",
        "用户行为",
        "score_strategy_card.py",
        "不预测阅读量",
    ):
        if term not in skill_text:
            print("FAIL missing required term in SKILL.md:", term)
            return 1

    for md_path in [PKG / "SKILL.md", PKG / "references" / "decision-guide.md", PKG / "references" / "handoff.md", PKG / "examples" / "one-card.md"]:
        text = md_path.read_text(encoding="utf-8")
        for rel in re.findall(r"\]\(([^)]+)\)", text):
            if rel.startswith(("http://", "https://", "#")):
                continue
            target = (md_path.parent / rel.split("#", 1)[0]).resolve()
            if not target.is_file():
                print(f"FAIL broken link in {md_path.relative_to(ROOT)}: {rel}")
                return 1

    secret_or_local_path = re.compile(
        r"(?i)(gh[pousr]_[A-Za-z0-9]{20,}|BEGIN (RSA|OPENSSH|PRIVATE) KEY|/Users/[^/]+/Documents)"
    )
    for path in ROOT.rglob("*"):
        if not path.is_file() or ".git" in path.parts or "__pycache__" in path.parts:
            continue
        if path == Path(__file__).resolve():
            continue
        content = path.read_text(encoding="utf-8", errors="ignore")
        if secret_or_local_path.search(content):
            print("FAIL sensitive or local-path content:", path.relative_to(ROOT))
            return 1

    print(f"OK: cwf-content-intent v{version} package structure, versions, links, and secret/path scan passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
