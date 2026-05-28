# hummbl-wargame

Wargame skill for security testing and adversarial analysis.

## Overview

This repository contains the wargame skill for multi-agent security testing and adversarial analysis. The skill implements a structured red→blue→purple security exercise simulation that orchestrates offensive (redteam), defensive (blueteam), and synthesis (purpleteam) analysis in coordinated rounds.

## Skill Structure

```
.agents/skills/wargame/
└── SKILL.md          # Skill definition and orchestration logic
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

## Repository Convention

This repository follows the HUMMBL naming convention: `HUMMBL/hummbl-<name>` (kebab-case, lowercase).

## License

Proprietary - HUMMBL Internal Use Only