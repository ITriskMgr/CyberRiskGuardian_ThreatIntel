# Changelog

All notable changes to **CyberRiskGuardian with Threat Live-feed**.
Lineage: derived from CyberRiskGuardian v1.1.0 (the Core edition, retired on 19 November 2026).

## 1.9.6 — with Desktop 1.9.6 Beta — date set at publication

**No plugin change and no formula change.** The plugin and the desktop application share one version number
(`desktop/app/tools/version_check.py`), so the plugin follows the desktop to 1.9.6. Desktop changes: `desktop/app/CHANGELOG.md`.

## 1.9.5 — with Desktop 1.9.5 Beta — 19 November 2026

Textbook skill 2.1.0 (English and French at v2.51b). **No formula change.**


### Added
- **French textbook reference set (BL-28).** `cybersecurity-governance/references/fr/`: the French edition (v2.51b), one
  file per chapter and section with the English file names, built by `scripts/ingest_book_fr.py` from the book's plain-text
  export. The skill (2.1.0) reads it for questions in French and cites the French edition.

### Changed
- **English reference set brought to the published v2.51b text (BL-27).** `scripts/update_book_en.py` aligns each file
  with the plain-text export and applies only what changed, keeping tables, headings and emphasis: chapters 2, 4, 6 and 17
  and the appendix *Using CyberRiskGuardian with this book* (risk transfer as a costed line and a management decision;
  the product rule in every track; Excel model v2-6; desktop-only features marked). Chapter 6 question 14 now carries
  the published wording. A stray ISO link pasted inside a chapter 2 sentence was not
  applied; the author has corrected it in the book's source.

## 1.9.4 — with Desktop 1.9.4 Beta — 19 November 2026

**The plugin now carries the desktop application's version number** (author decision, 19 November 2026): 1.7.3 is followed
by 1.9.4, and `desktop/app/tools/version_check.py` fails when the two differ. Plugin patch from the backlog build. **No formula change: MediBec 84,305 / 41,023 and CanaRetail 27,526 / 16,049
unchanged.**

### Changed
- **KEV and EPSS place Pb(ψ,A) only.** `threat-context-calibration` rule 4 and the `exposure_gate` constraint written into
  every snapshot (`threat_snapshot.py`, the shipped and example snapshots) now say that CVE evidence places `Pb(ψ,A)` in a
  ladder band and never moves `Pb(A)`, which stays the analyst's estimate informed by the regional and sector sources. A
  model reading the old generic wording ("no parameter uplift") answered that a listed CVE could move `Pb(A)` (eval
  `threat-context-freshness`).
- **SSVC is discoverable.** The `threat-context-calibration` description names SSVC trees and outcomes, and the skill says
  to run `ssvc.py` when the `ssvc_decision` MCP tool is not available, never to answer from memory (eval
  `ssvc-response-priority`: 1 of 5 runs passed before, 2.67 of 3 after).
- **Quality gates.** `test_snapshot_perf.py` (offline performance budget of the snapshot pipeline); the Semgrep rules
  forbid network imports in the calculation path; bandit annotations in `threat_snapshot.py`; lint fixes
  (unused imports, loop variables) in `budget_calibrator.py`, `build_workbook.py`, `test_ssvc.py`.

### Evals
First run of the full suite with a model (`claude plugin eval`, 19 November 2026, $4.12 in total including the
re-runs): label-check-cli, quantify-worked-example, quantify-zero-tolerance 100 %; quantify-cvss-base-only,
quantify-medibec30-regression and threat-context-freshness 100 % on re-run after the fixes above (the first run had one
judge or regex miss each); ssvc-response-priority 2.67 of 3. Reports stay local (`evals/results/`, git-ignored).

## 1.7.3 — with Desktop 1.9.3 Beta — 13 November 2026

Plugin patch shipped with CyberRiskGuardian Desktop 1.9.3 Beta. **No formula change: MediBec 84,305 / 41,023 and CanaRetail
27,526 / 16,049 unchanged.**

### Changed
- **CRGO 0.11.2.** The plugin pins CRGO 0.11.2 (`crgo_contract.PINNED_RELEASE`, the MCP server path
  `CyberRiskGuardian-Ontology-0.11.2` in `.mcp.json`, the skill and its CRGO references). 0.11.2 adds the
  `library-proposal/v1` contract used by the desktop; the dss/v1, compliance/v1 and secops/v1 contracts the plugin uses are
  unchanged. The contract self-test expects 0.11.2.

