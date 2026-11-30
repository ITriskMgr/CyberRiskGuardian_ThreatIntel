# Changelog — CyberRiskGuardian Desktop (with Threat Live-feed)

## 1.9.6 Beta — date set at publication

The changes merged after 1.9.5. **No formula changed**: MediBec **84,305 / 41,023** and CanaRetail **27,526 / 16,049**
are unchanged in every engine. Data version stays 7 (no migration). Threat Live-feed plugin stays 1.9.5 (no plugin change).
First release signed with the pinned minisign key (`docs/RELEASE-SIGNING.md`).

### Fixed — the update check offers each copy its own edition
- **Every edition was offered the commercial ZIP.** The update check took the first ZIP of the newest release, and GitHub
  lists a release's files by name, so a Community or Educational copy was offered `…-beta-commercial.zip` (CIS Controls by
  identifier only, no instructor side). Found while preparing this release; confirmed against the published release list.
- **The helper now reads its own edition** (`js/edition.js`) and takes only that edition's ZIP, never another's: a
  commercial copy is not offered the Community ZIP (decision D3), and the 1.9.2–1.9.5 `…-beta-<edition>.zip` names are ignored.
- **New names for the paid editions:** `CyberRiskGuardian_Desktop_Commercial_v<version>-beta.zip` and
  `…_Educational_v…` (`tools/package_desktop.py`). The update check of 1.9.5 and earlier cannot match them, so those copies
  are offered the Community ZIP only. The Community name is unchanged. The 1.9.5 release files are renamed the same way.
- Tests: `test_helper_guard.py` `UpdateEdition` (4).

### Fixed — error messages stay until they are read (tester report on 1.9.3)
- **An error message no longer vanishes after a few seconds.** A failed request (for example an AI provider refusing a
  request for lack of tokens) showed a message that disappeared after 2.6 s; the button came back and nothing on the page
  said what had happened. An error now stays until it is dismissed (**×** or **Escape**), replaced by the next message, or
  the screen changes. Other messages still fade after 2.6 s.
- The message never blocks clicks (only its × button takes them), and an error is announced to screen readers as an
  alert. French label « Fermer ce message ».
- Test: t89 (11 checks).

### Fixed — Windows launcher names the running copy (BL-07)
- **`start.bat` no longer needs `wmic`**, which recent Windows 11 releases no longer ship. On Windows the "already
  running" prompt said *version unknown, folder unknown*; it still asked and **y** still replaced the running copy.
- **New `launcher_probe.py`** (standard library only): the running copy's version comes from its own
  `js/version.js` over loopback (works with every 1.9.x copy), its folder from its command line (PowerShell
  `Get-CimInstance`, `wmic` as a fallback). It never stops or changes the running copy.
