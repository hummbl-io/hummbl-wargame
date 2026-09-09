# Primitives — hummbl-wargame

**Version:** v0.1

This document lists the primitives provided by hummbl-wargame.

## Skill Structure

| Module | Description |
|--------|-------------|
| `.agents/skills/wargame/SKILL.md` | Skill definition and orchestration logic |
| `templates/wargame/` | Reusable round/report templates |
| `examples/` | Completed fictional examples |
| `docs/` | Operational notes |

## Wargame Rounds

| Round | Phase | Description |
|-------|-------|-------------|
| 0 | Scope | Target, threat model, round budget, success criteria |
| 1 | Red + Blue | Independent red attack inventory and blue control inventory |
| 2 | Purple | Attack/defense/bypass reconciliation and residual-risk classification |
| 3+ | Iteration | Residual bypass/defense iteration until mitigation, acceptance, or escalation |

## Templates

| Template | Description |
|----------|-------------|
| `round-0-scope.md` | Scope definition template |
| `round-1-red.md` | Red team attack inventory template |
| `round-1-blue.md` | Blue team control inventory template |
| `round-2-purple.md` | Purple reconciliation template |
| `round-3-iteration.md` | Iteration template |
| `WARGAME_REPORT.md` | Final report template |