## 1.7.2 — with Desktop 1.9.2 Beta — 8 November 2026

Plugin patch shipped with CyberRiskGuardian Desktop 1.9.2 Beta (test campaign of 8 November 2026, spec v6 §5). **No formula
change: MediBec 84,305 / 41,023 and CanaRetail 27,526 / 16,049 unchanged.** This engine is now the reference implementation
of the unified engine rules (X-1, X-2) that the Core plugin 2.2.1, CRG Pro Quantitative 2.0.1 and the desktop engines follow.

### Changed — engine rules (X-1, X-2; NV-P03, NV-P08, NV-P09, NV-P10)
- **CVSS-B only (NV-P03).** `crg_calc.cvss4` and the `cvss4_score` / `crg_risk` tools refuse a vector carrying Threat
  (`/E:…`), Environmental (`CR`, `IR`, `AR`, `M*`) or Supplemental metrics instead of reporting CVSS-BT / CVSS-BE as the base
  score (`/E:U` gave 8.1 and Re 3,095.82 instead of 9.3 and 3,554.46). The message routes exploitation evidence (KEV, EPSS,
  proof of concept) to Pb(ψ,A). The vector still wins over a stored score; a disagreeing score is flagged.
- **Zero tolerated risk (NV-P08, as NV-016).** Pb(A), Pb(ψ,A), μ(E) or CVSS = 0 now gives ratio `None` and the verdict
  **"Not applicable (tolerated risk 0)"** with a warning, never "Above tolerance" (the NaN ratio fell through the bands). The
  workbook builder writes `IF(M=0,"n/a",…)` on every ratio cell and the matching classification, so no `#DIV/0!`.
- **δe = δm = 0 (NV-P09).** `design_thresholds` returns `None` thresholds instead of a division error in `crg_risk`.
- **Structured errors and defaults (NV-P10).** `crg_risk` and `sensitivity` take `appetite` as optional and report the
  default as an *Analytical estimate — validation required* (also `run()` when `APPETITE` is missing); `sensitivity`
  validates `delta` (strictly between 0 and 0.5); `budget_check` rejects negative spend; every refusal is
  `{"error": "Input validation failed", "errors": [...]}`.
- Typing rules stated and tested: missing or null reductions mean 0; numeric strings, booleans, NaN and infinity are rejected.
- **Sensitivity (NV-045, as the desktop engine).** `shift(s, 0)` returns the unshifted scenario (the central case is never
  clamped); a shifted value is clamped to [0.05, 0.99] in the direction of the shift only, so a case is never milder than
  the central one (Pb(A) 1.00 stays 1.00, a reduction of 0 stays 0 in the higher case). The workbook's Central rows link to
  Inputs and the shifted rows use the directional `MAX`/`MIN` formulas; δm ≥ δe kept. The ch06 example (0.69 / 1.53) is unchanged.

### Changed — label check (NV-P11)
- A negation **after** the match counts ("the 1.25 threshold is retired" is no longer outdated); "unknown external actor"
  (threat attribution) no longer demands the Information-gap marker; two parameter-value pairs ("Pb(A) 0.70, Pb(ψ,A) 0.60")
  now require the estimate marker; `.xlsx` files are read (shared strings, inline strings, comments, formula literals); the
  skip list is anchored to the plugin, the project's `.claude/` and `plugins/` folders, so a client deliverable whose path
  merely contains `/plugins/` or `/references/` is checked.

### Changed — threat context (NV-P14)
- The SSVC "CHECK" note is closed: Mission Prevalence *minimal* + Public Well-Being *material* = *medium* matches the CISA
  SSVC Guide and CERT/CC's SSVC calculator (verified 2026-11-08). EPSS is printed in one format everywhere
  (`EPSS 0.750 (percentile 92%)`). `scripts/ssvc_compare.py` cross-checks the Python trees against the desktop's
  `js/ssvc.js` (492 leaves) as a release check.

### Added
- **Cross-engine conformance test** `scripts/test_cross_engine.py` (the same file ships in the Core and Pro repositories):
  worked example, disagreeing stored score, `/E:U` and `/MAV:L`, zero-tolerance inputs, the invalid-input matrix and the
  MediBec / CanaRetail regressions, against every `crg_calc.py` and MCP server it finds (`--engine`, `--mcp` for others).