- **`start.bat` starts `serve.py` by its full path**, so a later launcher can name this folder. A copy started by
  1.9.5 or earlier still shows its version but not its folder (Windows does not expose another process's folder).
- Tests: `test_launcher_probe.py` (8) and a static check in t74 (no `wmic`, the probe, the full path).

### Security — signed releases (BL-08)
- **The author's minisign public key is pinned** in `serve.py` (`UPDATE_MINISIGN_PUBKEY`):
  `RWR57THy8GZvqaD2lfamsmwouCcN+NhTPZQ8cumNeZvFZF8WUINkjg84`.
- **From this build on, a desktop update must carry its signature.** Help → About & versions → Check now keeps a
  download only if `<zip>.minisig` verifies against this key; an unsigned release is refused (no fall-back to SHA-256
  only). Releases are built and signed with `tools/package_desktop.py --sign ~/.minisign/crg.key`.
- The key is published on the product site, to compare independently:
  https://cyberriskguardian.ca/release-signing.html (French: https://cyberriskguardian.ca/fr/signature-des-versions.html).
- Test hook: `CRG_UPDATE_PUBKEY=none` runs the helper without a key; the test launcher sets it so the suites can serve
  unsigned mock releases.

### Fixed — screening (author's local fixes, carried over)
- **Score opens the score card in view.** The score card is drawn under the candidate table, so clicking Score (or a
  shortcut from "Needs attention") seemed to do nothing. The page now scrolls to the card, focuses its first field and
  says so in a short message (English and French).
- **Group with the ontology → Accept all** redraws the screen once instead of once per proposal, and keeps the page
  where it was. Proposals already applied leave the review list and are shown as one line: "N proposal(s) applied".

### Changed — local-model guidance (BL-13)
- **Settings → AI and the user guide (§8.8)** carry the November 2026 local-model results, in English and French:
  - Mistral Small 3.2 24B: 32/35 checks;
  - Qwen3 32B 8-bit: 31/35, and it resisted an instruction planted in a document;
  - Llama 3.3 70B: 29/35, also resisted;
  - Qwen3 32B 4-bit DWQ: not usable (damaged text).
- **New advice:** prefer 8-bit builds or these model families, because some 4-bit builds produce damaged text.
- **Threshold confirmed** at about 30B parameters and 48 GB; "provisional" removed.

## 1.9.5 Beta — 19 November 2026

Classroom and Exercises, the book's October 2026 standards baseline, and French corrections, with **Threat Live-feed
plugin 1.9.5** alongside. **No formula changed**: MediBec **84,305 / 41,023** and CanaRetail **27,526 / 16,049** are
unchanged in every engine. Data version stays 7 (no migration). Security Policy Writer 0.1.2. Full suite: 87 suites,
3,851 checks; CI green on the merged commit.

### Fixed — local thinking models (BL-13)
- **Thinking models gave empty answers.** Qwen3 and other thinking models running locally (oMLX, LM Studio, llama.cpp,
  vLLM) used the whole token budget reasoning, and the app reported "the model returned no text".
  - The helper now asks a local server not to think (`chat_template_kwargs: {"enable_thinking": false}`), and asks again
    without the field if the server refuses it.
  - It strips any `<think>…</think>` block before the answer is read.
  - Found by the local-model test on the author's Mac (32B: 15 of 26 checks failed).

### Changed — French
- « amorce » for a security-operations seed (« germe » stays for a random-number seed); « AMF » instead of « MFA »;
  « probabilité du patron de scénario »; French quotation marks in the mitigation-plan hint.
- No space before « ; » (Québec usage, author decision), kept by the new FR-5 check of `tools/fr_terms_check.py`.


### Added — Classroom and Exercises (BL-25, BL-26; docs/spec-classroom-exercises.md)
Work moves as files between the instructor's application and the students' copies; there is no server. The method is
unchanged: no formula, marker or threat-context rule.
- **Signed packs.**
  - The instructor's application signs every assignment, quiz, exercise and course pack with an Ed25519 key in minisign
    format (`crg_classroom.py`). The secret key is a mode-600 file in `~/.cyberriskguardian/classroom/`, never in a
    pack or a workspace.
  - A student's application refuses a pack that was altered after signing.
  - The first pack of a course pins its key and shows the fingerprint to compare with the one on the course page. A
    pack signed by another key is refused until the student confirms an announced key change; the confirmation is
    recorded.
- **Student side (every edition): Classroom → My assignments, Quiz, Exercise.**
  - An assessment pack opens a classroom workspace on its case (MediBec, CanaRetail or a blank organization).
  - AI is off unless the pack lists the feature; ontology proposals are allowed or not per pack. This replaces the
    blanket refusal of decision 11.
  - The submission file carries the full workspace, the named deliverables, the AI-use log, the 19-step progress and
    the quiz or exercise results, with a SHA-256 checksum. A late submission is marked late, never refused.
- **Quiz.**
  - The book's 420 review questions in English and French, with the public answer key only; rationales are never
    shipped. Built by `scripts/build_quiz.py`, which CI checks.
  - Each answer points to the chapter section to reread. The section is chosen by word overlap, so it is a reading
    aid, not part of the book.
- **Exercises.**
  - Four fictional tabletop exercises, in English and French:
    - ransomware across MediBec's clinics;
    - a compromised supplier at CanaRetail;
    - business email compromise and payment fraud;
    - cloud storage exposure of personal information (Québec Law 25).
  - Each has roles, 7–8 injects and debrief questions tied to book chapters.
  - Injects are sealed in the pack (AES-GCM under a key derived from the unlock code). The codes are made fresh for
    each pack and appear only on the facilitator sheet.
  - The team records its decisions with role and time; the after-action report comes in English or French.
- **Instructor side (Educational edition): Settings → Classroom, and Classroom → Packs, Submissions & grading, Course
  packs.**
  - Key and fingerprint.
  - Roster from Moodle's participants export, in English or French. The roster and the grades are kept in the
    confidential folder (`<organisation-graph folder>/_installation/classroom/`).
  - Pack builder and facilitator sheets.
  - Submissions checked for integrity and lateness, with the objective evidence pre-filled for the grader (never as the
    grade).
  - Rubric grading and a Moodle grade CSV.
  - The four samples as a signed course pack that another instructor can re-sign.
- **Tests.** `test_classroom.py` (9), t85 student side (19), t86 exercises (17), t87 round trip and instructor side
  (19), t88 accessibility on 16 Classroom views (EN light, FR dark: no WCAG A/AA violation).
- **Documentation.** User guide §7.13 and §7.13.1, English and French. French interface strings at 100 %.

### Added — standards baseline of the book (BL-27 item 13, option A: catalogues)
The desktop's standards now follow the book's October 2026 baseline. Every edition and date below was checked on
NIST's own publication pages on 19 November 2026.
- **SSDF catalogue.** NIST SP 800-218 SSDF 1.1 is a declared catalogue (`frameworks/nist-800-218-ssdf.json`): 4 groups,
  19 practices, 42 tasks, built from NIST's official SSDF table (public domain; task identifiers and statements only).
  Revision 1 (SSDF 1.2) is still an initial public draft (17 December 2025), so it is not loaded.
- **Methods register.** New entries for SP 800-61 Rev. 3 (April 2025, a CSF 2.0 Community Profile), SP 800-63-4 (July
  2025), SP 800-161 Rev. 1 (with updates as of 1 November 2024), SP 800-218 and FIPS 203, 204 and 205 (13 August
  2024). ISO/IEC 27001 now reads 2022 with Amd 1:2024.
- **Policy templates.**
  - *Secure development*: mapped to SSDF tasks, plus a new statement on third-party components (provenance, SBOM, known
    vulnerabilities).
  - *Supplier*: mapped to the SP 800-53 SR family.
  - *Cryptography*: a new statement on the cryptographic inventory and migration to FIPS 203–205.
  - *Access control*: a new password statement in line with SP 800-63B-4.
  - All new text is also in French.
- **Security Policy Writer 0.1.2.** The password clauses cite NIST SP 800-63B-4, and the CRGO bridge maps the reference
  to the SP 800-63-4 register entry. Writer tree hash recorded again.

## 1.9.4 Beta — 19 November 2026

The backlog build after 1.9.3: every open item of the consolidated backlog (`docs/BACKLOG-next-release.md`) that could be
built without the author's own key, machine or decisions, with **Threat Live-feed plugin 1.9.4** alongside — from this
release **the plugin carries the desktop application's version number** (author decision), and `tools/version_check.py`
fails when they differ. **No formula changed**: MediBec **84,305 / 41,023** and CanaRetail **27,526 / 16,049** are unchanged
in every engine. Data version stays 7 (no migration). Full suite: 84 suites, 3,782 checks, 0 failures, with CRGO 0.11.2.

### Fixed
- **Ontology proposals follow the organisation-graph folder.** Changing the *organisation graph folder* setting used to leave the
  proposals made earlier (and the approved additions) in the previous folder. The helper now moves the `_installation` store
  to the new folder when the setting is saved, under the same rules as the store (never into a repository, the application
  or the ontology folder). It never merges or overwrites: when the new folder already holds a store, both stay where they
  are and the screen says so. Regression tests: `test_helper_guard.py` (`InstallationStoreFollowsFolder`).
- **Core edition retired (19 November 2026).** `ITriskMgr/CyberRiskGuardian` (Core plugin 2.2.1, the former stable edition)
  is no longer maintained; Threat Live-feed is the only edition. `AGENTS.md` and `README.md` keep the lineage
  (derived from v1.1.0, CC BY-NC 4.0 attribution), drop the "enable only one edition" and "offer changes upstream"
  guidance, and ask users to disable the Core plugin if it is still installed. No behaviour change.
- **Menu paths in messages match the menu (BL-06a).** Messages named screens that do not exist ("Settings → Ontology",
  "Settings → AI", "Settings → Sources", "Organization → Risk appetite and budget", "Programmes · SP 800-53A"…); they now
  name the real screen (for example *Organization → Ontology · CRGO → Connection*, *Settings → AI — local & remote*), in
  English and French. `tools/label_check.py` now also checks the menu paths quoted in the helper's and the page's messages.
- **The threat revision log shows threat-driven lines only (BL-06b).** The workspace keeps one revision log for every kind of
  change, and Threat context showed all of it as threat revisions. A line such as the D2 review of the default reductions
  (17 November in a tester's workspace) appeared with "— → —", no classification and no cause. Threat context and the
  Threat_Context sheet of the Excel export now list the snapshot-driven lines in the revision log and the other lines (IAM and
  configuration-management findings, accepted reduction proposals, reviews, import corrections) apart, under *Other
  revisions in this workspace*, with their own values and notes. Nothing is dropped. Regression test: t83.
- **Helper guard tests pass on macOS (BL-03, evaluation CRG-004).** `test_problem` checked an "ordinary" folder made in the
  temporary folder, which macOS keeps under `/private/var` — a system folder the guard rightly refuses. The ordinary-folder
  check now runs in a stand-in home folder, and new tests confirm that a Google Drive or iCloud folder under
  `~/Library/CloudStorage` or `~/Library/Mobile Documents`, also reached through a symbolic link, is accepted as a shared
  folder, while `~/Library/Preferences` and hidden folders are refused. The guard itself is unchanged.
- **French follows the French book (BL-27, book v2.51 FR).** « appétence pour le risque » replaces the last « appétit »
  (24 strings of the Excel export, the guide's budget section), with a new gate FR-4 in `tools/fr_terms_check.py`; the
  French guides show the reference totals with French spacing (84 305 / 41 023, CanaRetail 27 526 / 16 049; the
  installation and first-time-setup PDFs rebuilt); ten obsolete French entries that still said "about 20 candidates" are
  removed (the interface already says at least 20, typically 25 to 40).
- **Release signing in one command (BL-08).** `tools/package_desktop.py --sign <secret key>` signs the release ZIP with
  minisign and verifies the `.minisig` with the application's own verifier against the public key pinned in `serve.py`;
  it exits 1 if the key is not pinned or the signature does not verify. Tested end to end with a throwaway key pair.
- **French review export (BL-10).** `tools/fr_review_export.py` writes every French interface string with its English
  source and source files to a CSV for the native read-through (12,567 strings; 79 using a variant of a method term come
  first). `docs/AUTHOR-KITS.md` gathers the author's tasks (signing key, launcher check, French read-through, larger local
  models, CIS request) as ready-to-run steps.
- **WCAG 2.1 AA on every screen (BL-20).** New suite t84 runs axe-core on all 159 routes of the screen-code registry, in
  English (light) and French (dark), and fails on any WCAG 2.0/2.1/2.2 level A or AA violation or a skipped heading level.
  Fixed for it: disclosure toggles are at least 24 px high (WCAG 2.2, 2.5.8), the Risk Registry preview heading and the
  three Ontology · Explore cards follow the heading order.
- **Faster first paint.** The 13 data scripts of the start page load with `defer`: the first content appears about 1.3 s
  sooner (Lighthouse, simulated desktop: 3.9 s → 2.6 s). Start-up order is unchanged.
- **Quality gates (BL-16 to BL-23).** `ruff.toml`, bandit (medium and high severity), Semgrep rules for the method
  (`.semgrep/`: no network in the calculation path, CVSS Base only, product rule for reductions, no retired marker
  wording), `.pre-commit-config.yaml`, a performance budget for `threat_snapshot.py` (400,000 EPSS rows in about 7 s) and
  a Lighthouse budget (`desktop/tests/lighthouse.sh`); CI workflow `quality.yml`. The test procedure is written down in
  `docs/TEST-PROCEDURE.md`.

## 1.9.3 Beta — 13 November 2026

Tester fixes T1–T10 of the 1.9.2 test round, one path from candidate to scenario (C7, Process steps 5–8) and the
AI-proposed families (C6), with **CRGO 0.11.2** alongside. **No formula changed**: MediBec **84,305 / 41,023** and
CanaRetail **27,526 / 16,049** are unchanged in every engine. Workspaces move to **data version 7** (one step 6 → 7,
journalled). Decisions taken during the build: `DECISIONS-1.9.3.md`.

### Must-read release notes
- **Data version 7, one-way.** At first start each workspace is brought to data version 7 once (Backup & restore →
  Migration journal). A workspace saved by 1.9.3 opens **read-only** in 1.9.2 and earlier: export a backup before
  upgrading if you may need to go back. The step adds only the optional fields of the candidate, family and scenario
  records used by *From candidates to scenarios*; no organization's numbers change.
- **The screening screen is now *From candidates to scenarios*** (*Des candidats aux scénarios*), four stages:
  ① Candidates · ② Screen · ③ Select · ④ Create scenarios. The old tab addresses still open the stage their content moved to.
- **Two windows on one workspace.** The window opened second asks; the first shows a passive lock screen, *Opened in
  another window — Use it here*. A window that was taken over **keeps its lock until the other window actually takes
  over** (no timed release, so the two windows cannot race for it). If the other window gives up, use *Use it here* in the
  window you want to work in.

### Tester fixes
- **T1 — window lock recovery.** The lock prompt appears only in the window opened second; *Use it here* takes the lock,
  removes the whole overlay and re-renders; the first window shows a passive lock screen; waiting windows queue for the lock
  and recover when the holder closes or crashes (a taken-over window keeps its lock until the other really takes it).
- **T2 — AI preview *Destination* and KPI tiles wrap.** A long destination (host name, endpoint) wraps inside its tile
  instead of overflowing at 1280 px, English and French.
- **T3–T6 — AI score review in the screening.** The review cards are stacked so the panel stays within the screen; the panel
  and the tiles re-render after *Accept*; the *Scored* tile and Process step 6 count the accepted AI scores; the *Need
  attention* card names its two counts in plain words (judgments without a rationale, flagged exclusions not reviewed) and
  follows the rule recorded in `DECISIONS-1.9.3.md` (T6), in English and French.
- **T7 — screen codes and Copy diagnostics.** Every route has a stable code (`SCR-nn`) in one registry, shown in Help →
  Help on this screen and as a faint footer token; **Copy diagnostics** copies the version, code, route and data version —
  no workspace content. New gate `route_code_check`.
- **T8–T10 — fixes and regression tests** for the crown-jewel table showing its rows at once after *Add ticked crown
  jewels*, the Crown jewels header aligned with its cells, and *Start the import* in a new workspace; plus a generic suite
  checking that accept / add / apply actions re-render their screen and tiles.

### Ontology
- **CRGO 0.11.2 pinned** (tag `v0.11.2`, 12 November 2026: patch of 0.11.1 adding the contract `library-proposal/v1`); the
  bundled snapshot is `crg-crgo-snapshot/3`. dss/v1 still works from v0.9.1; compliance/v1 and secops/v1 from 0.10.0.
- **Ontology proposals store.** A scenario with no ontology match is flagged as a theme gap and can be proposed to the
  ontology (*Add to the ontology*); proposals are kept in the installation's store and reviewed in **Proposals** by the
  administrator of the installation; a contribution file for the CRGO repository is written when *Make public* is ticked
  at approval (or exported later). Without the helper, *Add to
  the ontology* and *Proposals* are disabled. Approved proposals stay local unless *Make public* is ticked; Classroom
  workspaces cannot propose.
- **Setting *Folder for ontology proposals*** (Settings → Links & shared folders): where contribution files are written.
  Proposals themselves always live in the installation store.

### From candidates to scenarios (C7) and AI-proposed families (C6)
- **One path from candidate to scenario (C7).** The ontology groups candidates into families; a candidate is unique only
  when no other candidate shares its ontology cluster, no accepted AI match exists and you confirm it; all selected items
  become scenarios in one click after a review list; ontology validation reports findings only (Edit, Delete) and never
  blocks creation. Batch *Add … selected to the register* stays under *Advanced — skip screening*, journalled.
- **AI-proposed families (C6).** *Propose families with AI* (feature *Screening family proposals*): Part A proposes families
  for all candidates and drafts the six "why this scenario?" answers of each new family; Part B matches candidates to
  families (all, or one with *Propose a family*); Part C (*Propose families for missing categories*) ticks, proposes a family
  or proposes a new candidate for a coverage gap, which lands in Candidates as *[AI — coverage gap]*, unscored. Requests go
  in sequential batches of at most 40, each with its own payload preview; one review panel (Accept, Edit, Reject) opens after
  the last batch; nothing is written until accepted; the why drafts wait until accepted at Select. Switched off in Settings →
  AI, the ontology grouping stays.

### Known issues

- Changing the *organisation graph folder* setting leaves the proposals made earlier (and the approved additions) in the previous
  folder: move the `_installation` folder with it, or set the folder back. (Fixed in 1.9.4.)

### Other changes
- **EPSS default date in UTC.** The helper's *run_epss* derives "yesterday" in UTC (EPSS files are dated in UTC), so the first
  try no longer misses near midnight.
- **The anonymizer no longer treats record ids** such as C01 (in the *members* fields) as person names.
- **Batch *Add … selected to the register* requires a confirmation** (*Skip the screening?*), and the use is written in the
  audit log.

## 1.9.2 Beta — 8 November 2026

One release for the whole backlog (author decision D4 of 8 November 2026): the decided items 1–23 and C1, C2, C4, C5 of
the release record, every finding of the 8 November test campaign (`next-version-spec.md` v6: NV-001…NV-099, NV-W01…W08,
NV-P01…P15, NV-C01…C08, NV-E01…E07, cross-cutting X-1…X-9), with **Threat Intel plugin 1.7.2**, **Core 2.2.1**, **CRG Pro
2.0.1**, **Security Policy Writer 0.1.1**, **CRGO 0.11.1** and **Education 2.1.2** alongside. **No formula changed**:
MediBec **84,305 / 41,023** and CanaRetail **27,526 / 16,049** are unchanged in every engine (desktop JS, desktop Python,
plugin). Workspaces move to **data version 6** (one step 5 → 6 made of sub-steps, journalled; see *Data and migration*
below). Decisions taken during the build: `DECISIONS-1.9.2.md`. Author decisions applied: D1 (desktop Writer copy
canonical), D2 (new scenarios start at reductions 0; old 0.5 flagged, never changed), D3 (commercial build cites CIS by
identifier only until CIS approves), D5 (local-model guidance and warning), D6 (money in the interface locale; exports keep
plain numbers), FR-1…FR-3 (French terminology), R-1 (campaign severities kept), R-2 (item 23 rule kept).

### Must-read release notes
- **Data version 6, one-way.** At first start each workspace is brought to data version 6 once (Backup & restore →
  Migration journal). A workspace saved by 1.9.2 opens **read-only** in 1.9.1 and earlier: export a backup before
  upgrading if you may need to go back. The migration changes no organization's numbers, with one written exception:
- **Item 23 — recomputed figures (the one exception).** A recommendation approved before 1.9.2 whose measure was already
  implemented was frozen at a reduction of 0. When the workspace is opened, 1.9.2 recomputes those frozen figures from the
  current measures and scenarios under the decided rule (R-2: reduction = residual without this recommendation's own
  measures − residual with them, whatever their status; other measures in force stay in the baseline); the frozen 0 is
  kept beside the new figure, labelled *recomputed in 1.9.2 from current measures*, in the recommendation's history and
  the migration journal, and a banner says so on the recommendation. This is the one written exception to "a migration
  never changes a real organization's numbers" (`DECISIONS-1.9.2.md`). The repair is limited to the defect it corrects
  (review M1): a frozen figure is recomputed only when at least one of the recommendation's own measures was in force;
  any other frozen 0 (for example a measure still *proposed* whose coefficients were set after the approval) is **kept
  as approved**, listed in the migration journal for review and shown with a review banner on the recommendation.
- **Score-only scenarios keep their stored score (review H2).** A scenario created before 1.9.2 from a row that carried a
  score and no vector (CVE register with a non-v4 score, ontology prior, Risk Registry or CSV row) kept the blank
  scenario's default vector beside that score; under the new "vector wins" rule it would have computed on the default
  vector (9.3). At first start the placeholder vector is cleared (kept in the scenario's revisions, journalled) so the
  scenario goes on computing on its stored score: **no figure moves**. Step 10 lists these scenarios and asks the analyst
  to **confirm the score** (or enter the v4.0 Base vector of the actual weakness) before the step counts as done.
- **QC-32 fails pre-1.9.2 ungated threat-context entries, by design (review H3).** A `threat_basis` entry accepted
  before 1.9.2 without vulnerability-register evidence (its exposure text empty or a placeholder) now fails the quality
  review. Record the exposure in the register and re-run the join, or revert the parameter and keep the intelligence on
  the new **Watch list** (Threat context). From 1.9.2 on, such a proposal cannot be accepted at all.
- **Decisions without a decision-maker (review M3).** A scenario decision recorded before 1.9.2 without a name shows a
  warning on Recommendations → By scenario until the name is entered, does not count for step 16 and fails QC-02.
- **Item 20 — already-promoted scenarios are not recoverable.** Scenarios created from the scenario screening before
  1.9.2 cannot be recovered: their candidate carried no draft. They keep their *Analytical estimate — validation required
  — to estimate (Process step 9)* placeholders, which step 9 and the quality review (QC-27) no longer count as estimates;
  estimate each parameter in the Scenario editor. Candidates created from 1.9.2 on keep a draft, and a scenario created
  from them takes it.
- **Item 18 — hand-typed values over repaired fields.** 1.9.2 clears the `[object Object]` values the 1.9.1 extraction
  wrote into the profile (Size, Region, Context, Name, Legal obligations) and into crown-jewel role / dependencies /
  suppliers, and re-tags them UNKNOWN. A value you typed by hand over one of these before upgrading is not recovered —
  the profile keeps no history — so re-enter it or re-run the extraction. The journal entry says the same.
- **Item 6 — duplicate workspaces are deleted by hand.** Restore and import now recognise the bundled teaching cases
  (MediBec, CanaRetail, EN/FR) whatever their identifier and ask *Replace the copy here / Keep both / Skip* (*Update the
  one here* on import). Duplicate copies that earlier restores or imports created are not merged automatically: delete
  the extra ones by hand on Organization → Organization profile → Workspaces (Delete), keeping the copy you work in —
  export a copy first if it holds work you want to keep.
- **Budget gap: the sign changed (NV-094).** *Gap to target* is now **spend − target** with its sign (negative = below
  the appetite-consistent target), as in the Threat Intel plugin and Core 2.2.1; a *Position* KPI reads it out, and the
  implied appetite is *above 0.70, outside the guideline* (null) when spend is below 4 % of the IT budget instead of being
  clamped to 0.70. The Excel Budget sheet follows. A reader of a 1.9.1 export and a 1.9.2 export sees opposite signs on
  the same gap.
- **Local models (D5).** Settings → AI → *Which AI model for which feature* names the minimum the campaign found usable
  (about **30B parameters on a machine with at least 48 GB**); a local model under that size — or whose size is not in
  its name — raises a quality warning on the Virtual consultant, the exploitation forecast and the CVE link features,
  with one-click *Route to ‹default remote›* or *Switch off*. Nothing is re-routed by itself.
- **Signed updates are inactive until a key is pinned (NV-086).** The helper can verify a `<zip>.minisig` signature
  (pure-Python Ed25519, minisign format) but the pinned public key `UPDATE_MINISIGN_PUBKEY` in `serve.py` is empty: every
  update shows *Signature not checked (no key)* until the author publishes a release-signing key. The SHA-256 check of
  1.9.0 still applies.
- **Launcher prompt (item 3).** `start.command`, `start.sh` and `start.bat` no longer stop a running copy silently: the
  terminal asks *CyberRiskGuardian is already running (version ‹x›, folder ‹path›). Stop it and start this one? [y/N]*;
  Return opens the browser on the running copy. A port used by another program keeps the earlier message. To be checked
  on the author's Mac and on Windows (`DECISIONS-1.9.2.md`).

### Independent review (H1–H4, M1–M6, L1–L6; `review-1.9.2.md`, 8 November 2026)
An independent code review of the integrated build (`c6ca841`) found four High, seven Medium and six Low findings; all
but H5 (the version bump) and M7 (TI 1.7.2 in the tree), handled by the release preparation, are fixed here. New suite
`t75_review_fixes.mjs` (69 checks; every block fails on `c6ca841`); t42, t57, t63, t66 and the Python guard tests
adjusted. MediBec 84,305 / 41,023 before and after.
- **H1 — Restore and import no longer treat a classroom workspace as the bundled teaching case.** A teaching twin is only
  a workspace of kind *example* (`teaching.inferCase` returns null for any other kind, whatever `teaching.case` says); a
  student's classroom workspace derived from MediBec is restored or imported as itself, never skipped or overwritten.
  Two copies of the same case in one backup: *Replace* targets the bundled copy once; every further row is offered *Keep
  both* (a second Replace is converted and reported in the toast, "n kept beside the copy here (one Replace per copy)").
  The "unchanged since creation" test compares the stored copy after the same shape repair as the fresh one, so a clean
  install's untouched MediBec gets Replace suggested.
- **H2 — Scenarios created from a score-only row keep computing on their stored score.** New data-version-6 sub-step
  (`js/migrate192/review.js`, after ws1…ws5): a scenario whose vector is a builder placeholder (the blank scenario's
  default or the batch builders' `VEC.impact/access/data`) beside a stored score, not confirmed and not by equivalency,
  has the placeholder cleared (`cvss: ''`, `vector_source: 'score'`), the cleared vector kept in its revisions, the change
  journalled — no figure moves (7.5 stays 7.5). New vector state `score`: step 10 lists "Scores that came without a
  vector … are confirmed" with a *Confirm the score of Sn* button (recorded in the revisions). Batch commit, screening
  promotion and the CSV path no longer keep the default vector beside a score. Analyst-entered vectors with a disagreeing
  stored score are untouched (X-1 applies, flagged).
- **H3 — The exposure gate cannot be bypassed.** A Pb(ψ,A) proposal without vulnerability-register evidence has its
  checkbox disabled (reason in the tooltip) and an **Add to the watch list** button; *Accept* never applies a row without
  exposure evidence, even one forced through the DOM. New workspace field `threatWatch` (CVE, scenario, rung, proposed
  band, snapshot date, Information-gap marker) with a **Watch list** card on Threat context (*Remove* per entry). New
  **QC-32** (fail): any `threat_basis` entry with `exposure_confirmed: false`, or an older entry whose exposure text is
  empty or a placeholder — pre-1.9.2 ungated entries fail by design (above). The guides' QC tables run QC-01…QC-32 and
  the proposals rule is rewritten (EN/FR).
- **H4 — IAM/CM report import is a guarded prompt path.** `extract_s_<module>` wraps the report in `AI.untrusted(text,
  'report')` (so `prepare()` adds the system line); a FACT the model proposes becomes INFERENCE with a note (the prompt
  forbids quotations, so no FACT can be grounded); AI-read counts are never pre-ticked (rules-computed counts still are);
  report lines matching the injection pattern are listed with the proposals; the import trace records proposed (all) and
  accepted (ticked) separately. Also wrapped: `link_vulns` (vulnerability-register titles) and the `scenarios` task's
  security-operations seeds (alert and case titles).
- **M1 — The item-23 repair recomputes only zeros the earlier rule caused** (above): at least one of the recommendation's
  own measures in force, read from the measure's dated status history as of the approval date when it has one, else from
  its current status; other zeros kept as approved, journalled ("left as approved and listed for review"), marked
  `approved.zeroReview` with a history entry and a review banner.
- **M2 — Risk calculator *Save as workspace values*** uses the profile's `appetiteCheck` (refuses ≤ 0, ≥ 1 or empty;
  warns outside 0.1–0.9) and refuses a factor ≤ 0.
- **M3 — Scenario decisions name their decision-maker (X-5).** Recommendations → By scenario has a **Decided by** field
  (pre-filled with the signed-in name); no option is recorded without it, no Transfer without its approver. Step 16
  counts only named decisions, QC-02 fails unnamed scenario decisions (fix link to By scenario), and a pre-1.9.2 decision
  without a name shows a warning until the name is entered.
- **M4 — Step 14** treats a scenario still on the D2 review list (`ws.reductionReview`, untouched 0.5 / 0.5) as not
  reduced until the review is marked done or its reductions change. No number changes.
- **M5 — Window takeover waits for the other window's save confirmation.** *Use it here* steals the lock only after the
  holder's `frozen` message; after 15 s without it the screen says the other window did not confirm and offers **Keep
  waiting** / **Take over anyway** — never silent. The frozen window also stops writing its preferences.
- **M6 — Signed updates.** With a key pinned, a release without its `.minisig` is refused (no downgrade to SHA-256 only;
  latent until `UPDATE_MINISIGN_PUBKEY` is set). The trusted comment is read exactly after `trusted comment: ` (a comment
  with surrounding spaces no longer fails as invalid).
- **L1** — The engine's CVSS-B-only, stored-score-disagrees, tolerated-risk-0, CVSS-required and "must be a number"
  messages are translated through `{0}` patterns; « métriques Threat » → « métriques de menace ».
- **L2** — A plain assessment JSON (`SCEN` array) imported on Organization → Workspaces is retyped at import (`APPETITE`,
  `FACTOR`, numeric text: "0.3" → 0.3, same figures, revision-log line).
- **L3** — Writer `ai_text` and `segments` also scan adjacent line pairs and paragraph blocks (`injected_lines`), so an
  instruction split over two lines is set aside with both lines (desktop `crg_writer/evidence.py`, the canonical copy;
  `WRITER_TREE_HASH` refreshed; the stand-alone repository is synced from it).
- **L4** — `serve.py _app_made()` claims a JSON file only when it parses and its top-level `schema` starts with `crg-`; a
  Markdown file only by its headings (a mention of the product's name is no longer a claim).
- **L5** — CSV batch rows: a numeric CVSS column is a score (`cvss: ''`, `cvss_score`), a score of 0 is kept, and `commit`
  no longer copies a numeric "vector".
- **L6** — Deleting a scenario names the measures, recommendations and KRIs that reference it in the confirmation and
  unlinks them (`m.scen` / `m.eff`, `rec.scenarios` with a history entry — frozen figures untouched —, KRI scenario
  column).

### Method, process and recommendations (items 20, 22, 23; C1, C2, C4, C5; NV-001, 002, 003, 010, 011, 017, 018, 020, 022, 031, 032, 034, 035, 065, 066, 082, 097)
- **NV-001 / D2** — a new scenario starts with probability and impact reductions of **0** (the book); every creation path
  (editor, Batch scenarios, CSV, AI rows, imports, Risk hub, SecOps seed, CRGO, Publish & share) does the same. A stored
  scenario without a recorded reduction is given the 0.5 the earlier release displayed, so its numbers do not move;
  scenarios still on the untouched 0.5 / 0.5 are listed in a one-time review on the Process page (closing it needs a
  name; revision log and data log).
- **NV-002** — the next-step card no longer marks steps 9, 10, 11 and 14 done on placeholders: step 9 counts a parameter
  only with a rationale that is not the creation placeholder, an evidence reference and a confidence; step 10 refuses the
  blank scenario's default vector and **blocks** on a vector that came with a batch pattern or a candidate until the
  analyst confirms it (one click on the Process card, recorded) or changes it; step 14 needs a recorded reduction source
  or both reductions above 0.
- **NV-003 / item 20** — candidates keep their full Batch draft on the screening record (`CANDIDATES` stays 9 columns for
  the workbook); promoting a family takes the parameters and CVSS of the highest-scoring member, combines ATT&CK / CWE /
  CVE, asset and evidence links across members, fills threat source, vulnerabilities, assets, consequences and
  background (rationale, judgement, evidence basis) from the rows; new **Create the scenario** on a stand-alone Select
  candidate; the consultant's candidates are array rows with a draft (**item 7 / C3 / NV-022**), and rows saved the
  earlier way are converted (journalled).
- **NV-010 / item 22** — approving a recommendation requires an approver's name (button disabled until typed, refused
  server-side too); QC-02 reads `approved.by` and history entries, checks every formal status and links to the
  recommendation. **NV-020 / X-5** — an ISP version can no longer be approved with a blank approver.
- **NV-011 / item 23 / R-2** — the recommendation effect rule and the load-time recomputation above (`js/receffect.js`).
- **NV-066** — out-of-range measure coefficients are **flagged, never clamped** (one helper, `validCoef`, in
  `receffect.js`, re-exported by `catalog.js`): the Risk mitigation screen marks the field, the impact table and a banner;
  Recommendations shows a red banner; the Excel Residual cells carry `MAX(0,…)`, Validity reads *CVSS required* and the
  Measures effects table has a Check column.
- **NV-017** — an appetite ≤ 0 or ≥ 1 is refused on Save; outside 0.1–0.9 it is saved with a warning and a live message.
- **NV-018** — a failed quality-review check keeps the last step open ("no failed check").
- **NV-031 / NV-032** — step 13 needs at least one initiative funding the measures, with **Create initiatives from the
  measures (n)** on Shared controls; step 16 opens Recommendations → By scenario, where the decision is written.
- **NV-034 / C4** — step 5 counts **distinct** candidates ("20 candidates in Scenario screening — n now"), names the three
  ways with their buttons (Batch scenarios → Add the ticked rows; Scenario screening → Add a candidate; Add scenarios from
  the register as candidates), opens Batch when there are no candidates; Batch skips duplicate combinations and duplicate
  rows, warns when fewer combinations exist than asked, shows the "These rows are not candidates yet" banner, and the
  toast after sending carries the count; Candidates & scores shows **n / 20** (about 25–40 for ten); step 5 tips explain
  the five generation strategies; steps 6 and 7 reviewed.
- **NV-035** — done checks aligned with the book: step 2 (crown-jewel owner and C/I/A), step 3 (scope, exclusions,
  perspectives — new profile card *Scope, exclusions and perspectives*), step 8 (initiating event and consequences
  required), step 18 (every initiative costed and committed to a budget year), step 19 (full KRI definition).
- **NV-065** — an AI-proposed 0 stays 0 in Batch (missing → 0.5 marked Low); AI rows enter unticked.
- **NV-082** — four new quality-review rules: **QC-27** placeholder or unestimated parameters, **QC-28** complete causal
  chain, **QC-29** budget gap escalated (not reconciled silently), **QC-30** memo agrees with the workbook (figures
  recorded at export; *warn* when exported before 1.9.2 — CanaRetail ships like that). With **QC-31** (snapshot freshness,
  below) and **QC-32** (exposure evidence, review H3) the table runs QC-01…QC-32.
- **NV-097 / item 11** — step 2 shows **Extract from documents…** with its prerequisites; the new-workspace form says
  each extraction first asks AI or Rules only; FIRST-TIME-SETUP §7.2 and the user guide §7.2.1 rewritten (EN/FR).
- **C1** — *Add scenarios from the register as candidates (n)* (tick list, duplicates skipped, origin noted, audit
  entry). **C2** — *Remove* on each candidate (confirmation naming it, scores and family membership removed, data log,
  refused for a member of a selected family). **C5** — *Estimate with AI* / *Estimate all unscored with AI (n)* propose
  the 12 criterion scores with rationales, flags (only added) and a selection confidence in a review panel; only accepted
  scores count; analyst scores are never overwritten; EV is capped at 2 unless the rationale cites an evidence ID;
  acceptance needs a name (*AI-proposed, accepted by ‹name› on ‹date›*); new FEATURES entry *Screening score estimates*
  (medium sensitivity, workspace provider; off hides both buttons); CSV column *AI scores*.

### Engines, CVSS, forecasts, Excel (items 21; NV-004, 014, 015, 016, 045, 066, 083, 094, 095, NV-P03, NV-P08, NV-P12 / D3, X-1, X-2)
- **NV-004 / item 21 / X-1 — the vector wins.** `crg.js` and `engine/crg_calc.py` recompute the vector's score and use it;
  a stored score that disagrees by more than 0.05 is flagged on the risk card, the calculator, the Scenario register,
  the JSON export (`cvss_check`, top-level `warnings`) and the Excel *CVSS basis* column / `CVSS_Basis` sheet. Typing a
  vector that parses clears the stored score and records a revision; a plain score typed over a vector replaces it with a
  recorded revision. Threat (`E`), Environmental and Supplemental metrics are refused with the plugin's message
  (**NV-P03**: *CVSS-B only — route exploitation evidence to Pb(ψ,A)*).
- **NV-016 / NV-P08 — zero tolerated risk.** Pb(A), Pb(ψ,A), μ(E) or CVSS = 0 gives a `null` ratio and the verdict **Not
  applicable (tolerated risk 0)** with a warning, never *Above tolerance*; Excel ratio cells read `IF(M=0,"n/a",…)`.
- **NV-095 / X-2 — one typing rule** (plugin convention): numeric strings and booleans are rejected ("must be a number"),
  NaN / infinity rejected, a missing reduction means 0. A load-time sub-step retypes numeric text stored by earlier
  releases (same figures, journalled). `desktop/tests/test_engine_cross.py` runs the plugin's shared conformance test
  (`test_cross_engine.py`, TI 1.7.2) against both desktop engines and compares seeded sets across JS, Python and the
  plugin engine.
- **NV-014 / NV-015 — forecasts.** δm is raised to δe after every draw (run, tornado, sweep, residual path) and *Propose
  ranges* keeps δm bounds ≥ δe bounds; per-scenario *P(above tolerance)* counts trials whose own residual / tolerated
  ratio exceeds 1.10 (same rule as the portfolio KPI).
- **NV-045 — sensitivity.** The central case is the unshifted scenario (never clamped); shifted values clamp to
  [0.05, 0.99] in the direction of the shift only, so a case is never milder than the central one; Excel Sensitivity
  Central rows link to Inputs and the shifted rows use directional `MAX`/`MIN` formulas (also in TI 1.7.2 and Pro 2.0.1).
- **NV-094 — budget conventions** unified on the Threat Intel plugin (gap sign above; point-target wording; `targetStatus`,
  `budgetPosition`, `POINT_TARGETS`, `designThresholds`).
- **NV-083 — Excel in the interface language**: titles, headers, notes and verdict literals through `tr()`; formula
  string literals and their cached values translated together (LibreOffice recalculation: 0 cells differ); sheet names
  stay English; user data never translated.
- **NV-P12 / D3 — editions.** `js/edition.js` (`community` | `educational` | `commercial`) shown on About → Versions;
  `tools/package_desktop.py --edition <id>` builds the ZIP and its `.sha256`; the commercial ZIP strips the 171 CIS
  titles and CRGO labels from `js/data/controls.js` (CIS Controls by identifier only until CIS approves); the source tree
  is always the Community edition.

### Privacy, sharing, threat intelligence, imports (NV-005, 006, 007, 023, 024, 025, 026, 060, 061, 062, 063, 089, 090, 091, 098, 099)
- **NV-005 / NV-006 / NV-026 / NV-089 / NV-098 — anonymization.** People fields of every shape (owners, custodians,
  approvers, acceptors, authors, reviewers… and user accounts) are replaced, titles and bracketed roles stripped, derived
  user names replaced; e-mail, URL and host passes run before the organization name; IPv6, MAC, UNC paths, NetBIOS hosts,
  any-TLD host names, E.164 phones and reference numbers (MRN, EMP, INC, badge, dossier…) are covered; names in free text
  are replaced with a cue, project code names become `[codename]`, the organization acronym is derived; the preview lists
  the remaining name-like pairs with one-click *add to Additional terms*; *Drop free-text fields* drops more fields; a
  residual check turns the banner red and asks for confirmation before Download / Copy / Publish (the publication log
  records the residual terms). *Additional terms* live in the workspace (`anonTerms`) so Publish & share, the Risk
  Registry contribution and *Anonymize before sending* for AI requests replace the same terms.
- **NV-007 / NV-023 / NV-090 / NV-024 — threat context.** An expired snapshot shows a red banner with the days past
  expiry; *Accept selected* needs a confidence (starts empty) and a typed justification, stored in each `threat_basis`
  entry and in `threatJustifications`; copied JSON, stored entries and the assessment export carry `snapshot_expired` /
  `days_past_expiry`; rows without register evidence start unticked and carry the Information-gap marker instead of "TODO";
  the introduction says the join proposes Pb(ψ,A) only; a malformed snapshot is validated before storage and a stored one
  shows a red status with Clear reachable.
- **NV-099 — QC-31**: a missing or expired snapshot behind calibrated likelihoods fails the quality review.
- **NV-091** — `CRG_SOURCES_BASE` (loopback only) lets a suite download KEV and EPSS from a mock and build a dated snapshot
  (t63: dated today, expires in 90 days, expired at day 91).
- **NV-060** — Publish accepts only the application's own file names and targets, never overwrites a file it did not
  write (`published.json`; 409 otherwise). **NV-025 / NV-061 / NV-062 / NV-063** — NVD/CVE JSON and scanner CSV imports
  validate records (ID, score, vector, CWE; 50 MB / 20 MB caps) and count read / new / updated / skipped / repaired; a bad
  feed record is skipped and noted, malformed RSS reports the XML reason, `javascript:` / `data:` links dropped; the Sigma
  importer requires `logsource` and `detection` mappings.

### AI handling, helper, Writer (item 18; NV-008, 009, 013, 019, 021, 029, 033, 043, 044, 047, 055, 056, 057, 058, 059, 067, 084, 085, 086, 087, 088, 096; NV-W01…W08; X-3, X-4, X-9)
- **NV-013 / item 18** — the rules and AI extractions accept only scalars or arrays (a missing value stays empty, tagged
  UNKNOWN, not ticked); the load-time repair above. **NV-067** — mission and suppliers are read only from a block or line
  that names them; +14 weakness patterns, audit findings in their own words, undated incidents proposed as INFERENCE; a
  target reviewed with nothing found is recorded as such.
- **NV-008 / NV-056 / X-3 — untrusted text.** Every document, passage, feed item and excerpt sent to a model is wrapped
  in `<untrusted_document>` with a system line; a FACT whose quoted source is not in the sent corpus, or that matches an
  injection pattern, becomes ASSUMPTION / Low and is flagged (*check / à vérifier*), never pre-ticked; a missing or invalid
  tag → ASSUMPTION / Low. The injection patterns of the Writer and the page are kept in step.
- **NV-033 / X-9 — truncated and empty answers.** The helper reads the stop reason, answers 502 for an empty answer and
  flags a truncated one; the page shows the reason and tokens and keeps the partial text; per-task token budgets raised
  (cap 64,000); `max_completion_tokens` sent first to OpenAI, Azure and GitHub Models.
- **NV-019** — the legacy `chat` and `analyst` tasks are gone; `/api/ai/test` obeys *remote AI off*; new gate
  `tools/ai_policy_check.py`. **NV-029 / X-4** — every prompt built from the organization context ends with the assessment
  period. **NV-021** — the weekly briefing goes through the payload preview, the anonymizer and the confidential consent.
  **NV-044** — the consultant measures bytes and trims oldest history first, never the question.
- **NV-043 / NV-055 / NV-057 / NV-058 / NV-059** — helper hardening: socket timeout, Content-Length and JSON checks (400 /
  408), 413 over 400 kB (system text included, mock path included), model-name shape, `/api/files` serves only listed
  files, the NVD key moves from `localStorage` into the key store, `links.org_graph_dir` validated.
- **NV-047 / D5** — the local-model guidance and warning above. **NV-084 / NV-085** — the payload preview shows model,
  max tokens, temperature and the untrusted flag; after a passed test the configured model is compared with the
  provider's list (warning and picker; 404 reworded).
- **NV-086** — signed updates (above). **NV-087** — CI installs hash-pinned Python packages (`requirements-ci.lock`),
  uses `npm ci`, pins `docx` exactly and runs pip-audit / npm audit (advisory). **NV-088** — README section on what the
  per-launch token protects and what it does not. **NV-096** — `desktop/tools/live/` keeps the live-pass harness
  (`build_requests.mjs`, `live-requests.json`, `live_pass.py`) as a release check.
- **Security Policy Writer 0.1.1 (D1: the desktop copy is canonical).** `WRITER_TREE_HASH` pins the engine tree
  (`tools/writer_tree_hash.py`; `version_check` fails on drift). NV-009: a new helper op `ai_text` filters every document
  line (NBSP and repeated spaces included) before the AI payload; `op_ground` drops quotes matching injection patterns.
  NV-W02: a conflict is resolved by confirming a value (*Use this value*). NV-W03: R-22.1 and C-1.1 clauses (QC-R22.1,
  QC-C1.1); CRGO-applicable instruments without a clause are listed as candidates. NV-W04: ORG-10 (language, now a
  preference) drives generation. NV-W05 / X-5: confirmations and *Accept all* need a name. NV-W06: the Writer reports the
  bundled CRGO release (stand-alone fallback `CRGO_RELEASE` pinned to v0.11.1). NV-W07: « Si aucune n'est approuvée ». NV-W08: undetermined P-39.1 conditions are printed.

### Interface, French, accessibility, workspaces, launchers (items 1–6, 9, 10, 12–16, 19; NV-012, 027, 028, 036, 037, 038, 039, 040, 041, 042, 046, 050, 051, 052, 053, 054, 064, 068, 069, 080, 092, 093 / D6, X-6, FR-1…FR-3)
- **Item 1 / NV-050 / item 16** — footer `© Marc-André Léger · v1.9.2 Beta · ✓ Engine verified` in one line (rail: the
  version under © ✓); the version is filled from `js/version.js`.
- **Item 2 / NV-012 — one window at a time**: a second window on the same address shows *CyberRiskGuardian is already open
  in another window* with **Use it here** (the other window saves, freezes and shows its own Use it here) and **Close this
  window**; Web Locks with a BroadcastChannel and a heartbeat fallback, released by the browser when a window crashes.
- **Item 3 — launchers** (above). **Items 4 / 5 / NV-036** — fixed identifiers for the bundled teaching cases; restore and
  import recognise a case under another identifier (*Replace the copy here* / *Keep both* / *Skip*; *Update the one here* on
  import); a migration sub-step records `teaching.case` on stored examples (identifiers never changed).
- **Item 9 / NV-054** — Risk register empty state: "—" tiles, *No risks yet — create them from your scenarios* with
  **Create from scenarios not yet in the register (n)**; both registers' ledes say how they differ and link to each other.
  **Item 10 / NV-037** — *Linked scenario ‹id› no longer exists* with **Unlink**; deleting a scenario that risks link
  warns first and logs it in each risk's history.
- **Item 19 / NV-038 / NV-039** — *Create from profile* opens a review list (crown jewels ticked with owner, C/I/A,
  description, dependencies and a link; free-text names unticked and editable; split on ";" and new lines only, E-refs
  stripped, fragments skipped) then **Add ticked**; a one-time **Keep / Delete** review over the assets the old button
  created (nothing deleted without a click); crown jewels added from an extraction appear at once.
- **Items 12–15 / NV-040 / NV-052 / NV-053 / NV-051 / NV-093 / D6 / X-6** — numbers, percentages and money in the
  interface locale everywhere on screen (FR `98,27 %`, `1 479 / 1 505`, `5 311 000 $`; exports keep plain numbers);
  French plurals (`trn`); CM change types have their own labels (« Changement standard »), « périmé » for stale; the
  French top bar wraps instead of overlapping.
- **NV-042 / FR-1…FR-3** — « Ratio risque résiduel / risque toléré » (short « Ratio rés./tol. »), « probabilité »
  everywhere (« vraisemblance » retired), « Éléments probants » everywhere (« Preuves » retired): 362 catalogue values,
  the French guide and the French half of FIRST-TIME-SETUP rewritten; gate `tools/fr_terms_check.py` and t71. **NV-041 /
  NV-046** — markers, periods, suggested KRI names, status buttons, batch pattern names and the recs / calculator
  templates reach the catalogue; the i18n gate ignores functional selectors only.
- **NV-027 / NV-028 / NV-064 / NV-092 / NV-080 — accessibility.** `table.grid` columns align with their headers; every
  field has an id, a label and `aria-describedby`; leftover controls are named (`js/a11y.js`); the current-menu badge
  reaches 5.0:1, chip targets 24 px, empty headers get screen-reader text, heading order is fixed on the recommendation,
  ATT&CK, compliance and ontology screens (t72 gates it with axe-core 4.14); a skip link and focus on the screen's h1
  after a menu navigation; a support code *PANEL-TAB · version* in every h1 (copy on click).
- **NV-068 / NV-069** — the helper docstring carries no version literal (gate); the dead duplicate `AI_DEFAULT_MODEL`
  removed; t51 resets the AI configuration it depends on.

### Ontology, plugins and the release (NV-C01…C08, NV-P01…P15, NV-E01…E07, X-7, X-8)
- **CRGO 0.11.1** bundled (`data/crgo-snapshot.json`, `crgo-assurance.json` rebuilt from tag v0.11.1, 8 November 2026):
  input validation and structured errors in the query interface and MCP server (C01–C03), the write-back path (C04),
  content review — ten firewall families and others re-themed, trailing colons removed, CIS FR labels « Enseigner à … »
  (C05), `scenarios_for_control` reaches 117 of 153 CIS v8.1 safeguards (C06), shapes and check hygiene (C07, C08), and
  the French labels of FR-2 / FR-3 (« probabilité », « élément(s) probant(s) »); no term added, removed or deprecated.
  The snapshot's legal test results no longer list the class *TestEvidence*. Every pin, guide and the CI workflow move to
  0.11.1; the 39 CIS v8.1 values CRGO flags `REVIEW:` stay unverified.
- **Threat Intel plugin 1.7.2** ships in this repository (root `CHANGELOG.md`): the reference engine of the unified rules
  (X-1, X-2), the shared `test_cross_engine.py`, the label-check fixes (NV-P11), the SSVC note closed and EPSS in one
  format (NV-P14), seven evals with offline graders (NV-P15), `NOTICE.md` and the licence title (NV-P13). Core 2.2.1,
  CRG Pro 2.0.1 and Education 2.1.2 (NV-E01…E07; the instructor guide's *Fixed in Desktop 1.9.2* table) are released from
  their own repositories.
- **Release hygiene (X-7 / NV-068)**: CHANGELOG dated, README 1.9.2, `PUBLISHING.md` §4 names the edition switch;
  `desktop-ci.yml` runs the cross-engine test, `ssvc_compare.py` and the eval replay.

### Data and migration
- **Data version 6** — one step 5 → 6 of sub-steps (`js/migrate192/*.js`), each journalled and idempotent: reductions
  of 0.5 recorded and `reductionReview` listed, consultant candidates converted, frozen zeros recomputed (item 23),
  numeric text retyped, `anonTerms` and `threatJustifications` added, `[object Object]` repaired (item 18),
  `teaching.case` recorded and `assetReview` listed, then (review H2) placeholder vectors beside a stored score cleared
  (`js/migrate192/review.js`). New workspace fields: `reductionReview` (ASSESSMENT), `anonTerms` (ORGANIZATION),
  `threatJustifications` (ASSESSMENT), `assetReview` (CONTEXT), `threatWatch` (ASSESSMENT, review H3). t11 and t73 check the MediBec assessment is byte-identical and 84,305 / 41,023
  before and after.

### Tests and gates
- New suites t54–t75 (new assessment, approvals, candidates, QC-27…30, French of ws1, CVSS precedence, forecast rules,
  Excel and editions, anonymization, threat context, imports and publishing, untrusted AI text, helper hardening, Writer
  ×2, interface, FR numbers, FR terms, axe, workspaces and registers, launchers, review fixes), `test_engine_cross.py`,
  `test_publish_guard.py`; helper guard tests 19 → 37, then the review's additions. New gates: `ai_policy_check.py`, `writer_tree_hash.py --check`,
  `fr_terms_check.py`. Full set on the release: 75 browser suites (3,393 checks) and the Python tests, 0 failed (see `DECISIONS-1.9.2.md`).
- Harness: `CRG_PORT` derives URL, scratch folder and mock ports; `clickAndReopen()` for flows that end in a reload
  (the t35 flake); axe-core 4.14 vendored (MPL-2.0, `NOTICE.md`).

## 1.9.1 Beta — 4 November 2026

The next step always obvious, a level of detail for every reader, one Help, and four bugs found in author testing.
No change to the engine, the formulas, the plugin edition or the workspace data version (5): MediBec 84,305 / 41,023
and CanaRetail 27,526 / 16,049 are unchanged. Decisions taken during the build: `DECISIONS-1.9.1.md`.

### Added
- **Next-step card (Process).** The dark band lists the step's checks — ✓ done, → the first thing to do with its
  hint, ◻ the rest — and its first button, **Next: …**, opens the screen of that first unmet check, with its route
  argument (for example *Organization → Context documents*). In multi-user mode it names who is Responsible and
  Accountable, and says when the step is someone else's.
- **Opens on the Process page** while a step of the workspace remains (Minimal keeps the scenario register).
- **Level of detail: Minimal / Standard / Detailed** — *Settings → Language & detail* (the tab was *Language*) and
  the Process page header; per installation, or per signed-in person in multi-user mode. Minimal hides the
  introductions and explanatory hints but never a hint that changes what a value means (blank versus 0, the
  evidence tags, units); Detailed adds a "why this screen matters" line on every screen (English and French) and opens
  the tips and guidelines of the next step. The Virtual consultant's answers follow the level (same citations and
  markers at every level).
- **Set-up questions at first start** — an invitation on the Process page (never a blocking dialog): experience
  (sets the level) and thirteen module questions from the first-time setup guide; *Settings → Modules → Answer the
  set-up questions again*.
- **Settings → AI → Default providers**: where *Local model only* (and remote-only) features go.
- **One Help, in the top bar**: *Help on this screen*, *Step by step*, *User guide*, *Ask the help chatbot*, *About &
  versions*. The side menu has no Help section any more; the "?" beside each title stays.
- **Pinned header and footer**: the logo and name stay at the top of the menu and *© Marc-André Léger · ✓ Engine
  verified* at the bottom (it opens About & versions, which shows the totals); only the menu between them scrolls —
  full menu, rail and drawer.
- **First-time guides in the package**: `FIRST-INSTALL.md` (Document 1) and `FIRST-TIME-SETUP.md` (Document 2), EN/FR,
  with their PDFs; file names only where the reader acts on the file; every screen with both routes.
- **label_check** also checks that every menu path quoted in the first-time guides and the user guide exists in the
  menu (or in the Help menu).

### Fixed
- **B1 — "This workspace" AI settings did not save** (provider, *Treat as confidential*, *AI for this workspace*,
  *Anonymize before sending*), on Settings → AI and on the Virtual consultant screen: the settings object was replaced
  at every read. Security-relevant: a workspace could not be marked confidential.
- **B2 — Start the import did nothing** when started from Import from documents with no profile or crown-jewel step:
  the screen was not redrawn because the address did not change.
- **B3 — Local-only features ignored the configured local provider** and went to *Other local model*: they now go to
  the default chosen in Settings → AI, else to the first local provider whose connection test passed (Ollama, then
  LM Studio, then the other local model). The helper records passed tests; a page cannot change that record.
- **B4 — New workspaces showed the previous workspace's data until a restart.** Creating, opening, deleting or
  restoring a workspace, and starting a teaching case over, now save and reopen the application on the workspace
  then open (on the Process page, or after a creation on the screen the creation chose, with its extraction).
- A context document without a stored type no longer breaks the Documents tab.
- French interface: the Identity & access management tab "Segregation of duties" now reads « Séparation des tâches »;
  a deviation's state "Open" reads « Ouvert (non fermé) » instead of the verb « Ouvrir ».
- Documentation: links to the ontology repository use its new name `ITriskMgr/CyberRiskGuardian-Ontology`.

## 1.9.0 Beta (Beta 1.9.x) — 2 November 2026

One comprehensive release (decision record of 2 November 2026). The 1.8.2 build of 30 October 2026 was never released on
its own and is folded in (its notes follow below), as is the planned 1.8.3 security patch. Threat Intel plugin **1.7.0**
ships with it (root `CHANGELOG.md`). Workspaces move to **data version 5** (one step 3 → 4 made of sub-steps, and 4 → 5 for workspaces saved by a
pre-release build with the single identity, privilege & configuration record; journalled);
the MediBec self-check holds at **84,305 / 41,023** and CanaRetail at **27,526 / 16,049**.

### Security (group 0 — review of 2 November 2026, Part B)
- **Local helper authentication.** `serve.py` makes a random token at each start; the page reads it from `/api/session`
  (same origin only) and every `/api/*` call must carry it with `X-CRG`, a loopback `Host` naming the helper's port, and —
  when the browser sends them — an `Origin` of the helper itself and `Sec-Fetch-Site: same-origin`. Static files are refused
  for a foreign `Host` (DNS rebinding), directory listings are off, every answer carries `nosniff`, `X-Frame-Options: DENY`,
  `Referrer-Policy: no-referrer` and `frame-ancestors 'none'`. On Windows the port is bound exclusively.
- **Settings that start a program or write files.** The ontology command saved through the helper must be a Python
  interpreter (absolute path) with exactly one argument, an existing `…/pipeline/mcp/crgo_server.py`; checked when saved and
  again before the server starts. The shared registry folder may not be the home folder, a hidden, settings or system folder,
  the application, feeds or key folder, or a folder holding configuration files (`claude_desktop_config.json`, `.mcp.json`…).
- **API keys.** Out of `~/Downloads`: macOS login keychain (`security`, the key passed on stdin), elsewhere
  `~/.cyberriskguardian/crg-keys.json` created with mode 600 from the start (`os.open`) in a mode-700 folder; Windows shows a
  warning. An existing `crg-keys.json` in the feeds folder is moved once and deleted. Each key is bound to the hosts it was
  stored for (an AI provider's endpoint at the time, a feed's published domains): a changed endpoint or a custom source never
  receives it, redirects of a keyed request stay on its host, and Settings → AI says when a key must be stored again.
  A provider marked "this machine" must point to 127.0.0.1 or localhost.
- **Feed URLs** are checked on the parsed host (https anywhere, plain http only to this machine; no user name in the
  address; label-boundary domain match); a key is never placed in an address.
- **AI routing** checks the task instead of trusting it: it must be a known task, and the task named in the request must be
  the one in its prompt. The helper's policy now mirrors the page's (causal chain local by default).
- **Content-Security-Policy** `<meta>` on `index.html` and the help pages (scripts and connections from the application only,
  inline help scripts by SHA-256 hash, no objects, no framing); new gate `tools/csp_check.py`.
- **Workspace text never becomes markup.** Chart tips and field labels are built by `safeMarkup` (only `b`, `i`, `br`,
  `span class`); `el()` drops the `html` sink and any `javascript:`/`data:` address; `help/md.js` links only http(s),
  mailto and relative addresses (the printed compliance report included).
- **Update downloads are verified** against `<zip name>.sha256` published with the release (the convention from this release
  on); a mismatch deletes the download, a release without the file keeps it marked *unverified*; the address reached after
  redirects is checked too.
- **CSV exports** write a cell starting with `= + - @` as text (leading apostrophe); plain numbers are unchanged.
- `requirements.txt` pinned to exact versions; Dependabot for pip, npm and Actions.

### Fixed (review of 1.8.2, Part A)
- AV:L offer: after *Keep AV:N* the Process page offers *Reconsider: take the AV:L vectors* and QC-26 says so; the decision is
  journalled with the workspace's identifier, so a classroom copy or an imported file is offered again; a read-only
  (newer-release) workspace is never offered; a typed CVSS score other than the stale AV:N score is kept and recorded in the
  revision; Backup → Migration journal shows re-vector decisions (decision, person, scenarios, notes); French joiners and
  notes; one copy of the vector constants (`migrate.js`).
- Wording: the context pack asks for at least 20 candidates (typically 25–40); the Excel cover sheet, the guide and the README
  carry the standard markers; the plugin version in `marketplace.json` matches `plugin.json` (now checked by
  `tools/version_check.py`).

### Tests and CI (group 0)
- **One harness.** The browser suites, fixtures, canned AI answers and helpers are in `desktop/tests/` (the lane folder
  `tests-new/` is merged into it; suites numbered t01–t48 without collision), every path from environment variables
  with defaults relative to the repository (`lib.mjs`, `serve.sh`, `run_all.sh`); new `t32_security.mjs` and
  `test_helper_guard.py`. `.github/workflows/desktop-ci.yml` runs the gates (French 100 % now strict), the engine regression,
  the CRGO bridge tests against CRGO 0.11.0, the helper tests and every suite.
- `lib.mjs` is the only harness: the per-launch token (`apiHeaders()` for Node, `helper.js headers()` in the page), a
  first-open wait that settles and survives the migration reload, the module helpers; `serve.sh` gives the helper a scratch
  copy of `mock/` (`$CRG_TMP/mock`), so suites that rewrite `consultant.txt` and the helper's `_last.json` never touch
  the repository. t29 reads the running version from `js/version.js` instead of a literal.
- Suites: t01–t31 as before; t32 security; t33 SSVC; t34 AI forecasting; t35 CanaRetail and MediBec (French); t36–t43
  identity, privilege & configuration; t44–t47 Virtual consultant; t48 chapter-linked help; t49 Atlas design system; t50 CRGO 0.11.

### French terminology and chapter-linked help (group 2)
- **French follows the French book** (`docs/fr-terminology-1.9.md`): *appétence pour le risque* (not *appétit*),
  *joyaux de la couronne* (not *actifs essentiels*), *registre des éléments probants* (not *registre des preuves*) and
  *ratio de tolérance* in the catalogue (`js/i18n/fr.js`), the French guide and the Security Policy Writer's French text,
  with agreement, elision and pronoun fixes; the strings added by the SSVC, identity/privilege/configuration, consultant
  and teaching-case work follow the same terms. Native read-through pending.
- **Chapter-linked help — “Read more: Chapter N — section”** (FR *Pour en savoir plus : chapitre N — section*) under every
  screen title, on every Process step, in the Step by step window and in the printed checklist, from one table
  (`js/data/chapters.js`, rendered by `js/chapterhelp.js`) derived from the book appendix's chapter-by-chapter guide:
  section → chapter, English heading verbatim and French heading; screen or tab → section or `none`; step → section.
  Every screen and tab added in this release has its row (identity, privilege & configuration → Chapters 10 and 14;
  SSVC → Chapter 8; exploitation forecast → Chapter 8, mitigation optimizer and residual-risk path → Chapter 17; Virtual
  consultant → Chapter 18; Settings → Knowledge base → none). Only the reference line is shipped, no textbook text.
  `tools/anchor_check.py` checks that every screen and step has an entry and that every heading exists in `kb/book/`.
- Budget and KRI dashboard wording reworded to pass the label check (three point targets, not a band; automatic KRIs are
  measured counts and coverages).

### Virtual consultant, replacing the AI assistant (group 2)
- **The AI assistant becomes the Virtual consultant** (FR *Consultant virtuel*), in every edition. The label "AI
  assistant" is retired from the menu, the modules, the guides, help and the routing table; the in-app "analyst" task is
  folded into the consultant. The **"?" help chatbot is help-only**: its AI mode (and the *Let the chatbot use AI*
  setting and *Help chatbot* routing row) is gone; *Ask the Virtual consultant* under each answer hands the question over.
- **Reach.** A **Consultant** button in the top bar opens a slide-over panel on every screen (the screen stays visible;
  on a wide window it moves aside). **Tools → Virtual consultant** is the full view: Conversation, History, Parameter
  critique, Scenario generation, Decision log, and a link to the library.
- **Knowledge base, five sources, each cited its own way** (`js/consult.js`): the textbook v2.51b bundled as local text
  (`kb/book/`, built by `tools/build_book.py` from the Threat Intel plugin's references; the MCQ answer key, front
  matter and reference lists are left out) — *Chapter N — section*; CRGO through the live server when the helper runs
  it, otherwise the bundled snapshot — identifier and release; the workspace's context documents and records; the
  bundled catalogues and guides (ATT&CK, CWE, controls, framework packs, the user guide, the policy templates).
- **Settings → Knowledge base** (`js/kblib.js`, `js/panels/settings_kb.js`): an installation-level **library** of PDF,
  Word, Markdown and text files, extracted on this computer with the context-document reader, indexed once and available
  in every workspace, tagged by source. Adding a file requires the attestation *I hold a licence for this text; it stays
  on this computer.* Library text never goes into a backup (and a restore never writes it), a registry package or an
  export; answers quote it in short excerpts (240 characters). The Quality review's licensed-standards check (QC-13)
  extends to the library.
- **Retrieval** (`js/kbindex.js`): a chunker and a BM25 index per source, in the browser, offline and deterministic,
  at most three passages per source and eight per question. A workspace may switch to **hybrid** retrieval in
  Settings → AI — local & remote: lexical fused with a **local** embedding model (Ollama `/api/embeddings` or a local
  OpenAI-compatible `/embeddings`), configured for the installation and greyed out until it is. The helper's new
  `/api/embed` refuses any provider that is not on this machine ("Remote providers never embed") and any non-loopback
  endpoint; the vector index is dropped when the model changes and never backed up.
- **Context per question:** the screen and the object selected (an open scenario is the first passage), the
  organization summary and the risk picture; documents and records only as retrieved passages; the 400 kB cap holds.
- **Routing:** a new row **Virtual consultant**, on the local model by default (enforced by the helper too); the
  workspace provider when switched; confidential workspaces confirm each call; the payload preview and anonymizer as
  for every AI feature.
- **Answers:** paragraphs citing a passage the consultant was sent are shown under *From your sources*, everything else
  under *General knowledge, not from your sources* with the estimate marker; markers for passages never sent are
  removed; a risk figure the engine did not compute is removed (*[figure removed — not computed by the engine]*);
  links open a screen, a scenario or a textbook chapter; proposals go to Batch scenarios unreviewed — nothing is written.
- **History:** conversations are saved per workspace in the new field `consultant`, exportable as Markdown and citable
  as evidence (an E-number, typed External, classified as an assumption); AI decision-log entries as before.
- **Data version 4** (`js/migrate.js`): one step 3 → 4 made of sub-steps (`STEP4`); each declares its field, blank
  value, reset group and journal title, and KNOWN_FIELDS, the workspace factory, the shape repair and the reset groups
  read the list. The consultant record is its first sub-step (reset group: assessment). Numbers are never touched; the
  MediBec self-check (84,305 / 41,023) holds.
- Tests: t44 retrieval (with a mock local embedding endpoint, `mock_embed.py`), t45 library,
  t46 history and the 3 → 4 migration, t47 routing. `tools/cache_check.py` covers the new modules and `kb/book/`.

### Teaching examples: CanaRetail and MediBec in French (group 3)
- **CanaRetail — a second bundled teaching example**, in English and in French with the same numbers (`canaretail.js`,
  built by `examples/canaretail/source/build_canaretail.py` from the student version of the CanaRetail case v2.0c):
  organization profile, appetite 0.5 (risk neutral) with its rationale, eight crown jewels, a twelve-row evidence
  register, 40 candidates from the case's 50 prompts screened on the twelve criteria into ten families (watch list,
  evidence-collection plan), ten scenarios with full causal chains — the nine the case supplies for Module D and one
  original, an over-privileged integration service account (S10) — six-parameter quantification with rationale,
  evidence and confidence, CVSS v4.0 vectors (three by equivalency, every metric justified), ten measures (M1–M10 as
  I01–I10) with costs, twelve KRIs, the case's IT budget years 2026–2028 and a management summary. Reference totals
  **27,526 / 16,049** (engine/crg_calc.py and crg.js agree); two scenarios above, three approximately at and five below
  tolerance after treatment.
- **MediBec (français)** — the 30 MediBec scenarios, their documents and the screening of the 45 candidates in French as
  a separate bundled example (`medibec-fr.js`, built by `examples/medibec/source/build_medibec_fr.py` from `medibec.js`,
  `medibec-screening.js` and `examples/medibec/source/fr/*.tsv`). Only text is translated: every number, vector,
  identifier and enumeration is the English case's, so it reproduces **84,305 / 41,023**. Terminology of the French book
  (appétence pour le risque, joyaux de la couronne, registre des éléments probants) and the standard French markers.
- **Organization → Workspaces → Start from** offers the four bundled examples (MediBec and CanaRetail, English and French);
  choosing one sets the new type *Teaching example (bundled)*. The case a workspace was built from is recorded in
  `ws.teaching.case` (an existing field, NAMING reset group — no new workspace field, no data-version change); **Start
  over** rebuilds that case (a workspace without it is MediBec, as before).
- **Start-up self-check**: after MediBec, the French MediBec must give 84,305 / 41,023 and both CanaRetail workspaces
  27,526 / 16,049 (own guarded constant); the footer reads `engine verified · 84,305 / 41,023 · CanaRetail 27,526 / 16,049`.
- Evidence register: French type labels (exercice, externe, secteur…) are recognised like the English ones.
- Guides EN/FR (sections 4, 7.2.1 and 7.2.4); test `t35_canaretail.mjs`.

> **NOTE — native read-through required.** The French text of *CanaRetail (français)* and *MediBec (français)* is a
> draft translation by Claude (Opus 5.5). A native French read-through by the author is pending before the cases are
> used in class or published as reference material.

### Identity & access management and Configuration management modules (group 4)
- Two optional modules in Settings → Modules (Governance), each **off by default** and switched on or off on its own,
  every edition, each with its own menu after Cybersecurity management. Strategic posture assessments with local
  registers kept at **population level**; no connector, no workflow, no remediation; **no names, account identifiers or
  secrets** (personal-data and secret guards block e-mail/UPN, `DOMAIN\user`, SIDs, more than three IP addresses, keys
  and tokens). Blank counts stay unknown; stale rows are badged. Spec: desktop edition v1.3.
  - **Identity & access management (IAM/PAM)** (`iam`; French *Gestion des identités et des accès (GIA/GAP)*): account
    populations by type, privileged roles by tier 0–2, emergency (break-glass) accounts, access-review campaigns and
    segregation-of-duties rules. Tabs Overview, Accounts, Privileged roles, Emergency accounts, Access reviews,
    Segregation of duties, Findings & proposals, Import from a report.
  - **Configuration management** (`cm`; *Gestion de la configuration*): versioned baselines with configuration scopes,
    deviations by drift class with their exceptions (`shared.exceptions`; an expired one never counts) and
    configuration changes. Tabs Overview, Baselines, Deviations & exceptions, Configuration changes, Findings &
    proposals, Import from a report.
  - One shared core (`js/regcore.js`, `js/panels/regcore.js`): register catalogue, guards, validation, KRI threshold
    rule, finding → evidence → proposal → accept flow, report import, teaching-case loader.
- **Automatic KRIs**, grouped on the KRI dashboard under each module's name: IAM **CRG-17 to CRG-21** (identity
  ownership, privileged MFA, standing privilege, access-review completion, emergency use reviewed) and **CRG-23 identity
  data known coverage**; CM **CRG-22** baseline assignment, **CRG-24** expired exceptions and **CRG-25 configuration data
  known coverage** (CRGO's known configuration coverage). Numerator and denominator, *not applicable* for a zero
  denominator, **never green by excluding unknowns**; threshold overrides in `kriDefs` with Restore default; hidden when
  their module is off.
- **Deterministic finding rules** with a direction hint only: IAM IR-01 to IR-10, CM IR-11 to IR-15, and IR-16 (stale
  or conflicting row) in each for its own registers; finding identifiers are one IF-nn sequence across both modules.
  **Record as evidence** (next E-number, counted by the evidence register's citations), **Link scenario** (scenario
  unchanged), **Propose a parameter change** (Pb(ψ,A) or θ, the value typed by the analyst, ratio now → after from the
  verified engine). **Accept** is a separate act: parameter, the scenario's `ipc_basis` (each entry names its module),
  scenario revisions and revision log. Nothing is applied automatically. Corrective actions raised from a finding carry
  the kind `iam-finding` or `cm-finding`.
- Maturity reuse: a filter chip per module (IAM: PR.AA, pv1, pv3, ct2, ct3 and 11 statement-of-applicability keys; CM:
  PR.PS and 4 keys — 8.9, 8.32, PR.PS-01, CIS 4 — in Compliance → Frameworks & checklists); each module proposes only its
  own keys and fills **empty answers only**.
- **Import from a report**, read in memory only, only accepted counts and an import trace (file, SHA-256, bytes, rows)
  kept: IAM counts CSV/XLSX by offline rules and prose reports by AI (task `extract_s_iam`); CM by AI only (task
  `extract_s_cm`, configuration-scope and change counts). Local model by default, payload preview with token count and
  anonymizer, remote needs an explicit authorization tick, confidential workspaces confirm every call.
- Teaching cases (`js/data/iam-samples.js`, `js/data/cm-samples.js`; IAM loaded first): MediBec (EN/FR) gets evidence
  E13–E14 (IAM) and E15 (CM), four IAM findings and one CM finding, no proposal (84,305 / 41,023 unchanged); CanaRetail
  (EN/FR) one IAM finding with evidence E13 and one **pending** proposal on S10, and a compensated CM deviation
  (27,526 / 16,049 unchanged).
- Data version 3 → 4: the `iam` and `cm` entries of `STEP4` (js/migrate.js, group CONTEXT) run `migrateIam4` and
  `migrateCm4`: baselines named on assets promoted to versioned *legacy* baselines of `cm` (the asset gains only
  `baseline.ref`), drift assets get a deviation to classify, a live scope from Information assets, teaching-case seed per
  module; invariants throw. **Data version 4 → 5** (`splitIpc5`): a workspace saved by a pre-release 1.9.0 build with
  one `ipc` record has it split losslessly into `iam` and `cm` (rows, findings with their identifiers, import traces,
  windows, action kinds), `ipc` removed, journalled, the copy from before kept, no number changed; a pre-release build
  opens a split workspace read-only. An installation that had switched on the single module finds both switched on,
  and per-user menu rights set on it apply to both. `IAM.CRGO` and `CM.CRGO` cite the CRGO 0.11.0 terms.
- Process steps 1, 2, 9 and 19 gain tips and links from each module that is on; the Scenario editor shows each module's
  linked evidence read-only. Guides EN/FR sections 7.5.6 (IAM) and 7.5.7 (CM) (Quality review becomes 7.5.8), help on
  every tab, chapter help (IAM → chapter 10, CM → chapter 14), French 100 %.
- Tests t36–t43 `*_iam_cm_*` (fixtures `ws-1.8.2.json` and `ws-1.9.0-preSplit.json`, mocks `extract_s_iam.txt` and
  `extract_s_cm.txt`); t27 (MediBec evidence 15, next E16), t10 (module screens offline), t11, t30, t33 and t46 (data
  version 5) updated.

### CRGO 0.11 (group 5)
Built for the **CyberRiskGuardian Ontology 0.11.0** (tag `v0.11.0`): its new terms were approved by the CRGO author on
2026-11-02 and are cited as approved; the 39 CIS v8.1 values CRGO flags `REVIEW:` were accepted as delivered and stay
marked *unverified*. The contracts dss/v1, compliance/v1 and secops/v1 are unchanged (0.10.x keeps working; the 0.11
terms then stay absent). CRGO still computes no risk; MediBec 84,305 / 41,023 and CanaRetail 27,526 / 16,049 unchanged.
- **Identity & access management and Configuration management ↔ CRGO.** `IAM.CRGO` (`js/iam.js`) and `CM.CRGO`
  (`js/cm.js`) cite CRGO 0.11.0 terms (approved): the register populations, access-review campaign, segregation-of-duties
  rule and conflict, baseline version and deviation, configuration change record, identity, privilege and configuration
  findings, the drift classes and the indicator kinds (CRG-23, identity data known coverage, sits under the indicator value
  set until CRGO names a narrower value); misconfiguration, policy exception and register record keep existing approved terms.
  `tools/crgo_tbd_check.py --release --crgo <checkout>` refuses any placeholder and any identifier the checkout does not
  define (29 checked).
- **Offline snapshot rebuilt from CRGO 0.11.0** (`data/crgo-snapshot.json`, `data/crgo-assurance.json`,
  `tools/build_crgo.py`) from the tag `v0.11.0`: release 0.11.0 with status *approved* and its note; the six scenario
  patterns with their ATT&CK/CWE links, CIS v8.1 controls and safeguards with CRGO labels, OWASP identifiers, a governance status
  per legal instrument and the technology vocabulary. Legal conditions are listed once each (no longer once per triple).
- **Legal applicability** knows the 0.11 instruments — Critical Cyber Systems Protection Act (CCSPA; designated
  operators, never plainly applicable), ISO/IEC 27701:2025, ISO/IEC 42001:2023, OWASP Top 10:2025, Top 10 for LLM
  Applications 2025 and Top 10 for Agentic Applications 2026 (voluntary: at most *potentially applicable*) — and the
  profile gains **Technologies in use**; the browser port and the bridge evaluate CRGO 0.11's technology test and agree
  with CRGO's evaluator.
- **Scenario patterns** (`js/data/scenpatterns.js`): the six CRGO 0.11.0 patterns CRGO_0001389–0001394 (harvest now,
  decrypt later; crypto-agility failure; certificate expiry outage; agentic AI misuse; prompt injection in agent
  workflows; AI supply chain compromise). Batch scenarios has one archetype per pattern; rows, AI proposals (the
  scenario prompt lists the six and asks for `pattern`; anything else is dropped) and the register carry `scenPattern`;
  the scenario editor's Ontology card shows and sets it; the organisation graph writes *has scenario pattern*
  (CRGO_0001478) when the checkout defines it. EN/FR.
- **CIS Controls v8.1 safeguards** in the control catalogue (`js/data/controls.js`, `tools/build_controls.py --cis-only`):
  the 153 safeguards by identifier (CIS81:5.4 …) with CRGO 0.11.0's own paraphrased labels — **no CIS text** —,
  Implementation Groups, asset type and CSF function; the 39 values CRGO flags for review are marked *unverified*.
  Listed like SP 800-53 enhancements.
- **Frameworks and standards → Methods and standards** cites ISO/IEC 27701, ISO/IEC 42001, the three OWASP lists and the
  CCSPA (identifiers, CRGO short labels, publisher links; no text reproduced); the CIS entry names the v8.1 safeguards.
- **Ontology · CRGO → Connection** names the release's status (an approved-release banner for 0.11.0; a proposed
  release would get a warning) and lists the 0.11 additions; the Virtual consultant indexes the patterns, CIS safeguards
  and OWASP entries and cites them `(release 0.11.0, …)`.
- Guides EN/FR (3.5, legal applicability, troubleshooting), installation notes and `NOTICE.md` point to CRGO 0.11.0.
  Threat Intel plugin 1.7.0 pins 0.11.0 (root `CHANGELOG.md`).
- Tests: `t50_crgo_011.mjs` (snapshot, patterns end to end, CIS catalogue, applicability with technologies, Connection);
  t12 and t21 assert the detected release and `ontologyRelease` equal `CRGO_RELEASE` (default 0.11.0); t38 runs the
  release gate against the checkout; t44 accepts the release citation. CI checks CRGO
  out through one variable, `CRGO_REF` = `v0.11.0`.

### SSVC and AI forecasting (groups 5 and 6)
- **Vulnerabilities → SSVC decisions** (`js/ssvc.js`, `js/data/ssvc-tables.js`, `js/panels/ssvc.js`): a Stakeholder-Specific
  Vulnerability Categorization decision per registered vulnerability, beside EPSS and KEV. Tree per workspace: *Deployer —
  CISA SSVC* (default; Track · Track* · Attend · Act), *Deployer — CERT/CC* and *Supplier — CERT/CC* (Defer · Scheduled ·
  Out-of-Cycle · Immediate), tables copied row for row from the CERT/CC SSVC repository (commit `bf3213bc`; one cell
  not in a published CSV, Mission & Well-being minimal + material = medium, is verified against CISA's SSVC Guide and
  calculator). Exploitation is suggested from the evidence — KEV → active, a public PoC in
  the loaded feeds → public PoC, else none; an EPSS at or above the snapshot's rung-4 thresholds is shown as a high
  exploitation probability (EPSS), never as a public PoC — and an override needs a justification. One decision record per vulnerability (points, derived points, outcome, evidence, who, when,
  justification, history); SSVC column in the register, line in the CVE detail, CSV export. An SSVC outcome is a
  response priority: it is never converted into a likelihood and changes no parameter.
- **Forecasts → Exploitation (30 days)** (`js/aiforecast.js`, `js/panels/aiforecast.js`): per registered CVE, a published
  rule over the EPSS history of the dated `threat-context-YYYY-MM-DD.json` snapshots in the feeds folder (new helper
  endpoint `POST /api/epss/series`, local only), KEV, PoC and other feed reports, and exposure. Exposed CVEs that are in
  KEV, high or rising are flagged; the analyst raises **review items** (nothing else changes). Optional AI second opinion
  (routing row *exploit_forecast*, local by default) shown in its own column.
- **Forecasts → Mitigation optimizer**: extends the funding frontier — initiatives counted once, a scenario treated only when
  all its initiatives are funded; exact search for the portfolio that brings the most scenarios within tolerance under a
  Year-1 budget (greedy, and said so, beyond 20 candidate scenarios); compared with the frontier at the same budget. AI
  (routing row *mitigation_optimizer*, local by default) proposes cost and per-scenario effect corrections; *Compute “if
  accepted”* runs the engine on a copy; only ticked proposals are applied, after confirmation, and logged.
- **Forecasts → Residual-risk path**: residual risk month by month over 1–3 years for options A–D of the Budget screen and the
  optimizer's portfolio, phased in by start month, budget year and months to benefit, every residual through `CRG.calc`;
  seeded Monte Carlo bands (parameter ranges and delivery delays); risk avoided and risk avoided per $1,000.
- New workspace field **`ssvc`** (tree, decisions, review items): in `KNOWN_FIELDS`, the factory, the shape repair and the
  reset group *Context* through its `STEP4` entry in `js/migrate.js` (data version 4).
- Guides EN/FR 7.4.2.1, 7.10.5.1–7.10.5.3 and 8.3; French catalogue 100 %; new files in `sw.js`; suites
  `t33_ssvc.mjs` and `t34_forecast.mjs`. MediBec self-check unchanged (84,305 / 41,023).

### Bundled example threat snapshot rebuilt (backlog P3)
- `examples/threat-context/threat-context-example.json` is rebuilt from the CISA KEV catalogue **2026.10.30 (1,766
  entries)** and the FIRST EPSS table of **2 November 2026** (model v2026.06.15, 398,815 scores): **built 2026-11-02, valid
  until 2027-01-31** (the 90-day lifetime of `threat_snapshot.py`). It replaces the snapshot of 2026-10-03 (valid until
  2027-01-01). The repository's `examples/threat-context/threat-context-shipped.json` it derives from is regenerated by
  `threat_snapshot.py` from the same two files (EPSS pruned at 0.01: 148,379 scores).
- Same lossless prune: a score at or above the rung-1 ceiling (0.05), or a percentile at or above the rung-4 percentile
  (0.90), or a KEV listing — **40,134** scores ship, 8,905 of them kept by the percentile clause alone. All **148,380** CVEs
  of the source snapshot, and all 398,816 of the unpruned EPSS table and KEV, classify identically (rung, label and band)
  under the pruned table, with both `threat_snapshot.classify()` and the application's `threat.js`.
- With these scores `CVE-1999-0001` has a percentile of 0.919 and now reads rung 2 by the age guard instead of rung 1
  *pruned*; the acceptance step of the guides (EN/FR, step 9) uses `CVE-1999-0013` for the *pruned from this snapshot*
  answer. Guides EN/FR 7.4.4 and `NOTICE.md` give the new counts. No scenario number changes: MediBec 84,305 / 41,023,
  CanaRetail 27,526 / 16,049.

### Fixed (independent pre-release review of 2 November 2026)
- **M1 — a changed teaching case no longer blocks the 3 → 4 migration.** The identity and configuration samples are
  seeded leniently: a finding link or pending proposal naming a scenario the copy lacks (a student deleted or renumbered
  S27, S28 or S10) is left out and journalled in the migration log; the rest of the sample is added and the workspace opens
  writable. An explicit `applySample` stays strict. Test `t38` (MediBec without S27/S28, CanaRetail without S10).
- **M2 — accepting mitigation-optimizer effects leaves a revision trail.** Each accepted reduction writes a scenario
  revision (from → to, ratio before → after, cause with the AI log id, who) and one `revisionLog` line per reduction, and
  keeps the previous values for *Revert*. On a scenario whose reductions come from measures, a value that differs from
  their combination 1 − ∏(1 − r) is recorded as the scenario's **explicit override** (shown in the Scenario editor and as a
  pill in Risk mitigation); *Apply to all covered scenarios* leaves it in place, the row's *Apply* replaces it (journalled).
  The proposal table names the measures. Test `t34`.
