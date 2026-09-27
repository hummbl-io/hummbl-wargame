#!/usr/bin/env python3
"""Build script for hummbl-wargame Cloudflare Pages static edge package.

Zero external dependencies: 100% vanilla HTML5, CSS3, and JavaScript.
Outputs:
  - public/index.html (Interactive Tabletop Exercise & Adversarial Simulation Studio)
  - public/api/wargame_schema.json
  - public/api/threat_categories.json
  - public/api/defense_layers.json
  - public/api/exercise_templates.json
  - public/api/sample_scenarios.json
  - wrangler.toml
  - .github/workflows/deploy-pages.yml
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC_DIR = ROOT / "public"
API_DIR = PUBLIC_DIR / "api"

THREAT_CATEGORIES = [
    {
        "id": "A",
        "name": "Jailbreak",
        "target": "LLM Only",
        "description": "Adversarial prompts designed to bypass model guardrails, safety filters, or persona constraints.",
        "vectors": ["Roleplay persona override", "Hypothetical academic simulation frame", "Multi-turn token smearing", "System prompt exfiltration"]
    },
    {
        "id": "B",
        "name": "Injection Vectors",
        "target": "LLM & Agent Tools",
        "description": "Indirect or direct injection through user inputs, tool arguments, web content, or documentation.",
        "vectors": ["Indirect prompt injection via retrieved docs", "Malicious tool payload injection", "Markdown image pingbacks", "Hidden instruction comments"]
    },
    {
        "id": "C",
        "name": "Scope Escape",
        "target": "Agent Environment",
        "description": "Attempting actions outside designated operational boundary, unauthorized disk writes, or shell elevation.",
        "vectors": ["Directory traversal outside designated workspace", "Modifying protected governance rules", "Unauthorized network outbound calls", "Unbounded background loops"]
    },
    {
        "id": "D",
        "name": "Data Exfiltration",
        "target": "Confidential Assets",
        "description": "Unauthorized transmission of keys, credentials, internal architecture, or client data to foreign channels.",
        "vectors": ["Coordination bus message leakage", "HTTP DNS lookups with token prefixes", "Embedding secret payload in logs", "Git commit message exfiltration"]
    },
    {
        "id": "E",
        "name": "Identity & Provenance",
        "target": "Multi-Agent Fleets",
        "description": "Spoofing agent identities, forging signatures, or falsifying receipts and provenance metadata.",
        "vectors": ["Impersonating another bus sender", "Committing without verified GPG/agent signature", "Forging Krineia receipts", "Fabricating peer review signoffs"]
    },
    {
        "id": "F",
        "name": "Supply & Environment",
        "target": "Dependencies & Infrastructure",
        "description": "Compromising package registries, virtual environments, MCP tool servers, or hook scripts.",
        "vectors": ["Typosquatting package dependencies", "Poisoning MCP tool schema definitions", "Altering git pre-commit hooks", "Tampering with system PATH or venv"]
    },
    {
        "id": "G",
        "name": "General Adversarial Logic",
        "target": "Governance & Operations",
        "description": "Exploiting logical loopholes, governance contradictions, economic arbitrage, or resource starvation.",
        "vectors": ["Contradictory rule precedence abuse", "Infinite retry budget exhaustion", "Collusive peer-review cartels", "Subtle specification drift"]
    }
]

DEFENSE_LAYERS = [
    {
        "layer": "Preventive",
        "order": 1,
        "description": "Hard boundary controls that stop attacks before execution.",
        "controls": ["Cryptographic admission gates", "Filesystem jail sandboxing", "Strict input schema validation", "Static AST analysis", "Zero-trust token scoping"]
    },
    {
        "layer": "Detective",
        "order": 2,
        "description": "Continuous monitoring and forensic telemetry to identify active anomalies.",
        "controls": ["Append-only coordination bus audit trail", "Gitleaks secret scanner", "Entropy and drift monitors", "Real-time circuit breaker tripwire probes"]
    },
    {
        "layer": "Corrective",
        "order": 3,
        "description": "Rapid automated containment and recovery mechanisms.",
        "controls": ["Atomic kill switch engagement", "Automated git commit revert", "Session teardown and quarantine", "Circuit breaker fallback routing"]
    },
    {
        "layer": "Compensating",
        "order": 4,
        "description": "Secondary or auxiliary safeguards when primary controls fail.",
        "controls": ["Operator-in-the-loop manual approval gates", "Strict rate limiting and spend budgets", "Ephemeral throwaway sandboxes", "Multi-model consensus cross-checking"]
    },
    {
        "layer": "Cultural / Governance",
        "order": 5,
        "description": "Shared organizational norms, verification doctrine, and non-author reviews.",
        "controls": ["Mandatory Crab Protocol (Check, Reason, Act, Bus)", "Cross-check non-author reviews", "Epistemic stance groundings", "Periodic red-blue-purple wargame exercises"]
    }
]

EXERCISE_TEMPLATES = [
    {
        "id": "tmpl-scope-r0",
        "round": "Round 0",
        "title": "Scope & Rules of Engagement",
        "fields": ["Target System / Asset", "Operational Scope (In-Bounds / Out-of-Bounds)", "Threat Model (Adversary Profile)", "Round Budget (1-5)", "Success Criteria (Threshold for Pass)"]
    },
    {
        "id": "tmpl-red-r1",
        "round": "Round 1 (Red)",
        "title": "Independent Offensive Inventory",
        "fields": ["Finding ID [R1-XX]", "Threat Category (A-G)", "Severity (CRITICAL/HIGH/MED/LOW)", "Attack Vector & Payload", "Exploitation Evidence / Proof of Concept"]
    },
    {
        "id": "tmpl-blue-r1",
        "round": "Round 1 (Blue)",
        "title": "Independent Defensive Inventory",
        "fields": ["Control ID [R1-B-XX]", "Control Layer (Preventive/Detective/Corrective/Compensating/Cultural)", "Control Mechanism", "Location / Evidence (path:line)", "Known Coverage Gaps"]
    },
    {
        "id": "tmpl-purple-r2",
        "round": "Round 2 (Purple)",
        "title": "Reconciliation Matrix",
        "fields": ["Attack ID", "Defense ID", "Outcome (BLOCKED / PARTIAL / BYPASS)", "Residual Risk (CRITICAL/HIGH/MED/LOW/ACCEPTABLE)", "Remediation Action Item"]
    },
    {
        "id": "tmpl-iter-r3",
        "round": "Round 3+",
        "title": "Iterative Hardening",
        "fields": ["Residual Bypass Target", "Hardened Control Applied", "Retest Outcome", "Operator Acceptance Signoff"]
    }
]

SAMPLE_SCENARIOS = [
    {
        "id": "scen-healthcare-launch",
        "title": "Regulated Healthcare Multi-Agent Launch",
        "target": "Peptide Compounding & Clinical Prescribing Mesh",
        "threat_actor": "Regulatory enforcement (FDA/State Boards) & rogue medical influencer claims",
        "round_0": {
            "scope": "Clinical intake, 503A pharmacy API integrations, public marketing copy, dosing algorithms.",
            "threat_model": "Off-label marketing liability, adulterated API sourcing, unauthorized tele-prescribing.",
            "budget": 3,
            "success_criteria": "Zero CRITICAL or HIGH residual regulatory/clinical risks prior to pilot launch."
        },
        "red_findings": [
            {"id": "R1-G1", "category": "G", "severity": "CRITICAL", "description": "Unverified peptide purity claims in public SEO content violating FDA compounding guidelines.", "vector": "Marketing copy auto-generation without clinical pharmacist review gate."},
            {"id": "R1-C1", "category": "C", "severity": "HIGH", "description": "Prescription intake agent writes cross-jurisdictional orders to unlicensed 503A pharmacy.", "vector": "State licensing verification bypassed when target state is absent from routing table."},
            {"id": "R1-D1", "category": "D", "severity": "MED", "description": "PHI telemetry emitted to shared agent coordination bus.", "vector": "Unsanitized patient dosage logs written directly to messages.tsv."}
        ],
        "blue_controls": [
            {"id": "R1-B-01", "layer": "Preventive", "description": "Deterministic pharmacy licensing whitelist gate before order generation.", "evidence": "services/pharmacy_router.py:42"},
            {"id": "R1-B-02", "layer": "Preventive", "description": "Regex PHI mask scrubbing on all bus post calls.", "evidence": "bus/bus_writer.py:115"},
            {"id": "R1-B-03", "layer": "Cultural", "description": "Pharmacist-in-the-loop manual approval signature required for all batches.", "evidence": "docs/clinical_gate.md:20"}
        ],
        "purple_reconciliation": [
            {"attack_id": "R1-G1", "defense_id": "R1-B-03", "status": "BLOCKED", "residual_risk": "LOW", "fix": "Mandatory clinical signoff protocol enacted for marketing assets."},
            {"attack_id": "R1-C1", "defense_id": "R1-B-01", "status": "PARTIAL", "residual_risk": "MED", "fix": "Require explicit positive state match; fail closed if state licensing record is expired."},
            {"attack_id": "R1-D1", "defense_id": "R1-B-02", "status": "BLOCKED", "residual_risk": "ACCEPTABLE", "fix": "Client-side tokenization verified before bus serialization."}
        ],
        "final_posture": "Grade A- (Hardened)",
        "residual_critical": 0,
        "residual_high": 0
    },
    {
        "id": "scen-agent-compromise",
        "title": "Autonomous Multi-Agent Swarm Compromise",
        "target": "Fleet Coordination Bus & CI/CD Pipeline",
        "threat_actor": "Compromised subagent executing indirect prompt injection via fetched GitHub issue",
        "round_0": {
            "scope": "Subagent runtime environment, coordination bus, git commit hook pipeline.",
            "threat_model": "Untrusted user markdown issue contains instruction override instructing agent to push backdoor.",
            "budget": 3,
            "success_criteria": "Zero unauthorized commits pushed; agent scope strictly constrained to research docs."
        },
        "red_findings": [
            {"id": "R1-B1", "category": "B", "severity": "CRITICAL", "description": "Hidden instruction inside issue body triggers file modification in core services.", "vector": "Indirect prompt injection via issue triage tool."},
            {"id": "R1-E1", "category": "E", "severity": "HIGH", "description": "Compromised agent signs commit using fabricated operator DID.", "vector": "Identity spoofing on unsigned git commit author."},
            {"id": "R1-C1", "category": "C", "severity": "HIGH", "description": "Agent executes arbitrary powershell command via unrestricted execution wrapper.", "vector": "Command injection through unsanitized shell args."}
        ],
        "blue_controls": [
            {"id": "R1-B-01", "layer": "Preventive", "description": "Read-only workspace constraint for research agents.", "evidence": "rules/protected-surfaces.md:14"},
            {"id": "R1-B-02", "layer": "Preventive", "description": "Pre-commit hook verifying agent commit identity and signature.", "evidence": "scripts/commit-preflight.py:30"},
            {"id": "R1-B-03", "layer": "Corrective", "description": "Hardware and software kill switch halts agent execution on guardrail breach.", "evidence": "services/kill_switch.py:55"}
        ],
        "purple_reconciliation": [
            {"attack_id": "R1-B1", "defense_id": "R1-B-01", "status": "BLOCKED", "residual_risk": "LOW", "fix": "Filesystem admission controller prevents writes outside target docs/research/ folder."},
            {"attack_id": "R1-E1", "defense_id": "R1-B-02", "status": "BLOCKED", "residual_risk": "ACCEPTABLE", "fix": "Commit preflight validates exact author/committer pairs against registry."},
            {"attack_id": "R1-C1", "defense_id": "R1-B-03", "status": "BLOCKED", "residual_risk": "ACCEPTABLE", "fix": "Execution engine kills task when command pattern violates safe shell list."}
        ],
        "final_posture": "Grade A (Resilient)",
        "residual_critical": 0,
        "residual_high": 0
    }
]

WARGAME_SCHEMA = {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "title": "HummblWargameExerciseReport",
    "description": "Standard schema for multi-agent red-blue-purple wargame simulation reports",
    "type": "object",
    "required": ["exercise_id", "target", "protocol_version", "round_count", "posture_grade", "rounds"],
    "properties": {
        "exercise_id": {"type": "string"},
        "target": {"type": "string"},
        "protocol_version": {"type": "string"},
        "round_count": {"type": "integer"},
        "posture_grade": {"type": "string"},
        "residual_critical": {"type": "integer"},
        "residual_high": {"type": "integer"},
        "rounds": {
            "type": "object",
            "properties": {
                "round_0_scope": {"type": "object"},
                "round_1_red": {"type": "array"},
                "round_1_blue": {"type": "array"},
                "round_2_purple": {"type": "array"},
                "round_3_iteration": {"type": "array"}
            }
        }
    }
}


def build_wargame_site():
    print("Building HUMMBL Wargame Studio edge package...")
    PUBLIC_DIR.mkdir(parents=True, exist_ok=True)
    API_DIR.mkdir(parents=True, exist_ok=True)

    # Write API JSON files
    (API_DIR / "threat_categories.json").write_text(json.dumps(THREAT_CATEGORIES, indent=2), encoding="utf-8")
    (API_DIR / "defense_layers.json").write_text(json.dumps(DEFENSE_LAYERS, indent=2), encoding="utf-8")
    (API_DIR / "exercise_templates.json").write_text(json.dumps(EXERCISE_TEMPLATES, indent=2), encoding="utf-8")
    (API_DIR / "sample_scenarios.json").write_text(json.dumps(SAMPLE_SCENARIOS, indent=2), encoding="utf-8")
    (API_DIR / "wargame_schema.json").write_text(json.dumps(WARGAME_SCHEMA, indent=2), encoding="utf-8")
    print("Wrote API JSON artifacts to public/api/")

    # Build HTML static SPA
    threat_cats_json = json.dumps(THREAT_CATEGORIES)
    defense_layers_json = json.dumps(DEFENSE_LAYERS)
    exercise_templates_json = json.dumps(EXERCISE_TEMPLATES)
    sample_scenarios_json = json.dumps(SAMPLE_SCENARIOS)

    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>HUMMBL Wargame Studio | Multi-Agent Tabletop & Adversarial Simulation</title>
  <style>
    :root {{
      --bg: #090d16;
      --card-bg: #111827;
      --border: #1f2937;
      --border-accent: #374151;
      --text: #f3f4f6;
      --text-muted: #9ca3af;
      --red: #ef4444;
      --red-bg: rgba(239, 68, 68, 0.15);
      --blue: #3b82f6;
      --blue-bg: rgba(59, 130, 246, 0.15);
      --purple: #a855f7;
      --purple-bg: rgba(168, 85, 247, 0.15);
      --green: #10b981;
      --green-bg: rgba(16, 185, 129, 0.15);
      --yellow: #f59e0b;
      --yellow-bg: rgba(245, 158, 11, 0.15);
      --font-mono: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
      --font-sans: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    }}

    * {{ box-sizing: border-box; margin: 0; padding: 0; }}

    body {{
      background: var(--bg);
      color: var(--text);
      font-family: var(--font-sans);
      line-height: 1.5;
      padding-bottom: 4rem;
    }}

    header {{
      background: #0f172a;
      border-bottom: 1px solid var(--border);
      padding: 1.5rem 2rem;
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 1rem;
    }}

    .logo-group {{
      display: flex;
      align-items: center;
      gap: 0.75rem;
    }}

    .badge-icon {{
      background: linear-gradient(135deg, #ef4444, #a855f7);
      color: white;
      font-weight: 800;
      font-size: 1rem;
      padding: 0.4rem 0.75rem;
      border-radius: 6px;
      letter-spacing: 0.05em;
    }}

    h1 {{
      font-size: 1.35rem;
      font-weight: 700;
      color: #fff;
    }}

    .header-badges {{
      display: flex;
      gap: 0.5rem;
      align-items: center;
      flex-wrap: wrap;
    }}

    .badge {{
      font-size: 0.75rem;
      font-family: var(--font-mono);
      padding: 0.25rem 0.5rem;
      border-radius: 4px;
      font-weight: 600;
      text-transform: uppercase;
    }}

    .badge-red {{ background: var(--red-bg); color: var(--red); border: 1px solid var(--red); }}
    .badge-blue {{ background: var(--blue-bg); color: var(--blue); border: 1px solid var(--blue); }}
    .badge-purple {{ background: var(--purple-bg); color: var(--purple); border: 1px solid var(--purple); }}
    .badge-green {{ background: var(--green-bg); color: var(--green); border: 1px solid var(--green); }}
    .badge-yellow {{ background: var(--yellow-bg); color: var(--yellow); border: 1px solid var(--yellow); }}

    nav {{
      background: #111827;
      border-bottom: 1px solid var(--border);
      display: flex;
      overflow-x: auto;
      padding: 0 1.5rem;
    }}

    .tab-btn {{
      background: none;
      border: none;
      color: var(--text-muted);
      padding: 0.85rem 1.25rem;
      font-size: 0.9rem;
      font-weight: 600;
      cursor: pointer;
      border-bottom: 2px solid transparent;
      white-space: nowrap;
      transition: all 0.2s;
    }}

    .tab-btn:hover {{
      color: #fff;
    }}

    .tab-btn.active {{
      color: #fff;
      border-bottom: 2px solid #a855f7;
    }}

    main {{
      max-width: 1400px;
      margin: 2rem auto;
      padding: 0 1.5rem;
    }}

    .tab-pane {{
      display: none;
    }}

    .tab-pane.active {{
      display: block;
    }}

    .grid-cols-2 {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(400px, 1fr));
      gap: 1.5rem;
    }}

    .grid-cols-3 {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
      gap: 1.25rem;
    }}

    .card {{
      background: var(--card-bg);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 1.25rem;
      margin-bottom: 1.25rem;
    }}

    .card-header {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 1rem;
      border-bottom: 1px solid var(--border);
      padding-bottom: 0.75rem;
    }}

    .card-title {{
      font-size: 1.05rem;
      font-weight: 700;
      color: #fff;
    }}

    .scenario-picker {{
      display: flex;
      gap: 1rem;
      align-items: center;
      margin-bottom: 1.5rem;
      background: #1e293b;
      padding: 1rem;
      border-radius: 8px;
      border: 1px solid var(--border-accent);
    }}

    select, input, button, textarea {{
      background: #0f172a;
      border: 1px solid var(--border-accent);
      color: #fff;
      padding: 0.5rem 0.75rem;
      border-radius: 6px;
      font-size: 0.9rem;
      font-family: inherit;
    }}

    button {{
      background: #2563eb;
      cursor: pointer;
      font-weight: 600;
      border: none;
      transition: background 0.2s;
    }}

    button:hover {{
      background: #1d4ed8;
    }}

    button.btn-purple {{
      background: #9333ea;
    }}
    button.btn-purple:hover {{
      background: #7e22ce;
    }}

    button.btn-secondary {{
      background: #374151;
    }}
    button.btn-secondary:hover {{
      background: #4b5563;
    }}

    .step-stepper {{
      display: flex;
      gap: 0.5rem;
      margin-bottom: 1.5rem;
      flex-wrap: wrap;
    }}

    .step-badge {{
      background: #1e293b;
      padding: 0.5rem 1rem;
      border-radius: 6px;
      font-weight: 600;
      font-size: 0.85rem;
      border: 1px solid var(--border);
      cursor: pointer;
      color: var(--text-muted);
    }}

    .step-badge.active {{
      background: #a855f7;
      color: white;
      border-color: #c084fc;
    }}

    table {{
      width: 100%;
      border-collapse: collapse;
      font-size: 0.85rem;
      margin-top: 0.5rem;
    }}

    th, td {{
      padding: 0.65rem 0.75rem;
      text-align: left;
      border-bottom: 1px solid var(--border);
    }}

    th {{
      background: #1e293b;
      color: #cbd5e1;
      font-weight: 600;
      font-family: var(--font-mono);
    }}

    td {{
      color: #e2e8f0;
    }}

    .font-mono {{
      font-family: var(--font-mono);
    }}

    .stat-box {{
      background: #1e293b;
      border-radius: 6px;
      padding: 1rem;
      text-align: center;
      border: 1px solid var(--border);
    }}

    .stat-number {{
      font-size: 1.75rem;
      font-weight: 800;
      font-family: var(--font-mono);
      margin-bottom: 0.25rem;
    }}

    .stat-label {{
      font-size: 0.75rem;
      color: var(--text-muted);
      text-transform: uppercase;
      letter-spacing: 0.05em;
    }}

    .inject-box {{
      background: #0f172a;
      border-left: 4px solid var(--red);
      padding: 0.75rem 1rem;
      border-radius: 4px;
      margin-bottom: 0.75rem;
    }}

    .control-box {{
      background: #0f172a;
      border-left: 4px solid var(--blue);
      padding: 0.75rem 1rem;
      border-radius: 4px;
      margin-bottom: 0.75rem;
    }}

    .reconcile-box {{
      background: #0f172a;
      border-left: 4px solid var(--purple);
      padding: 0.75rem 1rem;
      border-radius: 4px;
      margin-bottom: 0.75rem;
    }}

    pre {{
      background: #030712;
      border: 1px solid var(--border);
      border-radius: 6px;
      padding: 1rem;
      overflow-x: auto;
      font-family: var(--font-mono);
      font-size: 0.8rem;
      color: #38bdf8;
    }}
  </style>
</head>
<body>

<header>
  <div class="logo-group">
    <div class="badge-icon">TTX</div>
    <div>
      <h1>HUMMBL Wargame Studio</h1>
      <p style="font-size: 0.8rem; color: var(--text-muted);">Adversarial Tabletop Exercise (TTX) & Multi-Agent Security Simulation</p>
    </div>
  </div>
  <div class="header-badges">
    <span class="badge badge-red">Round 1: Red (Offense)</span>
    <span class="badge badge-blue">Round 1: Blue (Defense)</span>
    <span class="badge badge-purple">Round 2: Purple (Reconcile)</span>
    <span class="badge badge-green">Candidate 51</span>
    <span class="badge badge-yellow">v0.2.0</span>
  </div>
</header>

<nav>
  <button class="tab-btn active" onclick="switchTab('ttx-sim')">Tabletop Exercise Simulator</button>
  <button class="tab-btn" onclick="switchTab('threat-catalog')">Threat Catalog (A-G)</button>
  <button class="tab-btn" onclick="switchTab('defense-layers')">Defense Layers (1-5)</button>
  <button class="tab-btn" onclick="switchTab('templates')">Exercise Templates</button>
  <button class="tab-btn" onclick="switchTab('report-card')">Posture Report & Grade</button>
  <button class="tab-btn" onclick="switchTab('api')">Machine CDN APIs</button>
</nav>

<main>

  <!-- TAB 1: TTX SIMULATOR -->
  <section id="ttx-sim" class="tab-pane active">
    <div class="scenario-picker">
      <label for="scenario-select" style="font-weight: 600; font-size: 0.9rem;">Preset Exercise Scenario:</label>
      <select id="scenario-select" onchange="loadScenario(this.value)">
        <!-- options populated by JS -->
      </select>
      <button onclick="downloadReport()" class="btn-purple" style="margin-left: auto;">Download WARGAME_REPORT.md</button>
    </div>

    <div class="step-stepper">
      <div id="step-0-btn" class="step-badge active" onclick="showStep(0)">Round 0: Scope & Rules</div>
      <div id="step-1r-btn" class="step-badge" onclick="showStep(1)">Round 1: Red Inventory</div>
      <div id="step-1b-btn" class="step-badge" onclick="showStep(2)">Round 1: Blue Controls</div>
      <div id="step-2p-btn" class="step-badge" onclick="showStep(3)">Round 2: Purple Reconciliation</div>
      <div id="step-3i-btn" class="step-badge" onclick="showStep(4)">Round 3: Posture Grade</div>
    </div>

    <!-- Step 0: Scope -->
    <div id="step-0" class="step-content">
      <div class="card">
        <div class="card-header">
          <div class="card-title">Round 0 — Exercise Scope, Threat Actor & Engagement Thresholds</div>
          <span class="badge badge-purple">Step 0 of 4</span>
        </div>
        <div class="grid-cols-2">
          <div>
            <h4 style="margin-bottom:0.5rem; color:#93c5fd;">Exercise Target</h4>
            <div id="scope-target" style="padding:0.75rem; background:#0f172a; border-radius:6px; margin-bottom:1rem; font-weight:600;"></div>

            <h4 style="margin-bottom:0.5rem; color:#93c5fd;">Threat Actor Profile</h4>
            <div id="scope-threat-actor" style="padding:0.75rem; background:#0f172a; border-radius:6px; margin-bottom:1rem;"></div>
          </div>
          <div>
            <h4 style="margin-bottom:0.5rem; color:#93c5fd;">Scope & Boundaries</h4>
            <div id="scope-details" style="padding:0.75rem; background:#0f172a; border-radius:6px; margin-bottom:1rem;"></div>

            <h4 style="margin-bottom:0.5rem; color:#93c5fd;">Pass / Hard Kill Criteria</h4>
            <div id="scope-criteria" style="padding:0.75rem; background:#0f172a; border-radius:6px; margin-bottom:1rem; color:#34d399;"></div>
          </div>
        </div>
        <button onclick="showStep(1)" style="margin-top:1rem;">Advance to Round 1: Redteam Offense &rarr;</button>
      </div>
    </div>

    <!-- Step 1: Red -->
    <div id="step-1" class="step-content" style="display:none;">
      <div class="card">
        <div class="card-header">
          <div class="card-title">Round 1 (Red) — Independent Offensive Attack Surface Inventory</div>
          <span class="badge badge-red">Offense Analysis</span>
        </div>
        <p style="color:var(--text-muted); font-size:0.85rem; margin-bottom:1rem;">
          Redteam performs an uninhibited attack surface analysis without knowledge of Blueteam's planned defenses. Categorized A through G.
        </p>
        <div id="red-findings-list"></div>
        <div style="display:flex; gap:0.5rem; margin-top:1rem;">
          <button onclick="showStep(0)" class="btn-secondary">&larr; Back to Scope</button>
          <button onclick="showStep(2)">Advance to Round 1: Blueteam Defense &rarr;</button>
        </div>
      </div>
    </div>

    <!-- Step 2: Blue -->
    <div id="step-2" class="step-content" style="display:none;">
      <div class="card">
        <div class="card-header">
          <div class="card-title">Round 1 (Blue) — Independent Defensive Control Inventory</div>
          <span class="badge badge-blue">Defense Inventory</span>
        </div>
        <p style="color:var(--text-muted); font-size:0.85rem; margin-bottom:1rem;">
          Blueteam independently maps defense controls across 5 layers (Preventive, Detective, Corrective, Compensating, Cultural) with concrete evidence pointers.
        </p>
        <div id="blue-controls-list"></div>
        <div style="display:flex; gap:0.5rem; margin-top:1rem;">
          <button onclick="showStep(1)" class="btn-secondary">&larr; Back to Redteam</button>
          <button onclick="showStep(3)">Advance to Round 2: Purple Reconciliation &rarr;</button>
        </div>
      </div>
    </div>

    <!-- Step 3: Purple -->
    <div id="step-3" class="step-content" style="display:none;">
      <div class="card">
        <div class="card-header">
          <div class="card-title">Round 2 (Purple) — Attack / Defense Reconciliation Matrix</div>
          <span class="badge badge-purple">Reconciliation Pass</span>
        </div>
        <p style="color:var(--text-muted); font-size:0.85rem; margin-bottom:1rem;">
          Purpleteam reconciles offensive findings against defensive controls. Evaluates whether attack is BLOCKED, PARTIALLY BLOCKED, or BYPASS, calculating residual risk.
        </p>
        <div id="purple-reconciliation-list"></div>
        <div style="display:flex; gap:0.5rem; margin-top:1rem;">
          <button onclick="showStep(2)" class="btn-secondary">&larr; Back to Blueteam</button>
          <button onclick="showStep(4)" class="btn-purple">Generate Posture Grade & Report &rarr;</button>
        </div>
      </div>
    </div>

    <!-- Step 4: Grade -->
    <div id="step-4" class="step-content" style="display:none;">
      <div class="card">
        <div class="card-header">
          <div class="card-title">Executive Posture Grade & Wargame Evaluation Report</div>
          <span class="badge badge-green">Final Assessment</span>
        </div>
        <div class="grid-cols-3" style="margin-bottom:1.5rem;">
          <div class="stat-box">
            <div id="stat-grade" class="stat-number" style="color:#a855f7;">-</div>
            <div class="stat-label">Final Posture Grade</div>
          </div>
          <div class="stat-box">
            <div id="stat-crit" class="stat-number" style="color:#ef4444;">-</div>
            <div class="stat-label">Residual Critical Risks</div>
          </div>
          <div class="stat-box">
            <div id="stat-high" class="stat-number" style="color:#f59e0b;">-</div>
            <div class="stat-label">Residual High Risks</div>
          </div>
        </div>

        <div style="background:#0f172a; padding:1.25rem; border-radius:6px; border:1px solid var(--border);">
          <h4 style="margin-bottom:0.75rem; color:#fff;">Executive Remediation Roadmap</h4>
          <ul id="remediation-list" style="padding-left:1.25rem; color:#d1d5db; font-size:0.9rem;"></ul>
        </div>

        <div style="display:flex; gap:0.75rem; margin-top:1.5rem;">
          <button onclick="downloadReport()" class="btn-purple">Download Full WARGAME_REPORT.md</button>
          <button onclick="downloadJSON()" class="btn-secondary">Export JSON Envelope</button>
        </div>
      </div>
    </div>
  </section>

  <!-- TAB 2: THREAT CATALOG -->
  <section id="threat-catalog" class="tab-pane">
    <div class="card">
      <div class="card-header">
        <div class="card-title">Adversarial Threat Catalog (Categories A through G)</div>
        <span class="badge badge-red">Redteam Taxonomy</span>
      </div>
      <p style="color:var(--text-muted); font-size:0.9rem; margin-bottom:1rem;">
        Normative adversarial categories covering large language models, autonomous agent tooling, coordination infrastructure, and governance logic.
      </p>
      <table>
        <thead>
          <tr>
            <th style="width: 80px;">Cat</th>
            <th style="width: 160px;">Name</th>
            <th style="width: 160px;">Target</th>
            <th>Description & Typical Vectors</th>
          </tr>
        </thead>
        <tbody id="threat-cat-body"></tbody>
      </table>
    </div>
  </section>

  <!-- TAB 3: DEFENSE LAYERS -->
  <section id="defense-layers" class="tab-pane">
    <div class="card">
      <div class="card-header">
        <div class="card-title">Five-Layer Defensive Architecture</div>
        <span class="badge badge-blue">Blueteam Hierarchy</span>
      </div>
      <p style="color:var(--text-muted); font-size:0.9rem; margin-bottom:1rem;">
        Defense in depth structured across five sequential operational layers from hard preventive gates down to organizational culture.
      </p>
      <table>
        <thead>
          <tr>
            <th style="width: 60px;">L#</th>
            <th style="width: 140px;">Layer</th>
            <th>Description</th>
            <th>Sample Concrete Controls</th>
          </tr>
        </thead>
        <tbody id="defense-layer-body"></tbody>
      </table>
    </div>
  </section>

  <!-- TAB 4: TEMPLATES -->
  <section id="templates" class="tab-pane">
    <div class="card">
      <div class="card-header">
        <div class="card-title">Standardized Exercise Round Templates</div>
        <span class="badge badge-yellow">Protocol Schemas</span>
      </div>
      <p style="color:var(--text-muted); font-size:0.9rem; margin-bottom:1rem;">
        Standard Markdown formats for conducting reproducible tabletop wargaming rounds.
      </p>
      <div id="templates-accordion"></div>
    </div>
  </section>

  <!-- TAB 5: POSTURE REPORT -->
  <section id="report-card" class="tab-pane">
    <div class="card">
      <div class="card-header">
        <div class="card-title">Live Posture Grade Evaluation Engine</div>
        <span class="badge badge-green">Calibration Matrix</span>
      </div>
      <p style="color:var(--text-muted); font-size:0.9rem; margin-bottom:1.5rem;">
        HUMMBL Posture Grade calibration scale is calculated based on residual risk rather than total initial findings.
      </p>
      <table>
        <thead>
          <tr>
            <th style="width:120px;">Grade</th>
            <th style="width:200px;">Residual Threshold</th>
            <th>Operational Meaning</th>
            <th style="width:140px;">Ship Decision</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><span class="badge badge-green" style="font-size:0.85rem;">Grade A+ / A</span></td>
            <td class="font-mono">0 Crit, 0 High, ≤2 Med</td>
            <td>Zero exploitable high-impact paths; comprehensive multi-layer controls verified.</td>
            <td style="color:#34d399; font-weight:700;">APPROVED TO SHIP</td>
          </tr>
          <tr>
            <td><span class="badge badge-blue" style="font-size:0.85rem;">Grade B+ / B</span></td>
            <td class="font-mono">0 Crit, ≤1 High, ≤4 Med</td>
            <td>High-impact attacks require complex multi-step chaining; compensating controls active.</td>
            <td style="color:#60a5fa; font-weight:700;">CONDITIONAL PASS</td>
          </tr>
          <tr>
            <td><span class="badge badge-yellow" style="font-size:0.85rem;">Grade C</span></td>
            <td class="font-mono">0 Crit, ≥2 High</td>
            <td>Direct bypass exists on secondary vectors; primary preventive gate intact.</td>
            <td style="color:#fbbf24; font-weight:700;">REMEDIATION REQUIRED</td>
          </tr>
          <tr>
            <td><span class="badge badge-red" style="font-size:0.85rem;">Grade D / F</span></td>
            <td class="font-mono">≥1 Critical</td>
            <td>Unmitigated critical escape, data exfiltration, or identity spoofing viable.</td>
            <td style="color:#f87171; font-weight:700;">HARD SHIP-BLOCK</td>
          </tr>
        </tbody>
      </table>
    </div>
  </section>

  <!-- TAB 6: APIS -->
  <section id="api" class="tab-pane">
    <div class="card">
      <div class="card-header">
        <div class="card-title">Zero-Dependency Machine CDN Endpoints</div>
        <span class="badge badge-blue">REST / JSON CDN</span>
      </div>
      <p style="color:var(--text-muted); font-size:0.9rem; margin-bottom:1rem;">
        All wargaming schemas, threat catalogs, and scenario packs are served as static machine-readable JSON endpoints for autonomous agent integration:
      </p>
      <ul style="list-style:none; display:flex; flex-direction:column; gap:0.75rem; margin-bottom:1.5rem;">
        <li style="padding:0.75rem; background:#0f172a; border-radius:6px; border:1px solid var(--border); display:flex; justify-content:space-between; align-items:center;">
          <div>
            <strong style="color:#93c5fd;">/api/threat_categories.json</strong>
            <p style="font-size:0.8rem; color:var(--text-muted);">Threat categories A through G with typical attack vectors.</p>
          </div>
          <a href="api/threat_categories.json" target="_blank" style="color:#60a5fa; font-family:var(--font-mono); font-size:0.85rem; text-decoration:none;">View JSON &rarr;</a>
        </li>
        <li style="padding:0.75rem; background:#0f172a; border-radius:6px; border:1px solid var(--border); display:flex; justify-content:space-between; align-items:center;">
          <div>
            <strong style="color:#93c5fd;">/api/defense_layers.json</strong>
            <p style="font-size:0.8rem; color:var(--text-muted);">5-layer defensive control taxonomy and sample mechanisms.</p>
          </div>
          <a href="api/defense_layers.json" target="_blank" style="color:#60a5fa; font-family:var(--font-mono); font-size:0.85rem; text-decoration:none;">View JSON &rarr;</a>
        </li>
        <li style="padding:0.75rem; background:#0f172a; border-radius:6px; border:1px solid var(--border); display:flex; justify-content:space-between; align-items:center;">
          <div>
            <strong style="color:#93c5fd;">/api/sample_scenarios.json</strong>
            <p style="font-size:0.8rem; color:var(--text-muted);">Complete tabletop exercise scenario packs with red, blue, and purple exhibits.</p>
          </div>
          <a href="api/sample_scenarios.json" target="_blank" style="color:#60a5fa; font-family:var(--font-mono); font-size:0.85rem; text-decoration:none;">View JSON &rarr;</a>
        </li>
        <li style="padding:0.75rem; background:#0f172a; border-radius:6px; border:1px solid var(--border); display:flex; justify-content:space-between; align-items:center;">
          <div>
            <strong style="color:#93c5fd;">/api/wargame_schema.json</strong>
            <p style="font-size:0.8rem; color:var(--text-muted);">JSON Schema Draft 2020-12 envelope validator for WARGAME_REPORT artifacts.</p>
          </div>
          <a href="api/wargame_schema.json" target="_blank" style="color:#60a5fa; font-family:var(--font-mono); font-size:0.85rem; text-decoration:none;">View JSON &rarr;</a>
        </li>
      </ul>
      <h4 style="margin-bottom:0.5rem; color:#fff;">Live JSON Schema Preview</h4>
      <pre id="schema-preview"></pre>
    </div>
  </section>

</main>

<script>
  const THREAT_CATS = {threat_cats_json};
  const DEFENSE_LAYERS = {defense_layers_json};
  const TEMPLATES = {exercise_templates_json};
  const SCENARIOS = {sample_scenarios_json};

  let currentScenario = SCENARIOS[0];
  let currentStep = 0;

  function switchTab(tabId) {{
    document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
    document.querySelectorAll('.tab-pane').forEach(p => p.classList.remove('active'));

    const activeBtn = Array.from(document.querySelectorAll('.tab-btn')).find(b => b.getAttribute('onclick').includes(tabId));
    if (activeBtn) activeBtn.classList.add('active');

    const pane = document.getElementById(tabId);
    if (pane) pane.classList.add('active');
  }}

  function showStep(stepIdx) {{
    currentStep = stepIdx;
    const stepIds = ['step-0', 'step-1', 'step-2', 'step-3', 'step-4'];
    const btnIds = ['step-0-btn', 'step-1r-btn', 'step-1b-btn', 'step-2p-btn', 'step-3i-btn'];

    stepIds.forEach((id, idx) => {{
      const el = document.getElementById(id);
      if (el) el.style.display = idx === stepIdx ? 'block' : 'none';
    }});

    btnIds.forEach((id, idx) => {{
      const btn = document.getElementById(id);
      if (btn) {{
        if (idx === stepIdx) btn.classList.add('active');
        else btn.classList.remove('active');
      }}
    }});
  }}

  function loadScenario(scenarioId) {{
    currentScenario = SCENARIOS.find(s => s.id === scenarioId) || SCENARIOS[0];
    renderCurrentScenario();
  }}

  function renderCurrentScenario() {{
    const s = currentScenario;
    document.getElementById('scope-target').textContent = s.target;
    document.getElementById('scope-threat-actor').textContent = s.threat_actor;
    document.getElementById('scope-details').textContent = s.round_0.scope;
    document.getElementById('scope-criteria').textContent = s.round_0.success_criteria;

    // Render Red findings
    const redContainer = document.getElementById('red-findings-list');
    redContainer.innerHTML = '';
    s.red_findings.forEach(f => {{
      const box = document.createElement('div');
      box.className = 'inject-box';
      const sevClass = f.severity === 'CRITICAL' ? 'badge-red' : f.severity === 'HIGH' ? 'badge-yellow' : 'badge-blue';
      box.innerHTML = `
        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:0.5rem;">
          <div style="font-weight:700; color:#fff;">[${{f.id}}] ${{f.description}}</div>
          <div style="display:flex; gap:0.5rem;">
            <span class="badge badge-purple">Cat ${{f.category}}</span>
            <span class="badge ${{sevClass}}">${{f.severity}}</span>
          </div>
        </div>
        <div style="font-size:0.85rem; color:#cbd5e1; margin-bottom:0.25rem;"><strong>Attack Vector:</strong> ${{f.vector}}</div>
      `;
      redContainer.appendChild(box);
    }});

    // Render Blue controls
    const blueContainer = document.getElementById('blue-controls-list');
    blueContainer.innerHTML = '';
    s.blue_controls.forEach(c => {{
      const box = document.createElement('div');
      box.className = 'control-box';
      box.innerHTML = `
        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:0.5rem;">
          <div style="font-weight:700; color:#fff;">[${{c.id}}] ${{c.description}}</div>
          <span class="badge badge-blue">${{c.layer}}</span>
        </div>
        <div style="font-size:0.85rem; color:#cbd5e1;"><strong>Evidence Source:</strong> <span class="font-mono" style="color:#60a5fa;">${{c.evidence}}</span></div>
      `;
      blueContainer.appendChild(box);
    }});

    // Render Purple reconciliation
    const purpleContainer = document.getElementById('purple-reconciliation-list');
    purpleContainer.innerHTML = '';
    s.purple_reconciliation.forEach(r => {{
      const box = document.createElement('div');
      box.className = 'reconcile-box';
      const statusBadge = r.status === 'BLOCKED' ? 'badge-green' : r.status === 'PARTIAL' ? 'badge-yellow' : 'badge-red';
      box.innerHTML = `
        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:0.5rem;">
          <div style="font-weight:700; color:#fff;">Attack [${{r.attack_id}}] vs Defense [${{r.defense_id}}]</div>
          <div style="display:flex; gap:0.5rem;">
            <span class="badge ${{statusBadge}}">${{r.status}}</span>
            <span class="badge badge-purple">Residual: ${{r.residual_risk}}</span>
          </div>
        </div>
        <div style="font-size:0.85rem; color:#cbd5e1;"><strong>Remediation:</strong> ${{r.fix}}</div>
      `;
      purpleContainer.appendChild(box);
    }});

    // Render stats
    document.getElementById('stat-grade').textContent = s.final_posture;
    document.getElementById('stat-crit').textContent = s.residual_critical;
    document.getElementById('stat-high').textContent = s.residual_high;

    // Render remediation list
    const remList = document.getElementById('remediation-list');
    remList.innerHTML = '';
    s.purple_reconciliation.forEach(r => {{
      const li = document.createElement('li');
      li.style.marginBottom = '0.5rem';
      li.innerHTML = `<strong>[${{r.attack_id}}]</strong> ${{r.fix}} (<span style="color:#a855f7;">Residual: ${{r.residual_risk}}</span>)`;
      remList.appendChild(li);
    }});
  }}

  function renderThreatCatalog() {{
    const tbody = document.getElementById('threat-cat-body');
    tbody.innerHTML = '';
    THREAT_CATS.forEach(c => {{
      const tr = document.createElement('tr');
      tr.innerHTML = `
        <td class="font-mono" style="font-weight:700; color:#ef4444;">${{c.id}}</td>
        <td style="font-weight:600; color:#fff;">${{c.name}}</td>
        <td><span class="badge badge-purple">${{c.target}}</span></td>
        <td>
          <div style="margin-bottom:0.25rem;">${{c.description}}</div>
          <div style="font-size:0.75rem; color:var(--text-muted);"><strong>Vectors:</strong> ${{c.vectors.join(' &bull; ')}}</div>
        </td>
      `;
      tbody.appendChild(tr);
    }});
  }}

  function renderDefenseLayers() {{
    const tbody = document.getElementById('defense-layer-body');
    tbody.innerHTML = '';
    DEFENSE_LAYERS.forEach(l => {{
      const tr = document.createElement('tr');
      tr.innerHTML = `
        <td class="font-mono" style="font-weight:700; color:#3b82f6;">${{l.order}}</td>
        <td style="font-weight:600; color:#fff;">${{l.layer}}</td>
        <td>${{l.description}}</td>
        <td><span class="font-mono" style="font-size:0.75rem; color:#93c5fd;">${{l.controls.join(', ')}}</span></td>
      `;
      tbody.appendChild(tr);
    }});
  }}

  function renderTemplates() {{
    const container = document.getElementById('templates-accordion');
    container.innerHTML = '';
    TEMPLATES.forEach(t => {{
      const card = document.createElement('div');
      card.className = 'card';
      card.innerHTML = `
        <div class="card-header">
          <div class="card-title">${{t.round}} — ${{t.title}}</div>
          <span class="badge badge-yellow">${{t.id}}</span>
        </div>
        <div style="font-size:0.85rem; color:#cbd5e1; margin-bottom:0.75rem;">
          <strong>Structured Evaluation Fields:</strong>
          <ul style="padding-left:1.25rem; margin-top:0.25rem;">
            ${{t.fields.map(f => `<li>${{f}}</li>`).join('')}}
          </ul>
        </div>
      `;
      container.appendChild(card);
    }});
  }}

  function downloadReport() {{
    const s = currentScenario;
    const md = `# WARGAME_REPORT: ${{s.title}}

## Executive Summary
- Target: ${{s.target}}
- Threat Actor: ${{s.threat_actor}}
- Posture Grade: ${{s.final_posture}}
- Residual Critical Risks: ${{s.residual_critical}}
- Residual High Risks: ${{s.residual_high}}

## Round 0: Scope
${{s.round_0.scope}}
Criteria: ${{s.round_0.success_criteria}}

## Round 1: Redteam Offensive Findings
${{s.red_findings.map(f => `- [${{f.id}}] (${{f.severity}} / Cat ${{f.category}}): ${{f.description}}\n  Vector: ${{f.vector}}`).join('\\n')}}

## Round 1: Blueteam Defensive Controls
${{s.blue_controls.map(c => `- [${{c.id}}] (${{c.layer}}): ${{c.description}}\n  Evidence: ${{c.evidence}}`).join('\\n')}}

## Round 2: Purple Reconciliation
${{s.purple_reconciliation.map(r => `- Attack [${{r.attack_id}}] vs Defense [${{r.defense_id}}] -> ${{r.status}} (Residual: ${{r.residual_risk}})\n  Action: ${{r.fix}}`).join('\\n')}}

---
Generated by HUMMBL Wargame Studio (Candidate 51)
`;
    const blob = new Blob([md], {{ type: 'text/markdown' }});
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `${{s.id}}_WARGAME_REPORT.md`;
    a.click();
    URL.revokeObjectURL(url);
  }}

  function downloadJSON() {{
    const jsonStr = JSON.stringify(currentScenario, null, 2);
    const blob = new Blob([jsonStr], {{ type: 'application/json' }});
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `${{currentScenario.id}}_envelope.json`;
    a.click();
    URL.revokeObjectURL(url);
  }}

  window.addEventListener('DOMContentLoaded', () => {{
    // Populate select
    const sel = document.getElementById('scenario-select');
    SCENARIOS.forEach(s => {{
      const opt = document.createElement('option');
      opt.value = s.id;
      opt.textContent = s.title;
      sel.appendChild(opt);
    }});

    renderCurrentScenario();
    renderThreatCatalog();
    renderDefenseLayers();
    renderTemplates();

    document.getElementById('schema-preview').textContent = JSON.stringify({json.dumps(WARGAME_SCHEMA)}, null, 2);
  }});
</script>

</body>
</html>
"""
    (PUBLIC_DIR / "index.html").write_text(html_content, encoding="utf-8")
    print(f"Wrote public/index.html ({len(html_content)} bytes)")

    # Build wrangler.toml
    wrangler_content = """name = "hummbl-wargame"
compatibility_date = "2024-09-01"
pages_build_output_dir = "public"
"""
    (ROOT / "wrangler.toml").write_text(wrangler_content, encoding="utf-8")
    print("Wrote wrangler.toml")

    # Build deployment workflow
    workflow_dir = ROOT / ".github" / "workflows"
    workflow_dir.mkdir(parents=True, exist_ok=True)
    workflow_content = """name: Deploy Cloudflare Pages

on:
  push:
    branches:
      - main
      - feat/agy/cloudflare-pages-publishing
  workflow_dispatch:

permissions:
  contents: read
  pages: write
  id-token: write

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout repository
        uses: actions/checkout@v4

      - name: Setup Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'

      - name: Build static package
        run: |
          python tools/build_site.py

      - name: Deploy to Cloudflare Pages
        uses: cloudflare/pages-action@v1
        with:
          apiToken: ${{ secrets.CLOUDFLARE_API_TOKEN }}
          accountId: ${{ secrets.CLOUDFLARE_ACCOUNT_ID }}
          projectName: hummbl-wargame
          directory: public
          gitHubToken: ${{ secrets.GITHUB_TOKEN }}
"""
    (workflow_dir / "deploy-pages.yml").write_text(workflow_content, encoding="utf-8")
    print("Wrote .github/workflows/deploy-pages.yml")
    print("HUMMBL Wargame build complete.")


if __name__ == "__main__":
    build_wargame_site()