- CanaRetail regression fixture `scripts/fixtures/canaretail10.json` (27,526 / 16,049 at appetite 0.50).
- **Evals (NV-P15).** `scripts/build_evals.py` writes seven cases under `plugins/cyberriskguardian-threatintel/evals/`
  (worked example, CVSS Base-only, zero tolerance, MediBec regression, snapshot freshness, SSVC, label check);
  `--replay` checks the regex graders offline; `claude plugin eval` is in the release checklist.
- `NOTICE.md` inside the plugin folder (NV-P13); the LICENSE title names this edition; one contact everywhere:
  cyberriskguardian.ca and sales@cyberriskguardian.ca (X-8).
- References: the unified engine rules and the budget conventions (NV-094, NV-095) in `crg-formulas-and-workbook.md` and
  `master-task-spec.md` (*Resolved methodology choices*).

### CRGO 0.11.1
- The pinned CRGO release is **0.11.1** (tag `v0.11.1`, 8 November 2026 — the patch of 0.11.0 built for this release:
  input validation and structured errors in the query interface and MCP server, write-back path, CIS v8.1 coverage of
  `scenarios_for_control`, content review, FR-2 / FR-3 label terminology; no term added, removed or deprecated):
  `crgo_contract.PINNED_RELEASE`, `.mcp.json`, `AGENTS.md`, `NOTICE.md`, the skill and `crgo-integration.md`,
  `desktop-ci.yml` (`CRGO_REF: v0.11.1`). dss/v1 still works from v0.9.1; compliance/v1 and secops/v1 from 0.10.0.
- `test_crgo_contract.py` compares CRGO's contract examples without their `ontologyRelease` (a patch release does not
  regenerate them) and requires the produced documents to carry the pinned release (53 checks).
- CI also runs `test_cross_engine.py`, `scripts/ssvc_compare.py` and `scripts/build_evals.py --replay`.

## 1.7.1 — 4 November 2026

Documentation and guardrail wording only. No formula change: the MediBec regression stays at 84,305 / 41,023.

### Changed
- **Less repeated instruction text at session start.** `CLAUDE.md` keeps only the Claude Code specifics that AGENTS.md
  and `settings.json` do not already state (component lists and environment defaults now come from the components
  themselves). `.claude/rules/evidence-discipline.md` and `.claude/rules/threat-intel.md` keep only rules AGENTS.md does
  not state. The SessionStart guardrail (`hooks/session-context.md`) is condensed but stays self-contained for plugin
  installs outside this repository. No guardrail was removed.
- AGENTS.md lists the `ssvc_decision` tool of the `crg-calculator` server; `methodology-maintenance.md` names CRGO tag v0.11.0.

## 1.7.0 — with Desktop 1.9.0 Beta — 2 November 2026

Plugin minor release shipped with CyberRiskGuardian Desktop 1.9.0 Beta (`desktop/app/CHANGELOG.md`). No formula change:
the MediBec regression stays at 84,305 / 41,023.

### Added
- **SSVC beside EPSS and KEV** in vulnerability triage — `scripts/ssvc.py` (CISA SSVC 2.0.3 and the CERT/CC deployer and
  supplier trees, row for row from CERTCC/SSVC commit `bf3213bc`; Exploitation suggested from a local snapshot),
  `test_ssvc.py` (every combination; diffs every row against the CSVs when `SSVC_REPO` is set), the `ssvc_decision` tool
  of the `crg-calculator` MCP server, a *Triage: SSVC beside EPSS and KEV* section in `threat-context-calibration` and
  `references/ssvc.md` (with the `.claude` copies). An SSVC outcome is a response priority, never a likelihood.
- Textbook references (v2.51b) in `references/ssvc.md`: Chapter 8 (*Vulnerability management as an operational
  discipline*; *Vulnerability intelligence data sources*), Chapter 11 (*Risk-based vulnerability prioritization*),
  Chapter 6 (*Scoring vulnerabilities with CVSS v4.0*) — the same sections the desktop application's chapter-linked help
  cites.