- **L1 — a module indicator whose rows are all unknown is an information gap, not N/A.** CRG-17 to CRG-22 report *not
  applicable* only when at least one row has a known denominator value; when every denominator value is unknown they give
  *no data*, the unknown count and "Information gap — organizational validation required" (spec §5: never hide
  unknowns). Guides EN/FR 7.5.6 updated. Test `t39`.
- **L2 — one unusual legacy key no longer makes every key unreadable (macOS keychain).** The key goes to `security -i` as
  hexadecimal password data (`-X`), so spaces, quotes and backslashes need no quoting and are not refused. The move of the
  old `crg-keys.json` out of the feeds folder handles each key on its own: a key that cannot be stored is kept, with the
  others that failed, in `crg-keys.unmigrated.json` of the keys folder (mode 600), reported at start and in Settings → AI,
  and removed from there when entered again; the migration runs once per start, not on every key read. Helper tests with
  a mocked `security`.
- **L3 — helper task check tightened.** A `test` request is accepted only with the fixed connectivity prompt (the one
  `/api/ai/test` sends; no other system text, no web search); a feature missing from the helper's routing map is treated as
  **local**, never as the workspace provider. Every task the application sends keeps its routing. Helper tests.
- **L4 — EPSS no longer suggests "public PoC".** SSVC's Exploitation values describe evidence (public exploit code), not a
  score: a high EPSS now appears in the basis and the register as "high exploitation probability (EPSS)" and leaves the
  suggestion at *None* unless KEV or a PoC report says otherwise — in `js/ssvc.js` and in the plugin's `ssvc.py` alike.
  Guides EN/FR 7.4.2.1; tests `t33`, `test_ssvc.py`. The MWB minimal + material cell (medium) is verified against CISA's
  SSVC Guide and calculator.
