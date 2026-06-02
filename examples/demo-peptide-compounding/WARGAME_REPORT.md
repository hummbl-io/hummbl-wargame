# Wargame Report: DemoPeptideCo Simulation

Date: 2026-06-02
Target: fictional DemoPeptideCo launch/repositioning plan.

## Scope

[OBS] The target is a fictional telehealth/MSO peptide-compounding startup simulation. The packet already concluded the original broad GLP-1 and peptide catalog should not launch and should be corrected toward a narrower, state-gated, quality-led model (`10_EXECUTIVE_BRIEF.md:5-13`).

## Threat Model

- [ASSUMED] External adversaries: regulator, plaintiff counsel, competitor, journalist, pharmacy board, payment processor, patient complainant.
- [ASSUMED] Internal adversaries: growth team, founder, affiliate, med-spa partner, clinic partner, vendor.
- [ASSUMED] Supply-chain adversaries: research peptide supplier, weak pharmacy partner, partial-evidence pharmacy partner.

Round budget: 3.
Rounds executed: 3.

## Round Summary

Round 1 Red:

- 3 CRITICAL.
- 5 HIGH.
- 3 MED.
- 1 LOW.

Round 1 Blue:

- 9 preventive controls.
- 5 detective controls.
- 4 corrective controls.
- 3 compensating controls.
- 2 cultural/doctrinal controls.

Round 2 Purple:

- Defended/accepted: 1 LOW.
- Open: 11.
- Invalid: 0.

Round 3 Iteration:

- 10 residuals converged to concrete mitigations.
- 1 residual escalated for operator/client decision.

## Posture Grade

Grade: **C**

Criteria:

- [OBS] A requires zero CRITICAL/HIGH residuals and all residuals defended or accepted with explicit operator rationale.
- [OBS] B requires zero CRITICAL residuals and no more than two HIGH residuals, each with a mitigation plan.
- [OBS] C applies when there is one CRITICAL residual or more than two HIGH residuals and hardening is required before ship.
- [OBS] F applies when there are multiple CRITICAL residuals or a systemic defensive gap.

Rationale:

- [OBS] The current launch is already marked no-go (`10_EXECUTIVE_BRIEF.md:47-51`).
- [OBS] Legal, clinical, quality, and marketing gates are not passed (`11_LEGAL_CLINICAL_REVIEW_GATE.md:21`, `11_LEGAL_CLINICAL_REVIEW_GATE.md:36`, `11_LEGAL_CLINICAL_REVIEW_GATE.md:49`, `11_LEGAL_CLINICAL_REVIEW_GATE.md:61`).
- [INF] There are no acceptable CRITICAL residuals for launch, but the simulation has a feasible remediation path if gates are implemented.

## Critical Residuals

### CR-1: GLP-1 Copy Launch

- Evidence: [OBS] Semaglutide and tirzepatide are red and removed from launch (`06_PRODUCT_TRAFFIC_LIGHT_MATRIX.md:11-12`).
- Residual: [INF] Growth could still use approved-brand routing as a cover for compounded fallback pricing.
- Mitigation: [INF] hard product gate blocks GLP-1 pricing, checkout, SKU, fallback copy, and ad language unless legal memo and product approval exist.

### CR-2: Research Peptide Supplier

- Evidence: [OBS] DirectPeptide Labs lacks pharmacy license, prescription workflow, 503A/503B status, USP controls, finished-lot testing, and human-use basis (`04_PHARMACY_DILIGENCE_SIMULATION.md:67-74`).
- Residual: [INF] Affiliate or clinic partner could source independently.
- Mitigation: [INF] affiliate/clinic contracts ban research peptide human-use marketing and require pre-approved copy, monitoring, takedown, indemnity, and termination.

### CR-3: Sterile Injectable Evidence Laundering

- Evidence: [OBS] SterileWell lacks finished-lot COAs, potency, sterility, endotoxin, BUD/stability, cleanroom certification, cold-chain validation, and recall evidence (`04_PHARMACY_DILIGENCE_SIMULATION.md:14-26`).
- Residual: [INF] API COAs or sample partner docs could be overread as product approval.
- Mitigation: [INF] product-specific scorecard for exact substance, route, pharmacy model, state, finished-lot testing, BUD, cold chain, and evidence class.

## High Residuals

1. [INF] Approved-brand routing can be marketed as guaranteed low-cost access.
   - Mitigation: [INF] total-cost disclosure before intake submission.
2. [OBS] Legal and clinical owners are absent (`11_LEGAL_CLINICAL_REVIEW_GATE.md:3-5`).
   - Mitigation: [INF] named independent owners; founder-only ownership escalates.
3. [OBS] Multi-state launch is cut until state matrix is complete (`10_EXECUTIVE_BRIEF.md:23`).
   - Mitigation: [INF] state blocking across ads, lead forms, CRM, provider portal, checkout.
4. [OBS] Affiliate/clinic marketing controls are required (`11_LEGAL_CLINICAL_REVIEW_GATE.md:17`).
   - Mitigation: [INF] pre-approval, monitoring, takedown SLA, termination.
5. [OBS] Northstar is conditional with missing evidence (`04_PHARMACY_DILIGENCE_SIMULATION.md:45-56`).
   - Mitigation: [INF] only `approved` partners appear in sales/provider materials.

## Escalations

### E1: Founder-only compliance ownership

[INF] If the client wants the founder to own legal, clinical, quality, and claims approvals before launch, the wargame does not accept that residual. Escalate to operator/client/counsel.

## Calibration

- [INF] Red won Round 1 on bypass creativity: most attacks exploited advisory controls and commercial pressure.
- [OBS] Blue found meaningful existing controls, especially product matrix, claims audit, and gates.
- [INF] Purple convergence showed the control set is conceptually strong but operationally weak.
- [INF] The biggest gap is not risk awareness. It is enforceability: owner-signed gates, product-specific evidence, state blocking, and affiliate controls.

## Recommendation

No-go for original launch.

Proceed only after these hardening steps:

1. [INF] Implement product gate: no SKU/page/checkout/pricing/ad without legal, clinical, quality, state, and claims approval.
2. [INF] Reject DirectPeptide Labs permanently for human-use pathways.
3. [INF] Require product-specific pharmacy scorecards before any injectable.
4. [INF] Build approved-brand GLP-1 routing with total-cost disclosure.
5. [INF] Name legal, clinical, quality, claims, and compliance owners.
6. [INF] Block unsupported states across all funnel surfaces.
7. [INF] Add affiliate/clinic contracts and monitoring.
8. [INF] Convert `conditional` partner status into a non-launchable state.

Next exercise focus: wargame the revised product-gate workflow once the client facts, states, pharmacy partners, and launch surfaces are real.
