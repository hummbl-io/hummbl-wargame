# hummbl-wargame

Wargame skill for security testing and adversarial analysis.

## Overview

This repository contains the wargame skill for multi-agent security testing and adversarial analysis. The skill implements a structured red→blue→purple security exercise simulation that orchestrates offensive (redteam), defensive (blueteam), and synthesis (purpleteam) analysis in coordinated rounds.

## Skill Structure

```
.agents/skills/wargame/
└── SKILL.md          # Skill definition and orchestration logic
templates/wargame/    # Reusable round/report templates
examples/             # Completed fictional examples
docs/                 # Operational notes
```

## Usage

Invoke the wargame skill via the skill system:

```bash
/skill wargame
```

## Wargame Process

The wargame skill implements an independent red/blue opening followed by purple reconciliation:

1. **Round 0 (Scope)**: target, threat model, round budget, and success criteria.
2. **Round 1 (Red + Blue)**: red attack inventory and independent blue control inventory. Blue must not read or rely on the red findings before completing its inventory.
3. **Round 2 (Purple)**: attack/defense/bypass reconciliation and residual-risk classification.
4. **Round 3+ (Iteration)**: residual bypass/defense iteration until mitigation, explicit acceptance, or escalation.

## Templates

Use the templates in `templates/wargame/` when running a new exercise:

- `round-0-scope.md`
- `round-1-red.md`
- `round-1-blue.md`
- `round-2-purple.md`
- `round-3-iteration.md`
- `WARGAME_REPORT.md`

## Examples

`examples/demo-peptide-compounding/` contains a fictional regulated-market startup exercise. It demonstrates how to apply the wargame process to a business launch plan where the attack surface is regulatory, operational, claims, channel, and supply-chain risk rather than only software security.

## Anvil Gitea Verification (historical — Gitea retired)

Gitea was retired fleet-wide (SF-023); this repo now lives on GitHub and `gh` is authoritative. The notes below are kept for historical reference only. See `docs/research/anvil-gitea-auth.md`.

For authenticated Anvil Gitea checks, use Gitea REST with `GITEA_TOKEN`; `gh auth status` is not authoritative for this host because GitHub CLI probes GraphQL and Gitea returns HTTP 405.

## Repository Convention

This repository follows the HUMMBL naming convention: `HUMMBL/hummbl-<name>` (kebab-case, lowercase).

## License

Dual-licensed under MIT OR Apache-2.0 — see [LICENSE](LICENSE), [LICENSE-MIT](LICENSE-MIT), and [LICENSE-APACHE](LICENSE-APACHE).