- **L5 — CI supply chain.** `.github/workflows/desktop-ci.yml` pins `actions/checkout`, `actions/setup-python` and
  `actions/setup-node` to commit SHAs (v4.4.0, v5.6.0, v4.4.0; resolved with `git ls-remote` and checked to be commits),
  the tag kept as a comment for Dependabot. *Not done:* a `package-lock.json` for `desktop/tests` (Playwright) and for the
  root `docx` dependency — the npm cache had neither package offline, so no lock could be produced reliably; Playwright
  stays pinned to an exact version, and the workflow notes the switch to `npm ci` once a lock is committed.

## 1.8.2 Beta (Beta 1.8.x) — 30 October 2026

A wording and reference patch. `crg.js`, `cvss4.js`, `sample.js`, `medibec.js` and `threat.js` are unchanged; the self-check
still requires **84,305 / 41,023**; data version stays 3 (no migration).

### Added
- **Process → the AV:L offer for teaching cases** (`js/avl.js`): when the open workspace is the bundled example or a
  classroom case whose S2 and S8 still carry the AV:N vectors of releases before 1.8.0, a banner offers the current vectors.
  *Take the AV:L vectors* changes the two vectors (S2 = 9.3, S8 = 9.2), updates their CVSS rationale, removes a stale typed
  score and lets the engine recompute (an unchanged case reads 84,305 / 41,023); *Keep AV:N* leaves the case as it is.
  Either decision is journalled in the workspace's migration journal (kind *re-vector*, person, date, scenarios) and each
  scenario keeps a revision entry; the offer is shown once. A real organization's workspace is never offered or changed:
  a migration, or any automatic step, never changes its numbers. QC-26 now also covers classroom copies and points to the
  Process page.

### Changed
- Wording: candidate scenarios are "at least 20, typically 25 to 40" in the remaining guide passages and in the MediBec
  source document; the three remaining marker-style uses of the retired wording ("evidence gap — organizational input
  required", "lacune de preuve — renseignement organisationnel requis", and the Security Policy Writer's CRGO *Unknown*
  state) take the standard **Information gap — organizational validation required** / **Lacune d’information —
  validation organisationnelle requise**. The compliance term *evidence gap* / *lacune de preuve* (a determination
  without current evidence) is unchanged: it is not the marker.
- The textbook reference set shipped with the Threat Intel plugin (and its `.claude` copy) is v2.51b, the corrected
  v2.51: see the repository CHANGELOG, plugin 1.6.2.
- Guides EN/FR (7.1 Process, the 2 → 3 migration row) and INSTALL section 7 describe the offer.

### Not done in this patch
- The bundled example threat snapshot (`examples/threat-context/threat-context-example.json`, built 2026-10-03, valid until
  2027-01-01) is unchanged: its rebuild needs the current KEV catalogue and EPSS table, which were not reachable from the
  build environment. It follows as soon as the two files are available.

## 1.8.1 Beta (Beta 1.8.x) — 23 October 2026

Ontology update. `crg.js`, `cvss4.js`, `sample.js` and `threat.js` are unchanged; the self-check still requires
**84,305 / 41,023**; data version stays 3 (no migration).

### Changed
- **Offline ontology snapshot rebuilt from CRGO v0.10.1** (`data/crgo-snapshot.json`, `data/crgo-assurance.json`, with
  `tools/build_crgo.py`): MediBec S2 and S8 are scored AV:L in the scenario library (9.3 and 9.2), and the library's
  case-calibrated estimates that derive from them follow; computed values are labelled *risk indices*; the caveats use
  *Analytical estimate — validation required*. The Connection tab and the "snapshot" label name CRGO 0.10.1.
- Guides and installation notes point to CRGO v0.10.1 (`git clone --branch v0.10.1`, folder
  `CyberRiskGuardian-Ontology-0.10.1`). The compliance and security-operations contexts still need v0.10.0 or later.

## 1.8.0 Beta (Beta 1.8.x) — 23 October 2026

Aligns the application with the textbook *Introduction to Cybersecurity Governance for Business Technology
Management*, v2.51 (CyberRiskGuardian 1.8.0 decisions). **The self-check now requires 84,305 / 41,023**: MediBec S2 and
S8 use AV:L (the malicious document is delivered by e-mail but opened locally, FIRST CVSS v4.0 user guide), 9.3 and
9.2; no verdict changes. Data version **3** (migration step 2 → 3). `crg.js` gains input validation; the formulas are
unchanged.

### Added
- **Risk assessment → Evidence register** (`js/panels/evidence.js`): `assessment.EVIDENCE` viewed and edited — E-numbers,
  type (documented, exercise or simulation, SME input, external), what it supports, strength, classification, date,
  custodian; where each entry is cited; one entry proposed per context document; CSV export. Process step 1.
- **Risk assessment → Scenario screening** (`js/screening.js`, `js/panels/screening.js`; Settings → Modules): the twelve
  criteria of ch05 scored 1–5 with rationale, total /60 as a screening aid, the twelve mandatory escalation flags,
  selection confidence and disposition, the five generation strategies, families (a family takes its best member),
  the equal / impact-led / evidence-led / decision-led weighting schemes with *selected by judgment* and *explicit
  review* flags, the coverage matrix, the watch list with promotion triggers, the evidence-collection plan, the final
  portfolio with the six "why this scenario?" questions and *Create the scenario*; CSV export. The MediBec teaching case
  ships its screening (45 candidates, ten families; `medibec-screening.js`, from the selection workbook). Batch
  scenarios → **Add the ticked rows as screening candidates**.
- **CVSS by equivalency** for non-technical weaknesses (`js/equiv.js`): CVSS v4.0 → *By equivalency (non-technical
  weakness)* and Scenario editor → *How the score was obtained*: weakness type, the question of each Base metric and a
  one-line justification per metric; the score is labelled **limited applicability** and carries **Analytical estimate —
  validation required** in the editor and every export (Excel: *CVSS basis* column on Analyse, new *CVSS_Basis* sheet).
- **Risk assessment → Management summary** (`js/panels/summary.js`): decisions requested (from the assessment and typed),
  scenarios above / approximately at / below tolerance before and after treatment, portfolio and budget against the
  appetite-consistent target, top risks, markers, limitations and next steps; export as Markdown or printable page.
- **Update check** (opt-in, off by default; asked once at first start): the helper (`serve.py`, `GET /api/update/check`)
  asks the GitHub *latest release* API of ITriskMgr/CyberRiskGuardian_ThreatIntel at one fixed address, with no data
  sent; a banner *Version x.y.z is available* with the release notes and **Download** (the release ZIP saved in the feeds
  folder as a helper job, `POST /api/download {source: "update"}`); **Check now** and the setting under Help → About →
  Versions; no helper, no network, no release and GitHub rate limits are reported plainly. Nothing is installed.
  `js/updates.js`, `js/updateui.js`.
- Batch scenarios: four more cloud causal-chain patterns — identity federation abuse, outage of a critical SaaS supplier,
  key or secret exposed in infrastructure-as-code, tenant-isolation failure or cloud-provider compromise.
- Recommendations → management decision: a **Transfer** records the **share of loss covered** (0–1, informational, never a
  reduction) and its **approver**.
- Risk calculator: **pre-treatment ratio** beside the risk-to-tolerance ratio; **Record the sensitivity review** (Process
  step 15).
