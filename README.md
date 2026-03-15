# anti-drift-coding

A small Agent Skill for disciplined vibe coding.

It keeps coding sessions from drifting without forcing heavyweight process on every task.

## What it does

- Start small with `Quick` mode
- Escalate to `Standard` or `Deep` only when risk grows
- Force focused code review before edits
- Prefer clean refactors over patch stacking
- End with compact verification instead of long ceremony

## Included

- `anti-drift-coding/`: the skill itself
- `scripts/install_skill.py`: installer for Codex, Claude, and OpenClaw

## Install

```bash
python scripts/install_skill.py ./anti-drift-coding --cli all --scope user --mode symlink
```

## Supported targets

- Codex
- Claude
- OpenClaw

## Why

Most AI coding sessions fail the same way:

- they guess
- they drift
- they patch around the real problem
- they spend too many tokens on fake rigor

This skill is a minimal guardrail against that.
