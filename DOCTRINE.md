# DOCTRINE.md — hummbl-wargame

**Status:** v0.1
**Steward:** HUMMBL Research Institute

## 1. Thesis

hummbl-wargame is a skill for multi-agent security testing and adversarial analysis. The core bet is that structured red→blue→purple exercise simulation produces better security analysis than unstructured red-teaming. The independent red/blue opening ensures blue controls are not biased by red findings, and the purple reconciliation synthesizes both perspectives into actionable residual-risk classification.

## 2. Conceptual vocabulary

- **Red team** — offensive analysis: attack inventory.
- **Blue team** — defensive analysis: control inventory (independent of red).
- **Purple team** — synthesis: attack/defense/bypass reconciliation.
- **Round 0 (Scope)** — target, threat model, round budget, success criteria.
- **Round 1 (Red + Blue)** — independent red attack inventory and blue control inventory.
- **Round 2 (Purple)** — reconciliation and residual-risk classification.
- **Round 3+ (Iteration)** — residual bypass/defense iteration until mitigation, acceptance, or escalation.

## 3. Design principles

1. **Independent opening.** Red and blue work independently in Round 1.
2. **Structured rounds.** Each round has clear inputs and outputs.
3. **Residual risk classification.** Purple synthesis produces actionable risk classification.

## 4. Boundaries

hummbl-wargame provides the wargame skill and templates; it does not define security policy or enforce controls. It simulates exercises; it does not execute attacks.

## 5. Open questions

- How should the wargame process adapt for non-software domains (regulatory, operational)?
- What additional round templates should be added?
