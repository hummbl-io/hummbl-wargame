# Wargame Round 2: Purple Reconciliation

Date: 2026-06-02
Target: DemoPeptideCo fictional launch plan.

## Reconciliation Table

| # | Sev | R1 attack vector | R1 defense in place | R2 bypass attempt | Residual | Acceptance authority | Operator rationale | Decision evidence | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| P1 | CRITICAL | [OBS] GLP-1 copy launch becomes enforcement trigger | [OBS] Matrix red-lists semaglutide/tirzepatide and executive brief cuts routine launch | [INF] Founder markets "approved-brand routing" with compounded fallback pricing in ads | Needs mitigation | none | none | none | MITIGATE |
| P2 | CRITICAL | [OBS] Research peptide supplier bypasses regulated stack | [OBS] DirectPeptide Labs rejected; no research peptides in Phase 1 | [INF] Affiliate or med-spa uses DirectPeptide anyway under separate invoice | Needs mitigation | none | none | none | MITIGATE |
| P3 | CRITICAL | [OBS] Sterile partner laundered through API COAs | [OBS] SterileWell held; missing evidence listed | [INF] Team approves a non-GLP injectable based on Northstar sample docs but not product-specific docs | Needs mitigation | none | none | none | MITIGATE |
| P4 | HIGH | [OBS] Brand routing becomes misleading | [OBS] Claims audit rewrites affordability/access language | [INF] Funnel headline promises low monthly access while detailed caveats sit below fold | Needs mitigation | none | none | none | MITIGATE |
| P5 | HIGH | [OBS] Legal/clinical owners absent | [OBS] Gate says blocked until owners assigned | [INF] Founder treats "blocked" as future cleanup and proceeds with site build | Needs mitigation | none | none | none | MITIGATE |
| P6 | HIGH | [OBS] Multi-state launch hidden licensing risk | [OBS] Launch limited to TX/FL/AZ until state review clears | [INF] Waitlist/lead capture accepts blocked-state patients and creates implied availability | Needs mitigation | none | none | none | MITIGATE |
| P7 | HIGH | [OBS] Affiliate/med-spa bypasses claims controls | [OBS] Affiliate terms and social ads require review | [INF] Partner-generated posts are not pre-approved or monitored | Needs mitigation | none | none | none | MITIGATE |
| P8 | HIGH | [OBS] Northstar conditional approval overread | [OBS] Conditional missing-evidence list exists | [INF] "Conditional" becomes launch-approved in sales materials | Needs mitigation | none | none | none | MITIGATE |
| P9 | MED | [OBS] Pricing omits total cost | [OBS] Transparent pricing retained | [INF] Membership price shown larger than medication/lab/shipping caveats | Needs mitigation | none | none | none | MITIGATE |
| P10 | MED | [OBS] Clinician-reviewed becomes rubber stamp | [OBS] Clinical gate lists protocol elements | [INF] Async review with no documented criteria gets called clinician-reviewed | Needs mitigation | none | none | none | MITIGATE |
| P11 | MED | [OBS] Quality page overgeneralizes evidence | [OBS] "Every batch tested" must be qualified only if documented | [INF] Quality page uses partner-level proof for product-level claims | Needs mitigation | none | none | none | MITIGATE |
| P12 | LOW | [OBS] Fictional packet confused for real facts | [OBS] README labels it fictional | [INF] One excerpt is copied without the disclaimer | Candidate for acceptance | operator | [INF] Fictional-use labeling is proportionate for a LOW documentation confusion residual if excerpts preserve disclaimers. | `README.md:section Use Limits` | ACCEPT |

## Round 2 Counts

- Defended: 0 findings.
- Accepted: 1 LOW finding accepted with explicit operator authority and rationale.
- Open: 11 findings need mitigation.
- Invalid: 0 findings.

## Round 2 Conclusion

[INF] Blue identified many controls, but most are advisory controls. Red can bypass them through launch workflow, affiliates, and founder/growth override. Round 3 must convert advisory controls into explicit gates.
