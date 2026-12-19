# CONSTITUTION.md — hummbl-wargame

**Status:** v0.1
**Steward:** HUMMBL Research Institute
**Approving human:** Reuben Bowlby
**Source of record:** git

## 1. Identity

`hummbl-io/hummbl-wargame` — Wargame skill for multi-agent security testing and adversarial analysis. Implements a structured red→blue→purple security exercise simulation.

- **Class:** skill
- **Visibility:** private
- **License:** MIT OR Apache-2.0

## 2. Scope

This constitution operates under the HUMMBL Repo Standard. This constitution may be stricter, never weaker.

## 3. Protected invariants

1. **Independent red/blue opening.** Blue must not read or rely on red findings before completing its inventory.
2. **Purple reconciliation.** Purple synthesis happens only after independent red and blue phases.
3. **Structured rounds.** Round 0 (scope), Round 1 (red+blue), Round 2 (purple), Round 3+ (iteration).
4. **Dual license.** The license is MIT OR Apache-2.0 per fleet standing fact SF-036 (operator-ratified); this invariant is amended accordingly.
5. **Receipt integrity.** Any KRINEIA chain is append-only and SHA-256-chained.

## 4. Normative files

- `CONSTITUTION.md`
- `KRINEIA.md`
- `AGENTS.md`
- `SECURITY.md`

## 5. Authority

- **Steward:** HUMMBL Research Institute
- **Approving human:** Reuben Bowlby
- **Agent operating contract:** `AGENTS.md`
- **Receipt manifest:** `KRINEIA.md`

## 6. Receipt-triggering changes

- Any edit to `CONSTITUTION.md`, `KRINEIA.md`, `AGENTS.md`, or `SECURITY.md`
- Any change to a protected invariant (Section 3)
- Any release or version bump

## 7. Amendment

Changes to this constitution require: a PR, a KRINEIA receipt, and human approval (Reuben Bowlby).
