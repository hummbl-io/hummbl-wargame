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

The wargame skill implements a three-round security exercise:

1. **Round 1 (Red)**: Adversarial testing for agent systems
2. **Round 2 (Blue)**: Defensive analysis and control identification  
3. **Round 3 (Purple)**: Synthesis of attack/defense findings with residual risk assessment

## Templates

Use the templates in `templates/wargame/` when running a new exercise:

- `round-0-scope.md`
- `round-1-red.md`
- `round-1-blue.md`
- `round-2-purple.md`
- `round-3-iteration.md`
- `WARGAME_REPORT.md`

## Examples

`examples/asteriarx-peptide-compounding/` contains a fictional regulated-market startup exercise. It demonstrates how to apply the wargame process to a business launch plan where the attack surface is regulatory, operational, claims, channel, and supply-chain risk rather than only software security.

## Anvil Gitea Verification

For authenticated Anvil Gitea checks, use Gitea REST with `GITEA_TOKEN`; `gh auth status` is not authoritative for this host because GitHub CLI probes GraphQL and Gitea returns HTTP 405. See `docs/anvil-gitea-auth.md`.

## Repository Convention

This repository follows the HUMMBL naming convention: `HUMMBL/hummbl-<name>` (kebab-case, lowercase).

## License

Proprietary - HUMMBL Internal Use Only