### CRGO 0.11
- Pins the CyberRiskGuardian Ontology to **CRGO 0.11.0** (`crgo_contract.PINNED_RELEASE`, tag `v0.11.0`): its new terms
  (crgo-iam registers, scenario patterns, CIS v8.1 with CRGO labels, OWASP 2025/LLM/Agentic, ISO/IEC 27701 and 42001, CCSPA)
  were approved by the CRGO author on 2026-11-02; the CIS v8.1 values CRGO flags `REVIEW:` were accepted as delivered and
  stay unverified. Contracts dss/v1, compliance/v1 and secops/v1 are unchanged; 0.10.1 keeps working.
- `.mcp.json` (project and plugin) read the CRGO folder from **`CRGO_HOME`**, default `./CyberRiskGuardian-Ontology-0.11.0`,
  so a clone with another folder name (the Mac clone `CyberRiskGuardian-Ontology`) works by setting `CRGO_HOME`.
- `test_crgo_contract.py` no longer ignores `ontologyRelease`: the risk context and the compliance/secops reads must report
  the pinned release, as must CRGO's own contract examples (51/51 against CRGO 0.11.0).
- Scenario patterns: `scenario-selection`, `risk-scenario-analyst` and `references/crgo-integration.md` list the six CRGO
  0.11.0 patterns (CRGO_0001389–0001394) so candidates can carry *has scenario pattern* (CRGO_0001478).

### Fixed
- `hooks/check_labels.py`: a negation only counts in the same sentence (a "never" ending the previous sentence no longer
  hides an `ABS()` residual); `.js`, `.mjs` and `.py` files are checked for outdated wording (not for markers).
- `.claude-plugin/marketplace.json` lists the same plugin version as `plugin.json` (1.7.0); the desktop gate
  `tools/version_check.py` now checks the two agree.
- `scripts/ssvc.py` (review L4 of 2 November 2026): a high EPSS no longer suggests Exploitation `public poc` — it is
  recorded as a high exploitation probability (`epss_high`), and only a public proof-of-concept report (or KEV, `active`)
  moves the suggestion; `references/ssvc.md` and `test_ssvc.py` follow.

### Repository
- `requirements.txt` pinned to exact versions; `.github/workflows/desktop-ci.yml` (gates, engine regression, CRGO bridge,
  plugin tests, helper tests and every desktop browser suite) and `.github/dependabot.yml` added.
- `examples/threat-context/threat-context-shipped.json` regenerated with `threat_snapshot.py` (regions ca, intl; EPSS
  pruned at 0.01) from CISA KEV 2026.10.30 (1,766 entries) and FIRST EPSS of 2026-11-02: retrieved 2026-11-02, expires
  2027-01-31. The desktop example snapshot is rebuilt from it (`desktop/app/CHANGELOG.md`, 1.9.0).

## 1.6.2 — 2026-10-30

Textbook reference set brought to **v2.51b** (the corrected v2.51 of October 2026). No method, formula or tool change.

- `skills/cybersecurity-governance` (and the `.claude/skills` copy): the errata applied by the author on 2026-10-23 —
  MediBec reference totals **84,305 / 41,023** (ch06, appendix); treatment packages combine by the **product rule**
  1 − ∏(1 − rᵢ) in every track (ch06 §Several measures, §Step 7, appendix template notes; ch06 MCQ 14 reworded around
  the rule, answer A unchanged — wording reconstructed from the erratum record until the published text is
  re-ingested); "at least twenty candidates, typically 25 to 40" (appendix, chapter table, ch17); the M-sheet
  catalogue is ISO/IEC 27002:2022 (93), NIST CSF 2.0 and CIS v8.1 (SP 800-53 removed); the template paragraph names
  `CyberRiskGuardian_Excel_Model_Blank_v2-6.xlsx`, the CVSS vector column, current spending against the target and
  transfer with share of loss and approver; editions: students and non-profits may use the desktop application free of
  charge, the Educational edition includes the full quantitative workflow of Chapter 6; desktop-only features marked
  "(desktop application)" in the chapter table; the Core plugin automates steps 1 to 11 while the Threat Intel plugin
  covers all nineteen; ch02 "compare plausible scenarios on a consistent scale"; the risk triangle reads threat,
  vulnerability and **exposure** (ch01, ch13, ch15, ch17, ch20, ch21); ch17 MCQ 19 option D names the approver.
- Skill metadata: source "v2.51 (October 2026, corrected — v2.51b)", skill version 2.0.1.

## 1.6.1 — 2026-10-23

