# CLAUDE.md

## Project

**hummbl-wargame** — Wargame skill for multi-agent security testing and adversarial analysis. Implements a structured red→blue→purple security exercise simulation.

## Commands

```bash
# Invoke the wargame skill via the skill system
/skill wargame
```

## Architecture

- `.agents/skills/wargame/SKILL.md` — Skill definition and orchestration logic
- `templates/wargame/` — Reusable round/report templates
- `examples/` — Completed fictional examples
- `docs/` — Operational notes

## Wargame Process

1. Round 0 (Scope): target, threat model, round budget, success criteria
2. Round 1 (Red + Blue): independent red attack inventory and blue control inventory
3. Round 2 (Purple): attack/defense/bypass reconciliation and residual-risk classification
4. Round 3+ (Iteration): residual bypass/defense iteration until mitigation, acceptance, or escalation

## Key Conventions

- Blue must not read or rely on red findings before completing its inventory
- For authenticated Anvil Gitea checks, use Gitea REST with GITEA_TOKEN
- Apache 2.0 license
- Conventional Commits
