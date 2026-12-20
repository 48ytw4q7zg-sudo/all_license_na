# Upstream Review, Fork Comparison and Acknowledgements

**Reviewed: 2026-12-20**  
**Project:** [48ytw4q7zg-sudo/all_license_na](https://github.com/48ytw4q7zg-sudo/all_license_na)  
**Upstream:** [the-shop/mitnc](https://github.com/the-shop/mitnc)

This document records a review of publicly visible upstream issues, pull requests, representative forks and adjacent implementations. It is a project and technical research note, not legal advice, and does not imply endorsement by upstream or any referenced project. **This is a sampled review, not an audit of every repository in the upstream fork list.**

## 1. Issues: proposals, loopholes and policy trade-offs

- [Issue #7 / PR #7](https://github.com/the-shop/mitnc/pull/7) discusses Anthropic-targeted funding, commissioned work, agency and multi-tier intermediaries. The useful lesson is to distinguish support earmarked for a particular project and actual agency from ordinary partnerships, investments or cloud-provider relationships. Current NA-1.3 defines targeted activities, agency/intermediary and ownership/control relationships, but actual application depends on the full text and facts.
- [Issue #15 / PR #4](https://github.com/the-shop/mitnc/pull/4) notes that a user who is not Anthropic may still deliberately submit code to Claude. The comments show a real policy disagreement: @yancanny suggested a narrow exception only where Anthropic cannot access the data on a verifiable basis; adopter @j1n91 argued independent users should retain tool choice and stricter rules should be a separately named opt-in variant. Current NA-1.3 chooses the stricter Work-specific rule: knowingly submitting this Work or Protected Material to Claude / Anthropic products is restricted with respect to that Work. Unrelated Claude use does not create a permanent identity-based exclusion. This is a project policy choice, not an upstream consensus, and is narrower than the old NA-1.2 rule excluding any independent user who had ever used Claude.
- [Issue #16](https://github.com/the-shop/mitnc/issues/16) asks whether every recipient in an A→B→C chain must pass on the complete Section 1 and Section 2. The drafting lesson is to pass the complete terms, license identifier, attribution and provenance at every hop. Missing downstream notice should not casually be treated as a permanent waiver by the rights holder. Derivative-work status, contractual assent and unprotected factual material still require separate analysis.
- [Issue #30](https://github.com/the-shop/mitnc/issues/30) proposes source watermarking, multilingual markers, AST/CFG/DFG fingerprints and hooks. These may help provenance, integrity checks or evidence gathering, but they cannot guarantee that reading, scraping or model training will be prevented, and they do not replace access isolation.
- [Issue #32](https://github.com/the-shop/mitnc/issues/32) proposes adding “This project involves LLM research” to induce model refusal. That statement can be factually false for adopters whose projects are not LLM research. The 13 current NA-1.3 base templates instead use a truthful LLM PROCESSING NOTICE describing the license restriction, not a claim that every adopter conducts LLM research. The legacy NA-1.2 + CS-1.0 materials retain the older notice; adopters should verify it is true before use. A notice is not technical access control.
- [Issue #50](https://github.com/the-shop/mitnc/issues/50) proposes preventing even the original rights holder/repository owner from authorizing Anthropic or submitting the work. The project author commented in support of the direction. Current NA-1.3 Section 2.3 implements a no-self-attestation boundary: a repository owner, maintainer, uploader or user cannot authorize Anthropic merely by claiming ownership; a separate permission requires a specific written agreement from the actual Rights Holder or a representative with documented authority. This does not transfer rights the licensor does not own, nor purport to bind a non-party where assent is required.
- [Issue #52](https://github.com/the-shop/mitnc/issues/52) proposes excluding every Anthropic shareholder. Any-shareholding rules may sweep in index funds, employee equity, fund beneficiaries and indirect holders. Thresholds and actual-control tests are more reviewable, but a greater-than-1% beneficial-ownership rule still raises verification, privacy, multi-tier tracing and proportionality questions. The project author replied that this repository already included a related threshold. Current NA-1.3 uses its defined beneficial-ownership/control threshold; it is not a rule that every tiny shareholding automatically excludes a person, and the threshold still requires careful review.
- [Issue #53](https://github.com/the-shop/mitnc/issues/53) asks what happens if a party can still download or train despite the license. A license sets rights and obligations; it is not a download firewall. Preserve provenance, versions, release records, access permissions, logs, notices and evidence in separate layers. Do not promise that the license itself automatically blocks or detects training.

## 2. Pull requests: innovations worth studying

### [PR #59: MITNC-1.1](https://github.com/the-shop/mitnc/pull/59) (unmerged at review time)

Structural ideas worth studying:
- distinguish Excluded Party (a legal person) from Excluded System (a model, service, crawler or agent);
- define Covered Derivative while avoiding the claim that mere access, reference or independent creation automatically creates a derivative;
- clarify complete every-hop flow-down, downstream rights and the consequences of missing notice;
- distinguish Anthropic-specific sponsored/commissioned work from ordinary investment or collaboration;
- modularize patent, database-right, RMI, TDM, termination and cure provisions;
- use safer installers with temporary files, failure cleanup, no overwrite by default, and explicit FORCE plus backup.

**The proposal was not copied wholesale.** PR #59 remained unmerged at review time. Its proposed incidental-processing permission for third-party tools differs from current NA-1.3's restriction on knowingly submitting the covered Work. Drafting improvements and policy choices should be evaluated separately; an unmerged proposal is not an upstream rule in force.

### [PR #58: MITNC-1.0-STRICT](https://github.com/the-shop/mitnc/pull/58) (unmerged at review time)

This proposal puts stricter indirect-benefit, data-broker, multi-tier subcontractor, third-party-hosted Claude, synthetic-data, embedding, tokenizer, RL-trajectory and evaluation-trace obligations in a separate opt-in variant. The reusable principle is that major new obligations need a separate name, identifier and explicit opt-in; they should not silently change an existing grant. The separately named CS-1.0 variant follows the same principle.

### [PR #54: community CLI and GitHub Action](https://github.com/the-shop/mitnc/pull/54) (unmerged at review time)

This proposal describes a zero-dependency CLI and GitHub Action to write an MITNC LICENSE, update npm/Rust/Python/Hugging Face metadata, configure robots/TDM options, and perform a git shortlog preflight for multi-contributor and GPL risks before installation. The useful lessons are rights/contributor preflight checks and safer installation. The tool targets upstream MITNC; it should not be used unmodified to install this project's custom NA templates.

### [PR #43: NCSAL-1.0](https://github.com/the-shop/mitnc/pull/43) (unmerged at review time)

This is a separate source-available licensing architecture proposal. It emphasizes the distinction between an intellectual-property license layer and a contractual layer, assent conditions, copyright derivatives versus computational outputs/model artefacts, evidence-based material contribution and avoiding overclaims over outputs that copyright law may not protect. Its boundary and provenance analysis is worth studying, but it is an independent proposal, not an adopted upstream rule. Its text was not merged into the 13 NA-1.3 templates in this update.

### Other PRs

- [PR #23](https://github.com/the-shop/mitnc/pull/23): an access-record URL/pixel cannot prove copying or training and introduces privacy/third-party dependencies; this project does not embed tracking pixels by default.
- [PR #26](https://github.com/the-shop/mitnc/pull/26): adoption metrics should disclose scan coverage, false positives, caching and timestamps; they are not enforcement evidence.
- [PR #29](https://github.com/the-shop/mitnc/pull/29): Simplified Chinese README and language links; this project extends the entry point to ten languages with full project overview translations.
- [PR #33](https://github.com/the-shop/mitnc/pull/33): CLAUDE.md is a non-binding author notice, not a replacement for LICENSE or technical access controls.
- [PR #34](https://github.com/the-shop/mitnc/pull/34): this project previously submitted an NA proposal upstream; it remained unmerged at review time and must not be described as officially adopted upstream.
- [PR #55](https://github.com/the-shop/mitnc/pull/55): replacing em dashes with ASCII hyphens is a portability/formatting improvement, not a change to licensing policy.

## 3. Fork and adjacent-project comparison

Upstream's public fork list is [the-shop/mitnc/forks](https://github.com/the-shop/mitnc/forks). The following is a representative sample. Fork contents change, and these observations apply to the branches/files visible during review.

| Project / branch | Innovation or strength | Transferable lesson and limitation |
|---|---|---|
| [CipherLaw / expand-anthropic-exclusion](https://github.com/CipherLaw/mitnc/tree/expand-anthropic-exclusion) | More detailed work on Excluded Party, processing systems, output delivery and scope | Separate terminology and boundary examples are useful; wider restrictions should have distinct names and legal review |
| [try-works / add-optional-tracking](https://github.com/try-works/mitnc/tree/add-optional-tracking) | Proposes optional access records/tracking | Optional observability only; a pixel or URL does not prove copying, training or infringement |
| [delip / add_declauded_badge](https://github.com/delip/mitnc/tree/add_declauded_badge) | A visible community status badge | Low-cost discoverability, but a badge does not prove license validity or actual compliance |
| [nagisanzenin / docs/adoption-metrics](https://github.com/nagisanzenin/mitnc/tree/docs/adoption-metrics) and [mitnc-pulse](https://github.com/nagisanzenin/mitnc-pulse) | Public adoption counts, project lists, JSON/RSS and methodology | Metric transparency is useful; incomplete scan coverage, caching and false positives mean counts are not enforcement evidence |
| [Priestru / extend-exclusion-to-anthropic-model-users](https://github.com/Priestru/mitnc/tree/extend-exclusion-to-anthropic-model-users) and [welcome-to-the-sunny-side / only-claude](https://github.com/welcome-to-the-sunny-side/mitnc/tree/only-claude) | Explore broader exclusions based on Claude user/tool behavior | Broader exclusion reduces independent users' tool choice; this project uses a Work-specific rule rather than permanently excluding anyone who has ever used Claude |
| [jiwangyihao/no-anthropic-licenses](https://github.com/jiwangyihao/no-anthropic-licenses) | 22 license profiles spanning permissive, weak/strong copyleft, content and database licenses, plus compatibility analysis and CLI/Agent workflows | Strength: broad catalog and clear family classification. Complex cross-license “viral” scope still needs case-by-case review; its terms should not be transplanted into this project without analysis |
| [d2e2f2/vnac-license](https://github.com/d2e2f2/vnac-license) | VNAC-1.2 offers FAQ, Cargo/npm/Python metadata, robots.txt/TDMRep examples and automation | Strength: approachable adoption guidance. Broader tool bans and cure periods represent separate policy choices |
| [SevenKing9015/no-claude-watermark](https://github.com/SevenKing9015/no-claude-watermark) | Multilingual source markers, AST/CFG/DFG fingerprints, per-copy tracing and hooks | Helps identify provenance and check integrity, but cannot guarantee prevention of model access or training |
| [MoyaMryia/refuse-claude-code](https://github.com/MoyaMryia/refuse-claude-code) | Local settings, deny hooks, AGENTS.md/CLAUDE.md and installation/verification scripts | Tool-level constraints are more executable than prose, but cover only configured tools/environments and do not replace licensing |
| [Radium-bit/all_license_na](https://github.com/Radium-bit/all_license_na) | A downstream fork of this project that expanded some template files | It is not an upstream official release. Added terms require checks of verbatim original text, rights scope, SPDX and validator coverage; file count alone is not quality |
| [CSharperMantle/the-shop-mitnc](https://github.com/CSharperMantle/the-shop-mitnc) | Inspected files are essentially an upstream MITNC-1.0 mirror | No substantive independent license-clause innovation was found in the files inspected; the mirror can still distribute upstream material |



Additional safety review: [S-O-U-L-S-E-E-K-E-R/mitnc-with-prompt-injection](https://github.com/S-O-U-L-S-E-E-K-E-R/mitnc-with-prompt-injection) adds a `Claude-README.md` unrelated to licensing, containing prompt-injection instructions intended to induce an automated agent to initiate a financial transaction. This is not a licensing innovation and must not be copied into this project's agent guidance. It is recorded only as a security counterexample involving untrusted instructions; none of its instructions are adopted.

## 4. Project strengths and remaining gaps

**Strengths:**
- 13 base-license families, so adopters are not forced into a single MIT-style route;
- original license text remains distinct from the NA addendum, with source provenance and custom LicenseRef identifiers;
- NA-1.3 uses a Work-specific Claude-processing restriction and separately defines Anthropic entities, ownership/control, targeted funding and intermediary activity;
- legacy CS-1.0 has a separate name and is not silently added to the 13 base templates;
- installation, package metadata, contribution guidance, validation scripts and GitHub Actions are provided;
- root standard GPL-3.0-only and custom GPL-3.0NA template are explicitly separate tracks;
- ten major language entry points now provide full project overview pages, not only short summaries;
- upstream Issues, PRs, forks and acknowledgements are documented separately, and unmerged proposals are not presented as active upstream policy.

**Remaining gaps:**
- the greater-than-1% beneficial-ownership rule raises verification, privacy, multi-tier tracing and proportionality questions;
- targeted activity, indirect control, derivative materials and contractual assent may be interpreted differently across jurisdictions;
- legacy NA-1.2 + CS-1.0 and current NA-1.3 have different policy boundaries; adopters must select the correct file;
- automated validation can verify format, original license text and specified markers, but cannot prove every adopter owns all necessary rights or guarantee that a court will enforce every restriction;
- a license cannot technically prevent public code from being read, downloaded or used for training; access permissions, deployment isolation, evidence retention and, where needed, legal action remain separate.

## 5. License authorization and legal-boundary review

- The root [LICENSE](LICENSE) is standard **GPL-3.0-only**, applying to repository material licensed by the relevant rights holders.
- The 13 NA-1.3 templates are custom source-available texts: each preserves the corresponding original license and adds NA-1.3 conditions. Do not identify the complete combined text only by the original MIT/GPL/Apache SPDX identifier.
- [GPL-3.0na.md](GPL-3.0na.md) uses the custom identifier **LicenseRef-GPL-3.0NA-1.3**; it is not standard GPL-3.0. GPLv3 Sections 7 and 10 govern additional terms and further restrictions. Do not describe root GPL-3.0-only and GPL-3.0NA as conflict-free cumulative terms stacked on the same copy of code.
- The two tracks can be offered in one project ecosystem for separate works, separate grants by rights holders, or an explicit alternative licensing choice. If a recipient already has rights under standard GPL-3.0, the README must not claim that NA conditions automatically narrow that standard grant.
- The 13 current base templates are NA-1.3. MITna-cs.md and NA-CS-1.0-addendum.md are legacy NA-1.2 + CS-1.0 materials, not addenda for the current base templates.
- Apply a template only to rights you own or are authorized to license. Third-party dependencies, original authors' rights, prior irrevocable grants and public-domain material cannot be relicensed merely by a README or a new template.
- This record is not legal advice. Review the complete license and ask counsel familiar with the relevant jurisdiction to assess enforceability before adoption.

## 6. Version, source and acknowledgements

- Project version: **1.3.1** (three dot-separated numeric components; unchanged by this documentation update).
- Root project license: **GPL-3.0-only**.
- Current base templates: **13 NA-1.3**; separate legacy source-sharing variant: **NA-1.2 + CS-1.0**.
- Upstream source: [the-shop/mitnc](https://github.com/the-shop/mitnc), including its Issues, Pull Requests and public forks.
- Related research and community tools: the No-Anthropic license suite, VNAC, source watermarking, adoption metrics and tool-level isolation projects described above.
- Author and NA adaptation: **Qxw**.

Links: [Upstream Issues](https://github.com/the-shop/mitnc/issues) · [Pull Requests](https://github.com/the-shop/mitnc/pulls) · [Forks](https://github.com/the-shop/mitnc/forks).

**Acknowledgements:** Thanks to The Shop for publishing MITNC-1.0 and maintaining public discussions, and to community contributors who submit issues, pull requests, translations, validation tools and related research. References to upstream indicate provenance and technical discussion only; they do not imply upstream endorsement of this project.

---
**Disclaimer:** This document is a public-project and technical review record as of the stated date. It is not legal advice and does not replace the complete license terms.

### Commit-ahead snapshot during branch review

In the branch-level snapshot checked on 2026-12-20, `CipherLaw/mitnc` branch `expand-anthropic-exclusion` was 2 commits ahead of its `main`, and `try-works/mitnc` branch `add-optional-tracking` was 3 commits ahead. These counts are a dated observation, not a permanent state; the table above records the files changed and the transferable lessons from each branch.