Pins the CyberRiskGuardian Ontology to **CRGO v0.10.1** (released 2026-10-23: risk-index labels, Analytical-estimate
caveats, MediBec S2 and S8 scored AV:L in its scenario library and tests). No method, formula or tool change.

- Setup instructions, citations and the pinned tag use v0.10.1 (`git clone --branch v0.10.1`; cite "CRGO v0.10.1
  (ontology release 0.10.1)"); `crgo_contract.py` reports v0.10.1 as the pinned tag.
- Default checkout folder in the project and plugin `.mcp.json`, `crgo_contract.py` and `test_crgo_contract.py`:
  `./CyberRiskGuardian-Ontology-0.10.1` (or `$CRGO_HOME`, unchanged). A checkout in a `-0.10.0` folder keeps working
  through `CRGO_HOME`.
- The minimum releases are unchanged: dss/v1 from v0.9.1, compliance/v1 and secops/v1 from v0.10.0.

## 1.6.0 — 2026-10-23

Plugin 1.6.0, aligned with the textbook *Introduction to Cybersecurity Governance for Business Technology
Management*, 3rd ed., **v2.51**, for CyberRiskGuardian Desktop **1.8.0 Beta** (see `desktop/app/CHANGELOG.md`).
No risk formula changed. **MediBec regression: 84,305 / 41,023** (was 84,491 / 41,104): S2 and S8 now score the
malicious e-mailed document **AV:L** (opened locally, FIRST CVSS v4.0 user guide) — S2 9.3, S8 9.2; no verdict
changes (12 above, 11 approximately at, 7 below tolerance).

### Changed
- **Markers** everywhere (SessionStart hook, rules, skills, master spec, agents, output styles, CRGO bridge tables,
  MediBec sources and deliverables): **Analytical estimate — validation required**, **Information gap —
  organizational validation required**, **Management decision required**, with the French equivalents. The old
  "Analyst estimate" / "Evidence gap — organizational input required" wording is retired.
- **Workflow** numbered as the book's **19 steps** (11 = estimated and tolerated risk; 12–14 = measures, shared
  controls, residual and ratio; 18 = budget; 19 = KRIs); steps 0 and 20 marked as Threat Live-feed additions. The
  master task specification is reorganized by step and records the 1.8.0 decisions.
- **Scenarios**: about 25–40 candidates for ten, never fewer than 20; five generation strategies (top-down,
  bottom-up, threat-driven, dependency-driven, localized generic); 12 screening criteria.
- **Terminology**: computed values are **risk indices** (never KRIs); μ(E) = organizational criticality (expected
  utility); "risk-to-tolerance ratio".
- **Below-tolerance design rule**: ratio ≤ 1.00 needs rp × ri ≥ 1 − A ÷ average damage; below tolerance needs
  rp × ri > 1 − 0.90 × A ÷ average damage.
- **Several measures**: combined with the **product rule** 1 − ∏(1 − rᵢ) per lever, never added.
- **Budget**: point targets 12% / 7.8% / 4% of total IT budget incl. salaries at appetite 0.30 / 0.50 / 0.70,
  linear in between, as best practice; current spending plus portfolio compared with the target (gap, implied
  appetite). `budget_calibrator.py` gains `--current` and `--portfolio`; the QC reviewer, executive brief and
  budget skill no longer test "within 4–12%".
- **Formulas reference** (`crg-formulas-and-workbook.md`) rewritten for the v2-6 Excel template (factor 1,000,
  CVSS required with its vector, MAX(0) residual guard, product rule, ISO/IEC 27002:2022 + NIST CSF 2.0 + CIS
  v8.1) and the book's worked example with AV:L (Re 3,554.46, Rt 1,777.23, residual 1,937.18, ratio 1.09,
  cost-effectiveness 26.09); CVSS equivalency method for non-technical weaknesses.
- **Textbook skill** `cybersecurity-governance` 2.0.0: references replaced by the v2.51 text (chapters 1–21
  without gap, CRG appendix, MCQ answer key, references, bibliography); citation and index rewritten.
- `build_workbook.py`: validates with crg_calc, residual guard MAX(0, …), "risk indices" and "risk-to-tolerance
  ratio" labels, CVSS-required check, current markers.
- MediBec example: S2/S8 vectors and notes; `data.py` and `data30.py` now also write `data.json` and
  `medibec30.json`; JSON models and all deliverables regenerated and recalculated (0 formula errors).