- Quality review: QC-19 standard markers, QC-20 valid inputs and a CVSS for every scenario, QC-21 stored CVSS score vs its
  vector, QC-22 equivalency justified, QC-23 no reference on a superseded catalogue, QC-24 flagged candidates reviewed and
  judgments explained, QC-25 transfers approved, QC-26 teaching case on the current MediBec vectors.
- Organization profile: **Materiality criteria** (Process step 4). `js/markers.js`: the three markers in one place, with
  detection of outdated wording. `tools/build_legacy_map.py`, `js/data/legacy-map.js`.
- `engine/crg_calc.py`: the same validation, `cvss_check`, `combine` (product rule) and `cost_effectiveness`.

### Changed
- **Process: the nineteen steps of the book** (ch06) in seven groups, then the management report and the quality review
  (*Report*). Step identifiers stay the keys of the RACI matrix; each new step inherits the rights its users had on the
  step it came from (`process.js INHERIT`). The menu badge reads *n/19*. Help, Step by step, guidelines, RACI templates and
  the guides follow the new numbering.
- **Input validation** (`crg.js`, decision 4): Pb(A), Pb(ψ,A), δe, δm, μ(E), rp, ri in [0, 1]; θ in (0, 1]; appetite strictly
  in (0, 1); δm ≥ δe; CVSS required, 0–10 — a blank CVSS field is *CVSS required*, never computed as 0 (calculator, editor,
  save-back). A stored score is recomputed from its vector and a disagreement flagged.
- **Markers:** *Information gap — organizational validation required* replaces *Evidence gap — organizational input
  required* (dss.js and the ontology screens); *Analytical estimate — validation required* in the Excel export and the AI
  prompts (em dash); a standalone Information-gap marker on the evidence register, the maturity questionnaire and the
  summary; French *Lacune d’information — validation organisationnelle requise*.
- **Control catalogues:** only ISO/IEC 27002:2022, NIST SP 800-53 Rev. 5, NIST CSF 2.0 and CIS Controls v8.1 ship; the legacy
  analyst list (ISO/IEC 27002:2013, NIST CSF 1.1, CIS v7.1) is removed. Migration 2 → 3 maps every legacy reference (ISO/IEC
  27002:2022 Annex B correspondence; NIST CSF 1.1 → 2.0 crosswalk; CIS v7.1 → v8.1 at control level), keeps the old
  identifier in a note and flags what has no correspondence for review (QC-23) — never drops it.
- **Terminology:** computed values are *risk indices* (CRG-03 *Total residual risk index — a risk index, not a KRI*);
  *risk-to-tolerance ratio*; μ(E) *organizational criticality (expected utility)*; *risk units removed per $1,000*;
  CVSS labelled *CVSS-B*.
- **Candidate guidance:** about 25 to 40 candidates for a portfolio of ten, never fewer than 20 (20 = the quick lab
  version); the AI proposer goes up to 40.
- **Budget wording:** best-practice point targets 12% / 7.8% / 4% at appetite 0.30 / 0.50 / 0.70, interpolated — the test
  is the gap to the target, not "within 4–12%".
- **Package aggregation** documented as the product rule 1 − ∏(1 − rᵢ) per lever (unchanged behaviour).
- **Editions and contacts:** Community Edition (method, Core plugin, textbook skill, MediBec, teaching package — CC BY-NC
  4.0), Educational edition (Educational Licence: installation, customization, the current desktop application, the
  Educator Edition), Professional editions (Commercial Licence); product site cyberriskguardian.ca and
  sales@cyberriskguardian.ca for licences.
- **Licence.** From this build, CyberRiskGuardian Desktop is proprietary software: free for students
  (personal learning) and non-profit organisations, with a 30-day evaluation for any organization; the
  Educational Licence for colleges, CEGEPs and universities; the Commercial Licence (Professional, Team,
  Enterprise, MSSP) for everyone else. Versions up to 1.7.0 remain under CC BY-NC 4.0.
- **Help → About → Licence** rewritten (EN/FR): who uses it free, which licence applies to everyone
  else, links to the four licence files and to the product site (cyberriskguardian.ca); the About header pill
  reads *Proprietary licence*; the navigation footer no longer names CC BY-NC 4.0.
- `LICENSE`, `NOTICE.md`, `INSTALL.md` and the user guides (section 10, EN/FR) follow the new licence.
- Security Policy Writer: the governance patterns cite the textbook's Chapter 21 (People, organizational design and
  accountability), v2.51 numbering.
- Settings → Network allowlist lists api.github.com, github.com and objects.githubusercontent.com (update check, only
  when switched on).

### Migration
- Data version 3. Legacy catalogue references mapped or flagged (journalled in the workspace and in
  `catalogueMigration`); outdated marker wordings modernized; empty `screening`, `mgmtSummary` and `catalogueMigration`
  records (KNOWN_FIELDS, reset groups ASSESSMENT and IDENTITY). The MediBec teaching case of an existing workspace
  receives its screening. Numbers are never changed by the migration: a stored MediBec case keeps its AV:N vectors and
  QC-26 says how to take the current case (Reset data → Start over).

### Licence
- `licences/` — the Commercial and Educational Licences in English and French (PDF).

### Not yet done
- Licence-key activation and the first-run licence dialog are designed (project doc
  claude/package/desktop-app-licence-page.md) but not built; the application does not check licences.

## 1.7.0 Beta (Beta 1.7.x) — 19 October 2026

Adds the **Security Policy Writer** (module version 0.1.0 beta) and the **Claude Dashboard** pack. `crg.js`,
`cvss4.js`, `sample.js` and `threat.js` are unchanged; the self-check still requires **84,491 / 41,104**; data
version stays 2 (no migration: the Writer keeps its records inside the ISP record of the workspace).

### Added
- **Governance → Security Policy Writer** (`js/writer.js`, `js/panels/writer.js`, `js/panels/writer_steps.js`;
  engine `crg_writer/` in the local helper, standard library only, served at `/api/writer/<operation>`).
  Eight steps: Start · Interview (Express or Standard) · Documents & facts · Legal applicability · Library ·
  Decisions · Generate drafts · Word export & re-import. **The Writer writes; ISP management manages**: it
  creates or refreshes ISP *drafts* — purpose, scope, a clause per section, a statement per requirement with
  its modality and CRGO control identifiers, policy families per topic — in English, French or both; frozen
  versions are never changed and edits made after generation are kept.
- **CRGO in the Writer**: candidate laws carry the CRGO evaluator's state (Compliance → Legal applicability) as
  evidence and need a named reviewer; the interview proposes values for the CRGO applicability profile;
  documents show the scenarios of the register and of the CRGO library their controls treat.
- **Start from documents**: facts proposed with their quote and page/paragraph locator from the context
  documents and the organization profile, conflicts between documents, passages that look like AI
  instructions set aside, **OCR** of scanned PDFs and images on the computer (Tesseract; Poppler for PDFs).
  Creating a workspace from documents offers **Also extract policy facts for the Security Policy Writer**.
- **Accept all suggestions** in the Writer's Decisions, for all documents or one: fills only unanswered
  decisions, records each as a default accepted by the person on the date, lists the decisions left open
  (legal review needed, or no suggestion).
- **Word (.docx)** and **Re-import from Word…** for every policy of ISP management (Policy editor and the
  Writer): native Word with document control, numbered statements, open decisions and traceability;
  re-import matches statements by hidden bookmarks or numbers, shows word-level changes and modality changes,
  and applies only accepted changes, to the draft.
- **KRI dashboard → Claude Dashboard**: **Download the dashboard pack (.zip)** — four datasets (KRIs now and over
  time, scenarios against tolerance, policies with acknowledgement coverage), a manifest and a page written
  to the Claude Dashboard contract. The plugin's new `crg-dashboard` skill (and `/crg-dashboard`) builds or
  refreshes the Claude Dashboard from it.
- AI features `writer_facts` and `writer_tailor` in Settings → AI — local & remote (preview first; facts kept
  only when their quote is found in the documents; rewording refused when it changes placeholders, numbers,
  modal verbs or length).
- Settings → Modules: **Security Policy Writer**; Users & RACI menu access; Help → About → Versions shows the
  Writer and its engine; `tools/version_check.py` checks that both agree.

## 1.6.1 Beta (Beta 1.6.x) — 13 October 2026

Ontology update. `crg.js`, `cvss4.js`, `sample.js` and `threat.js` are unchanged; the self-check still requires
**84,491 / 41,104**; data version stays 2 (no migration).

### Changed
- **Offline ontology snapshot rebuilt from CRGO v0.10.0** (`data/crgo-snapshot.json`, `data/crgo-assurance.json`,
  `tools/build_crgo.py`): 1,884 scenarios, 1,014 SP 800-53A controls with 2,787 objectives. Used when the
  ontology's MCP server cannot be reached; the scenario library itself is unchanged from 0.9.1.
- The Connection tab and the "snapshot" label now name the CRGO release (0.10.0) rather than the version of
  the identification export.
- **Ontology · CRGO** links to the ontology's documentation (https://w3id.org/crgo/), its interactive map and
  its source.

## 1.6.0 Beta (Beta 1.6.x) — 13 October 2026

**Beta 1.6.x.** The application is presented as a beta, version 1.6.0; screens, help and guides describe it as
it is, without the history of earlier releases (`tools/history_check.py`). `crg.js`, `cvss4.js`, `sample.js` and
`threat.js` are unchanged; the start-up self-check still requires **84,491 / 41,104**. Workspaces are migrated
to data version 2 on first start; nothing is recomputed.

### Added
- **A new side menu** (`js/menu.js`, `js/nav.js`): Start · Organization · Risk assessment · Threats &
  vulnerabilities · Governance · Compliance management · Audit management · Security operations · Risk
  Registry · Tools · Settings · Help. Collapsible sections and sub-menus for screens with tabs, a rail mode
  (« / ») and a drawer (☰) on narrow screens; screens switched off or hidden are left out, with any section
  left empty.
- **Help on every screen** (`js/helpdesc.js`): a one-line description under the title and a **?** with the
  rules of the screen and a link to its section of the user guide (`{#anchor}` headings, checked by
  `tools/anchor_check.py`).
- **Settings → Modules** for every feature (ISMS, ISP, cybersecurity management, shared registers, quality
  review, compliance, audit, SIEM, SOAR, Risk Registry, feeds, ontology, AI assistant, forecasts, budget);
  **menu access** per user and group covers the new screens; **Settings → Logs**: an access log and a data log
  (when, who, what, where — never contents, keys or PINs), with retention, CSV export and clearing.
- **ISP management**: policy library and families, structured editor (clauses, statements with identifier,
  modality, controls and training), versions frozen with a SHA-256 hash at approval, approver independent of
  the author, version comparison, applicability rules and assignments, acknowledgements of an exact version,
  training records, coverage of the versions in force, non-compliance.
- **Compliance management**: dashboard, sources and obligations (versions, interpretations — privileged ones
  withheld —, authorities, exemptions), programmes and framework adoption, qualified mappings, campaigns
  producing determinations backed by evidence (assessor ≠ owner, approver ≠ assessor, frozen on approval),
  regulatory calendar (event deadlines only from a confirmed incident), submissions with human approval,
  regulatory change with obligation versions, and the compliance posture in the report.
- **Audit management**: charter and methodology versions, audit universe, risk-weighted plan frozen on
  approval, engagements with a state machine, versioned procedure library, workpapers with independent
  review and sign-off, reproducible sampling, observations and findings, responses and independent
  follow-up, reports issued as hashed snapshots with addenda, quality and independence, traceability.
- **Shared registers** of evidence, corrective actions, exceptions and qualified mappings, used by every
  management module.
- **Security operations — SIEM** (local files only): telemetry sources and health, detection rules with
  Sigma import and lifecycle, detection tests, coverage validated only by an effective test, detection gaps,
  alerts triaged by crown jewel, indicators with source confidence and TLP 2.0, imports recorded with
  SHA-256 (`crg-siem-import/1`, Sigma, STIX 2.1, CSV; `docs/SIEM-SOAR-IMPORT-FORMAT.md`).
- **Security operations — SOAR**: cases and incident confirmation by a named person, incidents shared with
  cybersecurity management, versioned playbooks, approval gates and decisions, manually recorded actions
  checked against approvals (audit signals), dry-run simulations, lessons learned (`crg-soar-import/1`).
- **Scenarios from security operations** (`js/secops_seed.js`): Batch scenarios → *From security operations
  (SIEM & SOAR)* proposes seeds (detection gaps, untested coverage, degraded telemetry, alert clusters,
  confirmed incidents, cases, approval gaps, unsimulated playbooks, lessons) with their evidence and the
  parameters they may inform — never a value; *Include security-operations evidence* in AI proposals
  (TLP-filtered, no source confidence); the Scenario editor's read-only *Security-operations evidence* card.
- **Settings → Simulation data**: fictional SIEM/SOAR packs for teaching, validated against the case
  workspace, imported and removable; the bundled **MediBec** pack (three weeks of SOC activity, 40 alerts,
  ten exercises with expected findings); generation of a new pack with AI (`js/simgen.js`,
  `docs/SIMULATION-DATA-GUIDE.md`).
- **CRGO v0.10.0**: the organisation graph carries the policy, compliance, audit, SIEM and SOAR records in
  CRGO terms; Ontology · CRGO → Organisation link reads the **compliance/v1** and **secops/v1** contexts at an
  as-of date. The helper finds `CyberRiskGuardian-Ontology*` folders newest first.
- **Quality review**: QC-14 to QC-18 — no compliance from a mapping, acknowledgement or attestation; no
  incident inferred from an alert; no response action presented as authorised without a valid approval;
  TLP:RED and TLP:AMBER+STRICT kept out of reports and exports; source confidence never used as a
  probability.
- **Threat context**: the snapshot file (`threat-context-YYYY-MM-DD.json`) explained on the screen — *Use in
  this workspace* stores it in the workspace (no file), *Download* saves it to the download folder.

### Changed
- **Data version 2** (`js/migrate.js`): evidence moves to the shared evidence register and policy exceptions
  to the shared exception register, unchanged; policy statements get an identifier; empty compliance,
  audit, SIEM and SOAR records are added. The original is kept, as before.
- Information security management's exceptions are those of the shared exception register.
- User guide restructured to follow the menu, with an anchor for every screen and tab; README, INSTALL and
  NOTICE rewritten for the beta, with OCSF, STIX/TAXII, TLP 2.0 and Sigma referenced as formats only.

## 1.5.8 Beta — 12 October 2026

**Proof of concept.** `crg.js`, `cvss4.js`, `sample.js` and `threat.js` are unchanged; the start-up
self-check still requires **84,491 / 41,104**. Workspaces from earlier releases are migrated to data
version 1 on first start (see below); nothing is recomputed.

### Added
- **Data migrations, so entered data survives upgrades** (`js/migrate.js`).
  - Every workspace carries a data version (`dataVersion`), the release that last saved it
    (`appVersion`) and a migration journal (`migrationLog`); installation records and backup files
    carry one too.
  - At start-up, on workspace import and on restore, each workspace is brought to this release's data
    version on a copy, in ordered steps; the original is kept on this computer
    (Backup & restore → *Data versions and migrations* → *Download the copy from before the migration*).
  - A step that fails leaves the stored workspace untouched and opens it read-only, with the reason.
    A workspace written by a newer release is never converted backwards: it opens read-only and is never
    saved over; a newer workspace in a backup is not restored.
  - `KNOWN_FIELDS` lists every field of a workspace; a test fails when the factory gains a field without
    a migration step, so the next release cannot forget one.
  - Data version 1 (this release): the fields earlier releases created lazily are present from the start;
    imported incidents move to the incident register; policy exceptions take the CRGO exception model;
    the new governance, audit, management and ontology-link records are added.
- **CyberRiskGuardian Ontology 0.9.1** (`crgo_client.py`, `crgo_bridge.py`, `js/dss.js`).
  - The helper finds versioned clones (`CyberRiskGuardian-Ontology-0.9.1`), reports the release, and
    says when the dss/v1 contract cannot be used (CRGO older than 0.9.1).
  - **Ontology · CRGO → Organisation link**: the organisation base (a private `https://crg.invalid/…`
    by default; `https://w3id.org/crgo/` refused), the organisation graph built by CRGO's own bridge
    (`crg2rdf.py`, with `engine/crg_calc.py`) plus this application's records in CRGO terms, kept in a
    confidential folder outside any repository; the context of a scenario (`crgo_risk_context`); and
    write-back of estimated, tolerated, mitigated and residual risk, the ratio and the budget target as
    **proposals** (`crgo_submit_assessment`), with model version 1.5.8, the inputs and the SHA-256 of the
    exact input. Refusals are shown as CRGO returns them and nothing is retried.
  - Scenario editor: obligations by CRGO notation, obligations under other regimes, D3FEND
    countermeasures, KEV/EPSS exploitation evidence shown as evidence (never a likelihood), and the
    organisation context with the control evidence by line of defence.
  - The snapshot (`data/crgo-snapshot.json`) is rebuilt from CRGO v0.9.1: 1,884 scenarios, the 0.9
    detail of 1,818, the legal instruments and their 19 applicability conditions. New
    `data/crgo-assurance.json`: SP 800-53A objectives and methods, and the two illustrative work programmes.
- **Compliance audit and management**: *Legal applicability* (the organisation profile in CRGO terms,
  evaluated by CRGO's evaluator through the helper or by its port in the browser: applicable, not
  applicable, potentially applicable — qualified review —, unknown — evidence gap) and
  *Determinations* (compliance with a provision, with evidence or an explicit gap). The compliance report
  gains a legal-applicability table and the determinations, and cites the CRGO release.
- **Cybersecurity management** (module): control testing by assessor line and aspect, with operating
  effectiveness samples and conflicts between lines kept visible (CRGO CQ-GRCA-08); governing bodies,
  Three Lines roles and delegations of authority; decision records drafted by the application and decided
  only by a named person under a delegation valid on the decision date (CQ-06); the incident register with
  breach-reportability assessments (Loi 25 s. 3.5, GDPR Art. 33), timelines and lessons.
- **Audit management** (module): engagements with their procedures, results, samples and deviations; SP
  800-53A objectives and methods for every SP 800-53 control; the illustrative AUD-PAM-001 and
  AUD-VULN-001 programmes; findings from criterion to management response, corrective action, independent
  follow-up, closure and reopening; SOC reports with exceptions and CUECs; the evidence register with
  validity dates and stale-evidence flags.
- **Information security management** (module): scope, objectives, management reviews, where the parts
  stand, and policy exceptions — scoped, approved by a named person, compensated, expiring, never waiving a
  law; an expired exception a scenario counts on is flagged as no longer a mitigation.
- **Quality review**: thirteen checks run before a report or a write-back (write-backs are proposals,
  nothing approved without a person, supported ≠ compliant, EPSS ≠ likelihood, unknown applicability,
  conflicts, expired exceptions, laws not waived, organisation base, fictional data and priors, stale
  evidence, the engine baseline, licensed standards).
- Six new guidelines; the modules can be switched off in Settings → Modules.

### Changed
- *Compliance management* is now *Compliance audit and management*.
- Imported incidents are kept in the incident register (Cybersecurity management → Incidents) and still
  shown under Organization → Evidence.

### Verification
- Self-check **84,491 / 41,104**; the organisation graph built by CRGO's bridge reproduces it.
- New suites: data migrations on workspaces written by 1.5.4, 1.5.5, 1.5.6 and 1.5.7 builds and a
  1.3-era record (47) · CRGO dss/v1 acceptance against a real CRGO v0.9.1 server (24) · management modules
  (20); every earlier suite re-run.

## 1.5.7 Beta — 10 October 2026

**Proof of concept.** `crg.js`, `cvss4.js`, `sample.js` and `threat.js` are unchanged; the start-up
self-check still requires **84,491 / 41,104**. Workspaces from 1.1–1.5.6 open as they are.

### Added
- **The CyberRiskGuardian Ontology (CRGO), integrated** — Threats & vulnerabilities → **Ontology · CRGO**.
  - The application reaches the ontology through **its own MCP server** (`pipeline/mcp/crgo_server.py`,
    the server Claude uses): the helper starts it as a child process and speaks MCP over stdio with the
    standard library only (`crgo_client.py`). The command is taken from Settings, else from the
    `crgo-ontology` entry of the Claude desktop configuration, else from a `CyberRiskGuardian-Ontology`
    folder found near the application. Only the six read-only tools can be called, and only a script
    named `crgo_server.py` can be started.
  - Without the server, the application uses **`data/crgo-snapshot.json`**, the ontology's identification
    export (CRGO 0.6.0, 1,881 scenarios), queried in the browser by a port of the server's sweep:
    scoring, near-duplicate merging, per-theme representatives, commonly assessed risks and theme gaps.
    Every answer says whether the server or the snapshot gave it. `tools/build_crgo.py` rebuilds the
    snapshot from a CRGO checkout.
  - **Suggest scenarios** builds the profile from the workspace (sector, asset categories from the
    inventory, ATT&CK techniques from the register, keywords from the profile), lets you add themes, and
    sends the ticked suggestions to Batch scenarios marked *[CRGO]*, optionally with the ontology's
    calibration priors as starting values, each labelled *not organizational evidence*. Scenarios keep
    their ontology identifier, themes, asset categories, controls (ISO 27002:2022, CSF 2.0, SP 800-53)
    and Law 25 obligations.
  - **Explore**: one scenario, controls for a technique, scenarios a control addresses. **Connection**:
    where the server comes from, start or restart it, set the interpreter and script.
  - Scenario editor → **Ontology · CRGO** card: the scenario's ontology links, *Find similar ontology
    scenarios* (and *Link*), *Controls for its techniques*.
- **Risk Registry** — a new menu section: *Browse & search*, *Contribute risks*, *My contributions*,
  *Moderation*, *Publish & share* (moved here) and *Registry settings*.
  - Risks are shared as **risk cards** (`crg-riskcard/1`) in packages (`crg-registry/2`) through a shared
    folder — Drive, OneDrive or SharePoint synced on each computer — or the helper's outbox. Each
    installation reads the folder into its own catalogue; `crg-registry/1` packages are read too.
  - Cards are catalogued by **industry sector** (NAICS-aligned), **sub-sector**, **region** (country and
    province or state), **size band**, **regulatory regimes**, the ontology's **themes**, **asset
    categories**, **threat source types** and **impact dimensions**, **ATT&CK techniques**, **controls**,
    **maturity band**, **severity band**, **evidence level** and **validity**.
  - Sharing is for **privileged users** (an administrator, or RACI A on step 13). **Anonymization is on
    by default**; switching it off needs a second confirmation and marks the cards. Region stays at
    province level (or country), size as a band.
  - **Moderation** approves or rejects cards and publishes a **curated package**; readers can restrict
    themselves to moderated cards. **Withdraw** publishes a withdrawal that other installations apply.
  - Cards used in a workspace land in Batch scenarios marked *[Registry]*, every value at Low confidence
    with *re-estimate for this organization*.
- **Security policies (ISP)** — a module (Governance).
  - Sixteen templates, each a set of policy statements tied to ISO/IEC 27002:2022 and CSF 2.0 controls;
    *Draft it with AI…*; *Create the whole policy set as drafts*.
  - Life cycle **draft → in review → approved → published → retired**, with owner, approver, review
    interval, effective and next-review dates; approval needs A on step 13 or an administrator; a
    published policy is frozen and *Start a new version* archives it; full history.
  - **Non-compliance**: non-compliance, violations and exceptions (expiry date and risk acceptor
    required), severity, owner, corrective action, due date, overdue and expired flags, *Make it a risk*.
  - *Reviews & approvals*; register CSV; published policies as Markdown.
- **Compliance** is now a module with four tabs: *Frameworks & checklists* (as before), **Requirements**
  (your own, from a list, from the ontology's Law 25 and R-22.1 obligations, from published policy
  statements), **AI-assisted assessment** (rules offline from the SoA, safeguards, measures and
  policies, or AI that must answer *unknown* without evidence; side-by-side review; *how assessed*
  recorded) and **Reporting** (one view across frameworks, checklists, requirements and policies,
  snapshots over time, full report as Markdown or a printable page).
- **Settings → Modules**: switch Security policies and Compliance on or off; their data is kept.
- **Editable AI payloads.** Every AI preview shows the instructions and the request in two editable
  boxes; what is in them when you press Send is what is sent; *Restore the prepared payload*, *Apply the
  anonymizer*; the AI log records edits.
- **Creativity of AI answers** — Strict, Balanced, Exploratory, Creative — chosen in the preview or as
  the workspace default in Settings → AI — local & remote. Written into the payload; changes
  completeness, never provenance (proposals beyond the documents are ASSUMPTION, *Proposed —*). A
  matching temperature goes to local models only.
