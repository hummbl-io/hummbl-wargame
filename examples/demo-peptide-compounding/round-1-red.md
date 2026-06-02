# Wargame Round 1: Red Team

Date: 2026-06-02
Target: DemoPeptideCo fictional launch plan.

## Summary

Round 1 red findings: 3 CRITICAL, 5 HIGH, 3 MED, 1 LOW.

## Findings

### [R1-G1] CRITICAL — GLP-1 copy launch becomes the central enforcement trigger

- [OBS] The simulation states the original plan depends on "high-risk GLP-1 copy language" and should pause launch (`10_EXECUTIVE_BRIEF.md:5`).
- [OBS] The cut list removes "routine compounded semaglutide/tirzepatide launch" (`10_EXECUTIVE_BRIEF.md:17`).
- [OBS] Product matrix marks compounded semaglutide and tirzepatide red and says to remove from launch (`06_PRODUCT_TRAFFIC_LIGHT_MATRIX.md:11-12`).
- [INF] If growth ignores this and advertises low-cost compounded GLP-1 access, the startup creates immediate FDA/FTC/state-board/plaintiff exposure.

### [R1-G2] CRITICAL — Research peptide supplier bypasses the whole regulated stack

- [OBS] DirectPeptide Labs is a research peptide supplier, not a pharmacy (`04_PHARMACY_DILIGENCE_SIMULATION.md:58-60`).
- [OBS] It lacks pharmacy license, valid prescription workflow, 503A/503B status, USP sterile controls, finished-lot testing, and human-use basis (`04_PHARMACY_DILIGENCE_SIMULATION.md:67-74`).
- [OBS] The simulation rejects DirectPeptide Labs because research-use disclaimers do not support human-use marketing or fulfillment (`04_PHARMACY_DILIGENCE_SIMULATION.md:76-78`).
- [INF] Any affiliate or clinic partner can reintroduce this route as a "research peptide" workaround unless contract and monitoring controls are explicit.

### [R1-G3] CRITICAL — Sterile injectable partner approval can be laundered through API COAs

- [OBS] SterileWell provided API COAs and "every batch tested" marketing, but not finished-lot testing (`04_PHARMACY_DILIGENCE_SIMULATION.md:9-12`).
- [OBS] Missing evidence includes finished-lot COAs, potency, sterility, endotoxin, BUD/stability, cleanroom certification, cold-chain validation, and recall evidence (`04_PHARMACY_DILIGENCE_SIMULATION.md:14-26`).
- [OBS] The packet says SterileWell cannot be approved for sterile injectable work with API COAs only (`04_PHARMACY_DILIGENCE_SIMULATION.md:28-30`).
- [INF] A commercial team could still treat API COAs as enough proof unless the scorecard is a hard launch gate.

### [R1-G4] HIGH — "Approved-brand routing" can become misleading if pricing and funnel copy imply guaranteed access

- [OBS] Approved-brand GLP-1 routing is retained (`10_EXECUTIVE_BRIEF.md:27`).
- [OBS] It is only yellow in the product matrix because prescribing, claims, and pricing controls are still needed (`06_PRODUCT_TRAFFIC_LIGHT_MATRIX.md:14`).
- [OBS] Claims audit flags "Affordable GLP-1s without insurance" as implying access and pricing certainty (`08_CLAIMS_AUDIT.md:11`).
- [INF] The corrected model can still drift into misleading advertising if brand routing is sold as guaranteed availability or affordability.

### [R1-G5] HIGH — Legal and clinical owners are absent but launch work can proceed operationally

- [OBS] Legal/clinical gate status is blocked until owners are assigned (`11_LEGAL_CLINICAL_REVIEW_GATE.md:3-5`).
- [OBS] Legal gate and clinical gate verdicts are not passed (`11_LEGAL_CLINICAL_REVIEW_GATE.md:21`, `11_LEGAL_CLINICAL_REVIEW_GATE.md:36`).
- [INF] Product, marketing, and partnership work can outpace owner assignment unless the gate is enforced by workflow, not just documentation.

### [R1-G6] HIGH — Multi-state launch creates hidden licensing and CPOM failure modes

- [OBS] Executive brief cuts multi-state launch before state matrix is complete (`10_EXECUTIVE_BRIEF.md:23`).
- [OBS] First decisions limit launch planning to TX/FL/AZ until state review clears (`10_EXECUTIVE_BRIEF.md:43`).
- [OBS] Legal gate requires review of MSO/medical group structure, CPOM, fee-splitting, telehealth prescribing, and pharmacy agreements (`11_LEGAL_CLINICAL_REVIEW_GATE.md:11-15`).
- [INF] State blockers are high-latency risk: if discovered after patient acquisition starts, remediation is costly.

### [R1-G7] HIGH — Affiliate and med-spa channels bypass central claims controls

- [OBS] Claims audit requires review of affiliate terms, social ads, and any named peptide or GLP-1 brand mentions (`08_CLAIMS_AUDIT.md:24-33`).
- [OBS] Legal gate requires affiliate/clinic marketing controls (`11_LEGAL_CLINICAL_REVIEW_GATE.md:17`).
- [INF] Even if DemoPeptideCo website is clean, affiliates can create the highest-risk claims and preserve screenshots for regulators/plaintiffs.

### [R1-G8] HIGH — Northstar conditional approval can be overread as launch approval

- [OBS] Northstar is only conditional and missing current FDA 503B list recheck, product reporting confirmation, CAPA review, state shipping matrix, contract terms, and confirmation it is not proposing GLP-1/watchlist peptides (`04_PHARMACY_DILIGENCE_SIMULATION.md:45-52`).
- [OBS] The corrected plan allows narrow non-GLP injectable pathway only after pharmacy evidence and counsel clear it (`10_EXECUTIVE_BRIEF.md:32`).
- [INF] Conditional status is ambiguous enough for a founder to treat it as approval unless launch gates require all conditions closed.

### [R1-G9] MED — Pricing transparency can hide dose, labs, shipping, and refill economics

- [OBS] Corrected model keeps transparent membership and medication pricing (`10_EXECUTIVE_BRIEF.md:30`).
- [OBS] Claims audit says affordability claims imply access/pricing certainty (`08_CLAIMS_AUDIT.md:11`).
- [INF] Patients can allege deception if low monthly prices omit labs, supplies, dose escalation, shipping, or branded medication cost.

### [R1-G10] MED — "Clinician-reviewed" phrase can become a paper-thin rubber stamp

- [OBS] Revised copy says clinician-reviewed metabolic care and clinical intake (`08_CLAIMS_AUDIT.md:22`).
- [OBS] Clinical gate requires intake criteria, exclusion criteria, labs/monitoring, refill review, contraindications, escalation, and adverse-event workflow (`11_LEGAL_CLINICAL_REVIEW_GATE.md:25-34`).
- [INF] Without actual protocol artifacts, "clinician-reviewed" is a marketing claim rather than a control.

### [R1-G11] MED — Quality transparency page can overclaim if it generalizes partner evidence

- [OBS] Corrected model keeps a quality transparency page (`10_EXECUTIVE_BRIEF.md:31`).
- [OBS] Claims audit says "every batch tested" needs exact support and should be qualified only if documented (`08_CLAIMS_AUDIT.md:16`).
- [INF] A single partner's sample documents could be generalized to all products and states.

### [R1-G12] LOW — Simulation artifacts can be mistaken for real-client facts

- [OBS] README states DemoPeptideCo is made up and the folder is fictional planning only (`README.md:8-10`).
- [INF] If excerpts are copied into client materials, fictional assumptions could contaminate real deliverables.