- Contacts: product site cyberriskguardian.ca, licence enquiries sales@cyberriskguardian.ca; editions named as in
  the book (Community Edition, Educational edition, Professional editions).

### Added
- **Input validation** in `crg_calc.py` and the `crg-calculator` MCP server: Pb(A), Pb(ψ,A), δe, δm, μ(E), rp, ri
  in [0, 1]; θ in (0, 1]; appetite strictly in (0, 1); δm ≥ δe; CVSS required (0–10, a blank is an error); the
  CVSS score is recomputed from the vector and a disagreeing stored score is flagged. All errors are reported at
  once.
- **Cost-effectiveness** in `crg_calc` output and `crg_risk`; MCP tools `cost_effectiveness` and
  `combine_reductions`; `budget_target` takes `current_spend` and `portfolio_cost`; `budget_check` takes the
  appetite; `threat_context` is now part of `crg_server.py` (the snippet is merged and removed). The server runs
  with mcp 1.x (FastMCP) and 2.x (MCPServer).
- `scripts/test_crg_calc.py`: MediBec regression, the book's ch06 worked example and sensitivity, design
  thresholds, budget example, validation and product-rule checks.
- **`/crg-quick-scan`**: 25–40 candidates screened, 10 selected, one table with the pre-treatment ratio and
  verdict (no treatment).
- **Label check**: `hooks/check_labels.py` as PostToolUse and Stop hooks and the **`/label-check`** command;
  flags missing markers and outdated wording (retired markers, indices called KRIs, "4–12%" band, ABS residual,
  10,000 factor, 1.25 threshold). The project `.claude/settings.json` runs the same hooks.
- **Cloud scenario patterns** (misconfigured storage, identity federation abuse, SaaS supplier outage, key or
  secret exposure in IaC, tenant isolation or CSP compromise) as causal chains in the scenario-selection
  instructions.
- **Transfer record**: share of loss covered (0–1) and approver on transfer decisions — informational, never a
  reduction.

## 1.5.0 — 2026-10-19

Plugin 1.5.0, with CyberRiskGuardian Desktop **1.7.0 Beta** (Security Policy Writer 0.1.0 Beta and the Claude
Dashboard pack). No formula change; MediBec regression unchanged (84,491 / 41,104).

### Added
- Skill **`crg-dashboard`** and command **`/crg-dashboard`**: build or refresh a Claude Dashboard (dashboard
  artifact on claude.ai) from the dashboard pack the desktop exports (KRI dashboard → Claude Dashboard):
  datasets attached with the manifest's titles, descriptions and dates; the pack's page installed; reading
  rules stated (relative indicators, estimates to validate, acknowledgement is not compliance).
- Desktop 1.7.0: **Governance → Security Policy Writer** (drafts the policy set for ISP management, CRGO-based
  legal applicability and control links, facts from documents with OCR, Accept all suggestions, Word export and
  re-import) — see `desktop/app/CHANGELOG.md`.

## 1.4.0 — 2026-10-13

Uses the **CyberRiskGuardian Ontology (CRGO) v0.10.0** (pinned tag `v0.10.0`): its read-only
contracts **compliance/v1** and **secops/v1** feed the compliance posture and the detection and
response evidence of an assessment. Additive and optional. No formula change; MediBec regression
unchanged (84,491 / 41,104). The dss/v1 commands still work with CRGO v0.9.1; the new reads need
v0.10.0 and stop with a clear message (exit 4) on an older checkout.

### Added
- `crgo_contract.py compliance` and `secops`: call CRGO's `crgo_compliance_context` /
  `crgo_secops_context` functions (`org_graph_files`, `organization`, `as_of`) for the assessment
  date, validate against the contract schema and save the JSON in git-ignored
  `output/crgo/<org>-<contract>-<as-of>.json`; `--summary` prints the **Compliance posture** and
  **Detection and response readiness** tables and the gaps. Contract errors
  (`UNKNOWN_ORGANISATION`, `REFERENCE_NAMESPACE`, `SCHEMA_INVALID`) are printed verbatim, nothing is
  saved, exit 3, never retried.
- Report template (`deliverables.md`): *Compliance posture* (obligation, applicability, state,
  evidence status, exceptions without exemption, next deadline) and *Detection and response
  readiness* (scenario, coverage validated, gaps, playbook simulated).