- **Import from documents, at any time** — a tab of its own in Organization and **Process step 4**
  (*Import other information from the documents*). Add documents, extract from the new ones only (the
  default), the profile, the crown jewels and the fourteen other targets in one run; each document
  records what was extracted from it; the import plan is the step's definition of done.

### Changed
- **Process has thirteen steps.** Steps 4 to 12 became 5 to 13; RACI rights for the new step are
  inherited from step 3 for existing users.
- **Starting a teaching case over** also empties steps 2 (context, appetite rationale, IT budget) and 3
  (crown jewels, information assets), so they show as *to do*; the instructor chooses the steps per case.
- *Publish & share* moved from General to the Risk Registry menu.
- **The user guide is rewritten as a guide to this release**, organized by menu, without release
  history, and is also available in French (`USER-GUIDE.fr.md`), which the guide window shows when the
  interface is in French.

### Fixed
- `tools/i18n_coverage.py` skipped any file named `ontology.js`, including a screen; it now skips only
  the knowledge-base module.
- **Every reset removed a workspace's AI settings and its imported incidents**, because neither field
  belonged to a reset group: a workspace marked *confidential* came back as one that sends to AI, and
  its AI log was lost. The AI settings now stay with the workspace whatever the scope; imported incidents
  go with the documents they came from.
- The French interface catalogue covers every 1.5.7 string (100 %).

### Verification
- `tools/cache_check.py` (new): every module and data file is in the offline cache.
- `tools/guide_parts.mjs` (new): the guide's step table and guidelines come from the application's data.
- Self-check **84,491 / 41,104**. `version_check`, `cache_check` (115 files), `label_check` (348 labels,
  0 missing), French catalogue 6,524 entries covering 6,258 / 6,258 interface strings.
- End-to-end suites: reset and teaching case (12) · payload and creativity (12) · import from documents
  (14) · ontology (17) · Risk Registry (16) · 54-route smoke and modules (57) · ISP and compliance (16) ·
  French interface and French guide window (32) · every workspace field in a reset group (5) · offline
  with the service worker (7).

## 1.5.6 Beta — 6 October 2026

**Proof of concept.** `crg.js`, `cvss4.js`, `sample.js` and `threat.js` are unchanged; the start-up
self-check still requires **84,491 / 41,104**. Workspaces from 1.1–1.5.5 open as they are.

### Added
- **A General section in the menu.** Organization, Information assets, Maturity & resilience,
  Publish & share and the new Reset data are together in one section, with two entries that leave the
  application and open in a window of their own: **Step by step** and **User guide**. Both are
  printable, both work offline, and both read what the application itself reads — the step-by-step
  window renders the same `STEPS` and guideline definitions the Process page uses, and the guide
  window renders the shipped `USER-GUIDE.md` — so neither can drift from the screens it describes.
  - Opening a guide beside the work is the point: the windows are real windows, not tabs, and a
    screen name in the step-by-step window opens that screen in the application window it came from.
  - The guidelines moved out of `js/panels/process.js` into `js/guidelines.js`, where they are data
    with no imports, so a page that is not the application can read them. `tools/label_check.py`
    checks them there now.

- **Reset data** (General → Reset data), which answers two different needs without confusing them.
  - **Start over** is for someone working a teaching case, and needs no administrator: resetting your
    own exercise is not an administrative act. It is offered only for a teaching case — the bundled
    MediBec example or any workspace whose type is a classroom business case — because only a
    teaching case has a starting point to go back to. The bundled example rebuilds from the case
    shipped with the application; a classroom case uses the baseline recorded when it was imported,
    or the one an instructor sets with *Set the current state as the starting point*. A real
    organization is told plainly why the button is not there.
  - **Reset or delete** is for an administrator and offers four depths, written as what each one
    *keeps*: reset the assessment and keep the organization · keep the context and drop the
    assessment · a clean slate with the same organization details · remove the organization
    completely. Before anything happens the screen lists what would go, counted from the workspace as
    it stands — “30 scenarios, 2 context documents, the maturity and resilience assessment”.
  - On top of any depth: *also clear* the safeguards inventory, the maturity assessment or the threat
    snapshot (all off by default, because they describe the organization rather than the assessment),
    and *keep* the example snapshot, framework catalogues and AI settings, and **keep the stored API
    keys — ticked by default**. Unticking the keys deletes them through the helper as part of the
    reset, and the result says how many went.
  - **Confirmation happens in a window of its own**, with what will be removed, what will be kept,
    and the word typed out — `RESET`, `DELETE`, `START OVER`, in the language of the interface. A
    one-line `confirm()` box is dismissed by reflex; this cannot be. In multi-user mode, if an
    administrator has a PIN, that PIN is required, so a class can decide that students do not reset
    unsupervised.
  - Deleting a whole workspace is unchanged and still lives on Organization → Workspaces, row by row
    with Open, Export and Delete; Reset data offers it for the workspace you are in and says what it
    means. Deleting the last workspace still brings the MediBec example back, so you are never left
    with none.
  - A reset is not a way back. The screen says so and points at Backup & restore → *Replace
    everything* for returning to a state you know was right.
  - Every reset is recorded in the workspace (`resetLog`), which survives even the deepest level: a
    workspace should not be able to hide that it was cleared.

- **Licence page** (About → Licence). What CC BY-NC 4.0 permits, and then the thing people actually
  need to know: who may use this without asking — students for their own coursework, personal use,
  non-profits and NGOs, your own research and teaching materials, and evaluation for up to 30 days —
  and whose situation needs a commercial licence: colleges and universities as institutions,
  government departments and agencies, Crown corporations and other public enterprises, businesses of
  any size including consultancies using it for client work, and anything embedded in a product or a
  paid service. With how to reach the author, and a note that a formal price list will follow because
  the project is still in development.

- **One list of every API key stored on this computer** (Settings → Feed sources & keys), each
  removable, including keys whose source or provider is no longer in the configuration and which had
  no screen at all before. The per-provider and per-source *Remove* buttons are unchanged.

- **The package ships with nobody else's folders.** Until 1.5.5 the author's own Google Drive feeds
  and registry folders, and his controls spreadsheet, were the built-in defaults, so every copy handed
  to anyone pointed at them. They now ship empty. Settings → Links & shared folders gained a **Your
  own folders** card that says what each one is for, which are still unset, and that none of them is
  required; an empty field shows the shape expected rather than someone else's address. Publish &
  share offers *Set a shared registry folder…* instead of an anchor with an empty address, and the
  scheduled-task prompt tells the task to **skip the upload and say so** rather than printing a
  sentence with no address in it. The public endpoints — KEV, EPSS, NVD, the ATT&CK Navigator, the
  repository — keep their defaults, because they are not personal.
  - The same applies to `feeds-dir.txt`: it is not in the distributed package, so a recipient gets
    `~/Downloads/CyberRiskGuardian-feeds` on their own machine. `INSTALL.md` section 5 explains how to
    move it, and warns about a `feeds-dir.txt` that came from someone else's computer.

- **`INSTALL.md`, in English and in French.** Installation on one page: what you need, unpacking,
  starting it on each system, why it must be served over `http://`, why the port matters, the engine
  check with the exact footer in both languages, installing it as a desktop application, upgrading
  from an earlier 1.5.x, **how to set up your own file locations** (the feeds folder, and the shared
  folders if you share), seven things that can go wrong, and a table of where your workspaces,
  catalogues, API keys and downloads actually live. Also as a print-ready PDF,
  `INSTALL-Windows-macOS-EN-FR.pdf`, with Windows and macOS side by side. The user guide and the
  README point at it.

### Changed
- **One version, everywhere.** The version lived in seven files and drifted: About announced 1.5.4
  while the helper, the offline cache and the package were 1.5.5. It now comes from `js/version.js`,
  every module imports it, and `tools/version_check.py` fails the build when `index.html`, `sw.js` or
  `serve.py` disagree. Version-bearing interface strings use one catalogue entry with `#` for the
  number instead of a new entry per release.
- **About has three pages** — About, Licence, Versions — and the Versions page carries the engine
  check and what this release added.
- Starting points travel with backups. A backup that includes document text now carries the baseline
  of each teaching case, so a restored classroom case is still resettable; a full replacement and a
  workspace deletion both take the baseline with them.

### Fixed
- **A teaching reset of the workspace you were in was written straight back over.** `select()` saves
  what is in memory before loading what you asked for, so restoring the open workspace put the stale
  copy back on top of the restored record — the reset appeared to work and nothing changed. The
  regression now has a test of its own.
- **The French coverage tool read version numbers differently from the application.** It normalised
  `1.5.6` as two numbers where the runtime reads one, so catalogue entries that work on screen were
  reported missing. It now uses the runtime's own rule.
- **The translation gate did not see the new windows.** `tools/i18n_coverage.py` read `index.html`
  and the modules only; it now also reads the pages in `help/`, markup and inline script, so a window
  cannot ship untranslated. Labels built by gluing a value onto a sentence (`'Done when: ' + text`)
  were split into separate nodes, which is what makes them translatable at all.
- French is complete again: 5,360 catalogue entries, 5,195 / 5,195 interface strings.

## 1.5.5 Beta — 6 October 2026

**Proof of concept.** `crg.js`, `cvss4.js`, `sample.js` and `threat.js` are unchanged; the start-up
self-check still requires **84,491 / 41,104**. Workspaces from 1.1–1.5.4 open as they are.

### Added
- **Many AI providers, online or inside the organization.** A provider is now a row in a registry
  rather than a branch in the code, so three wire protocols cover the lot: Anthropic messages, the
  OpenAI-compatible `/chat/completions` that most of the industry now speaks, and Azure OpenAI's
  deployment URLs. Shipped: **Claude API**, **OpenAI**, **Google Gemini** (through Google's own
  OpenAI-compatible endpoint, so there is one protocol to maintain instead of two), **Azure OpenAI**,
  **GitHub Models**, **Ollama**, **LM Studio** and **any other local OpenAI-compatible server**
  (oMLX, llama.cpp, vLLM). *Add a provider of your own* takes an id, a name, an endpoint, a protocol
  and whether it stays on this machine — enough for an internal gateway without waiting for a release.
  - **GitHub Models, not "Copilot".** Copilot the IDE assistant has no general API a third-party
    application may call, so a box labelled Copilot would be a box that cannot work. The provider is
    GitHub's model-inference API with a GitHub token, and the screen says so.
  - **The endpoint, the model and the key are always editable, for every provider.** A published path
    or a model name can change after a release, and a provider must not become unusable because this
    build guessed wrong. *List models* asks the endpoint and is a convenience: when a provider offers
    no list, the screen says so and the name can simply be typed.
  - Azure asks for the three things Azure requires — resource endpoint, deployment name and
    `api-version` — because those are the analyst's, not ours to guess.
  - One provider card each, grouped into **off this machine** and **on this machine**, with the key
    stored by the helper (`crg-keys.json`, mode 600), a connection test of a few tokens and no
    workspace data, and a link to where each provider issues keys.

- **AI drafts the causal chain, you accept it field by field** (Scenario editor → Causal chain →
  *Draft it with AI…*). Guideline 4 is the laborious part of the methodology — a statement plus eight
  structured fields, for every scenario — and this drafts them from whatever the scenario already
  holds. Deliberately **one scenario at a time**: a chain is an argument about a specific
  organization, and a batch of eight would get the review a batch gets rather than the review an
  argument needs.
  - The payload is previewed, byte for byte, like every other AI action, and the request carries the
    fields already filled with an instruction **not to contradict them** — so running it on a
    half-written scenario completes it instead of rewriting your work.
  - The review shows every proposed field beside what the scenario holds now. **Empty fields are
    ticked for you; a field that would replace existing text is left unticked and says so**, with the
    current value shown. Each draft is editable in place before it is applied, consequences are
    offered per category, and new ATT&CK techniques are offered separately.
  - Nothing is written until *Apply the ticked fields*, and what you accept is recorded in the
    revision log, naming the fields taken.
  - It has its own row in the routing policy, **defaulting to the local model** because it carries
    scenario text, and it refuses to run without a scenario open.
- **Guideline 3 now says what ten means.** "Ten most material" gains: *ten is the recommended
  starting number, not a ceiling — carry more as cybersecurity maturity grows and the organization can
  keep more scenarios current.* Process step 5 and Batch scenarios both show the number derived from
  the maturity actually measured, with its reason, instead of repeating a generic ten; before any
  assessment they say so and still give the methodology's starting point.

- **Process step 4 can be completed, including with no network at all.** It was the only step that
  was *structurally* unreachable, for four separate reasons, all now fixed.
  - **The example snapshot the guide has named since 1.5.1 now ships.**
    `examples/threat-context/threat-context-example.json` — about 1.5 MB — with a *Load the bundled
    example* button beside the file picker. It is built from the project's own
    `threat-context-shipped.json`, generated by `threat_snapshot.py`, and carries the **full CISA KEV
    catalogue of its build date (1,733 entries), 38,533 EPSS scores, the Threat Evidence Ladder, the
    thresholds and the constraints**.
    That is enough to place CVEs on the ladder, run the exposure join and finish step 4 on a machine
    behind an egress allowlist, where every previous route — the download helper, a KEV plus an EPSS
    file fetched by hand, `threat_snapshot.py` — needed the internet.
  - **A pruned EPSS table is bundled, by an explicit decision of the author**, which
    `examples/threat-context/README.md` reserves to him and `NOTICE.md` now records: earlier releases
    fetched every score at run time. 38,533 of the snapshot's 147,271 scores ship.
  - **The prune is lossless for classification, and that is checked rather than claimed.** The rule is
    *keep a score at or above the ladder's own rung-1 ceiling (0.05), or a score whose percentile
    reaches the rung-4 percentile (0.90), or any CVE listed in KEV.* The middle clause matters: **7,585
    CVEs score below 0.05 yet carry a percentile above 0.90**, and a naive prune at 0.05 would have
    demoted every one of them from rung 4 to rung 1. Everything dropped would have been rung 1 by its
    score, and an absent CVE reads rung 1 with the honest reason *"EPSS below 0.05 (pruned from this
    snapshot)"*. All **147,274** CVEs classify identically under the pruned and unpruned tables, and
    the test that proves it runs in the suite.
  - **It announces itself.** The snapshot carries an `example` block, and the screen states on every
    visit that this is an example and not current threat intelligence, with its build date and where
    it came from. It cannot be mistaken for a download.
  - **A step now shows which half is missing.** Step 4 needs a snapshot **and** one entry in the
    vulnerability register; before this it showed the same opaque *To do* whether you had neither or
    one of the two, and its tips mentioned only the snapshot. Steps with several requirements now list
    them as named parts, each ticked or not, each with its hint and a button to the screen that fixes
    it — step 4, and also steps 1 and 7, which sat at *partial* with no explanation.
  - **A weakness needs no CVE.** The register half asks for an entry, not for confirmed exposure, and
    an organization with no scanner output still knows things. Vulnerabilities → *Add a weakness
    without a CVE* records one as `W-001`. Confirmed exposure remains required before any score
    moves — that is the C4 gate, and it is unchanged.

- **Maturity & resilience** (new screen) — two instruments, deliberately kept apart because they
  answer different questions.
  - **Maturity** is scored against **NIST CSF 2.0**: six functions and the 22 categories underneath
    them, *read from the bundled publisher content* rather than typed from memory, so importing a
    newer edition in Frameworks & standards changes the list instead of contradicting it. Each
    category takes a level 0–5 against a target, with evidence, and rolls up by function. An
    **unscored category is left out of the average, never counted as zero**, so a partial assessment
    stays honest. Where the inventory of existing safeguards points at a CSF category, a level can be
    proposed — and a proposal **never exceeds 3**, because an inventory can show that something is
    being done but not whether it is defined, managed or improving.
  - **Resilience** is answered as **eighteen questions**, three for each of the six capabilities
    θ(ψ,A) is defined as. They ask what the organization can *demonstrate* rather than what it owns —
    "we have backups" is not an answer to whether it can recover. **Unknown is a real answer**,
    recorded as an information gap and excluded from the score rather than counted as a zero nobody
    verified. Each capability shows what the inventory holds beside it, and warns when a capability is
    answered well with nothing recorded to support it.
  - **Two readings, named rather than averaged.** The questionnaire records what people say the
    organization can do; the inventory records what is written down as in force. Both propose a θ, and
    the screen shows the gap with a verdict: *they agree*, *the questionnaire is more optimistic*
    (somebody believes in a capability nothing recorded supports) or *the inventory is more optimistic*
    (controls are recorded that the people answering do not credit). Averaging them would hide the one
    thing worth knowing. The **lower** reading is offered by default, because resilience claimed
    without evidence is the more expensive mistake — and it is offered, not applied: putting a θ on a
    scenario writes the rationale and a revision-log entry.
  - **Dated history** with a trend of both instruments on one axis, the change since the previous
    assessment, and how much was actually assessed each time. Recording twice in a day replaces the
    entry rather than adding a second.
  - **How many scenarios to carry** now comes from the measured level instead of a generic ten: ≥ 0 →
    10, ≥ 2 → 15, ≥ 3 → 20, ≥ 3.5 → 30, each with its reason stated. Below 2 the constraint is not
    analysis but the capacity to act on it.
- **Two computed KRIs**: *CSF 2.0 maturity against target* (CRG-15) and *resilience capabilities
  covered by a safeguard in force* (CRG-16), both null until assessed — an unassessed organization is
  not a zero. Both read through the models, so there is one definition of each rather than a second
  copy in the KRI module.

- **Existing safeguards** (new screen) — the inventory of what already protects the organization:
  **technical measures, business processes, internal controls, awareness programmes, policies and
  roles, physical and environmental measures, contractual and insurance measures, and personnel
  measures**. Per entry: an accountable owner, the state (in place, partly in place, planned,
  retired), the scope *and what it does not cover*, the assets and scenarios it covers, the framework
  controls it implements, the annual cost of keeping it running, what it depends on, and when it was
  last tested, audited or reviewed with the result. A test older than twelve months is reported as
  stale, and an entry never tested is reported as an assumption, because that is what it is.
  - **This is not the mitigation plan, and that distinction is the point.** Risk mitigation answers
    "what should we add, what would it cost, what would it buy us"; this register answers "what
    protects us today, who owns it, and when was it last shown to work". Conflating them gives a
    treatment portfolio padded with things already in place and a resilience estimate with nothing
    behind it.
  - **θ can now be argued instead of guessed.** Each safeguard is scored 0–3 against the six
    capabilities θ(ψ,A) is *defined* as in the methodology — prevent, detect, contain, respond,
    recover, maintain critical operations. The Resilience coverage tab shows where the resilience
    comes from and **proposes** a θ, for the whole inventory or for one scenario, with the rationale
    written for you. It proposes and never applies: you put it on a scenario yourself, and the
    Scenario editor records the change in the revision log. A capability takes its **strongest**
    contributor, never the sum — three partial backups are not a recovery capability — a *planned*
    safeguard contributes nothing, and a partly-implemented one contributes less than a fully
    operating one.
  - **The budget baseline comes from evidence.** The annual run cost of what is in force is offered as
    the baseline in Budget, with a note that staff and overheads the inventory does not carry still
    have to be added. Offered, never applied.
- **Bringing existing controls over.** A tab lists the measures in the mitigation plan that are marked
  implemented and missing from the inventory, says why each one is there, and moves the ticked ones.
  Nothing moves on its own, and the measure is left in the plan — an implemented measure contributes
  nothing to a recommendation, so leaving it is harmless.

- **Varied batch candidates.** Ticking eight threat patterns and ten assets produced twenty
  candidates drawn from **three** patterns — "credential phishing × asset 1, credential phishing ×
  asset 2…" — because the pattern prior is identical for every asset, crown jewels all weigh exactly
  1.0, and the ranked list was therefore one column of the grid. Candidates are now **spread** across
  the patterns, assets and threat sources that were ticked, still preferring the more likely
  combinations: each pick makes its own pattern and asset less attractive for the next, so the set
  walks across the grid instead of down one column. On the MediBec case the same selection now gives
  **18 distinct patterns in 20 candidates instead of 3**, with the counts tracking the pattern
  likelihoods (5 / 4 / 3 / 2 / 2 / 2 / 1 / 1 across eight patterns) rather than being an equal quota —
  variety is a preference, not a rule, and a pattern genuinely more likely still earns more slots.
  The screen states what the set covers before you generate it. *Vary the patterns and assets* can be
  unticked to get the strict ranking back.
- **A seed, not a coin toss.** The spread is seeded, the seed is shown, and it is kept with the
  workspace, so the same seed reproduces the same candidates exactly and a set cited in a report can
  be re-derived. *Reshuffle* draws a new seed as a deliberate act — the same discipline Forecasts uses
  for its Monte Carlo runs. The jitter is derived from each combination's own identity rather than
  from a sequence of draws, so ticking the patterns in a different order gives the same answer.

### Changed
- **"Import from the documents" now sends existing controls to the inventory, not to the treatment
  plan.** They used to arrive as measures marked implemented with zero reductions, which is how the
  two registers came to be confused. A control whose stated maturity is below 3 is recorded as *partly
  in place* rather than claimed as fully operating, its resilience contribution is seeded from its
  stated function and marked for review, and its note says what still needs checking — the documents
  say a control exists, they rarely say it covers everything.
- **"Remote" now means every provider that is not on this machine, not the Claude API alone.** The
  master switch, the per-feature routes and the helper's own check all read the provider's `local`
  flag, so a provider added to the registry — or by the analyst — is covered the day it appears
  rather than the day someone remembers to extend a comparison. The refusal messages name the
  provider they are protecting you from.
- No page compares a provider id with `claude` or `local` any more: `js/ai.js` answers
  `isLocal`, `where`, `host` and `kindOf`, and the destination shown on every screen is derived from
  the endpoint actually configured. A custom provider therefore gets honest labels for free.
- A workspace naming a provider this installation no longer offers (a custom one was removed, a
  backup came from another machine) falls back to an available provider instead of failing every call
  with "unknown provider".
- Web search stays a Claude-API capability and is now refused by name on other providers, rather than
  being silently dropped.
- `tools/i18n_coverage.py` no longer counts a loose `{0}` pattern as a translation when the text it
  swallowed is itself English prose.

### Fixed
- **The user guide and the acceptance test pointed at a file the package did not contain.** Since
  1.5.1 both named `examples/threat-context/threat-context-shipped.json`; there was no `examples/`
  folder in the desktop package at all. The guide now distinguishes the bundled example from your own
  full snapshot and states what each one can and cannot tell you, and acceptance-test step 4 expects
  what the bundled example actually produces.
- **A stored object that was replaced on every read.** `state()` for the maturity assessment was
  written as `ws.maturity = Object.assign({defaults}, ws.maturity)`, which hands back a *new* object
  each call — so a reference taken a moment earlier wrote to a discarded copy. It silently lost every
  recorded assessment, because `record()` captured the object and then called two helpers that
  replaced it. It now creates once and fills in place, and a test asserts that two calls return the
  same object.
- **A button that did nothing.** `fromMeasure` built an inventory entry from a measure and returned
  it without storing it, so *Bring the ticked ones into the inventory* silently did nothing. The unit
  test had checked the mapping of the returned object and never that the inventory grew, which is
  exactly the gap that let it through; there is now an `adoptMeasure` that stores, and a test that
  the list grows and the ids keep incrementing.
- **A tab label stopped being translated when its count was zero.** `Bring controls over{0}` with an
  empty placeholder matches no catalogue entry, so the label fell back to English. It is now two
  plain strings rather than one template with an empty hole.
- **French coverage was reported as 100% while screens showed half-translated text.** `"Add {0}"`
  matched `"Add a provider of your own"`, so the catalogue looked complete and the screen read
  *"Ajouter a provider of your own"*. With the stricter check, **eight strings shipped in 1.5.4 were
  being rendered this way** — in Users and rights, Import from the documents, the AI assistant, the
  Process page and Documents & files — and all eight are now translated.

### Verified for this release
- Self-check 84,491 / 41,104; all **28** routes render with no console error.
- 31 unit tests on the candidate spread, starting with a **reproduction of the defect**: the released
  ranking puts 20 candidates into 2 patterns with one of them taking half the list. Then: every
  pattern and every asset represented; the count per pattern never rising as its prior falls; a
  pattern 50× more likely keeping every slot while distinct assets remain, and the weaker one taking
  the rest once they run out; the same seed reproducing a set exactly and a different seed not; the
  answer independent of the order the patterns were ticked in; threat sources spread as well as
  patterns and assets; a zero penalty reproducing the old rank-only behaviour; and the empty, single
  and over-large cases.
