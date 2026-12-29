# Project Overview, Repository Map and Acknowledgements

**Project:** [all_license_na](https://github.com/48ytw4q7zg-sudo/all_license_na)  
**Maintainer / author of this NA edition:** Qxw  
**Upstream inspiration:** [the-shop/mitnc](https://github.com/the-shop/mitnc)

This guide explains the reorganized repository layout, the project's differentiators, and the upstream/community work that has informed the research. Historical 1.1.465 template snapshots remain archived and are not the current editions. The root intentionally keeps the two principal entry files (`LICENSE` and `README.md`); license templates, non-license deployment examples, language pages and supporting documentation are grouped under `licenses/`, `templates/`, `readmes/` and `docs/` respectively. Resources under `templates/` are helper examples, not license text. It is descriptive documentation, not a license grant, legal opinion, endorsement, or claim that every referenced branch has been merged.

## 1. Repository map

```text
all_license_na/
├── LICENSE
├── README.md
├── .gitattributes
├── licenses/
│   ├── 15 standard *_NA.md templates
│   ├── 15 optional *_NA_STRICT.md templates
│   ├── NA-1.1.467-ADDENDUM.md
│   ├── NA-1.3-ADDENDUM.md (historical master)
│   ├── NA-STRICT-1.1.467-ADDENDUM.md
│   ├── NA-STRICT-1.0-ADDENDUM.md (historical master)
│   ├── NA-ANTHROPIC-NETWORK-1.1.467-ADDENDUM.md
│   ├── NA-ANTHROPIC-NETWORK-1.0-ADDENDUM.md (historical module)
│   ├── NA-ANTHROPIC-NETWORK-STRICT-1.1.467-ADDENDUM.md
│   ├── NA-ANTHROPIC-NETWORK-STRICT-1.0-ADDENDUM.md (historical module)
│   └── legacy NA-1.2 + CS-1.0 files
├── templates/
│   └── tdmrep.json (optional website deployment example; not a license)
├── readmes/
│   ├── README.zh-CN.md and eight other full translations
│   ├── README.zh-TW.md (Traditional Chinese landing summary)
│   └── README.en.md (legacy compatibility entry point)
├── docs/
│   ├── installation, adoption and legal guides
│   ├── LICENSE-COMPATIBILITY-MATRIX.md / .zh-CN.md
│   ├── upstream research, policy decisions and exclusion register
│   ├── project overview, purpose and adopter worksheet
│   ├── network indicators, strict profile and governance
│   ├── AI scope and reciprocity decisions (EN / zh-CN)
│   ├── CHANGELOG.md / VERSION
│   └── VERSIONING.md / VERSIONING.zh-CN.md
├── tests/
│   └── test_installation_examples.py
└── .github/
    ├── scripts/validate.py
    ├── workflows/validate.yml
    ├── ISSUE_TEMPLATE/
    ├── CODEOWNERS
    └── pull_request_template.md
```

The ten full-language README files are `README.md`, `README.zh-CN.md`, `README.hi.md`, `README.es.md`, `README.ar.md`, `README.fr.md`, `README.bn.md`, `README.pt.md`, `README.id.md` and `README.ur.md`. `README.zh-TW.md` is an additional Traditional Chinese landing summary that links to the full Simplified Chinese guide; `README.en.md` is a compatibility entry point, not an additional full translation.

## 2. What this project is designed to provide

- **Choice across 15 base-license families and two distinct policy levels.** The repository offers 15 NA-1.1.467 templates and 15 opt-in NA-STRICT-1.1.467 templates. Both editions cover permissive, strong-copyleft, weak-copyleft and public-domain-dedication/waiver instruments; adopters are not forced to start from an MIT-style grant.
- **One immutable source section plus one unified project-authored addendum per edition.** Every template preserves its corresponding official/original license section verbatim; the validator compares source texts against the pinned SPDX License List release `v3.29.0` rather than a moving branch. All 15 NA-1.1.467 files share one byte-identical addendum maintained in [NA-1.1.467-ADDENDUM.md](../licenses/NA-1.1.467-ADDENDUM.md); all 15 NA-STRICT-1.1.467 files share a second byte-identical addendum maintained in [NA-STRICT-1.1.467-ADDENDUM.md](../licenses/NA-STRICT-1.1.467-ADDENDUM.md). Each complete template has its own custom `LicenseRef-` identifier.
- **Anthropic investment-network extension (project maintenance version 1.1.461).** Two optional addenda extend the Anthropic-specific exclusion to direct/indirect Anthropic investors, those investors' other portfolio companies, and current/former personnel of the defined network. The standard extension appends to NA-1.1.467; the strict extension appends to NA-STRICT-1.1.467. Neither bans unrelated AI providers merely for being closed-weight. Each has one canonical addendum file and a bilingual scope decision guide; adopters must use a new composite LicenseRef. 
- **User-selectable strictness.** NA-1.1.467 restricts knowing Anthropic processing of the covered Work. NA-STRICT-1.1.467 goes further: it also prohibits Anthropic product/service use in the Licensed Project's development, build, test, deployment, runtime, maintenance and support lifecycle. Both remain Work/project-specific rather than a lifetime identity ban on unrelated works.
- **More explicit entity and routing boundaries.** NA-1.1.467 addresses defined Anthropic-related entities, ownership/control, targeted activities, intermediaries, hidden routing, no owner self-attestation, no pass-through and anti-circumvention. The exact definitions and thresholds in the selected template control.
- **Clear separation of licensing tracks.** Historical NA-1.2 + CS-1.0 materials remain separately named and are not silently combined with the current 15 NA-1.1.467 templates.
- **Provenance and adoption support.** The repository includes installation instructions, package metadata examples, attribution/flow-down guidance, legal-boundary notes, a validator and GitHub Actions.
- **Optional TDM deployment resource.** `templates/tdmrep.json` provides a machine-readable TDM reservation example for self-hosted sites and is JSON-validated; it is not a license clause, access control or legal proof.
- **Multilingual discovery.** Ten full project introductions make the project easier to assess before an adopter selects a license text.
- **Reviewable research and governance.** Upstream discussions, sampled Fork branches, decisions to adopt/reject, and acknowledgements are documented instead of treating community proposals as official upstream rules.
- **Explicit exclusion register.** A bilingual register separates externally documented facts, rights-holder policy choices and unverified hypotheses, and records scope, evidence limits, review status and the absence of an automatic sunset.
- **Install-safety regression tests.** Offline tests exercise the published POSIX installation example, including fixed-SHA checks, invalid content, destination races and no-overwrite behavior.
- **Open contribution, controlled release.** Anyone may Fork, open Issues and submit PRs; the maintainer alone is intended to approve and merge the authoritative main branch. The repository avoids granting direct main write access as a condition of contribution.
- **Legal and technical controls kept distinct.** The strict addendum includes a dated, non-exhaustive indicator schedule, while bilingual network guides explain how to verify and deploy indicators without treating shared cloud IPs as conclusive identity or claiming a license is a firewall.

These are design and maintenance strengths, not proof that every restriction is enforceable in every jurisdiction. The project does not claim to be the largest license catalog, universally compatible, technically self-enforcing, or legally “the strictest” in all possible repositories.

## 3. Licensing tracks that must not be confused

- **NA-1.1.467:** choose one of the 15 `*_NA.md` complete templates for the standard Work-specific Anthropic processing restriction.
- **NA-STRICT-1.1.467:** choose one of the 15 `*_NA_STRICT.md` complete templates for the stronger project-lifecycle prohibition. The common addendum is maintained in `NA-STRICT-1.1.467-ADDENDUM.md` and replicated identically across all 15 strict templates.
- **No stacking:** select one full combined template only. Do not append the canonical addendum a second time, and do not combine NA-1.1.467 and NA-STRICT-1.1.467 on the same copy.

1. **Repository license:** root `LICENSE` is standard `GPL-3.0-only`.
2. **Custom template:** `GPL-3.0_NA.md` is a separate custom source-available text identified by `LicenseRef-GPL-3.0NA-1.1.467`. It is not the same license identifier as the root LICENSE.
3. **Current template family:** the 15 `*_NA.md` files use NA-1.1.467.
4. **Historical source-sharing variant:** `MITna-cs.md` and `NA-CS-1.0-addendum.md` are NA-1.2 + CS-1.0 legacy materials. Do not append them to NA-1.1.467 files.

Do not describe root GPL-3.0-only and GPL-3.0_NA as cumulative, conflict-free conditions on the same copy. Review [LEGAL.md](LEGAL.md) and the complete selected template before adoption.

## 3.1 Current differentiators and boundaries (reviewed 2026-12-29)

- **15 official-license families and 30 complete choices:** every family has a standard NA-1.1.467 template and a separately selectable NA-STRICT-1.1.467 template; adopters choose one complete file rather than stacking variants.
- **Verifiable source-text integrity:** each official base-license section is checked against the pinned SPDX License List v3.29.0 source; the project-authored addendum is kept identical across all 15 templates in its edition, and every complete custom text uses its own LicenseRef identifier.
- **Two explicit restriction profiles:** NA-1.1.467 restricts knowing Anthropic processing of the covered Work; NA-STRICT-1.1.467 adds a project-wide lifecycle condition against Anthropic products/services. They are not general bans on every closed-model provider and must not be combined on one copy.
- **Practical adoption controls:** the guides use immutable 40-character commit pinning, refuse silent overwrite, cover package metadata and self-hosted TDM signals, and warn adopters to preserve third-party LICENSE/SPDX notices and contributor rights.
- **Auditable maintenance:** the repository includes a validator and CI, bilingual legal/policy/evidence documentation, compatibility warnings, an exclusion register, contributor guidance and dated upstream/Fork research.
- **Accessible navigation:** ten full-language README introductions, a Traditional Chinese landing summary and a compatibility English entry point accompany the categorized licenses/, docs/ and readmes/ layout.

These are repository-maintenance advantages, not claims that every custom clause is enforceable or compatible with every base license. CC0/Unlicense combinations remain explicitly high-risk; copyleft/additional-restriction compatibility requires independent legal review. The root GPL-3.0-only LICENSE applies to this repository material only to the extent its relevant rights holders have licensed it, and is not an NA template.

## 3.2 Current release and commit-synchronized addenda (1.1.467)

- **All 30 current templates are synchronized.** Fifteen standard templates append `NA-1.1.467`; fifteen strict templates append `NA-STRICT-1.1.467`. Each profile has one canonical versioned master, byte-identical across its 15 complete templates.
- **Every project commit increments the project version.** The first two numbers follow the upstream MITNC baseline; the third is `git rev-list --count HEAD`. The same full version is embedded in both canonical addenda, both optional network modules, every current template's custom LicenseRef, the README/version files and validator.
- **History remains inspectable.** NA-1.3 / NA-STRICT-1.0 and earlier network addenda are retained as historical snapshots; the current files are separately versioned. No previous irrevocable grant is retroactively rewritten.
- **A new compatibility matrix guides selection.** It flags additional-restriction risks for GPL/LGPL/MPL/EPL and the public-domain dedication/waiver issue in CC0/Unlicense. It does not claim that a custom combination is OSI-approved, compatible or enforceable.
- **The current standard and strict profiles remain separately selectable.** NA-1.1.467 defines the Work-specific Anthropic restriction and explicitly addresses selected ZDR/no-training/session modes. NA-STRICT-1.1.467 further names repository collaboration and governance activity within the Licensed Project lifecycle.

## 4. Acknowledgements and research influences

The project is independently maintained. The references below acknowledge ideas reviewed and public technical discussions; they do not imply endorsement, affiliation, legal approval, or wholesale adoption of another project's code or terms.

| Person / project | Work reviewed | Contribution or useful idea considered | Project decision |
|---|---|---|---|
| **The Shop** — [the-shop/mitnc](https://github.com/the-shop/mitnc) | MITNC-1.0, upstream issues and pull requests | Origin of the MIT + NO CLAUDE licensing approach and the public discussion that informed the NA adaptation | Credited as upstream inspiration; this repository is independently maintained and is not endorsed by upstream |
| **LeonardoKidd** — [MITNC Strict branch](https://github.com/leonardokidd/mitnc/tree/add-mitnc-strict-1.0), [PR #89](https://github.com/the-shop/mitnc/pull/89) | Separately named Strict proposal | Separate version/identifier, explicit routing scope, no ZDR/enterprise shortcut, output-laundering analysis and remediation design | Borrow the separate-version principle; implement a project-authored uniform strict addendum rather than copying the unmerged text |
| **debug-zhang** — [PR #62](https://github.com/the-shop/mitnc/pull/62) | Fail-safe LICENSE adoption proposal | UTF-8-safe input, pinned source commit, exact identifier validation, no-overwrite behavior and offline regression tests | Added offline regression tests around this project's own POSIX/PowerShell instructions; kept its 15-family LicenseRef and strict-template checks rather than copying an MITNC-only script |
| **TurtlesMaster1** — [tooling branch](https://github.com/TurtlesMaster1/mitnc/tree/improve-tooling), [PR #108](https://github.com/the-shop/mitnc/pull/108) | Bash/PowerShell installers, TDMRep/robots templates and tests | Cross-platform adoption flow, refusing accidental overwrite, validation before writing and testable installer behavior | Adapted the safety/testing principles to this project's pinned template examples; did not import MITNC-specific scripts or apply scripts that execute a mutable remote main branch |
| **1-dcjiang** — [exclusion-register branch](https://github.com/1-dcjiang/mitnc/tree/add-exclusion-register), [usage-attestation branch](https://github.com/1-dcjiang/mitnc/tree/add-usage-attestation), [sunset branch](https://github.com/1-dcjiang/mitnc/tree/add-sunset-clause), [PR #111](https://github.com/the-shop/mitnc/pull/111) | Exclusion register, optional agent self-attestation and sunset proposal | Explicitly state grounds, scope, status and limitations; show why self-reported logs are weak evidence | Adopted the register structure only in a bilingual NA-specific register; did not import upstream's entity-only policy, automatic sunset or self-attestation logs |
| **Raindow-dev** — [CLAUDE.md branch](https://github.com/Raindow-dev/mitnc/tree/docs/add-claude-md) | Non-binding agent notice | A visible machine-reader instruction can communicate the author's preference before a human opens the full license | Keep an informational notice aligned with NA-1.3, while stating that it is non-binding and cannot block access |
| **minwiki7456** — [PR #57](https://github.com/the-shop/mitnc/pull/57) | Hugging Face metadata, SPDX header and TDM opt-out guidance | Correct custom-license metadata and per-file provenance | Hugging Face `license: other`, explicit `license_name` and `license_link` examples are already documented in the installation guide; no upstream script was copied |
| **PaulSpaceLab** — [PNAL](https://github.com/PaulSpaceLab/pnal) | Bilingual license guidance and [27-case FAQ](https://github.com/PaulSpaceLab/pnal/blob/main/FAQ.md) | Scenario-based answers for private chat, automatic routing, enterprise/ZDR settings, intermediary use, inadvertent routing and unrelated tools | Use scenario-based documentation as a model; the selected NA-1.3 text remains controlling |
| **Nagisa Nzenin** — [MITNC Pulse](https://github.com/nagisanzenin/mitnc-pulse) | Design and methodology notes | Make metrics inspectable, expose timestamps and records, retain last good snapshots, and disclose incomplete scans | Useful for any future adoption statistics; no unverified adoption counts are claimed here |
| **ProgrammedSoul** — [CIC-NA](https://github.com/ProgrammedSoul/CIC-NA) | CC-inspired licenses for non-code creative works | Shows an adjacent need for drawings, models, schematics and fabrication files | A separate project and licensing architecture; not copied into this software-oriented template family |
| **Community participants** | Upstream [Issue #15](https://github.com/the-shop/mitnc/issues/15), [Issue #52](https://github.com/the-shop/mitnc/issues/52), [Issue #90](https://github.com/the-shop/mitnc/issues/90) and related PR comments | Exposed the user-directed processing gap, shareholder-threshold problem and risk of an indiscriminate ban on all closed AI | Their competing views are recorded in [UPSTREAM.en.md](UPSTREAM.en.md); disagreement is not presented as consensus |
| **JunKoProject** — [mitnc-relay](https://github.com/JunKoProject/mitnc-relay) | Snapshot relay with source commits, per-project license preservation and explicit refusal to relicense pure MIT material | Preserve original notices, exact source license and provenance; keep mixed-license components separate | Adopted as a governance rule for template integrity and acknowledgements; no mirror or tooling was added |
| **HunLuanZhiZhu** — [mitncr](https://github.com/HunLuanZhiZhu/mitncr) | Dual-route AGPLv3 and conditional permissive option | Makes license choice and eligibility consequences explicit | Not copied because it changes the underlying grant architecture rather than providing the same original license plus a unified addendum |
| **shadowy-pycoder** — [mitnai](https://github.com/shadowy-pycoder/mitnai) | MIT + NO CLOSED-MODEL AI proposal | A distinct vendor-neutral restrictive policy concept | Not adopted: this project remains specifically Anthropic-targeted; all closed-model AI would require a separately named policy and separate legal review |
| **Manuel Paulo** — [awesome-mitnc](https://github.com/manuelpaulo/awesome-mitnc) | Adopter directory distinguishing confirmed license-file evidence from declared mentions | Transparent methodology and separation of confirmed from self-declared adoption | Acknowledged as a research reference only; this license-text repository does not publish unverified adoption counts |
| **no-claude/guard** — [repository](https://github.com/no-claude/guard) | Zero-dependency CLI, shell script, GitHub Action and adoption preflight | Multi-contributor/GPL checks, non-overwrite behavior, manifest awareness and reversible snapshots are useful safety patterns | Acknowledged as optional external tooling; do not run automated bulk relicensing without rights-holder review; this repository remains a template/documentation project |
| **currentai-org** — [mitnc-guard](https://github.com/currentai-org/mitnc-guard) | Runtime guardrails for MCP servers, LLM routers and HTTP endpoints | Separates license terms from observable runtime policy enforcement | Acknowledged as an independent technical layer; client identifiers can be omitted or spoofed, so it is not proof of identity or legal compliance |
| **CipherLaw** — [expand-anthropic-exclusion](https://github.com/CipherLaw/mitnc/tree/expand-anthropic-exclusion) | Community branch containing MITNC-1.1-style exclusion language | More explicit treatment of earmarked projects, indirect intermediaries and multi-tier subcontractors | Acknowledged as a proposal branch; not official upstream policy and not copied as operative text |
| **CTanNH** — [mit-minus](https://github.com/CTanNH/mit-minus) | Per-company policy builder spanning multiple entity categories and base-license families | Demonstrates that exclusion policies can be modular and entity-specific | Not adopted into NA templates: this project remains Anthropic-specific; broad multi-vendor rules require separate named policies and review |
| **jiwangyihao** — [no-anthropic-licenses](https://github.com/jiwangyihao/no-anthropic-licenses) | Independent multi-family no-Anthropic license suite | Explicit every-hop flow-down and routed-processing scenarios across 22 reference profiles | Acknowledged as a separate, more restrictive architecture; not copied because its license suite and assent model are not a drop-in addendum to the selected official base texts |
| **Wu-u-u** — [PR #122](https://github.com/the-shop/mitnc/pull/122), [Fork branch](https://github.com/Wu-u-u/mitnc/tree/docs/readme-zh-hant) | Open proposal for a full Traditional Chinese upstream README | Native-language navigation and consistent headings/code examples | Acknowledged the proposal; this repository keeps `README.zh-TW.md` explicitly labelled as a landing summary for the 15-family / 30-template catalog rather than copying MITNC-specific content as a full translation |
| **yun1091724578** — [PR #230](https://github.com/the-shop/mitnc/pull/230), [merged commit](https://github.com/the-shop/mitnc/commit/ae1b101db4b537710ae8634c95a265a903932d22) | MITNC-1.1 TDMRep deployment guidance (merged 2026-12-28; documentation only) | Machine-readable TDM reservation, live deployment verification, preservation of third-party SPDX notices and release-artifact provenance | Added an optional `templates/tdmrep.json` example and bilingual adoption notes; it is not license text and is not deployed by this repository |
| **HezyyyCode** — [PR #195](https://github.com/the-shop/mitnc/pull/195), [fork branch](https://github.com/HezyyyCode/mitnc/tree/clarify-mitnc-1.0) | Open MITNC-1.0 drafting clarification proposal | Separates legal persons from products/systems and highlights grant-language, downstream-notice and public-hosting ambiguities | Retain the useful drafting test; this project addenda already distinguish Excluded Parties from Products/Services and do not copy the unmerged upstream text |
| **LoopyBrainie / PNAL** — [PR #214](https://github.com/the-shop/mitnc/pull/214), [PNAL project](https://github.com/LoopyBrainie/PNAL) | Independent Permissive No-Anthropic license proposal | Highlights that names containing “MIT” can cause scanners to misclassify a custom license as the unmodified MIT License | The project already uses custom LicenseRef identifiers and a scanner-compatibility guide; PNAL is a separate license model and is not merged into these templates |
| **Felix-daoyu and upstream Issue #211 participants** | [No Double-Standard reciprocity discussion](https://github.com/the-shop/mitnc/issues/211) | Explores behavior-based triggers rather than company-name blacklists, with attention to objective evidence, symmetry and scope | Record as a distinct policy alternative; do not blend external-market behavior tests into the existing Work-specific NA-1.3 or lifecycle-based NA-STRICT-1.0 |
| **aya71404** — [PR #54](https://github.com/the-shop/mitnc/pull/54), [fork branch](https://github.com/aya71404/mitnc/tree/patch-1), [history-scrub commit](https://github.com/no-claude/guard/commit/837d17e) | Open community-tool proposal and independent `no-claude/guard` update | MITNC-1.1 support; dry-run by default; shallow/dirty-worktree refusal; ref backups; atomic ref changes, rollback, tree-hash checks and signature reporting | Acknowledge the safety design as an optional external tool; do not integrate it or automatically rewrite adopter repositories/history |
| **ajowens001** — [PR #54 review comments](https://github.com/the-shop/mitnc/pull/54#issuecomment-8104465351) and [identity-strip safety review](https://github.com/the-shop/mitnc/pull/54#issuecomment-8106763537) | Community review of history rewriting and crawler/API boundaries | Refuse shallow clones and dirty worktrees, preserve unaffected commits/signatures, back up refs, verify trees, retain rollback and do not auto-push; distinguish crawler controls from third-party cloud API processing | Credited for the review input; the safeguards are documented for adopters, not used to perform automatic history rewriting |
| **suiren0219** — [PR #201](https://github.com/the-shop/mitnc/pull/201) | Proposal for additional permissive license families and PatentNC | Compare ISC, zlib, BSD and Boost coverage against authoritative SPDX texts; distinguish independently drafted PatentNC from official Apache text | The project verified and added ISC/zlib from pinned SPDX v3.29.0; BSD and BSL families were already covered. PatentNC is not presented as an official base license and was not added |
| **SPDX and original license stewards** | [SPDX License List](https://spdx.org/licenses/) and the respective original license texts | Authoritative identification and source texts for the underlying license families | Original copyright and license notices remain with their respective holders; listing does not imply endorsement |

The upstream PRs #58, #59, #62, #73, #89 and #108 discussed below remain proposals unless their current GitHub state says otherwise; unmerged work is not described as official policy. Newly reviewed community tools are acknowledged as independent projects, not as endorsed or integrated dependencies. The current branch snapshot and review date are recorded in [UPSTREAM.en.md](UPSTREAM.en.md).

### New community discussion and tooling acknowledgements — 2026-12-29

Thanks to participants in upstream Issue #199 for the catalog-governance suggestion: independently selectable variants for official license families, distinct LicenseRefs, and explicit incompatibility warnings for GPL and similar families. This project implements the engineering/documentation goals through its 15-family matrix and new compatibility matrix without claiming OSI approval for custom source-available text.

Thanks to [anyone-but-anthropic/skills](https://github.com/anyone-but-anthropic/skills) and participants in upstream Issue #210 for the dry-run robots audit, conflict-aware rule merging and self-hosted deployment checks. These remain optional external tools, not license terms or project runtime dependencies.

Thanks to [no-claude/guard](https://github.com/no-claude/guard) for its latest history-rewrite safety work, and contributors to PR #220 for the AGENTS.md machine-reader notice discussion. The former is documented only as dry-run/backup/atomic-update/verification practice; the latter is a non-binding notice, not operative license text. Upstream PR #237 is this repository's open contribution to upstream and has not become an upstream-merged rule.

## 5. Maintainer and reuse acknowledgement


**Author of this NA edition:** Qxw.  
**Upstream source of the NO CLAUDE concept:** The Shop, MITNC-1.0.  
**Project repository:** https://github.com/48ytw4q7zg-sudo/all_license_na

Anyone reusing or adapting the NA template text must preserve the complete attribution and provenance requirements in the selected template, including its custom identifier and applicable flow-down terms. Acknowledging a reference project here does not grant permission to copy its code or license text.

## 6. Limits and legal notice

This repository provides custom source-available license texts. They are not unmodified standard licenses and are not OSI-approved open-source licenses. Adding NA terms to an original license can create compatibility or enforceability questions, especially across different base-license families and jurisdictions. A license is not a firewall, crawler blocker or proof-of-training system.

Use only rights you own or are authorized to license. Review the complete chosen template and seek qualified legal advice for important, commercial or cross-border adoption.


## 7. Additional governance and decision records

The project maintains [POLICY-DECISIONS.md](POLICY-DECISIONS.md) and [EXCLUSION-REGISTER.md](EXCLUSION-REGISTER.md) to document policy trade-offs, evidence labels, exclusion scope, review/end status and verification limits. The CC0 and Unlicense combinations are flagged as high-risk and are not recommended when enforceable exclusion is the objective, because their official public-domain dedication / waiver text remains unchanged. [GOVERNANCE.md](GOVERNANCE.md) describes the public Fork/PR model, maintainer-controlled main and the technical controls that still require owner-side GitHub settings.


## 8. Additional adopter resources and project strengths

- [LICENSE-SCANNER-COMPATIBILITY.md](LICENSE-SCANNER-COMPATIBILITY.md) explains custom LicenseRef metadata, SBOM handling, scanner false-positive risks and manual review.
- [PURPOSE-TEMPLATE.md](PURPOSE-TEMPLATE.md) is an optional blank worksheet for adopters to state beneficiaries, costs, failure evidence, narrower alternatives and review/retirement triggers. It is not a license clause or certification.
- The project's core advantages are breadth (15 original license families, each with standard and stricter options), consistency (one canonical addendum per edition), provenance (official source text checked against pinned SPDX release `v3.29.0`), safety (pinned installation examples and offline regression tests), transparency (policy decisions, exclusion register and network indicator limitations), and reuse (complete templates that rights holders can adapt for their own projects).
- The strict profile is intentionally more restrictive than the standard NA edition but remains Anthropic-specific. The separate all-AI-training proposal in upstream PR #156 is not silently merged into it; that would be a different license scope and requires its own name, version and compatibility review.


## 9. Robotic source acknowledgement and network-indicator boundary

Thanks to [LEXUGE/robotic](https://github.com/LEXUGE/robotic) for the original project and [geri4/robotic](https://github.com/geri4/robotic) for preserving its historical data and deployment examples. The preserved `main` snapshot supplies 19 IP/CIDR entries, ASN/routing observations, nftables and Cloudflare exports, plus a data updater. It does **not** supply an exhaustive crawler-domain list. This repository records the dated network indicators in the optional strict addendum's Schedule A and in [NETWORK-INDICATORS.md](NETWORK-INDICATORS.md), separating crawler source ranges, service ranges, API destination ranges, hostnames, user-agent tokens and ASN observations. Each indicator is a dated corroborating clue, not conclusive proof of actor identity. Do not block shared cloud/CDN infrastructure indiscriminately; deploy technical controls only on systems you administer and retain a rollback path.

The project remains a license-template and documentation repository, not a live IP feed, crawler-blocking service or firewall manager. Its comparative strengths are the 15-family / 30-template catalog, byte-identical canonical addenda per edition, verbatim preservation checks for original license sections, opt-in strict and Anthropic-network modules, reproducible no-overwrite installation guidance, offline tests, multilingual documentation, provenance records and explicit legal/technical limitations. The optional network module is deliberately broad and must be chosen only after reviewing the zero-threshold investor/personnel definitions and evidence requirements.


## 10. 2026-12-22 upstream follow-up and contributor acknowledgements

Thanks to [Kevin233B](https://github.com/Kevin233B/mitnc/tree/propose-mitnc-1.1) (PR #59), [debug-zhang](https://github.com/debug-zhang/mitnc/tree/fix/harden-license-installer) (PR #62), [minwiki7456](https://github.com/minwiki7456/mitnc/tree/feat/mitnc-strict-variant) (PR #58 and [PR #57](https://github.com/the-shop/mitnc/pull/57)), and [1-dcjiang](https://github.com/1-dcjiang/mitnc/tree/add-exclusion-register) (PR #111) for public proposals on drafting structure, strict variants, installer safety, metadata and exclusion registers. These remain proposals unless merged; this project credits the ideas reviewed, not an endorsement or wholesale code reuse.

We also acknowledge the MIT + NO AI discussion (Issue #156, following closed Issue #155) and the KCRL reciprocity draft discussed in Issue #153. They explore materially different policies—vendor-neutral training restrictions and reciprocal model openness—so they are not silently added to this Anthropic-specific license family.

The strictest current choice remains NA-STRICT-1.0: it prohibits knowing processing of the Work through Anthropic products and separately excludes Anthropic products from the Licensed Project lifecycle. It does not ban every AI provider. The upstream MITNC-1.1 draft's narrower incidental-processing route is not copied because it conflicts with this project's strict-profile choice. Current review and fork-branch provenance are recorded in UPSTREAM.en.md and UPSTREAM.md.


## 11. 2026-12-22 policy discussion and additional acknowledgements

This follow-up records additional public discussion reviewed after the earlier snapshot. It does not imply that an open upstream proposal has been merged or endorsed.

- **1-dcjiang** — [repository Issue #12](https://github.com/48ytw4q7zg-sudo/all_license_na/issues/12) and [closed, unmerged PR #13](https://github.com/48ytw4q7zg-sudo/all_license_na/pull/13): thanks for the detailed prompt on stating purpose, affected parties, proportionality, falsifiable failure criteria and review/retirement conditions. This repository now records its own maintainer purpose and review criteria in [PROJECT-PURPOSE.md](PROJECT-PURPOSE.md). The separate [PURPOSE-TEMPLATE.md](PURPOSE-TEMPLATE.md) remains a blank worksheet for each adopting rights holder; neither document is a license clause or certification.
- **CodingLikeCoking** — [MIT-No-Proprietary-AI](https://github.com/CodingLikeCoking/MIT-No-Proprietary-AI): an independent MITNC-derived design that targets development of proprietary AI models while preserving ordinary independent assistant use. It illustrates a narrower model-development policy distinct from the current NA rule.
- **Andy7yan** — [AI Copyleft License](https://github.com/Andy7yan/ai-copyleft-license): an experimental reciprocal proposal that offers a choice between publishing usable model weights and the training data for each covered stage. It is an adjacent architecture, not an exclusion clause.
- **Upstream Issue #90** raises whether the restriction should extend to every closed AI provider; comments express competing positions and do not establish consensus. Issue #144's “APL”, “Apache 2.0 NC” and “BSDNC” suggestions are not precise enough to define authoritative source texts or scope; this repository already includes Apache-2.0, BSD-2-Clause and BSD-3-Clause.
- **Upstream Issue #146** contains strongly worded criticism of restrictive licensing. The project treats criticism as a reason to disclose scope, costs, source-available status and legal uncertainty—not as proof of invalidity, validity or community consensus. See [UPSTREAM.en.md](UPSTREAM.en.md) and [POLICY-DECISIONS.md](POLICY-DECISIONS.md).

The current strict profile remains Anthropic-specific. A vendor-neutral all-AI ban, a closed-model development restriction, or a weights/data reciprocity regime would materially change the policy. None is silently inserted into NA-1.3 or NA-STRICT-1.0; a future version would need its own name, identifier, opt-in status and compatibility review.

At this review snapshot, the upstream repository's official branch list contains only `main`; the relevant work appears in contributor forks and open PRs rather than merged upstream policy. The local repository has no open PR at this snapshot; historical branches are not treated as merged and are not automatically folded into `main`. The detailed branch/issue status and adoption decisions are recorded in [UPSTREAM.md](UPSTREAM.md) and [UPSTREAM.en.md](UPSTREAM.en.md).


## 12. 2026-12-22 latest upstream review and contributor acknowledgements

The upstream search snapshot returned 141 Issues and 34 Pull Requests; the official upstream branch list contained only `main`. Recent active work is in contributor forks. Thanks to:

- **paranoiaccc** — [PR #29](https://github.com/the-shop/mitnc/pull/29), for the Simplified Chinese README proposal and its byte-for-byte code-block / relative-link checks. Its upstream-specific translation is a useful quality reference, not a direct translation of this multi-license catalog.
- **Wu-u-u** — [PR #122](https://github.com/the-shop/mitnc/pull/122), for the Traditional Chinese README proposal and emphasis on structural parity. Our Traditional Chinese landing page remains labelled as a summary until a complete 13-family / 26-template translation exists.
- **nagisanzenin** — [PR #26](https://github.com/the-shop/mitnc/pull/26) and [MITNC Pulse](https://github.com/nagisanzenin/mitnc-pulse), for publishing independent adoption metrics with explicit coverage and timestamp limitations. We do not display unverified third-party counts as project adoption or compliance proof.
- **notnorelock** — [PR #175](https://github.com/the-shop/mitnc/pull/175), for articulating dissent against targeted licensing restrictions. The proposal is recorded as criticism; its actual patch removes the LICENSE without supplying replacement MIT text, so it is not adopted as an installation or license change.
- **[Issue #162 participants](https://github.com/the-shop/mitnc/issues/162)** — for prompting a review of installer simplicity. The unsafe direct-to-`LICENSE` pipeline is not adopted; reproducible SHA pinning, checked substitutions, no-clobber behavior and recovery remain mandatory in our guidance.

This project keeps its differentiators explicit: 15 base-license families and 30 selectable templates; one canonical and identical addendum per edition; pinned-source checks for the original license sections; a separately opt-in strict profile; reproducible no-overwrite installation examples and regression tests; multilingual entry pages; and documented legal, compatibility and technical limits. These are repository-maintenance and documentation properties, not a claim of universal enforceability or legal certification. No contributor fork was edited.


## 13. 2026-12-27 latest policy discussion and project boundaries

The upstream search snapshot returned 181 Issues and 48 Pull Requests. The official upstream branch list still contains only `main`; its current release is MITNC-1.1 / v1.1, while MITNC-1.0 / v1.0 is frozen historical text. The current upstream change is conduct-based and platform-agnostic, with safe harbors and a 30-day cure; it is not a direct continuation of the named Anthropic-only rule. Issue #227 records unresolved drafting questions, so this repository does not mirror that text.

- **Issues #233 and #212** ask whether a broader, behavior-based restriction should replace a named-company scope and criticize the removal of entity names. These are competing policy views. Existing NA identifiers remain Anthropic-specific; any broader design requires objective criteria, definitions, evidence rules, safe harbors and a separately named opt-in profile.
- **Issue #208** proposes a Claude-GPL/model-weight release obligation. **Issues #182 and #211** explore training authorization and reciprocity models. They concern separate disclosure and downstream duties, not the current Work-specific exclusion; they are not added to NA-1.3 or NA-STRICT-1.0.
- **Issue #163** includes a paid Japanese README translation offer to upstream. This is not a contribution to this repository or a reuse license. Future translations must reflect the 13-family / 26-template catalog and its legal/adoption guides.
- **PR #180** motivates maintainer-confirmed adoption records pinned to an exact license revision; no unverified metrics or adoption badges are added. **PR #217** proposes satirical automatic appeal rejection and is not adopted.
- **PR #195** highlights the party/product distinction already present in the NA definitions, but its inspected patch contains a second conflicting license block and a literal merge-conflict separator, so it is unsafe to reuse. **PR #175** remains recorded dissent, not a legal finding or consensus.
- The local maintenance branch retained after merged PR #14 has the same tree as `main`, but a divergent history caused by squash merging. The protected `main` remains authoritative; the branch is not wholesale merged again.

The project's strengths remain the documented 15 base-license families / 30 selectable complete templates, one canonical addendum per edition, pinned official-source checks, strict opt-in separation, no-overwrite installation and regression tests, multilingual adoption guidance, and explicit legal/technical limits. No official license text or operative template was changed by this review.


## 14. 2026-12-27 official-base expansion and contributor acknowledgement

Following upstream PR #201, the catalog now adds ISC and zlib from the pinned SPDX License List v3.29.0. The existing BSD-2-Clause, BSD-3-Clause and Boost BSL-1.0 families were already covered; they were not duplicated. Thanks to suiren0219 for raising the additional-family comparison. The proposed PatentNC text is not represented as an official Apache license and is not included.

The catalog contains 15 official base-license families and 30 complete opt-in templates. The four new ISC/zlib templates reuse the existing two canonical addenda exactly. This expands the catalog, not the Anthropic-specific policy scope.
## 15. Incremental review — 2026-12-28: upstream release, community proposals, and branch sampling

This section refreshes the public snapshot used for the project map and comparison. Upstream [the-shop/mitnc](https://github.com/the-shop/mitnc) `main` points to [8dea197](https://github.com/the-shop/mitnc/commit/8dea197056e82416279401cd7223d6ff8ad0f198), the latest published [MITNC-1.1 / v1.1 release](https://github.com/the-shop/mitnc/releases/tag/v1.1); its official branch listing still contains only `main`. GitHub search currently returns 181 Issues and 48 Pull Requests. Upstream has frozen MITNC-1.0 as a historical text. MITNC-1.1 uses a conduct-based No Capture rule with safe harbors, an ephemeral-inference route for independent users, and a 30-day publicly verifiable cure mechanism.

This review covered [Issues #227](https://github.com/the-shop/mitnc/issues/227), [#228](https://github.com/the-shop/mitnc/issues/228), [#231](https://github.com/the-shop/mitnc/issues/231), [#233](https://github.com/the-shop/mitnc/issues/233), [#208](https://github.com/the-shop/mitnc/issues/208), and [#232](https://github.com/the-shop/mitnc/issues/232), plus [PR #230](https://github.com/the-shop/mitnc/pull/230), [#195](https://github.com/the-shop/mitnc/pull/195), [#214](https://github.com/the-shop/mitnc/pull/214), [#201](https://github.com/the-shop/mitnc/pull/201), [#202](https://github.com/the-shop/mitnc/pull/202), and [#54](https://github.com/the-shop/mitnc/pull/54). Reusable ideas concern TDM/deployment signals, preservation of third-party SPDX notices, hosting-platform terms, release provenance, separated definitions, and immutable-SHA installation. Unmerged PRs remain proposals, not official upstream license terms. Issue #233 is currently a one-line suggestion to include other AI companies, without reviewable trigger criteria or definitions, so it is not inserted into the existing NA terms.

New sampled Forks include the v1.1 mirror at [MITNC/mitnc](https://github.com/MITNC/mitnc/tree/main), the agent notice at [Raindow-dev/mitnc](https://github.com/Raindow-dev/mitnc/tree/docs/add-claude-md), satirical reverse-grant text at [eyes-through-the-crack/mitnc](https://github.com/eyes-through-the-crack/mitnc/tree/only-claude), and Galygious, af0b9b, and antartica0000 Forks whose default READMEs still show MITNC-1.0. Agent notices are not license clauses; satirical text is unsuitable for real licensing. Detailed provenance, branch names, PR status, and individual decisions are in [UPSTREAM.en.md](UPSTREAM.en.md) and [UPSTREAM.md](UPSTREAM.md).

### Project decisions and differentiators

- Retain 15 official base-license families and 30 complete opt-in templates. Preserve every official base-license body verbatim. Standard NA-1.3 and strict NA-STRICT-1.0 each continue to use one canonical addendum master. This review did not change any template body, LicenseRef, legacy CS-1.0 text, or the root GPL-3.0-only license.
- Do not replace NA-1.3 / NA-STRICT-1.0 with MITNC-1.1. NA-1.3 restricts knowing processing of this Work through Anthropic products. NA-STRICT-1.0 further restricts Anthropic-product use throughout the Licensed Project's development, build, test, deployment, operation, maintenance, and support lifecycle. They are stricter on the Claude/Anthropic-use dimension, but they are not a universal ban on every AI provider.
- Do not silently insert the undefined scope expansion in Issue #233, unmerged PRs, or community Fork text into the current terms. A future vendor-neutral No Capture family would need a separate name, version, LicenseRef, template matrix, and explicit opt-in process.
- The project's differentiators are base-license coverage, two independently selectable restriction levels, unified addendum masters, official-source text verification, pinned-SHA/no-overwrite installation guidance, offline tests, multilingual documentation, and transparent disclosure of compatibility, legal, and technical limits. These are engineering and documentation properties, not legal certification or a guarantee of enforceability.

Thanks to [yun1091724578](https://github.com/yun1091724578) for the deployment/TDMRep documentation proposal in PR #230; [HezyyyCode](https://github.com/HezyyyCode) for the MITNC-1.1 drafting review; and [dSupertramp](https://github.com/dSupertramp), [lorin-aokami](https://github.com/lorin-aokami), and [Bortor](https://github.com/Bortor) for distinct views on scope. Acknowledgement means the work was recorded and reviewed, not endorsed or treated as an operative clause.
## 16. Incremental review — 2026-12-28: upstream changes and community tooling

Upstream [the-shop/mitnc](https://github.com/the-shop/mitnc) `main` now points to [ae1b101](https://github.com/the-shop/mitnc/commit/ae1b101db4b537710ae8634c95a265a903932d22), the documentation-only merge of PR #230 on 2026-12-28. That PR adds only upstream `docs/COUNTERMEASURES.md` and `templates/tdmrep.json`; it does not change LICENSE or frozen MITNC-1.0. Issue #227 closed after a maintainer reply clarified the narrow ephemeral-inference exception in v1.1, conduct-based status without a registry, and the 30-day public-cure mechanism. See Section 16 of [UPSTREAM.en.md](UPSTREAM.en.md).

### New directory resource and community proposals

- The new `templates/tdmrep.json` is an optional self-hosted deployment example, not license text, not one of the 30 license templates, and not evidence that this GitHub repository has deployed a reservation. Adopters may copy it to `/.well-known/tdmrep.json` on a host they control, adapt its location rules, and verify the live HTTP response. TDMRep is not access control or legal analysis.
- The deployment verification, third-party SPDX preservation, hosting-platform ToS boundaries and release-provenance ideas from merged upstream PR #230 are reflected in the bilingual adoption guides.
- The derived-material, embedding/index, data-broker, multi-tier intermediary, third-party-hosted Claude, no-automatic-ZDR-exception and results-only proxy-evaluation themes from PR #58 are already addressed by the current NA-STRICT-1.0 definitions and §§2.6, 3.2–3.4, and 4.1–4.3. This update avoids duplicate stacking and does not change the published strict edition.
- Newly sampled independent tools include [CTanNH/mit-minus](https://github.com/CTanNH/mit-minus), [wwxxzz666/open-knowledge-mitnc](https://github.com/wwxxzz666/open-knowledge-mitnc), [manuelpaulo/awesome-mitnc](https://github.com/manuelpaulo/awesome-mitnc), [no-claude/guard](https://github.com/no-claude/guard), [nagisanzenin/mitnc-pulse](https://github.com/nagisanzenin/mitnc-pulse), and [alesha-pro/mitnc-radar](https://github.com/alesha-pro/mitnc-radar). They are independent generators, migration tools, adopter indexes or scanner projects—not upstream official license text. Their metrics and scan findings are not generalized as universal facts, and none is integrated into this repository.
- Issue #211's behavioral-reciprocity discussion and Issue #233's suggestion to include other companies remain separate policy directions; the current NA family remains Anthropic-specific. A future vendor-neutral rule would need its own name, version, LicenseRef, canonical addendum and complete template matrix.

The project's differentiators remain 15 official base-license families, 30 complete opt-in templates, one canonical addendum per edition, pinned SPDX source checks, pinned-SHA/no-overwrite installation, offline regression tests, multilingual adoption documentation, and transparent status/legal/technical boundaries. Thanks to [yun1091724578](https://github.com/yun1091724578) and upstream maintainer [lotar](https://github.com/lotar) for the PR #230 / Issue #227 work and clarification, and to the independent tool authors above for publishing approaches worth reviewing. Acknowledgements are not endorsements or adoption of their full license text.


## 7. Anthropic investment-network extension and latest policy

The current project version is **1.1.467**: the upstream baseline is 1.1 and the third component is the total number of commits reachable from this repository's HEAD (464 at this commit). Each subsequent main-branch commit increments that component by one. See [VERSIONING.md](VERSIONING.md). It is not an upstream release, Git tag or commit hash.

The cross-provider AI addenda previously introduced during version 1.1.461 have been withdrawn and removed. Current optional extensions are [NA-ANTHROPIC-NETWORK-1.1.467](../licenses/NA-ANTHROPIC-NETWORK-1.1.467-ADDENDUM.md) for one complete NA-1.1.467 base template, and [NA-ANTHROPIC-NETWORK-STRICT-1.1.467](../licenses/NA-ANTHROPIC-NETWORK-STRICT-1.1.467-ADDENDUM.md) for one complete NA-STRICT-1.1.467 base template. Both preserve the specific Anthropic target while extending the Excluded Party network to Anthropic investors, those investors' other portfolio companies, and current/former network personnel. No general closed-model ban is added.

The network definition deliberately has no minimum investment percentage or passive diversified-fund exception. It can therefore reach publicly traded portfolio companies where a covered investor holds a qualifying interest. Mere family, social or political association is not enough; the claimed connection must meet a defined legal/financial/role test and have verifiable evidence. See the bilingual [AI scope and reciprocity decision](AI-SCOPE-AND-RECIPROCITY.md).

Latest upstream snapshot (2026-12-29): upstream main remains the only official branch at ae1b101. PR #230 merged documentation/TDMRep changes only; Issue #227 closed after maintainer interpretation. Issue #234 contains a renewed community preference for explicit No-Claude naming; Issues #90 and #211 remain contested, Issue #233 remains under-defined, and PR #54 remains an open community-tool proposal. PRs #195, #201, #214, #217 and #229 remain unmerged. None of these discussions makes a blanket closed-AI ban an upstream rule. Representative Fork and tool acknowledgements are recorded in [UPSTREAM.en.md](UPSTREAM.en.md); the sample is not exhaustive.


## Current release review — 1.1.467 (2026-12-29)

The current catalog contains 30 complete, selectable templates: 15 standard and 15 strict. Each template retains its corresponding original license section byte-for-byte and ends with the exact canonical addendum for its edition. The 1.1.467 standard addendum adds an explicit, rights-limited rule for knowing output-only and derived-signal laundering; the strict addendum itemizes synthetic corpora, embeddings/indexes, tokenizer artifacts, model adapters/weights, reinforcement-learning trajectories, preference/reward signals, evaluation traces, scores, error analyses, red-team reports, patches, summaries, metadata and training recipes. The rule addresses intentional commission, funding, procurement or routing for an Excluded Party even where only results reach it, without asserting that every output is copyrightable or owned by the Rights Holder.

**Project advantages:** (1) one source-of-truth addendum per edition, mirrored exactly in all 15 family templates; (2) the official base license is kept separate from the project-authored restriction text and validated against pinned SPDX List v3.29.0; (3) the same 15 families are available at two opt-in strictness levels; (4) full bilingual adoption, compatibility, legal and installation guidance; (5) reproducible versioning and CI checks for all 30 templates and their LicenseRefs; and (6) explicit boundaries for CC0/Unlicense, copyleft, contribution authority, hidden routing, ZDR and third-party intermediaries. None of these features guarantees enforceability or technical prevention.

**Acknowledgements and reviewed community work:** the foundational No-Claude/No-Anthropic concept comes from [The Shop / MITNC](https://github.com/the-shop/mitnc); original license-source verification relies on the [SPDX License List](https://github.com/spdx/license-list-data). The project reviewed upstream PR #230's TDMRep deployment and provenance documentation, PR #54's dry-run/backups/atomic-ref history-scrubbing safeguards, PRs #58/#89's strict indirect-benefit and derived-output proposals, PR #214's LicenseRef/scanner naming concerns, and Issue #12's optional purpose worksheet. Selected ideas are adapted or acknowledged; no unmerged proposal is represented as official upstream policy. The independent [no-claude/guard](https://github.com/no-claude/guard) tool is not integrated and never rewrites adopter history automatically.

**Branch and upstream comparison:** upstream `the-shop/mitnc` has only the `main` branch at `ae1b101` in the checked snapshot. A sample of related forks (`manuelpaulo/awesome-mitnc`, `no-claude/guard`, `nagisanzenin/mitnc-pulse`, `alesha-pro/mitnc-radar`, `Galygious/mitnc`, `CTanNH/mit-minus`, `jiwangyihao/no-anthropic-licenses`, and `d2e2f2/vnac-license`) also exposed only `main` in the branch listings checked; this sample is not exhaustive. In this repository, the three stale branches are diverged from main: `docs/upstream-review-2026-12-29` is 22 ahead / 3 behind, `docs/versioning-by-commit-count` is 1 ahead / 2 behind, and `licenses/unified-templates-1-4-strict-1-1` is 1 ahead / 1 behind. Their useful material is either already in main or superseded; they should not be merged wholesale.