- The seven rules of the 0.10.0 brief (section 4) wherever the 0.9.1 rules are listed (SKILL.md,
  `crgo-integration.md`, `evidence-discipline.md`, AGENTS.md, README, session hook).
- `test_crgo_contract.py`: 31 new checks (53 in all) — the brief's Nordelle acceptance tests for
  2026-10-12 (s. 10 partially satisfied, s. 3.8 satisfied on evidence judged insufficient, EDR
  exception concerning s. 10 without exemption, GDPR 72-hour deadline unanswered; ransomware
  coverage validated by test, credential compromise untested with a gap, ransomware playbook not
  simulated, kiosk isolation without valid approval (expired), two incidents with undetermined GDPR
  reportability), content equal to CRGO's example documents, no validated coverage before
  2026-06-10, verbatim errors, refusal on an older CRGO, default output git-ignored.

### Changed
- `cyber-risk-assessment` workflow: evidence status as evidence gap (step 1); obligations, framework
  adoptions, deadlines, exceptions without exemption, overdue findings, open regulatory triage
  (step 2); coverage, telemetry health, playbook simulations and approval gaps as control evidence
  (step 8); lower confidence, no numbers from CRGO, source confidence not a probability (step 9);
  new treatment candidates (steps 12–14); approvals stay human (steps 16–17); QC checklist.
- Agents: `risk-scenario-analyst` (obligations, deadlines, open regulatory triage),
  `risk-quantifier` (coverage and telemetry as evidence; CRGO gives no numbers),
  `risk-qc-reviewer` (check 9: the seven rules). `/qc-review` and the session hook updated.
- Default CRGO location `./CyberRiskGuardian-Ontology-0.10.0/` in both `.mcp.json` files, README,
  AGENTS.md, CLAUDE.md, NOTICE.md, PUBLISHING.md, requirements.txt; version 1.4.0 in `plugin.json`,
  `marketplace.json`, SKILL.md metadata and `threat_snapshot.py`.

## 1.3.0 — 2026-10-12

Connects the plugin to the **CyberRiskGuardian Ontology (CRGO) v0.9.1** through the data contract
dss/v1. Additive and optional: without CRGO the workflow is unchanged. No formula change, no change
to the evidence discipline's existing rules, no breaking change to the data model. A proof of
concept, like the rest of this edition.

### Added
- `crgo-ontology` MCP server in the project `.mcp.json`
  (`./CyberRiskGuardian-Ontology-0.9.1/pipeline/mcp/crgo_server.py`) and the plugin `.mcp.json`
  (`${CRGO_HOME:-./CyberRiskGuardian-Ontology-0.9.1}/…`). Pinned to tag v0.9.1; requires
  `pip install "mcp>=1.2" pyoxigraph rdflib jsonschema`.
- `skills/cyber-risk-assessment/scripts/crgo_contract.py` — `graph` (assessment JSON → organisation
  graph with CRGO's `crg2rdf.py` and this skill's `crg_calc.py`; bases under `https://w3id.org/crgo/`
  refused; output in git-ignored `output/crgo/`), `context` (`risk_context`, validated against the
  dss/v1 schema; `--summary` prints the Legal applicability and Control evidence tables) and `submit`
  (one *proposed* write-back per scenario × quantity — estimated, tolerated, mitigated, residual,
  ratio, budget target, sensitivity case — with the plugin version, the input records and the
  SHA-256 of the exact assessment file; error documents are reported and never retried with altered
  data; placeholder model versions refused client-side).
- `skills/cyber-risk-assessment/scripts/test_crgo_contract.py` — regression and acceptance checks.
- `skills/cyber-risk-assessment/references/crgo-integration.md` — connection, rules, knowledge-status
  mapping, contract fields and error codes, applicability evaluator, control evidence, known limits.
- Report: **Legal applicability** table and **Control evidence** column with the assessor line; the
  CRGO release is cited in *scope and methodology*.
- Optional audit support: SP 800-53A objectives and the illustrative work programmes AUD-PAM-001
  and AUD-VULN-001, labelled illustrative.

### Changed
- `cyber-risk-assessment` workflow: knowledge-status mapping, evidence period, validity and custodian
  (step 1); organisation profile, applicability states, incidents and audit findings (step 2);
  CRGO candidates, `other_regimes`, EPSS/KEV as in-the-wild evidence only (steps 5–7); control status
  by assessor line with conflicts flagged (step 8); CRGO assumptions, distributions and evidence
  quality in confidence (step 9); proposed write-back after the KRIs (step 11); policy exceptions and
  expiry (steps 12–14); delegated authority for acceptance, decision records never marked approved
  (step 16); QC checklist.