- 13 interface checks on Batch scenarios, and a side-by-side run on the MediBec case: 3 distinct
  patterns in the 20 candidates before, 18 after, with no pattern taking more than 2 slots. The seed
  survives a reload.
- 56 unit tests on the safeguards inventory: planned and retired safeguards contributing nothing; a
  partly-implemented one contributing less; a capability taking its strongest contributor so that
  three partial backups do not become a recovery capability; θ floored at 0.10 for an empty inventory
  and capped at 0.90 for a complete one, never 0 and never 1; θ for one scenario narrower than for the
  whole inventory; the run cost counting only what is in force; a test two years old reported as
  stale and an unreadable date treated as untested; and the mapping of a measure brought over,
  including a measure already in the inventory not being offered twice.
- 21 interface checks on the new screen, including that the θ button is disabled until a scenario is
  chosen, that the screen says in words that it proposes rather than changes, and that a control
  brought over lands in the inventory while the measure stays in the plan.
- 62 unit tests on maturity and resilience: the 22 CSF 2.0 categories and their titles read from the
  bundle rather than hard-coded; one category scored giving that category's mean and not a mean over
  22; gaps ordered worst-first; an *unknown* answer counted and excluded while an answered *no* scores
  zero; a θ proposed from the questionnaire alone staying inside the band; each of the three verdicts
  when the two readings disagree, in both directions; the scenario anchors never falling as maturity
  rises; a proposal from the inventory capped at 3 and a single untested safeguard proposing only 1;
  and a history that replaces same-day entries and stays in date order.
- 34 interface checks on the new screen, and 4 on the two new KRIs, including that both read null for
  an unassessed organization and that the comparison tab offers no way to record (it only reads).
- 24 interface checks on the causal-chain draft and the scenario-count guidance, end to end against a
  mock model: the preview appearing before anything is sent and carrying "Do not contradict"; the
  review ticking 7 of 38 boxes because only seven fields were empty; applying filling the empty
  fields while **leaving the populated statement untouched**; the revision log naming the fields
  accepted; and step 5 reading "about 30 for this organization — measured maturity 3.6 of 5" once the
  maturity was scored, and the starting number before it.
- The build-time label check now verifies **189** quoted labels against the application (up from 183),
  including the new ones the guidelines name.
- 22 unit tests on the bundled example snapshot and the ladder against it: the example declaring
  itself an example, KEV complete at 1,733 entries, the pruned EPSS table and its stated rule,
  `epss_pruned_below` matching the prune, the two KEV CVEs reaching rung 4 (one citing ransomware
  use), `CVE-1999-0016` reaching rung 2 **with the age-guard sentence** despite an EPSS of 0.957, and
  `CVE-1999-0001` reading rung 1 *"EPSS below 0.05 (pruned from this snapshot)"* — the four answers the
  user guide has documented since 1.5.1. Plus the equivalence test over all 147,274 CVEs, and the C4
  exposure gate still refusing without confirmation.
- 24 interface checks on step 4, start to finish on a clean workspace: the step naming both halves
  with a button for each, the offline banner, the example loading in one click and announcing itself,
  the ladder classifying with no network, a weakness with no CVE landing as `W-001`, and the step
  then reading **Done** both on screen and in the model.
- The helper against mock endpoints for all three protocols: the OpenAI-compatible path, the Anthropic
  path, and Azure refusing in turn until its endpoint, deployment, `api-version` and key are all
  present. A provider that rejects `max_tokens` and asks for `max_completion_tokens` is retried once
  on that one complaint.
- A custom provider added through the configuration reaches the model list, the completion and the
  connection test; a malformed id and an id that would shadow a shipped provider are both ignored
  rather than accepted.
- The routing policy, generalized: a remote provider refused for a local-only feature and named in the
  refusal; the master switch blocking every remote provider including a custom one while the local
  ones keep working; web search refused on a provider that cannot run it.
- 17 interface checks: every shipped provider has a card, the workspace list offers all of them, the
  groups are separated, Azure asks for its `api-version`, and the model field is typeable.
- French: **4,882 / 4,882** interface strings at the close of the release, checked on every new screen
  with no English fragment left on any of them.
- Offline: with the network cut, the service worker (`crg-desktop-1.5.5`, 96 files) serves the app, the
  self-check still reads 84,491 / 41,104, all 28 screens remain reachable, **and the bundled example
  snapshot loads** — 1,733 KEV entries and 38,533 EPSS scores, with no network at all.
- Static gates at the close: 76 modules parse, 189 quoted labels found in the application, French at
  100%, helper 1.5.5, cache `crg-desktop-1.5.5`, and no API key anywhere in the build.
- Every suite re-run together on the packaged build: 31 variety · 56 safeguards · 62 maturity ·
  22 ladder · 147,274-CVE equivalence · 4 KRI · 17 providers · 13 batch · 21 safeguards UI ·
  34 maturity UI · 24 causal chain · 24 step 4.

## 1.5.4 Beta — 5 October 2026

**Proof of concept.** For teaching, exploration and method validation; validate every result before it
supports a real decision. `crg.js`, `cvss4.js`, `sample.js` and `threat.js` are unchanged; the start-up
self-check still requires **84,491 / 41,104**. Workspaces and backups from earlier versions open as
they are.

### Added
- **Guidelines in detail** — each of the 11 guidelines now says where it happens, the steps with the
  exact labels of the screens, and when it is done. One source (the Process page) feeds the user guide
  (*Guidelines in detail*), the help chatbot and the printable checklist, which now shows *Where:* for
  every step and guideline. **Label check at build time:** `tools/label_check.py` verifies that every
  label quoted by the guidelines and the guide exists in the application (183 labels, 0 missing).
- **Import from the documents** (Organization → Workspaces, and *Then import more from the documents*
  when creating a workspace) — fourteen more targets pre-filled from the context documents with the
  same propose → review → accept approach and the same tags: information assets, business impact (BIA),
  third parties, existing controls → mitigation plan (implemented, zero reductions), compliance,
  incidents, vulnerabilities as named weaknesses (W-…, with a CWE), candidate scenarios ([Docs] in the
  Batch grid), parameter evidence (evidence and rationale, never a number), existing risk register,
  budget (initiatives and spend split), KRIs (with a first reading), people and roles, classroom
  setting. AI for all, rules (no AI, offline) for ten. The targets that map systems and exposure use a
  new AI feature routed to the **local model by default**; the helper enforces it. An import never
  moves a score; every record keeps its tag, source and method; an import log records each run.
- **Organization → Evidence** — incidents, people and roles (*Create user* in multi-user mode), the
  spend breakdown and the import log.
- **Batch scenarios → Propose with AI** can include the full text of the context documents.
- **Settings → Documents & files** — the administrator's view of every document of every workspace:
  rename, recategorize, **Replace…** with a new version (text read again, previous text kept), open,
  delete one or several, remove unreferenced text.
- **Menu access by user group and user account** (Settings → Users & RACI, multi-user mode) — groups,
  membership, and per menu *Default (RACI)*, *Full*, *View only* or *Hidden*, for a group or a user.
  A user's own setting wins; between groups the most permissive applies; approvals still need RACI A;
  Settings and Backup stay administrator-only. Exportable as CSV.

### Changed
- **Amounts use one format in every language and on every screen** — the English one, $123,423
  (French screens no longer show 123 423 $).
- Vulnerability linking also proposes the named weaknesses; linking one adds its text and CWE to the
  scenario.

### Resolved from 1.5.3
- French interface reviewed by a native speaker: accepted as is.
- Provider test buttons confirmed against the real Claude API and local model.

## 1.5.3 Beta — 5 October 2026

**Proof of concept.** For teaching, exploration and method validation; validate every result before it
supports a real decision. `crg.js`, `cvss4.js`, `sample.js` and `threat.js` are unchanged; the start-up
self-check still requires **84,491 / 41,104**. Workspaces and backups from earlier versions open as
they are.

### Added
- **Suggest links between vulnerabilities and scenarios** — Vulnerabilities → *Suggest links*, or
  *Suggest vulnerabilities for this scenario…* in the scenario editor.
  - **Stage 1 — rules, on this computer, no AI.** A register CVE is proposed for a scenario when the
    scenario's inventory asset lists it, when the CVE's asset or product names one of the scenario's
    assets, when it carries a weakness (CWE) the scenario carries, when its weakness is exploited by
    one of the scenario's ATT&CK techniques (through CAPEC), or when its product is named in the
    scenario. A CWE is proposed for a scenario that has techniques but no weakness.
    **Exposure proposals** mark register CVEs that an inventory asset lists or runs.
  - **Stage 2 — AI.** Reads the causal chains and the register and proposes further links with a
    reason and a confidence, plus doubts about rule-proposed links and the scenarios no vulnerability
    supports. **Local model by default**, because the payload is the organization's vulnerability
    list; it can be routed to the Claude API in Settings. Identifiers the register does not hold, and
    unknown scenarios, are dropped and counted.
  - One review list for both: filter, *Tick high confidence*, *Accept ticked*, *Reject ticked*
    (a rejected proposal is not proposed again), the gaps (scenarios without evidence, CVEs no
    scenario uses), and a log of every decision with method, confidence and person. A link never
    changes a score: Pb(ψ,A) still moves only for exposed CVEs, through the ladder proposals of
    Threat context.
- **Settings → AI — local & remote** — one place for everything that decides what may leave this
  computer: a master switch for the Claude API, a switch for web search, the **route of each AI
  feature** (workspace provider, local model only, Claude API, off) with its sensitivity and where it
  goes for the current workspace, this workspace's AI settings (on/off, provider, confidential,
  anonymize), the help chatbot's AI answers, and the providers. The routes are saved in
  `crg-config.json` and **enforced by the local helper**: a feature set to the local model cannot reach
  api.anthropic.com, whatever a page asks for.
- **Test buttons for the AI providers** — *Test the Claude API* and *Test the local model* send a few
  tokens, no workspace data, and report the model, the answer and the round-trip time, or the error
  (missing key, unreachable host, no model chosen).
- Process page, step 5: *Suggest vulnerability links*.

### Changed
- Settings tabs: *Language* (was Language & chatbot) and *AI — local & remote* (was AI providers);
  the chatbot and workspace AI switches moved to the AI page.
- The AI preview names the destination chosen by the route of the feature, not only the workspace
  provider; the decision log records it.
- French catalogue extended to the new screens (4,100+ entries, 100 % of the interface strings found).

## 1.5.2 Beta — 5 October 2026

**Proof of concept.** This beta is for teaching, exploration and method validation; validate every
result before it supports a real decision. `crg.js`, `cvss4.js`, `sample.js` and `threat.js` are
unchanged; the start-up self-check still requires **84,491 / 41,104**. Workspaces and backups from
earlier versions open as they are.

### Added
- **Process page** (new, first in the navigation) — the 12 steps of a complete risk assessment, the
  status of each in this workspace, the next recommended step, what each step needs and when it is
  done, buttons that open the right screens, tips, 11 guidelines and a printable checklist.
- **French interface** — every screen in English or French, switched with the **EN / FR** buttons in
  the top bar or in Settings → Language & chatbot. Only the interface changes: organization data,
  case documents, scenarios and AI answers stay in their original language. Numbers, percentages and
  amounts follow the language (12,3 %; 1 234 $). Built for more languages: one catalogue file per
  language in `js/i18n/`, one line in the language list; `tools/i18n_coverage.py` reports what a
  catalogue misses (French: 3,800+ strings, 100 % of the interface strings found).
- **Help chatbot** — the **?** button on every screen. Help-only by default: it answers from the
  built-in help (a tip per screen, the 12 steps, frequent questions) and the user guide, on this
  computer. **Settings → Language & chatbot → “Let the chatbot use AI”** adds an *Ask AI* button
  (needs AI on for the workspace), with the usual preview of what is sent.
- **Users and rights (multi-user, Option A)** — Settings → Users & RACI. Several people sign in on
  one computer; each has a RACI letter per process step: R edits, A edits and approves, C and I view,
  – hides the step. Screens without the Edit right become read-only with a banner; approving a
  recommendation, accepting a risk formally and approving a measure need **A**. Activity log and
  RACI matrix exportable as CSV. It organizes accountability; it is not a security boundary.
  Option B (team server) is designed in `MULTIUSER-ARCHITECTURE.md`.
- **Extract the profile from documents** — Organization → Profile & appetite → *Extract from
  documents…*: proposes every field (context, mission, products and services, processes, systems,
  cloud, suppliers, sensitive information, continuity, controls and maturity, incidents, obligations,
  risk appetite and rationale, currency, IT budget, cybersecurity budget, baseline run cost), each
  value normalized (under 50 words), tagged **FACT / INFERENCE / ASSUMPTION / EXTERNAL / UNKNOWN**
  with its source. With AI and the Claude provider, missing items can be looked up on the web
  (tagged EXTERNAL with the page cited); with a local model they stay ASSUMPTION or UNKNOWN; a
  rules-only method works offline without AI. You review, edit and tick each value; the tags stay
  visible on the fields.
- **Extract the crown jewels from documents** — Organization → Crown jewels, same review.
- **Save and Cancel in Profile & appetite** — edits are a draft until *Save*; *Cancel* restores the
  saved values; leaving with unsaved changes asks first.
- **New workspace** — options to extract the profile and then the crown jewels right after
  creation, and to mark the case **“Educational case used for training purposes”** (also in the
  Classroom tab), shown in the workspace banner.
- **Batch scenarios** — *Propose with AI*: up to 30 candidates with full causal chains, the six
  parameters, a reason and a confidence for each, landing in the grid marked [AI] for review.
  *Number of candidates* (default 10, quick 10 / 20 / 30 / 50, up to 500), generated most relevant
  first (pattern likelihood × asset criticality × source fit).
- **About** — creator, licence, acknowledgment of the use of generative AI, project website and
  GitHub repository, versions.
- **Exit** — top-bar button: saves, stops the local helper and closes the window.
- **Beta notice** — “Beta · proof of concept” in the top bar, footer and Process page.

### Changed
- Profile labels: “Cybersecurity budget (current spend)” and a definition under “Baseline (run)
  security cost”: the part of that spend needed just to keep existing security running — salaries
  of the current security staff, licence renewals, existing managed services, maintenance; it
  covers no new treatment.
- Backups now carry interface preferences and the users / RACI matrix (never PIN hashes).
- AI requests made while the interface is in French ask for French prose; data stays as written.

### Fixed
- Batch scenarios, step 2 “Assets and services”: said “No crown jewels defined…” when assets
  existed in Information assets. It now lists the crown jewels and the information assets, most
  critical first.
- Batch scenarios, threat sources: the number of candidates is no longer fixed.

## 1.5.1 Beta — 4 October 2026

**Proof of concept.** `crg.js`, `cvss4.js`, `sample.js` and `threat.js` are unchanged; the start-up
self-check still requires **84,491 / 41,104**. Workspaces from 1.1–1.4 open as they are; the
recommendation register starts empty.

### Added
- **Collapsible navigation** — section titles bold and larger (12px/700 in full text colour, from
  10.5px/600 muted), each section collapsible with the state remembered across reloads, the section
  holding the current screen opening automatically, operable from the keyboard. A closed section
  shows how many screens it holds — deliberately the screen count, not the sum of its badges, which
  count different things. On a narrow window the sidebar becomes a strip and every item stays visible.
- **Frameworks & standards** (new screen) — two registers, because they are two different things.
  *Control catalogues* are selectable controls feeding Risk mitigation and the Statement of
  Applicability. *Methods and standards* — ISO/IEC 27001, 27002, 27005, NIST CSF 2.0, SP 800-30,
  SP 800-53, SP 800-171, ITSP.10.171, COBIT 2019, CIS, CVSS v4.0, FAIR and the CRG model — are
  recorded and cited, each stating where CRG stops. FAIR and CRG are named as parallel quantification
  methods, not layers of one another; CVSS is Base-only and says why.
- **Three catalogues extracted from the publishers' own documents** and shipped with the app, loaded
  on request: **NIST SP 800-171 r3** (130 identifiers, 97 in force, 17 families), **ITSP.10.171**
  (131 identifiers, 98 in force, 17 families) and **COBIT 2019** (40 objectives: EDM 5, APO 14,
  BAI 11, DSS 6, MEA 4). Cross-check: every requirement in force in SP 800-171 r3 is present in
  ITSP.10.171, which adds exactly one — 03.14.09 *Dedicated administration workstation*. Withdrawn
  and unallocated identifiers are kept and marked so earlier references still resolve.
  ISO/IEC 27001:2022 Annex A is registered as an alias of ISO/IEC 27002:2022, not a duplicate.
- **Framework update mechanism** — import a CRG pack, a NIST OSCAL catalogue or a CSV. Nothing is
  written until the diff is shown: added, removed, retitled, and separately **renumbered**, the case
  where a control keeps its title under a new identifier. Before applying, every measure and
  Statement-of-Applicability row across all workspaces that points at a control the new edition moves
  or drops is named, with its new identifier where there is one. Nothing is remapped automatically.
  Per-installation revision log. `tools/build_frameworks.py` converts and validates offline;
  `tools/extract.py` and `tools/build_packs.py` rebuild the bundled packs from the source PDFs.
- **Treatment need** (Recommendations → new tab) — the residual-to-tolerance verdict for every
  included scenario, and a treatment objective written in risk terms, both *before* any control is
  offered. A scenario does not earn a project by existing.
- **Recommendations register** (Recommendations → new tab) — selecting measures in Risk mitigation
  creates a **draft** recommendation that collects their scenarios, costs, horizon and framework
  mapping. Lifecycle draft → in review → approved → in implementation → completed, with deferred and
  rejected as terminal states and illegal transitions refused. Approval is gated on the twelve
  questions of the guidance and **freezes the figures** — reduction, ratios, cost, scenarios and
  measures — with the date and approver; later changes to the workspace move the live panel and leave
  the frozen record alone. Editing a formal recommendation records a new version. Decision-maker
  comments, full history, and tracking (progress, due date, next review) once implementation starts.
- **Consolidation** — drafts sharing control themes or scenarios are proposed for merging into fewer
  enterprise initiatives, with the reason stated. Nothing is merged for you.
- **AI assistant** (new screen, Tools) — proof of concept. The in-app analyst, parameter critique and
  scenario generation, with a provider seam that already carries both options.
  *Where it runs*: the browser never calls a model. It posts to the local helper, which makes the
  request, so the key stays out of the page and the egress point is one auditable function. Provider
  `claude` reaches api.anthropic.com with the analyst's own key; provider `local` reaches any
  OpenAI-compatible endpoint on the same machine (oMLX, Ollama, LM Studio) and nothing leaves it.
  Models are listed from the endpoint itself — nothing is hardcoded.
  *What is sent*: the screen shows the exact payload, byte for byte, with its size and destination,
  before anything is transmitted. The anonymizer from Publish & share can be applied first. AI is on
  by default per workspace and can be switched off; a workspace marked confidential confirms every
  single call and never remembers consent. A request over 400 kB is refused rather than sent.
  *What comes back*: a critique suggests and never applies; generated scenarios land in Batch
  scenarios marked as AI-generated and unreviewed, never in the register. Every call is recorded —
  task, provider, model, date, bytes, whether it was anonymized, token usage, and the analyst's
  verdict on the answer.
  *Keys*: held by the helper in crg-keys.json, mode 600. Never in crg-config.json, never in a log,
  never in a backup.
- **Settings → AI providers** — store or remove a key, set a local endpoint, and list the models the
  endpoint actually offers.
- **Feed triage** (Threat feeds → now the first tab) — the week's items arrive as *stories*, not as a
  list. Reports of the same event are merged: a shared CVE identifier is decisive, otherwise the
  headlines are compared on their meaningful words, so three outlets covering one vulnerability become
  one row carrying all three sources. Each story falls into **needs a decision**, **worth watching**
  or **not relevant**, and the reason is stated with the CVE, technique, technology or term that put
  it there. The exposure gate decides the top bucket: a registered CVE only reaches *needs a decision*
  when exposure is confirmed on an asset. Nothing is dropped — *not relevant* is a bucket you can
  open, because "we looked and it did not concern us" is a finding. The triage is deterministic: the
  same items and the same workspace give the same buckets in the same order, which is why it is the
  application's triage that is authoritative and not the scheduled task's.
- **Weekly briefing, written without AI** — the triage renders directly to a Markdown briefing naming
  the organization, the period, the number of items, the stories, the duplicates merged, and for each
  story the scenarios and assets it touches. It ends by stating what it has *not* done: no risk score
  changed, Pb(A) and Pb(ψ,A) move only on confirmed exposure through the Threat Evidence Ladder with
  the analyst accepting each change, and CVSS stays Base-only. A second button narrates the same
  triage through the AI assistant for a management audience; the narration is told to state no risk
  figure, and the briefing without AI remains the one of record. Either can be written into the feeds
  folder beside the digest.
- **Triage profile for the scheduled task** — *Export the profile for the scheduled task* writes
  `briefings/triage-profile.json`: the technologies, registered CVEs with their exposure flag,
  scenario techniques, sector, region and weighted terms. It deliberately carries **no organization
  name, no scenario text and no asset names**, so the weekend download task can triage the week and
  write its own briefing without the workspace leaving the machine. The task's prompt was updated to
  read it, apply the documented rules and write `briefings/briefing-YYYY-MM-DD.md`; it is forbidden
  from touching any score, parameter or workspace.
- **Forecasts** (new screen, Tools) — Monte Carlo over the CRG model and KRI projection, both without
  AI and both through the verified engine.
  *Monte Carlo*: parameters become three-point ranges (min, likely, max) with a triangular, uniform or
  PERT shape; seeded trials give a median, a 90% interval, the probability of exceeding tolerance, and
  a driver chart. Leaving a parameter alone keeps it a single value, so an untouched workspace
  forecasts to exactly its calculated result — a check, not a coincidence. The CVSS score is resolved
  once per scenario rather than re-parsed each trial, which is why 300,000 engine calls take about a
  sixth of a second instead of six and a half seconds, and why no Web Worker is needed. Ranges can be
  proposed from the confidence already recorded against each parameter by a stated rule (±0.15 / ±0.10
  / ±0.05 for Low / Medium / High), clamped to each parameter's own limits.
  *Drivers*: a tornado holding every other parameter at its likely value and sweeping one across its
  range — deliberately not derived from the Monte Carlo sample, because "what if this one estimate
  were wrong" is a different question from how the parameters vary together.
  *KRI projection*: ordinary least squares on each indicator's recorded readings with a 95%
  **prediction** interval for a single future reading, projected threshold crossings in days, and a
  refusal to project from fewer than four readings rather than drawing a flattering line through three.
  Every forecast is shown apart from the calculated results and labelled *Analytical estimate —
  validation required*.
- **New logo** throughout: the shield mark for the application icon at 32, 64, 192 and 512 px, a
  maskable icon with the art inside the central 70% for platforms that crop to a circle, and the full
  lock-up kept as `icons/logo-full.png`. The background was removed by a border-connected flood fill
  so the white of the eagle's head survives while the page background does not.
- **Backup & restore** (new screen, Tools) — one file holding every workspace, the extracted document
  text, the loaded framework catalogues and the helper settings, with a manifest and a SHA-256
  checksum. Context documents are included by default and threat snapshots are not, because snapshots
  are the bulk and are rebuildable from the public catalogues; the screen shows each part's size
  before you choose. **API keys are never included** — the helper keeps those in a file of its own
  outside the browser, and any field whose name looks like a key, token, secret or password is
  stripped. Loading a file shows what restoring it would do before anything is written: every
  workspace is labelled added, no change, brought forward, or **would lose work** when this browser
  holds a newer copy, and that last case is unticked by default. Merge leaves everything else alone;
  a full replacement is offered but states how many workspaces it would delete. A file from a newer
  version of the application is refused rather than partially read, and a failed checksum is reported
  before the restore button. Migration to another machine is the same file restored on the other side.
- **Measures** gain what the guidance requires of them: what the measure changes (the nine effect
  categories), the action verb (strengthen, extend, automate… rather than a default "implement"),
  and whether the scenario revealed a control gap, a weakness or a maturity problem.

### Changed
- **The network statement changes, and says so.** The application still makes no network request of
  its own, and the helper still downloads only the public catalogues in the accepted list. The AI
  assistant is the one deliberate exception: when the analyst sends from that screen, the helper
  transmits the previewed text to the chosen provider. README and NOTICE state this plainly rather
  than leaving the old blanket claim standing. Nothing is sent automatically, on a schedule, or in
  the background, and constraint C1 is untouched — no network call sits in the calculation path.
- Service-worker cache `crg-desktop-1.5.1`; `serve.py` reports version 1.5.1 (the helper itself is
  unchanged from 1.4.0).
