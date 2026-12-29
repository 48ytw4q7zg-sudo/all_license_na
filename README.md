**Language:** [English](README.md) · [简体中文](readmes/README.zh-CN.md) · [हिन्दी](readmes/README.hi.md) · [Español](readmes/README.es.md) · [العربية](readmes/README.ar.md) · [Français](readmes/README.fr.md) · [বাংলা](readmes/README.bn.md) · [Português](readmes/README.pt.md) · [Bahasa Indonesia](readmes/README.id.md) · [اردو](readmes/README.ur.md) · [繁體中文](readmes/README.zh-TW.md)

# all_license_na

**30 complete, opt-in custom templates across 15 official license families: 15 NA-1.1.466 editions and 15 stricter NA-STRICT-1.1.466 editions. Each keeps the corresponding official license text unchanged and appends a project-maintained, unified restriction addendum.**

[![Repository license: GPL-3.0-only](https://img.shields.io/badge/Repository%20license-GPL--3.0--only-blue.svg)](LICENSE)
[![Example template: MITNA-1.1.466](https://img.shields.io/badge/Example%20template-MITNA--1.1.466-red.svg)](licenses/MIT_NA.md)
[![Version](https://img.shields.io/badge/version-1.1.466-informational.svg)](docs/VERSION)
[![declauded](https://raw.githubusercontent.com/delip/declauded/main/declauded.svg)](https://github.com/delip/declauded)

**Project version:** 1.1.466 · **Standard custom edition:** NA-1.1.466 · **Optional strict edition:** NA-STRICT-1.1.466 · **Legacy opt-in variant:** NA-1.2 + CS-1.0 · **NA-edition author:** Qxw · [Changelog](docs/CHANGELOG.md)

**Anthropic network scope update (1.1.461):** This project remains specifically No Anthropic / No Claude. The new [NA-ANTHROPIC-NETWORK-1.1.466 addendum](licenses/NA-ANTHROPIC-NETWORK-1.1.466-ADDENDUM.md) extends the Excluded Party network to Anthropic investors, their other portfolio companies, and current/former personnel in those entities. The stricter [NA-ANTHROPIC-NETWORK-STRICT-1.1.466 addendum](licenses/NA-ANTHROPIC-NETWORK-STRICT-1.1.466-ADDENDUM.md) applies the same network exclusion to the strict base edition. The investment test has no minimum investment percentage or general passive-fund exception: a qualifying small holding can bring another portfolio company, including a public company, into scope. Family, friendship or social contact alone is not enough; a defined investment, ownership, control, governance, employment or agency link must be evidenced. No blanket closed-AI ban is introduced: unrelated AI providers remain outside the restriction unless they independently meet the Anthropic-network definitions or knowingly route the Work to Anthropic. These are append-only modules, not stand-alone licenses; use a composite LicenseRef and preserve the complete base text. See the [scope and investment-network decision](docs/AI-SCOPE-AND-RECIPROCITY.md).


**Upstream follow-up (2026-12-29, refreshed review):** Upstream `main` remains its only official branch at `ae1b101`. PR #230 merged documentation/TDMRep deployment guidance only. PR #237, submitted from this repository, remains open and unmerged; PRs #89 and #58 were closed unmerged. Issue #211's behavior-based reciprocity and Issue #233's multi-vendor expansion remain unadopted; Issue #234 records community support for explicit No-Claude language. The current 1.1.466 text borrows the narrow results-only / derived-signal drafting ideas from PRs #58/#89 without importing their unmerged licenses. The upstream `no-claude/guard` PR #54 remains a separate tool proposal; its dry-run, backup, atomic-ref and rollback safeguards are documented but the tool is not integrated. Representative fork branch checks found `main` only; this was a sample, not a complete fork audit. See the dated [upstream research log](docs/UPSTREAM.en.md).

**1.1.466 policy clarification:** The common addenda now explicitly address knowing results-only proxy arrangements and derived signals—synthetic corpora, embeddings/indexes, tokenizer artifacts, adapters/weights, RL trajectories, preference/reward data, evaluation traces, benchmark scores, error analyses and training recipes. The clause is limited to knowing conduct involving the Work or Protected Material and rights actually controlled by the Rights Holder; it does not presume every model output is copyrightable or owned. Every one of the 30 standard/strict templates uses its matching unified addendum; the original license text remains byte-preserved against the pinned SPDX source.

**Repository:** [48ytw4q7zg-sudo/all_license_na](https://github.com/48ytw4q7zg-sudo/all_license_na) · **Upstream:** [the-shop/mitnc](https://github.com/the-shop/mitnc)

> This repository provides license texts and adoption documentation. It is not a runtime tool, crawler blocker or technical access-control system. Each NA template is a custom **source-available** license text, not an unmodified standard license or an OSI-approved open-source license. Read the complete selected file and [LEGAL.md](docs/LEGAL.md) before adopting it.

**Project map and credits:** [Repository structure, project strengths and acknowledgements](docs/PROJECT-OVERVIEW.md) · [Optional TDMRep deployment manifest](templates/tdmrep.json) · [License scanner and SBOM compatibility](docs/LICENSE-SCANNER-COMPATIBILITY.md) · [Project purpose and review criteria](docs/PROJECT-PURPOSE.md) · [Versioning policy](docs/VERSIONING.md) · [License-family compatibility matrix](docs/LICENSE-COMPATIBILITY-MATRIX.md) · [Optional adopter purpose worksheet](docs/PURPOSE-TEMPLATE.md) · [NA-STRICT-1.1.466 edition guide](docs/STRICT-PROFILE.md) · [Upstream/Fork research](docs/UPSTREAM.en.md) · [Policy decisions and compatibility risks](docs/POLICY-DECISIONS.md) · [Exclusion register and scope record](docs/EXCLUSION-REGISTER.md) · [Contribution governance](docs/GOVERNANCE.md) · [Robotic-derived network indicators and deployment limits](docs/NETWORK-INDICATORS.md).

---

## Current template release — 1.1.466

The 15 standard templates now use the unified `NA-1.1.466` addendum; the 15 strict templates use `NA-STRICT-1.1.466`. Both canonical addenda carry the complete project version: the first two components follow the upstream MITNC baseline, and the third equals the number of Git commits reachable from this repository. Every project commit must update the version, both canonical masters, both optional Anthropic network modules, all 30 complete templates and their custom LicenseRefs in the same commit. Official SPDX base-license text remains verbatim. Earlier addenda and their templates remain preserved as historical snapshots. Review the [license-family compatibility matrix](docs/LICENSE-COMPATIBILITY-MATRIX.md) before choosing a base family.

---

## 1. What this project is

all_license_na adapts the NO CLAUDE / NO ANTHROPIC licensing idea introduced by [the-shop/mitnc](https://github.com/the-shop/mitnc) into two separately selectable multi-template editions. The 15 NA-1.1.466 templates and 15 NA-STRICT-1.1.466 templates each preserve the corresponding original license text verbatim and append the shared addendum for that edition. The original grant and project-authored restrictions remain distinguishable so adopters can review the source license, custom terms, identifier and provenance separately.

The 15 standard NA-1.1.466 templates cover:

- **Permissive licenses:** MIT, Apache-2.0, BSD-2-Clause, BSD-3-Clause, BSL-1.0, ISC and zlib.
- **Public-domain dedication / waiver instruments:** CC0-1.0 and Unlicense.
- **Strong copyleft:** GPL-2.0, GPL-3.0 and AGPL-3.0.
- **Weak copyleft:** LGPL-2.1, MPL-2.0 and EPL-2.0 (with file-level copyleft mechanisms in MPL and EPL).

### The key NA-1.1.466 distinction: a restriction tied to the Work

NA-1.1.466 is not a blanket rule that permanently disqualifies every person who has ever used Claude. It is a restriction tied to the particular Work and the rights governed by the addendum.

A person or entity that **knowingly submits, uploads, connects, retrieves, or causes the covered Work or Protected Material to be accessed or processed through an Anthropic Product or Service** is an Excluded Party with respect to that Work. There is no independent-user exception for knowingly processing the covered Work through Claude or another Anthropic Product or Service. By contrast, using an Anthropic product in an unrelated context does not, by itself, permanently exclude that person from licensing unrelated works.

The addendum's defined terms matter. “Knowingly” includes actual knowledge or deliberate continuation after clear and specific notice; it does not automatically capture genuinely undisclosed third-party routing where the person neither knew nor reasonably could have known and did not direct or authorize the routing. The text also distinguishes ordinary partner, vendor or customer relationships from specifically defined targeted activity. Merely hosting or publishing the Work in a public repository, package registry or website does not, by itself, constitute a knowing pass-through or grant an implied license to an Excluded Party.

The public license makes no grant to an Excluded Party, whether royalty-free or commercial, and no permission is implied by public hosting, indexing, package-registry availability or possession of a copy. A repository owner, maintainer, uploader, contributor, employer or account holder is not automatically the Rights Holder for every item in a repository. A claim of ownership by one of those persons does not itself authorize an Excluded Party to access or process the Work, even at a user's request or for a fee. Any separate permission must come from the actual Rights Holder, or a representative with documented authority, through a specific written agreement identifying the Work, the rights granted and the authorized party.

The 1% rule and the control test are separate. More than 1% of direct or indirect beneficial ownership, equity, voting, profit or economic interests can trigger the ownership-based definition; control can independently trigger exclusion regardless of the percentage held. The text also addresses persons with more than 1% beneficial ownership in Anthropic or governance rights such as board appointment or veto rights. A person acting only as custodian, fund administrator or passive holder for a diversified pooled investment vehicle, without beneficial ownership or governance rights, is not excluded solely for that administrative role.

The named Anthropic Product or Service definition includes Claude, Claude Code, Claude API, Anthropic Console, Claude Desktop and successor or rebranded services. Names such as Opus, Sonnet, Haiku, Mythos or Fable are included only when they identify an Anthropic model, product, service or system; those names alone do not establish separate corporate affiliates. A repository owner, maintainer, uploader, employer, contributor or account holder is not automatically the Rights Holder for every item in a repository. A claim of ownership does not itself grant an Excluded Party permission; a separate grant must come from the actual Rights Holder or a representative with documented authority.

NA-1.1.466 further addresses:

- **Ownership and control:** more than 1% direct or indirect beneficial ownership, equity, voting, profit or economic interests are addressed separately from control. Actual control can also arise through governance rights, board appointment, veto rights, management agreements or equivalent powers, regardless of the percentage held.
- **Targeted activity and intermediaries:** defined funding, commissioning, agency, procurement, project-specific direction and intermediary activity; ordinary commercial relationships alone do not automatically trigger exclusion.
- **Anti-circumvention and no laundering:** specified shell-company, intermediary, routing and transfer arrangements cannot be used knowingly to evade the addendum.
- **Verification and privacy:** representations, reasonable records and rights-holder review are addressed in the text. The license itself does not require a third-party tracking pixel, telemetry callback or verification URL.
- **Distribution and flow-down:** notices, the applicable LicenseRef identifier and provenance must be passed on as required by the selected template.
- **Prior grants and technical limits:** the text addresses prior licenses, its effective date and no retroactive revocation of previously granted irrevocable rights, as well as termination, cure, severability and automated agents; it does not claim to technically prevent access, scraping or training.

The exact definitions, thresholds, carve-outs and obligations are in the selected license file. This overview is not a substitute for that text.

### Project purpose and review

This repository exists to give rights holders a reviewable, consistent set of optional custom-license templates—not to claim that excluding a named provider automatically benefits the public. The restrictions can impose real costs on independent developers, researchers and small teams, especially the Work-specific processing rule. Intended beneficiaries, affected parties, alternatives, failure criteria and retirement considerations are recorded in [PROJECT-PURPOSE.md](docs/PROJECT-PURPOSE.md). Adopters may complete or omit the separate [PURPOSE-TEMPLATE.md](docs/PURPOSE-TEMPLATE.md); it is not a license clause, certification or proof of proportionality.

### A quick adoption path

1. Read Section 2 and decide whether the policy and trade-offs fit your project.
2. Select one base license from the [license matrix](#3-license-matrix).
3. Follow [INSTALLATION.md](docs/INSTALLATION.md) to install the file, replace only the applicable copyright placeholders and retain the complete license text.
4. Identify the complete custom license and its LicenseRef identifier in your README, NOTICE and package metadata.
5. Review [LEGAL.md](docs/LEGAL.md), especially for commercial distribution or cross-jurisdiction use.

---

## 2. Why choose this project instead of upstream MITNC or another fork?

The project does not claim that every fork is inferior, that it has the largest license catalog, or that its terms are legally enforceable everywhere. Its proposition is specific: **15 familiar original license families, each available in two separately selectable custom editions—NA-1.1.466 and NA-STRICT-1.1.466—with the official source text kept verbatim and one identical project-authored addendum per edition.**

### Where the idea comes from

The current upstream license is [MIT + No Capture License (MITNC-1.1)](https://github.com/the-shop/mitnc), not MITNC-1.0. MITNC-1.1 is **conduct-based and platform-agnostic**: its Excluded Party test requires defined model-training/commissioning conduct plus specified asymmetric research restrictions or exclusive capability gating, subject to express safe harbors. It does not name Anthropic as the sole excluded provider. Its §2(d) also permits a narrow, independent-user route for ephemeral session-scoped inference at third-party AI services, without granting the service retention or training rights. The older [MITNC-1.0](https://github.com/the-shop/mitnc/blob/main/versions/MITNC-1.0/LICENSE) is frozen historical No-Claude text and should not be described as the current upstream policy.

all_license_na intentionally takes a different, explicitly Anthropic-targeted route: 15 base-license families with NA-1.1.466 and NA-STRICT-1.1.466, plus separate optional network addenda extending the defined Anthropic exclusion to investors, their portfolio companies and current/former network personnel. The network modules have no minimum investment threshold or general passive-fund exception; they are intentionally broad and may include listed portfolio companies through a small qualifying holding. They are optional append-only modules, not standalone licenses, and require the appropriate composite LicenseRef. This repository does not claim that its policy is upstream consensus or that every combination is enforceable.

**Current upstream status (2026-12-29):** Upstream `main` remains the only official branch and points to [`ae1b101`](https://github.com/the-shop/mitnc/commit/ae1b101db4b537710ae8634c95a265a903932d22). [PR #230](https://github.com/the-shop/mitnc/pull/230) merged on 2026-12-28 and changed deployment documentation/TDMRep materials only; neither the current `LICENSE` nor frozen 1.0 text changed. [Issue #227](https://github.com/the-shop/mitnc/issues/227) closed after the maintainer explained the deliberate No-Capture shift, the narrow §2(d) inference exception and the 30-day public cure mechanism. The latest comment on [Issue #234](https://github.com/the-shop/mitnc/issues/234) continues to argue for explicit No-Claude naming; this remains community opinion, not a new upstream amendment. [PR #54](https://github.com/the-shop/mitnc/pull/54) remains open; its fork branch now documents dry-run, backup, atomic ref-update, rollback and tree/signature safeguards for optional history rewriting. The external tool is not integrated here. See [UPSTREAM.en.md](docs/UPSTREAM.en.md) for the current sampled review.

### Main differences

| Dimension | Upstream the-shop/mitnc | Representative community branches / adjacent projects | all_license_na |
|---|---|---|---|
| Base-license choice | Current MITNC-1.1 is one MIT-style custom license; MITNC-1.0 is frozen historical text | PR #201 proposed extra base families; some were already present in SPDX or this project, while PatentNC is independently drafted | 15 official SPDX base-license families, each with a standard NA-1.1.466 and optional NA-STRICT-1.1.466 complete template |
| Excluded-party trigger | MITNC-1.1 uses a behavior-based Controlled Group test: model training/commissioning plus asymmetric research restriction or VIP gating, subject to safe harbors | Community discussion includes both company-named No-Claude views and broader No-Capture / reciprocity proposals | NA remains explicitly Anthropic-targeted; optional network addenda cover defined investors, portfolio entities and current/former personnel |
| Independent-user inference | MITNC-1.1 §2(d) permits a narrow independent-user path for ephemeral third-party session inference, with no extra retention/training grant; MITNC-1.0 had a broader non-Anthropic-purpose tool-choice clause | PNAL proposes a different permissive architecture and a ZDR path; it is not an upstream standard amendment | NA-1.1.466 has no independent-user exception for knowingly processing this Work through Anthropic; unrelated Claude use is not a permanent identity ban |
| Optional stricter edition | MITNC-1.1 has no corresponding full project-lifecycle strict edition in its current single license; strict variants remain separate proposals | LeonardoKidd / DeepSpaceGo strict proposals and PR #214's PNAL design are independent, not merged upstream terms | NA-STRICT-1.1.466 is a separately selectable full template and prohibits Anthropic product/service use through the Licensed Project lifecycle; network-strict is a separate optional addendum |
| Investment / personnel network | MITNC-1.1 does not use a named Anthropic-only investor blacklist | Issue #52 and the newer network proposals debate any-shareholder exclusions and proof problems | Optional NA network modules deliberately use no minimum investment percentage and no general passive-fund exception; the evidence requirement and public-company impact are disclosed |
| Targeted activity and intermediaries | Covers Anthropic-directed activity and defined actors under the upstream wording | Some branches add more explicit commission, result-delivery or intermediary language | NA-1.1.466 defines targeted funding, commissioning, agency and intermediary activity, while ordinary partner/vendor/customer status alone is not automatically enough |
| Source-sharing extension | CS-1.0 source-sharing is not the central MITNC-1.0 condition | Some proposals explore stricter opt-in conditions | Separate legacy NA-1.2 + CS-1.0 materials are retained; they are not silently added to the 15 current NA-1.1.466 templates |
| Installation and package metadata | Upstream README provides adoption instructions; PR #57 proposes Hub metadata and PR #62 improves fail-safe installation | Forks add an optional tracking endpoint, adoption metrics and tools such as license-switch | Shared POSIX/PowerShell non-overwrite guidance, reproducible SHA instructions, UTF-8 placeholder handling, ecosystem metadata and Hugging Face custom-license fields, plus validation across the template set |
| Maintenance | Maintained in the upstream repository | Varies by fork and independent project | Versioned templates, validation script, GitHub Actions, contribution guidance and a separate upstream-research record |

### Representative upstream branches checked

The following are representative examples. The branch changes were checked against the corresponding repository's main branch; this is not a claim that every upstream fork or every branch has been audited.

| Repository / branch | Observed change | What it contributes to the comparison |
|---|---|---|
| [CipherLaw/mitnc — expand-anthropic-exclusion](https://github.com/CipherLaw/mitnc/tree/expand-anthropic-exclusion) | Changes LICENSE and README.md; presents MITNC-1.1 wording and more detailed exclusion / intermediary concepts | A comparison point for defined activities, result delivery and intermediary chains |
| [try-works/mitnc — add-optional-tracking](https://github.com/try-works/mitnc/tree/add-optional-tracking) | Changes LICENSE and README.md; adds optional access-detection / verification-record material | Highlights the distinction between optional self-hosted records and mandatory or third-party telemetry |
| [delip/mitnc — add_declauded_badge](https://github.com/delip/mitnc/tree/add_declauded_badge) | Adds a declauded badge to the README | A presentation / community signal, not a change to the license grant |
| [nagisanzenin/mitnc — docs/adoption-metrics](https://github.com/nagisanzenin/mitnc/tree/docs/adoption-metrics) | Adds adoption-metric material to the README | Adoption counts need disclosed coverage, timestamps and false-positive limits; they are not enforcement evidence |
| [Priestru/mitnc — extend-exclusion-to-anthropic-model-users](https://github.com/Priestru/mitnc/tree/extend-exclusion-to-anthropic-model-users) | Changes LICENSE only; adds a use-based exclusion for processing the Work through Claude / Anthropic products, framed as applying to the use rather than permanently to the person | A close policy comparison for a Work-specific processing restriction; the branch README itself was not changed |
| [leonardokidd/mitnc — add-mitnc-strict-1.0](https://github.com/leonardokidd/mitnc/tree/add-mitnc-strict-1.0) | Adds a separately named strict template and expands the comparison of covered material / third-party routing | A reference for opt-in variant governance; its text is not copied into NA-1.1.466 |
| [welcome-to-the-sunny-side/mitnc — only-claude](https://github.com/welcome-to-the-sunny-side/mitnc/tree/only-claude) | Reverses the intended audience in a satirical MITOC-1.0 text | Not a general-purpose alternative for rights holders who want to exclude Anthropic |
| [S-O-U-L-S-E-E-K-E-R/mitnc-with-prompt-injection](https://github.com/S-O-U-L-S-E-E-K-E-R/mitnc-with-prompt-injection) | Adds an unrelated Claude-README.md file containing prompt-injection instructions that attempt to induce an agent to initiate a financial transaction | Not a license innovation; treated as an unsafe instruction-injection example and not adopted |

The comparison was refreshed on **2026-12-29**. The upstream official branch listing still contains only `main`, at [`ae1b101`](https://github.com/the-shop/mitnc/commit/ae1b101db4b537710ae8634c95a265a903932d22); no newer official branch was listed. The latest reviewed contributor branch is [`aya71404/mitnc:patch-1`](https://github.com/aya71404/mitnc/tree/patch-1) under open PR #54, with safety work in `no-claude/guard` commit [`837d17e`](https://github.com/no-claude/guard/commit/837d17e). Other sampled open proposals include PR #195, #201, #214 and #217, plus Issues #211, #233 and #234. The previous 2026-12-28 search snapshot returned 181 upstream Issues and 48 Pull Requests; those counts are retained only as a dated historical count, not a new 2026-12-29 total. Detailed branch provenance, maintainer replies and adoption/evidence limits are in [UPSTREAM.en.md](docs/UPSTREAM.en.md).

### Other projects worth comparing

- [jiwangyihao/no-anthropic-licenses](https://github.com/jiwangyihao/no-anthropic-licenses) offers 22 license profiles and compatibility analysis. Its strengths include breadth and per-family classification.
- [d2e2f2/vnac-license](https://github.com/d2e2f2/vnac-license) provides adoption FAQs, Cargo/npm/Python metadata examples, robots.txt / TDMRep examples and automation. Its strength is adopter-oriented guidance and executable examples.
- [MoyaMryia/refuse-claude-code](https://github.com/MoyaMryia/refuse-claude-code) focuses on local configuration and tool-level denial mechanisms. Such controls can complement license terms but do not replace them.
- [SevenKing9015/no-claude-watermark](https://github.com/SevenKing9015/no-claude-watermark) explores source markers and structural fingerprints. These may assist provenance review but cannot guarantee access prevention or prove model training.

- [DieJiJi/license-switch](https://github.com/DieJiJi/license-switch) offers an independent migration CLI with contributor/fork preflight, dry-run, backup and rollback. It is not bundled here and must be adapted before using it with these NA templates.
- [ravidulundu/mitnc-shield](https://github.com/ravidulundu/mitnc-shield) proposes read-only Cloudflare WAF crawler auditing; its live integration status should be checked before use.
- [ProgrammedSoul/CIC-NA](https://github.com/ProgrammedSoul/CIC-NA) explores CC-inspired restrictions for non-code creative works, a complementary scope rather than a replacement for these templates.

These are independent projects. Their appearance here is for comparison and acknowledgement, not affiliation or endorsement.

### When to choose upstream, this project, or a technical control

- **Choose upstream MITNC** when one MIT-style grant is sufficient and its policy boundaries match your intended use.
- **Choose all_license_na** when you want one of 15 original license families with a choice between the standard NA-1.1.466 Work-specific processing restriction and the stricter NA-STRICT-1.1.466 project-lifecycle restriction.
- **Use technical access controls as well** when your goal is to prevent a local agent, process or service from reading files. A license cannot technically block public downloads, scraping or model processing.

---

## 3. License matrix

The 15 standard templates in this first matrix use **NA-1.1.466**. Their common project-authored addendum is maintained in [NA-1.1.466-ADDENDUM.md](licenses/NA-1.1.466-ADDENDUM.md) and reproduced identically in all 15 complete templates. The original SPDX identifier describes the reproduced base text; the custom `LicenseRef-` identifies the complete combination. Do not identify the complete custom template solely by the original standard SPDX identifier.

> **High-risk compatibility notice:** The CC0-1.0 and Unlicense combinations reproduce public-domain dedication / waiver language. Additional NA restrictions may not bind rights already waived, dedicated or irrevocably granted. These four combinations (standard and strict) are **not recommended when enforceable exclusion is the objective**. The official source text is intentionally not rewritten. See [POLICY-DECISIONS.md](docs/POLICY-DECISIONS.md).

| File | Original license | Original SPDX identifier | Custom identifier |
|---|---|---|---|
| [Apache-2.0_NA.md](licenses/Apache-2.0_NA.md) | Apache License 2.0 | Apache-2.0 | LicenseRef-Apache-2.0NA-1.1.466 |
| [GPL-3.0_NA.md](licenses/GPL-3.0_NA.md) | GNU General Public License v3.0 | GPL-3.0-only | LicenseRef-GPL-3.0NA-1.1.466 |
| [MIT_NA.md](licenses/MIT_NA.md) | MIT License | MIT | LicenseRef-MITNA-1.1.466 |
| [BSD-2-Clause_NA.md](licenses/BSD-2-Clause_NA.md) | BSD 2-Clause Simplified License | BSD-2-Clause | LicenseRef-BSD-2-Clause-NA-1.1.466 |
| [BSD-3-Clause_NA.md](licenses/BSD-3-Clause_NA.md) | BSD 3-Clause New / Revised License | BSD-3-Clause | LicenseRef-BSD-3-Clause-NA-1.1.466 |
| [BSL-1.0_NA.md](licenses/BSL-1.0_NA.md) | Boost Software License 1.0 | BSL-1.0 | LicenseRef-BSL-1.0NA-1.1.466 |
| [CC0-1.0_NA.md](licenses/CC0-1.0_NA.md) | Creative Commons Zero v1.0 Universal | CC0-1.0 | LicenseRef-CC0-1.0NA-1.1.466 |
| [EPL-2.0_NA.md](licenses/EPL-2.0_NA.md) | Eclipse Public License 2.0 | EPL-2.0 | LicenseRef-EPL-2.0NA-1.1.466 |
| [AGPL-3.0_NA.md](licenses/AGPL-3.0_NA.md) | GNU Affero General Public License v3.0 | AGPL-3.0-only | LicenseRef-AGPL-3.0NA-1.1.466 |
| [GPL-2.0_NA.md](licenses/GPL-2.0_NA.md) | GNU General Public License v2.0 | GPL-2.0-only | LicenseRef-GPL-2.0NA-1.1.466 |
| [LGPL-2.1_NA.md](licenses/LGPL-2.1_NA.md) | GNU Lesser General Public License v2.1 | LGPL-2.1-only | LicenseRef-LGPL-2.1NA-1.1.466 |
| [ISC_NA.md](licenses/ISC_NA.md) | ISC License | ISC | LicenseRef-ISCNA-1.1.466 |
| [MPL-2.0_NA.md](licenses/MPL-2.0_NA.md) | Mozilla Public License 2.0 | MPL-2.0 | LicenseRef-MPL-2.0NA-1.1.466 |
| [Unlicense_NA.md](licenses/Unlicense_NA.md) | The Unlicense | Unlicense | LicenseRef-Unlicense-NA-1.1.466 |
| [Zlib_NA.md](licenses/Zlib_NA.md) | zlib License | Zlib | LicenseRef-ZlibNA-1.1.466 |

### Naming convention

File names now use the original SPDX short identifier followed by `_NA.md`, making the custom edition visually distinct from the unmodified base license. Examples include `MIT_NA.md`, `Apache-2.0_NA.md`, `GPL-3.0_NA.md`, `BSD-2-Clause_NA.md` and `Unlicense_NA.md`. The custom SPDX identifiers remain unchanged and begin with `LicenseRef-`.

### Optional stricter edition: NA-STRICT-1.1.466

The project provides a second, opt-in edition across the same 15 original license families. The CC0-1.0 and Unlicense strict combinations carry the public-domain compatibility warning above and are not recommended for exclusion enforcement. Select **one complete template** according to the policy you want: the existing `*_NA.md` file (NA-1.1.466) or its stricter `*_NA_STRICT.md` counterpart (NA-STRICT-1.1.466). Do not combine both editions on the same copy.

All 15 strict templates reproduce the same corresponding original license section without changing its wording, then append the exact same project-authored [NA-STRICT-1.1.466 Addendum](licenses/NA-STRICT-1.1.466-ADDENDUM.md). The standalone addendum file is the canonical source copy; the complete license to adopt is one of the 15 full `*_NA_STRICT.md` files. The CC0 and Unlicense strict files are retained for source comparison but are high-risk compatibility options, not recommended for enforceable exclusion.

| Original license family | Complete strict template | Custom identifier |
|---|---|---|
| MIT | [MIT_NA_STRICT.md](licenses/MIT_NA_STRICT.md) | `LicenseRef-MITNA-Strict-1.1.466` |
| Apache-2.0 | [Apache-2.0_NA_STRICT.md](licenses/Apache-2.0_NA_STRICT.md) | `LicenseRef-Apache-2.0NA-Strict-1.1.466` |
| BSD-2-Clause | [BSD-2-Clause_NA_STRICT.md](licenses/BSD-2-Clause_NA_STRICT.md) | `LicenseRef-BSD-2-Clause-NA-Strict-1.1.466` |
| BSD-3-Clause | [BSD-3-Clause_NA_STRICT.md](licenses/BSD-3-Clause_NA_STRICT.md) | `LicenseRef-BSD-3-Clause-NA-Strict-1.1.466` |
| BSL-1.0 | [BSL-1.0_NA_STRICT.md](licenses/BSL-1.0_NA_STRICT.md) | `LicenseRef-BSL-1.0NA-Strict-1.1.466` |
| CC0-1.0 | [CC0-1.0_NA_STRICT.md](licenses/CC0-1.0_NA_STRICT.md) | `LicenseRef-CC0-1.0NA-Strict-1.1.466` |
| EPL-2.0 | [EPL-2.0_NA_STRICT.md](licenses/EPL-2.0_NA_STRICT.md) | `LicenseRef-EPL-2.0NA-Strict-1.1.466` |
| AGPL-3.0 | [AGPL-3.0_NA_STRICT.md](licenses/AGPL-3.0_NA_STRICT.md) | `LicenseRef-AGPL-3.0NA-Strict-1.1.466` |
| GPL-2.0 | [GPL-2.0_NA_STRICT.md](licenses/GPL-2.0_NA_STRICT.md) | `LicenseRef-GPL-2.0NA-Strict-1.1.466` |
| GPL-3.0 | [GPL-3.0_NA_STRICT.md](licenses/GPL-3.0_NA_STRICT.md) | `LicenseRef-GPL-3.0NA-Strict-1.1.466` |
| LGPL-2.1 | [LGPL-2.1_NA_STRICT.md](licenses/LGPL-2.1_NA_STRICT.md) | `LicenseRef-LGPL-2.1NA-Strict-1.1.466` |
| ISC | [ISC_NA_STRICT.md](licenses/ISC_NA_STRICT.md) | `LicenseRef-ISCNA-Strict-1.1.466` |
| Zlib | [Zlib_NA_STRICT.md](licenses/Zlib_NA_STRICT.md) | `LicenseRef-ZlibNA-Strict-1.1.466` |
| MPL-2.0 | [MPL-2.0_NA_STRICT.md](licenses/MPL-2.0_NA_STRICT.md) | `LicenseRef-MPL-2.0NA-Strict-1.1.466` |
| Unlicense | [Unlicense_NA_STRICT.md](licenses/Unlicense_NA_STRICT.md) | `LicenseRef-Unlicense-NA-Strict-1.1.466` |

NA-STRICT-1.1.466 adds a separate project-lifecycle condition: no Anthropic product or service may be used in, by, for or in connection with the Licensed Project, including development, code review, build, test, deployment, runtime, hosting, maintenance and support. It also covers knowing third-party routing, has no ZDR/no-training/enterprise-plan shortcut, and uses no 1% minimum beneficial-ownership threshold. Unrelated use of Claude on unrelated material remains outside the Work-specific license restriction.

This is a custom source-available option, not an unmodified MIT/Apache/GPL/BSD/CC0/Unlicense license and not an OSI-approved open-source license. Additional restrictions may conflict with the Original License—especially GPL restrictions on additional terms and the public-domain dedication nature of CC0/Unlicense. Read [LEGAL.md](docs/LEGAL.md) and obtain qualified legal review before adoption.

### Separate legacy CS-1.0 materials

[MITna-cs.md](licenses/MITna-cs.md) and [NA-CS-1.0-addendum.md](licenses/NA-CS-1.0-addendum.md) are separate legacy materials based on **NA-1.2 + CS-1.0**. They are not part of the 15 current NA-1.1.466 base templates. The addendum was written for NA-1.2 base text and must not be appended to a current NA-1.1.466 template. The legacy files retain an LLM RESEARCH NOTICE; adopters must verify that the factual statement is true before using the legacy text.

---

## 4. Installation and adoption

Start with [INSTALLATION.md](docs/INSTALLATION.md) for the complete instructions, including safe installation, placeholder replacement, UTF-8 handling, package metadata, badges and reproducible references.

Do not use a one-line `curl -o LICENSE` command: it can truncate or replace an existing file and does not validate the selected custom identifier. Follow the pinned, temporary-file, no-overwrite procedure in [INSTALLATION.md](docs/INSTALLATION.md). Choose exactly one complete template.

For reproducible adoption, review the exact source revision and pin its full commit SHA. The repository's VERSION file states **1.1.466**, but a version string is not proof that a corresponding Git tag exists. The v1.3.0 tag is historical and points to the earlier NA-1.2 generation; do not use it as a pinned reference for current NA-1.1.466 templates.

---

## 5. Validation, maintenance and contribution

This repository includes a validation script, offline installer regression tests and a GitHub Actions workflow. CI checks all 15 NA-1.1.466 templates, all 15 NA-STRICT-1.1.466 templates, canonical addenda, byte-identical original-license sections, required attribution, legacy CS-1.0 files, the root GPL-3.0-only license, localized project introductions and safe installer behavior.

Contributions are welcome through the normal fork workflow:

1. Fork the repository and create a branch in your fork.
2. Make the change while preserving the complete original license text and required provenance.
3. Register any new template in both [README.md](README.md) and [README.zh-CN.md](readmes/README.zh-CN.md), and update the validator mapping where applicable.
4. Run python3 .github/scripts/validate.py.
5. Open a pull request and complete the repository's [PR checklist](.github/pull_request_template.md).

The maintained main branch is the project's baseline. Non-collaborators should push to their own forks and propose changes through pull requests; direct changes to the project's main branch are controlled by the repository owner.

### Required project attribution

The NA templates contain a project attribution and flow-down requirement. Forks, copies, modifications and redistributions must preserve the required source and author acknowledgement in the location and form specified by the selected license. The canonical attribution text is:

~~~text
Based on all_license_na: https://github.com/48ytw4q7zg-sudo/all_license_na
Author: Qxw
Upstream: MIT + NO CLAUDE License (MITNC-1.0), Copyright (c) 2026 The Shop — https://github.com/the-shop/mitnc
~~~

Do not remove, obscure or falsify the original license notices, the author-of-this-NA-edition line, the applicable addendum, the custom identifier or provenance. See [CONTRIBUTING.md](docs/CONTRIBUTING.md) and the selected license's flow-down section for the complete requirements.

### Adding a new base-license template

Use the official original license text from the [SPDX License List](https://spdx.org/licenses/) or its source data. Reproduce the source text verbatim, assign a unique LicenseRef-...NA-1.1.466 identifier, append the complete current NA-1.1.466 addendum, preserve the required attribution and provenance, and register the file in the English and Chinese matrices and the validator. Follow [CONTRIBUTING.md](docs/CONTRIBUTING.md) for the full procedure.

---

## 6. Additional practices and research

Optional technical practices can complement a license, but they do not amend the license or become license conditions merely by appearing in this README.

- **TDM opt-out and crawler preferences:** for websites you control, [ADOPTION.md](docs/ADOPTION.md) includes robots.txt, TDM Reservation Protocol and response-header examples. robots.txt does not govern GitHub-hosted repository contents.
- **Self-hosted verification records:** the project does not embed a third-party verification URL, tracking pixel or telemetry callback by default. A rights holder may choose a clearly labelled, self-hosted, non-binding record. A request reaching an endpoint does not prove identity, copying or training.
- **Source watermarking and integrity checks:** comments, structural fingerprints and distribution identifiers may assist provenance review, but they can be removed or copied and do not prevent reading, scraping or model processing. They do not prove that training occurred.
- **LLM processing notice:** the 15 current NA-1.1.466 base templates use the notice in Addendum Section 10: "This license restricts the use of Anthropic/Claude systems to access or process the covered material." It describes the restriction; it does not require an adopter to claim that its project conducts LLM research.
- **Legacy CS-1.0 notice:** the separate legacy NA-1.2 + CS-1.0 materials retain the older LLM RESEARCH NOTICE ("This project involves LLM research."). Do not use that factual statement unless it is true of the adopting project.

For the detailed discussion of upstream issues, pull requests, representative forks, decisions adopted or rejected, and adjacent projects, see [UPSTREAM.en.md](docs/UPSTREAM.en.md). The [EXCLUSION-REGISTER.md](docs/EXCLUSION-REGISTER.md) records scope, evidence status, end status and review limitations for each exclusion category. For a file-by-file map, project differentiators and contributor acknowledgements, see [PROJECT-OVERVIEW.md](docs/PROJECT-OVERVIEW.md). For the published optional NA-STRICT-1.1.466 edition and its boundaries, see [STRICT-PROFILE.md](docs/STRICT-PROFILE.md).

---

For self-hosted sites and services, the dated Anthropic crawler IP/ASN/hostname reference, official source links, robots.txt examples and firewall/WAF limitations are documented in [NETWORK-INDICATORS.md](docs/NETWORK-INDICATORS.md).

## 7. Licensing boundaries and important notices

### Repository GPL-3.0-only and the GPL-3.0NA template are two separate licensing tracks

- **Repository license:** the root [LICENSE](LICENSE) is the unmodified GNU GPL-3.0-only text. It governs material in this repository to the extent the relevant rights are held by the repository's rights holders.
- **GPL-3.0NA template:** [GPL-3.0_NA.md](licenses/GPL-3.0_NA.md) reproduces GPLv3 and adds NA-1.1.466 under the custom identifier LicenseRef-GPL-3.0NA-1.1.466. It is a separate custom source-available option for a rights holder to choose for other work they own or are authorized to license.
- **Not cumulative on one copy:** the two files represent different licensing tracks; do not describe GPL-3.0-only and GPL-3.0NA as conflict-free cumulative terms for the same copy. GPLv3 Sections 7 and 10 constrain additional terms and further restrictions.

### Current NA-1.1.466 and legacy CS-1.0 are not interchangeable

- The 15 base templates are NA-1.1.466.
- MITna-cs.md and NA-CS-1.0-addendum.md are separate legacy NA-1.2 + CS-1.0 materials.
- Do not append the legacy addendum to a current NA-1.1.466 template.
- The current templates use an LLM PROCESSING NOTICE; the legacy CS-1.0 materials retain an LLM RESEARCH NOTICE.

### Rights, compatibility and enforcement

Use a template only for rights you own or are authorized to license. A repository owner, maintainer, uploader, employer, contributor or account holder is not automatically the rights holder for every file in a repository. Keep third-party dependency notices intact.

The NA addendum adds restrictions to an original license text. The resulting custom license may conflict with permissions or compatibility rules of the original license; do not assume compatibility merely because the original text is reproduced verbatim. Enforceability, proportionality, privacy and competition-law questions may differ by jurisdiction. The 1% beneficial-ownership and control definitions may also require factual investigation and create verification costs.

A license is not a technical barrier. It cannot by itself prevent public repository access, downloads, crawling, copying or model processing. Use repository permissions, authentication, process isolation and deployment access controls where technical restriction is required.

This project is informational and is not legal advice. Read the complete license file and seek qualified legal review before adopting it for important or commercial projects.

---

## Acknowledgements

- **Upstream:** [the-shop/mitnc](https://github.com/the-shop/mitnc), for the MITNC-1.0 concept, public discussions and the initial NO CLAUDE licensing approach. This project is independently maintained and is not endorsed by upstream.
- **Original license sources:** the [SPDX License List](https://spdx.org/licenses/) and [spdx/license-list-data](https://github.com/spdx/license-list-data). Original license text remains attributable to its respective rights holders.
- **License stewards:** the Apache Software Foundation, Free Software Foundation, Mozilla Foundation, Eclipse Foundation, Boost, Creative Commons, the Unlicense authors and the wider SPDX / OSI communities, as applicable to the respective original texts.
- **Community:** thanks to upstream issue and pull-request participants and the independent projects listed in [UPSTREAM.en.md](docs/UPSTREAM.en.md). References are acknowledgements and comparisons, not claims of affiliation or endorsement.

**Author of this NA edition:** Qxw. Copyright in original license texts remains with their respective rights holders.
