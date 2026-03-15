#!/usr/bin/env python3
"""Install an Agent Skill into Codex, Claude, and/or OpenClaw skill directories.

Official paths as verified on 2026-03-15:
- Codex user skills: ~/.agents/skills/<skill-name>/
- Codex project skills: <project>/.agents/skills/<skill-name>/
- Claude user skills: ~/.claude/skills/<skill-name>/
- Claude project skills: <project>/.claude/skills/<skill-name>/
- OpenClaw user skills: ~/.openclaw/skills/<skill-name>/
- OpenClaw project skills: <project>/skills/<skill-name>/
"""

from __future__ import annotations

import argparse
import os
import shutil
import sys
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("skill_dir", help="Path to a skill directory containing SKILL.md")
    parser.add_argument(
        "--cli",
        choices=["codex", "claude", "openclaw", "all"],
        default="all",
        help="Which CLI target to install for",
    )
    parser.add_argument(
        "--scope",
        choices=["user", "project"],
        default="user",
        help="Install into the user-level or project-level skills directory",
    )
    parser.add_argument(
        "--mode",
        choices=["symlink", "copy"],
        default="symlink",
        help="Whether to symlink or copy the skill into the target directory",
    )
    parser.add_argument(
        "--project-dir",
        default=os.getcwd(),
        help="Project root used when --scope project is selected",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Replace an existing installed skill at the destination",
    )
    return parser.parse_args()


def read_skill_name(skill_dir: Path) -> str:
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        raise SystemExit(f"[ERROR] Missing SKILL.md in {skill_dir}")

    lines = skill_md.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        raise SystemExit(f"[ERROR] {skill_md} is missing YAML frontmatter")

    for line in lines[1:]:
        if line.strip() == "---":
            break
        if line.startswith("name:"):
            value = line.split(":", 1)[1].strip().strip('"').strip("'")
            if value:
                return value

    raise SystemExit(f"[ERROR] Could not find frontmatter name in {skill_md}")


def target_root(cli: str, scope: str, project_dir: Path) -> Path:
    home = Path.home()
    if cli == "codex":
        return home / ".agents" / "skills" if scope == "user" else project_dir / ".agents" / "skills"
    if cli == "claude":
        return home / ".claude" / "skills" if scope == "user" else project_dir / ".claude" / "skills"
    if cli == "openclaw":
        return home / ".openclaw" / "skills" if scope == "user" else project_dir / "skills"
    raise ValueError(f"Unknown CLI target: {cli}")


def remove_existing(path: Path) -> None:
    if path.is_symlink() or path.is_file():
        path.unlink()
        return
    if path.is_dir():
        shutil.rmtree(path)
        return


def install_one(skill_dir: Path, destination: Path, mode: str, force: bool) -> str:
    destination.parent.mkdir(parents=True, exist_ok=True)

    if destination.exists() or destination.is_symlink():
        if (
            mode == "symlink"
            and not force
            and destination.is_symlink()
            and destination.resolve() == skill_dir.resolve()
        ):
            return "already-linked"
        if not force:
            raise SystemExit(
                f"[ERROR] Destination exists: {destination}\n"
                "        Re-run with --force to replace it."
            )
        remove_existing(destination)

    if mode == "symlink":
        destination.symlink_to(skill_dir.resolve(), target_is_directory=True)
        return "linked"

    shutil.copytree(skill_dir, destination)
    return "copied"


def main() -> int:
    args = parse_args()
    skill_dir = Path(args.skill_dir).expanduser().resolve()
    project_dir = Path(args.project_dir).expanduser().resolve()

    if not skill_dir.is_dir():
        raise SystemExit(f"[ERROR] Skill directory not found: {skill_dir}")

    skill_name = read_skill_name(skill_dir)
    cli_targets = ["codex", "claude", "openclaw"] if args.cli == "all" else [args.cli]

    print(f"Installing skill: {skill_name}")
    print(f"Source: {skill_dir}")
    print(f"Mode: {args.mode}")
    print(f"Scope: {args.scope}")

    for cli in cli_targets:
        root = target_root(cli, args.scope, project_dir)
        destination = root / skill_name
        result = install_one(skill_dir, destination, args.mode, args.force)
        print(f"[{cli}] {result}: {destination}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