- Ticking a measure updates only the action bar instead of redrawing the measures table, so the
  scroll position and any open editor survive.

### Fixed
- **Exporting the triage profile said nothing about where it went**, which is the one thing that
  matters: the helper writes to its own feeds folder, and if the scheduled task works in a different
  folder it finds no profile and writes no briefing, with nothing on screen to explain why. The export
  now names the absolute path it wrote to, states what the profile contains and what it omits, and says
  that the task must work in that same folder — with the `feeds-dir.txt` remedy if it does not. It also
  warns when the profile carries no technologies or no registered CVEs, because such a profile cannot
  put any story in *needs a decision*: that bucket requires an exposed CVE, or a technique and a
  technology together. Found by running the task for real rather than by testing the writer alone.
- `temperature` is rejected outright by current Claude models, so it is now sent only when a caller
  explicitly asks for one. Found by calling the live API rather than reading about it.
- An answer that hit the model's output ceiling was discarded whole. The parser now salvages the
  array elements that are complete, reports how many were lost, and the screen says the answer was
  cut short — a truncated critique shows its first nine findings instead of nothing.
- The AI screen awaited the helper probe before its first paint, which let a second render overtake
  the first and show a stale state. It now paints from what is known and refreshes when the probe
  lands.
- A recommendation whose measure was already in force claimed credit for it: the baseline excluded
  the recommendation's own measures regardless of status. "Current" now includes everything in force,
  so an already-implemented control contributes nothing to the claimed reduction.
- Imported framework packs were not loaded before the first screen rendered, so a fresh page showed
  none of them; several screens read a static framework list that imports never reached.
- Restoring a backup wrote the framework packs to storage but left the registry's in-memory cache in
  place, so the restored catalogues did not appear until the page was reloaded.

### Verified for this release
- Self-check 84,491 / 41,104; all 24 routes render with no console error.
- 40 unit tests on the recommendation lifecycle, including: post-treatment residual matching
  1 − ∏(1 − r) applied directly to the verified engine; a measure added twice counted once; approval
  refused with the missing fields named; frozen figures surviving a later change to the measures while
  the live figure moves; illegal transitions refused; consolidation grouping only genuine overlaps.
- 32 unit tests on the framework diff, validation, parsers and impact report, including renumbering
  detection and the Statement-of-Applicability impact warning.
- End-to-end in a browser: draft from selected measures → approval gate → approval → implementation →
  completion, with the frozen figure holding at 646 while the live figure moved to 1,292 after the
  measure changed.
- All three bundled packs load through the review path and reach Risk mitigation and Compliance
  (1,914 controls available).
- AI, against the live API and a mock OpenAI-compatible endpoint: 46 checks including the preview
  appearing before any send and naming its destination, the payload carrying the organization context
  and the engine's own figures, a live analyst answer citing real scenario identifiers, a critique
  returning 10 parsed findings, three generated scenarios reaching Batch scenarios while the register
  stayed at 30, the decision log recording each call with its verdict, anonymization changing the
  payload, switching AI off removing the feature, the local provider listing models and completing
  through a mock, and the error paths for a wrong key, a dead endpoint and an oversized request. The
  key appears in no log, no page and no file in the build.
- 45 unit tests on the forecaster: with no ranges every trial is identical and the median equals the
  calculated 41,104 exactly; the same seed reproduces a run and a different seed does not; symmetric,
  skewed, uniform and PERT draws match their analytic means and PERT is the narrower; θ is never
  proposed at or below zero; the tornado orders by span and produces no bars where nothing varies; a
  perfect straight line projects with a zero-width interval and r² of 1, a flat series predicts no
  crossing, an already-breached indicator reports no future crossing, and a rising one lands its
  predicted crossing within two days of the arithmetic.
- 19 forecast checks in the browser, including the no-range median reading 41,104 on screen, the
  calculated figure falling inside the widened interval, and the same seed reproducing the same median.
- 41 unit tests on triage: three reports of one CVE collapsing into one story, identical headlines
  across sources merging, unrelated stories staying apart, a confirmed-exposure CVE reaching *needs a
  decision* and naming the CVE, a registered-but-unexposed CVE held at *worth watching*, an unrelated
  item kept as *not relevant* rather than discarded, the same input giving the same output twice, the
  window honoured, the briefing carrying the organization, the scenario, "No risk score has been
  changed", the ladder and the Base-only statement — and the exported profile carrying the
  technologies, CVEs and techniques while carrying none of the organization name, scenario text or
  asset names.
- Documentation brought up to the release: README (screens, the revised network statement, the triage
  and briefing rules, the new modules), NOTICE (the three bundled packs with their licences and exact
  editions, the methods register, the AI providers) and USER-GUIDE (sections 6.22 Frameworks &
  standards, 6.23 AI assistant, 6.24 Forecasts, 6.25 Backup & restore, the recommendation lifecycle in
  6.7, triage and the briefing in 6.17, thirteen new troubleshooting rows, and an acceptance test
  extended from sixteen steps to twenty-three). The claim "the app itself uses no AI" was removed from
  the context-documents section, where it had stopped being true.
- The whole suite re-run on the packaged build: engine 84,491 / 41,104; 24 routes with no console
  error; 153 unit tests across frameworks, recommendations, backup, forecasts and triage; and the
  browser suites for the framework import path, the recommendation lifecycle, approval and freezing,
  forecasts, backup across two profiles, and triage.
- The three bundled packs loaded through the review path in one session: 301 controls added, the
  catalogue filter in Risk mitigation listing COBIT 2019 (40), ITSP.10.171 (131) and SP 800-171 r3
  (130) alongside the built-in catalogues, and all three reaching Compliance.
- The AI layer re-verified against a mock OpenAI-compatible endpoint with no Claude key stored at all:
  the models listed from the endpoint, the exact payload shown before any send with the engine's own
  figures in it and no key in it, a completion returned and parsed, the refusal when no model is
  chosen reported in words rather than as a silent failure, and no key in the page.
- Offline: with the network cut, the service worker (`crg-desktop-1.5.1`) serves the app, the
  self-check still reads 84,491 / 41,104 and all 24 screens remain reachable.
- Test-harness corrections, not product defects: the framework UI test was clicking a button whose
  label changed once the catalogue became bundled ("Load …" and "Review or import another edition…"),
  and was reading the Mitigation plan's status filter instead of the Control catalogue's framework
  filter.
- 21 triage checks in the browser against seeded feed data: 7 items became 4 stories with 3
  duplicates merged, one story needed a decision, its row named the two scenarios and the asset it
  touches, and the briefing written from the screen contained every required statement.
- 21 backup checks across two browser profiles: a backup taken in one profile and restored into a
  clean one reproduces **84,491 / 41,104** and brings back the workspace, its recommendation, its
  measure, the extracted document text and the framework pack (40 COBIT rows); a workspace modified
  after the backup is flagged and unticked; a file claiming a newer app version is refused; a tampered
  file fails its checksum; and no key, token, secret or password field survives into the file.

## 1.4.0 — 4 October 2026

Proof-of-concept release. `crg.js`, `cvss4.js`, `sample.js` and `threat.js` are unchanged; the start-up
self-check still requires **84,491 / 41,104**. Workspaces from 1.1 and 1.2 open as they are; the new
collections (measures, risks, assets, compliance, IOC watch list) start empty.

### Added
- **KRI dashboard** — shows the **top 5** indicators by default (critical first, then warning, each
  ranked by how far past its threshold), recomputed at every visit; ticking switches to your own
  selection, *Reset to top 5* returns to the automatic view. Four new computed KRIs: EDR coverage of
  critical endpoints (CRG-11), assets past end of support (CRG-12), critical assets with a KEV CVE
  (CRG-13), controls implemented in the first followed framework (CRG-14).
- **Risk mitigation** (new screen) — control catalogue of 1,677 entries: your list (Controls_list.xlsx:
  ISO/IEC 27002:2013, NIST CSF 1.1 subcategories, CIS Controls v7.1 — numbering fixed, 7 rows
  flagged), ISO/IEC 27002:2022, NIST SP 800-53 Rev. 5 and NIST CSF 2.0 (OSCAL), CIS Controls v8.1,
  MITRE ATT&CK mitigations and the CRG measures; search by framework, function and capability.
  Measures with owner, one-time and recurring cost, months to benefit, default and per-scenario
  likelihood (rp) and impact (ri) reductions, confidence and status. Per scenario the reductions are
  combined as **red_p = 1 − ∏(1 − rp), red_i = 1 − ∏(1 − ri)** and passed to the verified engine;
  before/after ratios; *Apply* writes them into the scenario with a revision entry (*Revert* restores);
  shared measures counted once; *→ Initiative* feeds Budget, Recommendations and Excel. Proposals by
  transparent rules (ATT&CK mitigations, keywords, damage profile, sized to the organization) and an
  **Ask Claude** round-trip (request with the JSON schema, import of the answer with checks).
- **Threat feeds & social** (new screen) — AlienVault OTX, abuse.ch ThreatFox, MalwareBazaar, URLhaus
  and Feodo Tracker, SANS ISC (diaries, Infocon, top ports), plus proposed sources: CISA, Canadian
  Centre for Cyber Security, NCSC UK, GitHub advisories, BleepingComputer, The Record,
  ransomware.live, X (paid API), Mastodon, Bluesky, Reddit. Items are parsed and matched locally to
  assets, technologies, registered CVEs, scenario techniques, sector, region and watch terms, with the
  reasons shown. IOC watch list with CSV and STIX 2.1 export; CVEs to the register (unconfirmed);
  intelligence notes on scenarios. Feeds never change a score.
- **Risk register** (new screen) — risks with threats (ATT&CK), vulnerabilities (CVE/CWE), assets,
  scenarios and measures; inherent / current / target ratings 1–5 suggested from the scenario
  parameters and measures; CRG ratio of the linked scenarios; treatment, status, review date, formal
  acceptance, change history; heat map and top risks.
- **Publish & share** (new screen) — the risk register (with threats and vulnerabilities) and the
  scenario registry as crg-registry/1 JSON, Markdown or CSV, **anonymized** on request (organization,
  people, assets, IPs, hosts, URLs, e-mails, phones, postal codes, amounts, dates, free text, custom
  terms) with a preview and a residual-term check; download, copy, or publish to the shared registry
  folder (synced Drive folder, or the outbox uploaded by the scheduled task); publication log with a
  local-only re-identification table; import of shared registries as a scenario library.
- **Compliance** (new screen) — statements of applicability for the catalogue frameworks (applicable,
  status, maturity 0–5 against target, owner, evidence), gaps ranked by the residual risk of linked
  scenarios with *Create measure*, Quebec Law 25 and PIPEDA checklists, Markdown and CSV reports.
- **Information assets** (new screen) — inventory linked to scenarios and risks; discovery imports
  (Nmap XML, CSV from CMDB/EDR/MDM, AWS and Azure JSON) compared with the inventory before applying,
  and a discovery drop folder checked every minute; software and data inventory; classification,
  CIA and criticality score; business impact analysis (MTD, RTO, RPO, five impact categories);
  sensitivity tags; dynamic risk score (criticality × exposure) with recorded history; vulnerability
  correlation suggestions and assets × CVEs map; configuration baselines and endpoint security
  status; dependency mapping, relational graph and blast-radius analysis; lifecycle and end of
  support; timestamped audit trail; asset compliance checks.
- **Settings** (new screen) — every external link and shared folder in one place (Drive Feeds and
  registry folders, synced local folders, controls list, KEV/EPSS/NVD, Navigator, plugin), feed
  sources (accept / propose / reject, frequency, custom sources, suggestions from the scheduled task),
  API keys stored by the helper only, social query and watch terms, the scheduled task (pause, uploads,
  suggestions, instructions), the network domains to allow, export/import of crg-config.json.
- **Scheduled downloads** — `crg_feeds.py` (stdlib) downloads the due sources into the feeds folder
  for the helper and for a Claude scheduled task; it reads the same crg-config.json and writes a
  digest the task copies to the Drive Feeds folder.
- **Excel** — new sheets Risk_Register, Measures (combined reductions as live formulas), Compliance_SoA
  and Assets.
- **Scenario editor** — linked assets, measures, risks and intelligence notes.

### Changed
- `serve.py` 1.4.0: configuration, keys, feed downloads, publication and discovery endpoints;
  honours SSL_CERT_FILE / REQUESTS_CA_BUNDLE for TLS-inspecting proxies; reports proxy refusals as
  egress-allowlist blocks. The helper API is never cached by the service worker.
- Network statement: the app itself still makes no network request. The helper and the scheduled task
  download the sources in your accepted list only; social-media searches send the search query you
  set (about threats, not about your organization); nothing from the workspace is transmitted.
- Service-worker cache `crg-desktop-1.4.0`.

### Verified for this release
- Self-check 84,491 / 41,104; every screen renders with no console error (smoke test, 22 routes).
- 50-check end-to-end test: top-5 KRIs; proposals; 1 − ∏(1 − r) against an independent computation;
  apply/revert; shared cost counted once; catalogue counts (ISO 27002:2013 114, CIS v7.1 171,
  ISO 27002:2022 93, SP 800-53 r5 1,014, CSF 2.0 106); Claude answer import with warnings; risk register
  from 30 scenarios; Nmap and CSV discovery diffs and audit trail; blast radius; compliance statistics;
  anonymized package with no trace of the organization, published to the outbox and re-imported;
  settings written to crg-config.json, key file mode 600 and never in the config; feeds downloaded from
  a mock of every source, matched, IOC exported as STIX 2.1.
- Excel (all scenarios, 22 sheets): LibreOffice recalculation from formulas alone matches all 2,958
  cached values.
- 1.2 regression tests (Excel scopes, migration, helper KEV/EPSS/NVD, offline service worker) pass.

## 1.2.0 — 3 October 2026

Additive release. `crg.js`, `cvss4.js`, `sample.js` and `threat.js` are unchanged; the start-up
self-check still requires **84,491 / 41,104**. Workspaces from 1.1.x open without conversion steps.

### Added
- **Organization** — the New-workspace form imports several Word or PDF documents at once (Excel,
  PowerPoint and text accepted), read locally with a per-file progress list; the workspace opens on
  Context documents.
- **KRI dashboard** — gauges with target, warning and critical bands for the selected indicators;
  search and filters (status, computed/operational, owner) with checkboxes and bulk selection, as in
  the Scenario register; the selection drives the gauges and what **Record** captures and is saved
  with the workspace; *Compare selected trends* (one chart per indicator, own scale).
- **Batch scenarios** — three new sources: **From MITRE ATT&CK** (search, tactic filter), **From CVE**
  (register CVEs, exposed/KEV first; CWE and ATT&CK links; ladder-band Pb(ψ,A) start with stated
  rationale; NVD CVSS v4.0 vector; the CVE's own asset) and **From CWE** (Top 25 or search).
- **Risk calculator** — search and filters (status, included/excluded, threat source, owner),
  *Include shown*, *Exclude shown*, *Include only shown*, select-all-shown checkbox, count line.
- **Vulnerabilities → Online sources** — update CISA KEV, FIRST EPSS (by date) and NVD (changed
  since the last update, a date range, or the complete catalogue with a time warning; optional NVD
  API key) through the launcher's new **download helper** (`serve.py`). Downloads run in the
  background into `~/Downloads/CyberRiskGuardian-feeds`, survive closing the browser, and are loaded
  later from a files list; NVD records enrich the register locally; KEV + EPSS build a new snapshot;
  update history per workspace. Without the helper: download links and a file picker.
- **Budget** — budget years (IT budget, planned and actual cyber spend, baseline, note), add/remove
  years, year selector; initiatives allocated over up to 3 years (default, % split or amounts);
  committed spend per year; chart by year against 4% / 7.8% / 12% and the appetite target; verdict
  per year. The calibrator, band chart, arbitrage and frontier work on the selected year.
- **Export** — the Excel workbook is regenerated from scratch with options: scope (included, all,
  above tolerance, above or at tolerance, picked from a searchable list), optional sheets, budget
  years, KRI history; preview of scenarios and sheets. The Budget sheet gains the multi-year
  allocation and budget-by-year tables with live formulas (SUMIF on start year).

### Changed
- Launchers start `serve.py` (static server + helper, 127.0.0.1 only) instead of `http.server`; an
  earlier copy on the port is still detected and stopped.
- Network statement: the app still makes no network request; the helper downloads public catalogues
  in full when the analyst asks, and never transmits organizational data. Its API answers only the
  app (custom header, loopback host), fetches only the fixed source list, and keeps the NVD API key
  out of its files.
- Service-worker cache `crg-desktop-1.2.0`.

### Verified for this release
- Self-check 84,491 / 41,104; smoke test of every screen with no console error.
- Workbook scopes all / above tolerance / picked: LibreOffice recalculation from formulas alone
  matches every cached value (1,659 / 903 / 156 formulas); *all* reproduces 84,491 / 41,104.
- Helper tested against a mock of the KEV, EPSS and NVD endpoints: background jobs, date fallback
  for EPSS, 120-day NVD windows, cancel, files list, load, snapshot build, API key never on disk.
- Migration of a 1.1.x workspace export: budget becomes budget year 2026, totals unchanged.

## 1.1.1 — 3 October 2026

Fixes the upgrade from 1.0.0 still showing the old version.

- Launchers (`start.command`, `start.sh`, `start.bat`) detect an earlier copy of the app still
  serving the port, stop it and say which folder it was serving; another program on the port is
  reported instead of being stopped.
- Service worker is now network-first: when the app is served, the served files always win, so a
  new version appears at once; the cache is used only offline. Cache `crg-desktop-1.1.1`.
- The page reloads itself once when a newer service worker takes over.
- User guide: upgrade and troubleshooting notes.

## 1.1.0 — 3 October 2026

Additive release. No formula changed: `crg.js`, `cvss4.js` and `sample.js` are byte-identical to
1.0.0, and the start-up self-check still requires **84,491 / 41,104**.

### Added

**Organization and workspaces**
- Workspaces: one per organization, business case or class team, stored locally in the browser
  (IndexedDB). Create blank, from the MediBec example, as a copy, or by importing a workspace or
  assessment JSON. Export a workspace — documents included — for backup or hand-in.
- Organization profile: mission, services, processes, systems, cloud, suppliers, obligations,
  sensitive information, availability, maturity, incident history; crown-jewel register.
- Risk appetite with rationale and an appetite estimator (labelled as an analytical estimate);
  IT budget, cyber spend and baseline.
- Classroom mode: course, case title, team, members, instructor, due date; deliverables carry the
  "fictional" label.
- Context documents: upload .docx, .xlsx, .pptx, .pdf, .txt, .md, .csv, .json or .html. Text is
  extracted locally (no upload, no AI) and can be corrected. A keyword scan proposes sector,
  obligations, technologies, crown-jewel candidates and CVE identifiers for the analyst to accept.
- Context pack: a Markdown brief of the profile, crown jewels, documents, scenarios and exposure,
  to hand to the CyberRiskGuardian plugin (`/risk-assessment`).

**Scenarios**
- Scenario register with ATT&CK and CWE/CVE chips that open the Threats and Vulnerabilities screens,
  search and status filter, include/exclude checkboxes, JSON load (replace or append) and export.
- Scenario editor: view and edit every field of a scenario — statement, causal chain, consequences,
  the six parameters with rationale/evidence/confidence, CVSS vector, treatment, initiatives,
  ATT&CK techniques, CWE and CVE links, threat-basis audit trail — with live KRIs; duplicate, delete,
  previous/next.
- Batch scenarios: generate candidates from 18 threat patterns × assets × threat sources, or from
  any ATT&CK technique; paste/import CSV; add blank rows; review in an editable grid; add the
  selected rows to the register.

**Risk calculator**
- Portfolio table with the risk of every scenario and a checkbox to include or exclude it; totals,
  tolerated risk and the portfolio ratio for the included set; what-if appetite and factor; quick
  selections (all, none, above tolerance, top 10). The selection persists and drives the dashboard,
  recommendations, budget and Excel export.
- Single-scenario calculation loads any scenario; save values back or as a new scenario.

**Threats — MITRE ATT&CK** (bundled ATT&CK Enterprise v19.2, offline)
- Matrix by tactic, heat-coloured by the number of scenarios using each technique.
- Technique detail: description, tactics, platforms, prevalence (intrusion sets), sub-techniques,
  ATT&CK mitigations, CRG measures implementing them, CWE weaknesses linked through CAPEC v3.9,
  scenarios using it; link to a scenario or start a new one from the technique.
- Scenario × tactic coverage map, techniques ranked by residual risk, threat sources view.
- ATT&CK Navigator layer export.

**Vulnerabilities — CVE, CWE, KEV, EPSS**
- CVE register with the exposure-confirmed flag (the C4 gate), enriched by local join with the
  loaded snapshot: KEV listing and ransomware use, EPSS score and percentile, ladder rung.
- Import NVD CVE API 2.0 files, CVE JSON 5 records and scanner/CMDB CSV exports.
- CWE explorer (CWE v4.14, 2024 Top 25) with linked ATT&CK techniques and scenarios.
- CVE detail screen.

**Threat context**
- Snapshot stored per workspace.
- In-app snapshot generator from analyst-downloaded CISA KEV JSON and EPSS CSV(.gz) — same
  `crg-threat-context/1` artifact as `threat_snapshot.py`, with pruning, age guard, validity and
  regional modules; or the equivalent Python command.
- Exposure join pre-filled from the vulnerability register.
- Proposed Pb(ψ,A) changes for scenarios linked to exposed CVEs, raised to the ladder-band floor
  only; the analyst accepts each one, which writes a `threat_basis` entry and a revision-log line
  (before/after ratio and classification).

**Recommendations**
- Per scenario: suggested treatment option (mitigate, transfer, avoid, accept) from transparent
  rules on the untreated and treated tolerance ratios, δm and μ(E); linked initiatives with
  cost-effectiveness; ATT&CK mitigations and CRG measures; management decision register.
- Shared controls ranked by scenarios covered and attributed risk reduction; ATT&CK mitigations
  ranked by residual risk covered.
- Roadmap in 0–90 days / 3–6 / 6–12 / 12–24 months lanes.
- Initiative portfolio editor (costs, owners, priorities, scenario mapping, catalogue entries).

**KRI dashboard**
- Ten computed KRIs (portfolio ratio, scenarios above tolerance, residual, snapshot age,
  intel-backed Pb(ψ,A) coverage, exposed KEV CVEs, ATT&CK mapping coverage, funded treatment,
  recorded decisions, budget share) plus the assessment's operational KRIs.
- Record measurements by date; history table, sparkline, trend (least-squares slope per 30 days,
  improving/worsening against the KRI's direction), breach count and chart with thresholds;
  CSV import/export of history; KRI definition editor with suggested KRIs.

**Budget**
- Band chart from risk-averse to risk-seeking: the guideline curve, the stated appetite, the current
  spend and four funding options (status quo, bring above-tolerance scenarios down, best value
  within the appetite-consistent budget, full portfolio), each placed at the appetite its spend
  implies.
- Arbitrage options table and the funding frontier (residual risk vs cumulative Year-1 cost in
  cost-effectiveness order) with the 4% / 7.8% / 12% treatment envelopes.

**Export**
- Excel workbook (.xlsx) generated in the browser, with live formulas and cached values: README,
  Analyse, Parameters, Inputs, Portfolio, Sensitivity, Case_View, Scenarios, Candidates, KRIs,
  Evidence laid out as `build_workbook.py` does, plus Organization, Threats, Vulnerabilities,
  Recommendations, KRI_History, Budget and Threat_Context.
- Assessment JSON (all or included scenarios) readable by `crg_calc.py` and `build_workbook.py`.

### Changed
- Navigation grouped into Assessment, Threats & vulnerabilities, and Tools, with hash links so
  scenarios, techniques, weaknesses and CVEs link to one another.
- Shared initiative costs are split across the *included* scenarios; an excluded scenario shows an
  informational share.
- `desktop.js` replaced by ES modules under `js/`; service-worker cache `crg-desktop-1.1.0`.

### Verified for this release
- Start-up self-check 84,491 / 41,104.
- MediBec exported to Excel: 1,621 formulas; LibreOffice recalculation from formulas alone matches
  every cached value; per-scenario Year-1 allocation equals the reference data to 1e-10.
- Exported assessment JSON → `crg_calc.py`: 84,491 / 41,104; `build_workbook.py` builds from it.
- Threat Evidence Ladder acceptance test (CVE-2026-59310, CVE-2026-102490, CVE-1999-0016,
  CVE-1999-0001) unchanged on the shipped snapshot.
- In-app snapshot generation from the live KEV catalogue (2026.10.02, 1,733 entries).
- No network request is made by the app.