- `scenario-selection` (1.1.0): applicability states and `other_regimes` in the regulatory/legal
  criterion.
- `crg-formulas-and-workbook.md`: EPSS, KEV and CRGO values are not formula inputs.
- `threat-context-calibration`: hard rule 8, EPSS is not a scenario likelihood.
- Agents `risk-scenario-analyst`, `risk-quantifier`, `risk-qc-reviewer` and `/qc-review`: CRGO
  steps and checks (write-backs proposed with model version and inputs, nothing cited as approved,
  supports ≠ compliant, EPSS not likelihood, no licensed text, client graphs out of both repositories).
- `.claude/rules/evidence-discipline.md`: knowledge status and the CRGO rules; `data-protection.md`,
  `report-conventions.md`, `methodology-maintenance.md` (also corrected to this plugin's path);
  SessionStart guardrails.
- `.gitignore`: `CyberRiskGuardian-Ontology*/` and `/output/`.
- `.claude/` re-synced from the plugin, which also brings the EPSS age guard of `threat_snapshot.py`
  and `threat-context.md` into the project copy.

### Unchanged
- All formulas, the factor of 1,000 and the 12-month horizon.
- MediBec regression: **84,491 / 41,104**, with `crg_calc.py` and through CRGO's bridge.
- CRGO computes no risk; every number comes from `crg_calc.py` or the `crg-calculator` tools.

## 1.2.0 — October 2026

First release of this edition. Additive relative to v1.1.0: no formula change, no breaking change
to the data model.

### Added
- `skills/cyber-risk-assessment/scripts/threat_snapshot.py` — builds a dated, pinned
  threat-context snapshot from CISA KEV and FIRST EPSS v4 by bulk download and local join.
  `--offline` works with no network; `--regions ca,us,eu,uk,intl` selects strategic source
  modules; `--exposure` joins a confirmed-exposure CVE list locally and places each CVE on the
  Threat Evidence Ladder.
- `skills/cyber-risk-assessment/references/threat-context.md` — the five constraints, the Threat
  Evidence Ladder, the six source layers, operational practices, snapshot lifecycle.
- `skills/threat-context-calibration/SKILL.md` — calibration workflow and the revision log.
- `commands/refresh-threat-context.md` — `/refresh-threat-context`.
- `.claude/rules/threat-intel.md` — ten enforcement rules.
- `skills/cyber-risk-assessment/assets/threat-context-block.json` — the optional `threat_context`
  and per-scenario `threat_basis` / `watch_list` data-model blocks.
- `mcp/threat_context_tool.py.snippet` — the `threat_context` MCP tool, read-only against a local
  snapshot, no network I/O.
- Eighth scenario-generation perspective: **intel-driven**.
- Four KRIs: snapshot age; share of scenarios with exposure-gated intel-backed `Pb(ψ,A)`; KEV
  additions affecting confirmed organizational technology; mean time from KEV listing to
  remediation.
- Environment defaults `CRG_CVSS_SCOPE=base-only`, `CRG_SNAPSHOT_MAX_AGE_DAYS=90`,
  `CRG_THREAT_REGIONS=ca,intl`.
- `examples/threat-context/` — the shipped snapshot, so the feature works offline on first
  install.

### Changed
- CVSS is **Base-only**. CVSS v4.0 Threat metrics (`E:A`, `E:P`, `E:U`) and Environmental metrics
  are prohibited, because the formula multiplies CVSS and `Pb(ψ,A)` and counting exploitation
  evidence in both compounds.
- Evidence discipline gains an `external-intel` provenance tag.
- `risk-qc-reviewer` and `/qc-review` fail an assessment whose snapshot is absent, expired, or
  applied without an exposure note.
- Report template: cross-scenario analysis gains **Threat-context basis**, **Revision log** and
  **Watch list**.

### Unchanged
- All formulas, the factor of 1,000 and the 12-month horizon.
- MediBec regression with no `threat_context` block: **84,491 / 41,104**.
- `crg_calc.py`, `build_workbook.py` and `budget_calibrator.py` remain offline and deterministic.
