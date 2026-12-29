# Upstream Review, Fork Comparison and Acknowledgements

**Reviewed: 2026-12-29**  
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

- The root [LICENSE](../LICENSE) is standard **GPL-3.0-only**, applying to repository material licensed by the relevant rights holders.
- The 13 NA-1.3 templates are custom source-available texts: each preserves the corresponding original license and adds NA-1.3 conditions. Do not identify the complete combined text only by the original MIT/GPL/Apache SPDX identifier.
- [GPL-3.0_NA.md](../licenses/GPL-3.0_NA.md) uses the custom identifier **LicenseRef-GPL-3.0NA-1.3**; it is not standard GPL-3.0. GPLv3 Sections 7 and 10 govern additional terms and further restrictions. Do not describe root GPL-3.0-only and GPL-3.0NA as conflict-free cumulative terms stacked on the same copy of code.
- The two tracks can be offered in one project ecosystem for separate works, separate grants by rights holders, or an explicit alternative licensing choice. If a recipient already has rights under standard GPL-3.0, the README must not claim that NA conditions automatically narrow that standard grant.
- The 13 current base templates are NA-1.3. MITna-cs.md and NA-CS-1.0-addendum.md are legacy NA-1.2 + CS-1.0 materials, not addenda for the current base templates.
- Apply a template only to rights you own or are authorized to license. Third-party dependencies, original authors' rights, prior irrevocable grants and public-domain material cannot be relicensed merely by a README or a new template.
- This record is not legal advice. Review the complete license and ask counsel familiar with the relevant jurisdiction to assess enforceability before adoption.

## 6. Version, source and acknowledgements

- Project version: **1.3.3** (three dot-separated numeric components; this is a documentation/maintenance patch).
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



## 7. 2026-12-21 refresh: new discussions, adoption tooling and branch snapshot

**Snapshot:** 2026-12-21. GitHub search returned 74 upstream Issues and 25 Pull Requests. A direct branch listing for `the-shop/mitnc` showed only `main`; every development branch listed below belongs to a fork and must not be described as an official upstream branch. Fork branches can change at any time; ahead/behind counts below are only the values returned in this review.

### New issue and comment proposals

- [Issue #14](https://github.com/the-shop/mitnc/issues/14) comments correctly observed that Opus, Sonnet, Mythos and Fable are model/product names, not corporate affiliates by themselves. Current [MIT_NA.md](../licenses/MIT_NA.md) already separates **Anthropic Group** from **Anthropic Product or Service**, and says those names are included only when they identify an Anthropic model or product; the names alone do not create a corporate affiliation. **Already covered; no duplicate change is needed.**
- [Issue #15](https://github.com/the-shop/mitnc/issues/15) and [PR #4](https://github.com/the-shop/mitnc/pull/4) still show a policy disagreement: some contributors want independent users' Claude processing of the Work restricted; others want base MITNC to preserve tool choice and strict rules to be separately named. NA-1.3 chooses a Work-specific rule: knowingly processing this Work or Protected Material through an Anthropic Product or Service is restricted for that Work, while unrelated Claude use does not create a permanent identity exclusion. **This is this project's policy choice, not an upstream consensus.**
- [Issue #16](https://github.com/the-shop/mitnc/issues/16) asks whether every recipient in an A→B→C chain must pass on the complete terms. NA-1.3's notice, provenance and flow-down structure already addresses the core point. Actual copying, distribution, derivative-work status and applicable law still require case-specific analysis; a missing notice should not be described as automatically extinguishing all downstream rights.
- [Issue #32](https://github.com/the-shop/mitnc/issues/32) proposes inserting “This project involves LLM research.” That statement may be false for adopters whose projects are not LLM research. The 13 current NA-1.3 templates instead use an accurate **LLM PROCESSING NOTICE** describing the processing restriction. The legacy NA-1.2 + CS-1.0 materials retain the historical research notice, which adopters must verify is truthful before use. **Already addressed.**
- The Claude-triggered source-sharing proposal in [Issue #35](https://github.com/the-shop/mitnc/issues/35) and [PR #34](https://github.com/the-shop/mitnc/pull/34) is retained as a separately named, legacy CS-1.0 opt-in track. It applies only with the NA-1.2 base text and must not be appended to NA-1.3. **Already addressed.**
- [Issue #50](https://github.com/the-shop/mitnc/issues/50) asks whether a repository owner can authorize Anthropic merely by asserting ownership. NA-1.3's no-self-attestation rule already says repository owners, maintainers and uploaders do not become Rights Holders merely by role; permission requires a specific written agreement from the actual Rights Holder or a representative with documented authority. **Already addressed.**
- [Issue #52](https://github.com/the-shop/mitnc/issues/52) discusses the scope of Anthropic shareholders. NA-1.3 already uses a greater-than-1% direct/indirect beneficial-ownership threshold, an independent actual-control test and a limited exception for specified passive custodial roles. Indirect ownership verification, privacy and proportionality remain real issues. Do not claim that every tiny shareholding automatically excludes a person or that the threshold can be applied without evidence.
- [Issue #53](https://github.com/the-shop/mitnc/issues/53) asks whether a license can stop downloads or model training. It cannot: a license defines rights and obligations; it is not an access firewall. This project's [ADOPTION.md](ADOPTION.md) and [LEGAL.md](LEGAL.md) already discuss complementary technical measures such as private repositories, permission isolation, network policy, logs and evidence preservation. **Already addressed.**
- [Issue #67](https://github.com/the-shop/mitnc/issues/67) shares [license-switch](https://github.com/DieJiJi/license-switch), which focuses on multi-contributor/fork checks, backups, dry runs, rollback and avoiding automatic pushes. It is a useful independent adoption tool, but it targets MITNC and must not be used unmodified to install this project's 13 NA templates. It may be referenced as an optional third-party tool, not a built-in dependency.
- [Issue #69](https://github.com/the-shop/mitnc/issues/69) requests a general NO CLAUDE addendum that can be combined with any MIT, Apache or BSD license. This project already supplies 13 complete combinations, each paired with its respective base-license family. **Do not describe one generic addendum as conflict-free with arbitrary licenses:** grants, compatibility and relicensing limits differ; adopters must review the actual text and rights they hold.
- [Issue #85](https://github.com/the-shop/mitnc/issues/85) shares [MITNC Shield](https://github.com/ravidulundu/mitnc-shield), a proposed read-only audit tool for Cloudflare WAF crawler restrictions. The proposal said live Cloudflare integration testing was still pending at the time; it may be observed as an optional external tool, but should not be represented as verified or built into this project.
- [Issue #90](https://github.com/the-shop/mitnc/issues/90) proposes extending the restriction to all closed AI. The comments did not establish consensus. This project keeps an Anthropic/Claude-specific scope and does not use “closed weights” as an exclusion test; broadening the target changes the policy, compatibility and impact on users and needs a separately named, explicit choice.
- [Issue #92](https://github.com/the-shop/mitnc/issues/92) shares [CIC-NA](https://github.com/ProgrammedSoul/CIC-NA), a CC-inspired family for drawings, 3D-printing, machining files and other non-code creative works. It is complementary work in an adjacent domain, not a direct replacement for this project's 13 software/content base-license templates.
- [Issue #80](https://github.com/the-shop/mitnc/issues/80) and [PR #95](https://github.com/the-shop/mitnc/pull/95) attempt to express MITNC as Rust code and evaluate caller-supplied facts. A program can render text or check explicit inputs, but cannot independently determine actual rights holders, agency, knowledge, protected scope or other legal facts. **This project keeps the complete, reviewable license text as its normative source rather than claiming that a program can automatically adjudicate legal liability.**

### New PR discussions: what to adopt and what not to copy

- [PR #62](https://github.com/the-shop/mitnc/pull/62) proposes stronger adoption safety: immutable commit pinning, SPDX/copyright-sentinel checks, refusal to overwrite an existing LICENSE, temporary-file cleanup and offline regression tests. This project already had POSIX temporary-file + hard-link no-clobber installation, PowerShell `-NoClobber`, UTF-8 editing and full-SHA reproducibility guidance. This review added Hugging Face custom-license metadata to [INSTALLATION.md](INSTALLATION.md) and [INSTALLATION.zh-CN.md](INSTALLATION.zh-CN.md). **This refresh now adds full 40-character commit pinning, post-download custom SPDX/NA-1.3 marker checks and temporary-file cleanup to both POSIX and PowerShell examples. Offline automated regression tests for these installer examples remain a worthwhile next step.**
- [PR #57](https://github.com/the-shop/mitnc/pull/57) offers useful Hugging Face Model/Dataset Card metadata. The installation guides now include `license: other`, the complete custom `license_name` and `license_link: LICENSE`. Adopters must use the exact selected template's LicenseRef and must not label the complete custom template as plain MIT/GPL/Apache.
- [PR #74](https://github.com/the-shop/mitnc/pull/74) review comments correctly warn against conflating Open Source Definition §§5 and 6. The precise distinction is that excluding a named actor is relevant to OSD §5's non-discrimination requirement; §6 is a separate field-of-endeavor test and should not be used as the explanation for §5. Project docs should accurately describe this family as source-available/custom licenses, not OSI-approved Open Source Licenses, and should not imply qualified legal review.
- [PR #73](https://github.com/the-shop/mitnc/pull/73) proposes ATTEST.log / Stop-hook records. These are self-reported by agents that honor project settings and can be disabled or forged; crawlers and pretraining fetchers do not run hooks. Such records cannot prove that access did not occur or that training did not occur. This project does not add these logs by default, to avoid privacy costs and overstatement of evidentiary value.
- [PR #89](https://github.com/the-shop/mitnc/pull/89) and [PR #76](https://github.com/the-shop/mitnc/pull/76) explore stricter opt-in variants, indirect benefit, third-party hosted models and output/derivative material. The reusable governance lesson is that major new obligations should have a separate name, identifier and explicit opt-in. The precise scope of derived material, internal use and result delivery still needs Rights Holder review; a wider definition in another branch is not a reason to copy it automatically.
- [PR #54](https://github.com/the-shop/mitnc/pull/54) proposes a batch CLI / GitHub Action with contributor, GPL and authorization preflight. The checks are worth studying, but its install target is upstream MITNC and it should not write this project's NA templates without adaptation.
- [PR #26](https://github.com/the-shop/mitnc/pull/26) shows how adoption counts might improve discoverability, but metrics must disclose sampling coverage, update time, false positives and caching limits. This project does not put independently unverified live adoption counts on its front page.
- [PR #23](https://github.com/the-shop/mitnc/pull/23) and [PR #73](https://github.com/the-shop/mitnc/pull/73) both concern access/usage records. This project prefers optional, self-hosted and data-minimized guidance; it does not embed third-party tracking pixels by default or equate a request record / agent self-report with copying or training evidence.

### Fork branch comparison snapshot (2026-12-21)

Each development branch below was compared with its own fork's `main`; all listed development branches were not behind their respective main branches at the time of comparison.

| Fork / branch | Relative to main | Transferable idea | Treatment in this project |
|---|---:|---|---|
| [CipherLaw/mitnc — expand-anthropic-exclusion](https://github.com/CipherLaw/mitnc/tree/expand-anthropic-exclusion) | ahead 2 | Clearer fact patterns for commissioning, project-earmarked support, joint ventures/commercialization, cloud providers/reseller agreements, intermediaries and result delivery | NA-1.3 already covers targeted commissioning, funding, agency and intermediaries; ordinary partner, investment, customer or supplier status alone does not automatically exclude. More examples may be useful without expanding the entity scope |
| [try-works/mitnc — add-optional-tracking](https://github.com/try-works/mitnc/tree/add-optional-tracking) | ahead 3 | Optional verification URL and access records with timestamp/source classification | No default third-party tracking; an endpoint request cannot prove copying or training, and raw IP/request logs create privacy and retention concerns |
| [delip/mitnc — add_declauded_badge](https://github.com/delip/mitnc/tree/add_declauded_badge) | ahead 1 | A community status badge | This project's README already includes the declauded badge; it is a navigation/presentation signal, not proof of compliance |
| [nagisanzenin/mitnc — docs/adoption-metrics](https://github.com/nagisanzenin/mitnc/tree/docs/adoption-metrics) | ahead 2 | MITNC Pulse exposes repository lists, adoption/migration metrics, timestamps and methodology | Independent counts can be referenced, but coverage is partial and caching/misclassification remain; do not turn unverified counts into this project's metrics |
| [Priestru/mitnc — extend-exclusion-to-anthropic-model-users](https://github.com/Priestru/mitnc/tree/extend-exclusion-to-anthropic-model-users) | ahead 1 | A use-based restriction for processing Work through Anthropic models, rather than a permanent identity label | Current NA-1.3 already adopts a Work-specific processing rule |
| [welcome-to-the-sunny-side/mitnc — only-claude](https://github.com/welcome-to-the-sunny-side/mitnc/tree/only-claude) | ahead 1 | A satirical reverse-license | Not a general alternative for rights holders who want to exclude Anthropic |
| [leonardokidd/mitnc — add-mitnc-strict-1.0](https://github.com/leonardokidd/mitnc/tree/add-mitnc-strict-1.0) | ahead 1 | A separately named strict variant, derived-material and third-party Claude-routing terms, SHA-pinned installation and standalone-template permission | Borrow the separate-name/identifier and explicit opt-in versioning principle; do not copy its license text or silently expand the current NA-1.3 grant |

### Summary: current strengths and remaining improvements

The project's positioning is not that it is “better than every fork.” It provides a consistent multi-base-license implementation: **13 base-license families, verbatim reproduction of each corresponding original text, a shared NA-1.3 addendum, Work-specific Claude-processing rules, separately retained legacy CS-1.0 opt-in material, ten full-language project introductions, installation/package-metadata guidance, a validator and CI, provenance/legal-boundary documentation, and a reviewable upstream comparison record.** This refresh adds Hugging Face custom-license metadata and records new adoption-tool and fork-branch findings.

Remaining worthwhile work:
1. Add post-download LicenseRef, NA-1.3 marker and pinned-revision checks to the POSIX/PowerShell installation flow, with offline regression tests.
2. Study an optional multi-contributor/fork authorization preflight so adopters do not accidentally relicense work they do not fully control.
3. Before publishing adoption counts, establish an independently auditable methodology with coverage, timestamps and error disclosures; do not treat badges or endpoint requests as usage proof.

**Not adopted by default:** third-party tracking pixels, forgeable agent self-attestation logs, a blanket exclusion of all closed AI, or a Rust rules engine claiming to adjudicate license liability automatically. Technical supplements do not replace real access controls or legal analysis.


## 8. Follow-up review: Strict proposal, installer tooling and exclusion register (2026-12-21)

This section records a further review of upstream PRs and newly observed Fork branches. Status was checked during this review: [PR #89](https://github.com/the-shop/mitnc/pull/89), [PR #108](https://github.com/the-shop/mitnc/pull/108) and [PR #111](https://github.com/the-shop/mitnc/pull/111) were **open and unmerged**. They are proposals, not current upstream license terms. The upstream repository's own branch list still showed only `main`; the development branches below are in separate Fork repositories.

### PR #89 — separately named MITNC Strict proposal

The [LeonardoKidd branch](https://github.com/leonardokidd/mitnc/tree/add-mitnc-strict-1.0) proposes a separately named `MITNC-Strict-1.0` with a new `LicenseRef`. Its design considers third-party routing through cloud/IDE/API/MCP services when knowingly configured to reach Anthropic, no ZDR/enterprise/commercial-plan exception, commissioned and specifically resourced projects, multi-tier intermediaries, results-only evaluations, and restrictions on laundering covered material through generated patches or transformed outputs. It also tries to distinguish deliberate prohibited processing from genuinely silent forwarding and unwitting downstream contributions.

**Decision:** reuse the principle of a separate name, identifier and explicit adoption before introducing materially broader duties. The new [STRICT-PROFILE.md](STRICT-PROFILE.md) records a strict policy design checklist, including provider-routing checks and the no-plan-shortcut rule, but is explicitly non-operative and does not change any NA-1.3 template. The proposal's exact text is not copied.

### PR #108 — cross-platform installation and tests

The [TurtlesMaster1 tooling branch](https://github.com/TurtlesMaster1/mitnc/tree/improve-tooling) proposes Bash and PowerShell application scripts, robots.txt and TDMRep examples, and shell/CI tests. Its useful direction is to treat installation as a transaction: verify the intended template, avoid overwriting an existing LICENSE by default, clean up after failures, and exercise behavior in tests.

**Decision:** this project already documents pinned-revision installation and no-clobber procedures. This refresh adds clearer provider-route preflight to both adoption guides and strengthens the validator's required-document checks. The upstream scripts were not copied wholesale: any future executable installer should use an immutable full commit SHA, verify the exact custom `LicenseRef-` and NA version before writing, create a unique temporary file in the destination directory, refuse symlink/overwrite surprises, preserve backups for explicit force operations, clean up on every failure path, and have offline cross-platform regression tests. PR #108's presence does not itself establish that its proposal has been merged or independently audited.

### PR #111 — exclusion register

The [1-dcjiang exclusion-register branch](https://github.com/1-dcjiang/mitnc/tree/add-exclusion-register) adds an `EXCLUSIONS.md` record with grounds, scope, status/end-date and an objection route. Its strongest contribution is transparency: readers can inspect why an exclusion is listed, exactly which conduct is covered, what is not claimed, and whether the record has an end date.

The proposal also takes a permissive position for people using Claude products in their own capacity, while excluding only use for Anthropic's benefit. That boundary is different from this project's NA-1.3 rule, which restricts knowing processing of the covered Work through Anthropic products even where an independent user initiates it.

**Decision:** borrow the register's documentation structure for future rights-holder-specific records, but do not adopt its permissive user interpretation as NA policy. A public register must not purport to determine ownership, guilt, or legal status by itself. PR #111 was open and unmerged at review time.

### Additional Fork branches observed

| Fork / branch | Observed idea | Decision / limitation |
|---|---|---|
| [1-dcjiang/mitnc — add-usage-attestation](https://github.com/1-dcjiang/mitnc/tree/add-usage-attestation) | Append-only `ATTEST.log` and a Claude Code Stop hook recording agent/session metadata | Not adopted as evidence: only cooperative agents run hooks; logs can be disabled or forged; crawlers do not run them. Avoid recording prompts, personal data or working-directory details by default |
| [1-dcjiang/mitnc — add-sunset-clause](https://github.com/1-dcjiang/mitnc/tree/add-sunset-clause) | Sunset/review mechanism tied to a published Anthropic policy | Automatic expiry would weaken a strict and stable rights reservation. A periodic review and transparent status log can be useful, but no automatic sunset is added to NA-1.3 |
| [1-dcjiang/mitnc — add-for-human-definition](https://github.com/1-dcjiang/mitnc/tree/add-for-human-definition) | Adds explanatory language referring to a separate "author-declared exclusion" proposal | Useful for careful disclosure that targeted exclusions are not ordinary OSI Open Source terms; the separate draft is not a license certification and is not adopted |
| [Raindow-dev/mitnc — docs/add-claude-md](https://github.com/Raindow-dev/mitnc/tree/docs/add-claude-md) | A non-binding `CLAUDE.md` notice for automated readers | The current repository's [CLAUDE.md](CLAUDE.md) is aligned to NA-1.3 and states the no-route request, but does not claim technical prevention |
| [Kevin233B/mitnc — propose-mitnc-1.1](https://github.com/Kevin233B/mitnc/tree/propose-mitnc-1.1) | Reworks definitions for Covered Derivatives, excluded systems, project support and flow-down | Useful comparison for separating legal persons from systems and defining derivative scope. It remains an independent branch, not upstream policy; no text was imported |
| [TurtlesMaster1/mitnc — improve-tooling](https://github.com/TurtlesMaster1/mitnc/tree/improve-tooling) | Cross-platform installer and CI-test proposal | Recorded with PR #108 above; implementation needs independent security review |

### Adjacent-project lessons

- [PNAL FAQ](https://github.com/PaulSpaceLab/pnal/blob/main/FAQ.md) provides 27 bilingual scenarios, including private chat, automatic fallback, third-party cloud routing, ZDR, contractors, split/encoded excerpts, generated plug-ins, public hosting and downstream remediation. The scenario-based format is useful; every example here must remain subordinate to the chosen NA template.
- [MITNC Pulse](https://github.com/nagisanzenin/mitnc-pulse) emphasizes inspectable metrics, timestamps, raw snapshots, separate detection and commit time, visible incomplete scans and retention of the last good snapshot. This project does not publish unverified adoption counts.
- [MITNC Shield](https://github.com/ravidulundu/mitnc-shield) describes a read-only, least-privilege Cloudflare WAF audit. This can only inspect a site controlled through that Cloudflare zone; it cannot protect GitHub-hosted repository contents, and User-Agent strings are forgeable.
- [CIC-NA](https://github.com/ProgrammedSoul/CIC-NA) explores non-code creative assets. It is an adjacent licensing model, not an add-on to these 13 templates.

### Policy conclusions for this project

1. Apply the strict Work-specific Anthropic processing restriction to the actual covered Work, including knowingly configured third-party routes; do not create a permanent identity ban for unrelated work.
2. A retention setting, enterprise contract or "training off" promise is not itself a license from the actual Rights Holder.
3. Keep intentional submission/pass-through/circumvention distinct from genuinely hidden routing and innocent downstream receipt; immediate stopping and containment are strict, while remedial rights depend on the actual selected license.
4. Do not claim that every output is automatically a copyright derivative, that a webhook proves training, or that a license/notice blocks access.
5. Do not broaden the project to every closed-weight AI provider by default. [Issue #90](https://github.com/the-shop/mitnc/issues/90) remains a contested policy question; a vendor-neutral policy would need its own name and adoption decision.
6. Preserve the current 13 NA-1.3 templates unchanged until a separately identified version has complete legal and compatibility review.

**Review limitation:** this is a representative sample of new/active discussions and visible Fork branches, not an exhaustive audit of every repository or branch in the upstream Fork network. Branch names, commits and PR states can change after this snapshot.


## 9. Fresh review: new upstream discussion and additional forks (2026-12-21)

**Scope and status:** this is a fresh, sampled review of the upstream repository and visible community forks. The official [the-shop/mitnc branch list](https://github.com/the-shop/mitnc/branches) still showed only `main`; all feature branches identified below belong to separate Fork repositories. PR and branch states were checked during this review and can change later.

### New or updated upstream PRs

| Upstream item | Status at this review | Finding | Decision in all_license_na |
|---|---|---|---|
| [PR #89 — MITNC-Strict-1.0 companion](https://github.com/the-shop/mitnc/pull/89) | Open, unmerged | A separately named Strict edition, broader routing and processing boundaries, no ZDR/enterprise shortcut, output-laundering treatment and remediation language | Adopted the separate edition/identifier principle. The project now publishes its own NA-STRICT-1.0 unified addendum and 13 complete family templates; no license wording was copied from the PR |
| [PR #108 — application scripts and tests](https://github.com/the-shop/mitnc/pull/108) | Open, unmerged | Bash/PowerShell installers, robots/TDMRep examples and test coverage | Not adopted: scripts, installers, automation and platform changes are outside this repository's Markdown-only scope |
| [PR #111 — exclusion register](https://github.com/the-shop/mitnc/pull/111) | Open, unmerged | A register explaining grounds, scope, status/end date and an objection path | Borrowed the transparency principle for documenting decisions. Its permissive interpretation of independent Claude users is not the policy of NA-1.3 or NA-STRICT-1.0 |
| [PR #107 — sunset/review clause](https://github.com/the-shop/mitnc/pull/107) | Closed by its author, unmerged | The author withdrew a proposed fixed review date after explaining that 2027-06-30 was invented rather than grounded in a known future fact | No invented sunset date is added. A future policy review must rely on verifiable facts and an explicit new version, not a guessed expiry date |
| [PR #121 — Traditional Chinese README](https://github.com/the-shop/mitnc/pull/121) | Closed, not merged | A Traditional Chinese project introduction | Language support is useful, but this item does not change license terms |
| [PR #122 — Traditional Chinese README](https://github.com/the-shop/mitnc/pull/122) | Open, unmerged | A second Traditional Chinese README proposal | Same documentation-only observation; not treated as a license-text innovation |
| [PR #37 — No Thanks](https://github.com/the-shop/mitnc/pull/37) | Open | Proposes removing the upstream license and README; discussion is primarily a dispute about the protest rather than a specific licensing improvement | No terms adopted. The practical lesson is to keep license design discussion focused on precise rights, scope and consequences rather than personal attacks |
| [PR #95 — Rust rewrite](https://github.com/the-shop/mitnc/pull/95) | Open, unmerged | Attempts to express MITNC rules as code | Not adopted: the project is a Markdown license-template collection and does not implement a software rules engine |

PR #89 is a proposal, not upstream policy. PR #108 and PR #111 also remained unmerged at this snapshot. Closed PR #107 was not merged; its author's reason for closing is documented above, and its proposed date is not treated as an established fact.

### New or updated Issues

- [Issue #106 — “The license does nothing”](https://github.com/the-shop/mitnc/issues/106) questions whether a license can prevent model training. The discussion underscores an important distinction: a license defines rights and obligations but cannot technically stop public access, copying, scraping or use. Claims about training, infringement and remedies depend on applicable law and evidence; this project does not claim that a text file is a firewall or proof-of-training detector.
- [Issue #112 — proposal to rename MITNC to MITNA](https://github.com/the-shop/mitnc/issues/112) argues that the restriction targets the company rather than a model name. The all_license_na project already uses the NA / NO ANTHROPIC naming convention to emphasize the target of the reservation; the original upstream name and source attribution remain credited.
- [Issue #124 — NoAnts accuracy check](https://github.com/the-shop/mitnc/issues/124) accurately identifies MITNC-1.0's independent-user tool-choice route. This is an important comparison: NA-1.3 has a stricter Work-specific restriction on knowingly processing the Work through Anthropic products; NA-STRICT-1.0 additionally prohibits project-lifecycle use of Anthropic products. Neither should be misrepresented as identical to upstream MITNC-1.0.
- [Issue #126 — proposal to cover all closed-model AI](https://github.com/the-shop/mitnc/issues/126) points to the separate MITNAI proposal. The scope is materially broader than this project's Anthropic-specific objective. It is not adopted; a vendor-neutral restriction would require its own edition, definitions, compatibility analysis and explicit user choice.
- [Issue #129 — Chinese discussion about Claude](https://github.com/the-shop/mitnc/issues/129) expresses support and dissatisfaction but does not offer a specific clause or verifiable license design improvement. No wording is derived from it.
- [Issue #15](https://github.com/the-shop/mitnc/issues/15) continues to show disagreement between retaining independent-user tool choice and restricting any user-directed Claude processing of covered material. The project's resolution is separate selectable editions: NA-1.3 provides the Work-specific processing rule; NA-STRICT-1.0 adds project-wide lifecycle restrictions. This is the project's choice, not upstream consensus.
- [Issue #52](https://github.com/the-shop/mitnc/issues/52) includes a warning that excluding every shareholder may be too broad and reduce practical adoption. NA-1.3 retains its defined greater-than-1% threshold and independent control test. NA-STRICT-1.0 removes the minimum beneficial-interest percentage for a stricter option but avoids treating genuinely non-beneficial, passive pooled-fund exposure as ownership or control.
- [Issue #90](https://github.com/the-shop/mitnc/issues/90) includes discussion against automatically extending the restriction to every closed-model AI provider. The project remains Anthropic-specific; it does not silently expand either current edition to all closed AI.

### Additional Forks and related projects reviewed

| Repository / branch | Observed contribution | Decision and acknowledgement |
|---|---|---|
| [DeepSpaceGo/mitnc-na](https://github.com/DeepSpaceGo/mitnc-na) (`main`) | MITNC-NA-1.0 adds a condition against using Anthropic products in or for a Licensed Product, including dependency, runtime, development, build and testing | Its project-lifecycle idea informed Section 3 of the project's optional NA-STRICT-1.0 Addendum. The text and identifiers were independently drafted; no license text was copied |
| [JunKoProject/mitnc-relay](https://github.com/JunKoProject/mitnc-relay) (`main`) | Archives snapshots with original licenses, source commits and provenance; explicitly refuses to relicense pure MIT material and preserves mixed-license layers | Adopted as a project governance lesson: preserve each original license and source attribution; do not relicense material without authority |
| [HunLuanZhiZhu/mitncr](https://github.com/HunLuanZhiZhu/mitncr) (`main`) | A reciprocity model with an AGPLv3 option and a separate conditional permissive route; later draft identified separately from the 1.0 text | Not adopted because it changes the base grant architecture; this project keeps each official base license and appends a shared, edition-specific addendum |
| [currentai-org/mitnc-guard](https://github.com/currentai-org/mitnc-guard) (`main`) | Runtime enforcement/guardrail software | Not adopted because executable guardrails are outside a Markdown-only license-template repository |
| [shadowy-pycoder/mitnai](https://github.com/shadowy-pycoder/mitnai) (`main`) | A vendor-neutral “NO CLOSED-MODEL AI” proposal | Not adopted; it targets a different set of entities and policy objectives |
| [manuelpaulo/awesome-mitnc](https://github.com/manuelpaulo/awesome-mitnc) (`main`) | A directory methodology separating confirmed license-file adoption from declared mentions and ordinary references | Acknowledged as a research reference; its independently gathered counts are not reproduced as this project's adoption statistics |

### Existing feature branches checked again

The following active feature branches were also rechecked. They are Fork branches, not upstream branches:

- [TurtlesMaster1/mitnc — `improve-tooling`](https://github.com/TurtlesMaster1/mitnc/tree/improve-tooling): Bash/PowerShell application scripts and tests. Not adopted because code and installer work are out of scope.
- [1-dcjiang/mitnc — `add-exclusion-register`](https://github.com/1-dcjiang/mitnc/tree/add-exclusion-register): exclusion register; transparency structure considered, but its user-use interpretation is not adopted.
- [1-dcjiang/mitnc — `add-for-human-definition`](https://github.com/1-dcjiang/mitnc/tree/add-for-human-definition): a separate conceptual definition; not a license certification and not adopted as operative text.
- [1-dcjiang/mitnc — `add-usage-attestation`](https://github.com/1-dcjiang/mitnc/tree/add-usage-attestation): optional self-reported agent logs; not treated as proof and not added.
- [1-dcjiang/mitnc — `add-sunset-clause`](https://github.com/1-dcjiang/mitnc/tree/add-sunset-clause): linked to the withdrawn PR #107; its fixed date is not used.
- [LeonardoKidd/mitnc — `add-mitnc-strict-1.0`](https://github.com/leonardokidd/mitnc/tree/add-mitnc-strict-1.0): separate Strict edition; the versioning principle was adopted, while the wording was independently drafted.
- [Kevin233B/mitnc — `propose-mitnc-1.1`](https://github.com/Kevin233B/mitnc/tree/propose-mitnc-1.1): expanded definitions for Covered Derivatives, systems and flow-down; reviewed as a comparison, not copied.
- [Priestru/mitnc — `extend-exclusion-to-anthropic-model-users`](https://github.com/Priestru/mitnc/tree/extend-exclusion-to-anthropic-model-users): use-based exclusion; compared with the Work-specific standard and stricter selectable editions.
- [CipherLaw/mitnc — `expand-anthropic-exclusion`](https://github.com/CipherLaw/mitnc/tree/expand-anthropic-exclusion): more detailed commission, sponsorship and intermediary fact patterns; concepts compared against the common addenda.

### Resulting project structure and scope

The repository now offers **26 complete Markdown templates: 13 NA-1.3 and 13 NA-STRICT-1.0**, covering the same 13 original license families. Each full template keeps its corresponding original license text verbatim and appends a common project-authored addendum for its selected edition. The canonical addendum files make the common text inspectable and provide a single source of truth for future Markdown-only revisions.

This refresh intentionally changes license Markdown and explanatory Markdown only. It does not add scripts, programs, GitHub Actions, automation, CI configuration, installers, platform integrations or runtime enforcement code.

**Review limitation:** repository search and branch checks provide a representative sample, not an exhaustive audit of every fork, repository or commit in the wider community. The official upstream branch list showed only `main`; all feature branches named in this document belong to separate forks. PR and branch states can change after this snapshot.


## 5. Follow-up snapshot — 2026-12-21 17:00 (UTC+08:00)

This follow-up checks newer upstream discussions and newly indexed community repositories after the earlier 2026-12-21 review. The official upstream branch listing still returns only `main`; the feature branches below are in forks, not in `the-shop/mitnc`.

### Newer upstream pull requests and decisions

- [PR #107 — sunset and review clause](https://github.com/the-shop/mitnc/pull/107) was **closed without merge**. Its author explained that the proposed 2027-06-30 review date was invented rather than grounded in an observed future policy event; a later correction also withdrew the cited “mirror source” framework. The branch remains a proposal only. **Not adopted:** neither a speculative expiry date nor automatic suspension on silence is inserted into NA-1.3 or NA-STRICT-1.0. A stricter text must not manufacture facts or dates to appear more defensible.
- [PR #108 — Bash/PowerShell installers, TDMRep/robots templates and tests](https://github.com/the-shop/mitnc/pull/108) remains **open and unmerged** at this snapshot. Its no-overwrite default, explicit force option, placeholder escaping, cross-platform parity tests and metadata warnings are useful engineering patterns. This repository already documents pinned-revision, temporary-file and no-overwrite adoption; the proposed upstream installer is MITNC-specific and is not copied or represented as compatible with NA templates. TDMRep/robots instructions remain optional website practices, not license enforcement.
- [PR #111 — exclusion register](https://github.com/the-shop/mitnc/pull/111) remains **open and unmerged**. Its register format is a useful transparency idea, but its stated “whose use, not which tool” interpretation expressly does not exclude ordinary end users merely because they use Claude. That interpretation conflicts with the Work-specific processing restriction chosen for NA-1.3 and the project-lifecycle rule in NA-STRICT-1.0. **Not adopted as operative scope.** Any future register must be clearly subordinate to the selected complete license and must not silently narrow it.
- [PR #95 — Rust rewrite](https://github.com/the-shop/mitnc/pull/95) remains an open proposal. It attempts to turn a text license into a Rust permission engine; this repository intentionally remains a set of human-readable license templates and does not claim to implement a runtime authorization system. Not adopted.
- [PR #122 — Traditional Chinese README](https://github.com/the-shop/mitnc/pull/122) is an upstream documentation proposal. It is acknowledged as a localization contribution, not as a change to upstream license terms.

### Newer upstream issue discussions

- [Issue #134 — mixed-license history and separately authorized snapshots](https://github.com/the-shop/mitnc/issues/134) raises a practical rights-chain problem: distinguish already-released versions, newly licensed original changes, third-party dependencies and a separately authorized snapshot. The project applies the conservative rule: preserve each earlier grant and third-party notice; identify the exact files/revision and rights holder for any separate permission; do not let a maintainer authorize material they do not own or control; and do not assume later fixes or same-path files are included in a snapshot grant.
- [Issue #112 — MITNC → MITNA naming proposal](https://github.com/the-shop/mitnc/issues/112) argues that the restriction targets Anthropic rather than the Claude product name. This project already uses “NO ANTHROPIC” / “NA” in its edition names while retaining explicit upstream MITNC attribution. The proposal remains upstream discussion, not a rename of the upstream project.
- [Issue #130 — adoption tracker](https://github.com/the-shop/mitnc/issues/130) links a community-maintained tracker. Such directories can aid discovery, but counts are time-stamped, method-dependent and subject to false positives or incomplete coverage; this project does not claim those counts as its own verified adoption statistics.
- [Issue #139 — community contributor invitation](https://github.com/the-shop/mitnc/issues/139) is a general invitation without a concrete licensing clause or implementation proposal at this snapshot. No legal text is derived from it.

### Newly indexed community tools and fork branches

- [wwxxzz666/open-knowledge-mitnc](https://github.com/wwxxzz666/open-knowledge-mitnc) publishes a batch-migration script that skips forks, archived repositories and suspected third-party material. Its explicit skip/preflight concepts are worth acknowledgement; **not adopted** because bulk license replacement is high-impact and requires repository-by-repository rights-holder review, which a heuristic cannot establish.
- [flashclub/mitnc-radar](https://github.com/flashclub/mitnc-radar) provides a GraphQL-checked public repository directory with JSON/CSV data and a stated verification methodology. Acknowledged as a discovery resource only; its live counts are not copied into this repository or treated as legal proof.
- [christopheranzalone/mitnc-license-check](https://github.com/christopheranzalone/mitnc-license-check) uses an offline, pinned-template digest check. The reproducibility principle is useful; this project strengthens its own validator by checking the canonical addendum and byte-identical original-license sections across standard and strict template pairs.
- [luoyeETH/mit2mitnc](https://github.com/luoyeETH/mit2mitnc) offers a web bot and CLI for migrating repositories to upstream MITNC. It is an independent migration tool, not an installer for this project's custom templates; no automated mass-relicensing is adopted.
- [Raindow-dev/mitnc — `docs/add-claude-md`](https://github.com/Raindow-dev/mitnc/tree/docs/add-claude-md) adds an agent-facing notice but repeats upstream MITNC's independent-user tool-choice carve-out. It is acknowledged as a documentation branch only; its policy wording is not copied because the NA editions intentionally use different scope.
- [Galygious/mitnc](https://github.com/Galygious/mitnc) and [antartica0000/mitnc](https://github.com/antartica0000/mitnc) are newly indexed repositories carrying upstream-style MITNC README material. They are recorded as community mirrors/references, not independent legal authorities.

### Repository quality gate strengthened

The repository validator now checks all 13 strict-template files in addition to the standard family. For each pair it verifies that the original-license section is identical between the NA-1.3 and NA-STRICT-1.0 files, and that each edition's appended addendum exactly matches its canonical master file. This is a content-integrity check; the official-source check for the standard templates remains in place. The root `LICENSE`, all 26 complete template texts, legacy CS-1.0 files and project version remain unchanged by this validator update.

**Snapshot limitation:** this is a point-in-time review of the upstream branch listing, selected PRs/issues and newly indexed community repositories. It is not an exhaustive audit of all forks, commits or legal positions. PR/issue states may change after this timestamp.

## 10. Follow-up snapshot — 2026-12-21 18:20 (UTC+08:00)

This review checks the upstream PR/Issue activity visible later on 2026-12-21, newly indexed community repositories, and the state of this repository's own outstanding branches. The official upstream branch search still returns only `main`; feature branches discussed below belong to forks. PR and Issue status is a point-in-time observation and can change.

### Upstream pull requests: new proposals and decisions

- [PR #62 — fail-safe and reproducible LICENSE adoption](https://github.com/the-shop/mitnc/pull/62) is open and unmerged. Its strongest engineering ideas are UTF-8-safe input, a pinned source commit, checking that the expected copyright line exists exactly once, safe handling of shell-special characters, default refusal to overwrite, temporary-file cleanup and offline regression tests. This repository now makes the selected template and exact custom LicenseRef explicit, pins adoption instructions to a reviewed commit, validates the downloaded template before installation and refuses to overwrite an existing LICENSE on POSIX and PowerShell. The upstream Bash script itself is not copied.
- [PR #58 — MITNC-1.0-STRICT](https://github.com/the-shop/mitnc/pull/58) and [PR #89 — MITNC-Strict-1.0 companion template](https://github.com/the-shop/mitnc/pull/89) remain separate upstream strict proposals, not merged upstream policy. They enumerate synthetic data, embeddings, tokenizer vocabularies, RL trajectories, preference/reward signals, evaluation traces, data brokers, multi-tier subcontractors, third-party hosted Claude and zero-data-retention scenarios. The existing NA-STRICT-1.0 already addresses these classes through Protected Material, Anthropic-Routed Service, Excluded Party, Prohibited Processing, anti-circumvention, results/outputs, project-lifecycle and no-retention provisions. No redundant second strict addendum was added. The project's strict template remains a separately named opt-in edition, not a silent change to NA-1.3.
- [PR #59 — proposed MITNC-1.1](https://github.com/the-shop/mitnc/pull/59) remains open and unmerged. Its drafting lessons include separating legal entities from technical systems, distinguishing covered derivatives from mere access or independent creation, clarifying every-hop flow-down, addressing project-earmarked funding and proxy evaluations, and separating IP reservations from contractual obligations. Those clarity principles are reflected in the NA documentation and existing definitions. Its third-party-service carve-out is not imported where it would contradict NA-1.3's Work-specific no-Anthropic-processing rule or NA-STRICT-1.0's stronger project-lifecycle condition.
- [PR #73 — optional ATTEST.log and Stop hook](https://github.com/the-shop/mitnc/pull/73) remains unmerged. A local agent-generated log can be disabled, forged or omitted and does not observe crawlers or training pipelines. The repository therefore does not treat self-attestation as proof, and does not add a misleading compliance badge or telemetry dependency.
- [PR #54 — community no-anthropic CLI and GitHub Action](https://github.com/the-shop/mitnc/pull/54) remains unmerged. Its contributor/GPL preflight and explicit soft-versus-relicense distinction are valuable. Automated batch relicensing is not adopted: repository heuristics cannot establish ownership or contributor consent.
- [PR #43 — NCSAL-1.0](https://github.com/the-shop/mitnc/pull/43) proposes a different architecture separating IP permissions and contractual assent, with provenance and assent records. Its distinction between legal rights, contractual obligations and evidence is useful; it is not a drop-in revision of the current "original text + unified NA addendum" design and is not copied.
- [PR #57 — Hugging Face metadata, SPDX headers and W3C TDMRep examples](https://github.com/the-shop/mitnc/pull/57) remains unmerged. The optional metadata and machine-readable reservation examples are useful adoption guidance, but technical signals do not independently block access or prove a violation. These practices remain optional and separate from the operative license.
- [PR #108 — Bash/PowerShell installers, TDMRep/robots examples, tests and CI](https://github.com/the-shop/mitnc/pull/108) remains unmerged. Its no-overwrite, cross-platform testing and placeholder-safety ideas are acknowledged. The project keeps the safer manual installation path rather than adopting an upstream MITNC-specific installer without adaptation and full tests.
- [PR #111 — exclusion register](https://github.com/the-shop/mitnc/pull/111) remains unmerged. A register can make scope and status transparent, but its interpretation of independent end-user tool choice conflicts with this project's stricter Work-specific processing policy. No register is treated as a mechanism to narrow operative license terms.
- [PR #74](https://github.com/the-shop/mitnc/pull/74) emphasizes plainly stating that MITNC is source-available rather than OSI Open Source; this repository already labels both NA editions as custom source-available licenses and disclaims OSI approval.
- [PR #95 — Rust rewrite](https://github.com/the-shop/mitnc/pull/95) remains a proposal to implement a permission engine. This repository intentionally provides human-readable legal templates, not a runtime authorization engine.
- [PR #122 — Traditional Chinese README](https://github.com/the-shop/mitnc/pull/122) remains a documentation proposal; the community localization work is acknowledged, while this repository independently maintains its own ten-language introduction set.
- [PR #107 — sunset/review date](https://github.com/the-shop/mitnc/pull/107) is closed without merge. Its speculative review date is not adopted. The NA addenda do not invent an automatic expiry date or treat silence as a grant or suspension.

### Newer issues: scope and disposition

- [Issue #143 — proposed "bottle-based" physical-use condition](https://github.com/the-shop/mitnc/issues/143) is an open suggestion, but it is not a coherent or relevant licensing boundary. It is not adopted.
- [Issue #145 — Human-Only license family](https://github.com/the-shop/mitnc/issues/145) proposes a different policy based on human-only commits. It is not an Anthropic-specific restriction and would require a separately named license, evidence model, contributor rules and legal review. It is not added to NA-1.3 or NA-STRICT-1.0.
- [Issue #144 — additional APL/BSD license families](https://github.com/the-shop/mitnc/issues/144) is an open request. This repository already includes BSD-2-Clause and BSD-3-Clause templates. "APL" is ambiguous without an exact license name, version and authoritative source text; no additional base template is added until those are identified and compatibility is reviewed.
- [Issue #140 — claimed verified adoption snapshot](https://github.com/the-shop/mitnc/issues/140) advertises a repository dataset and anti-bulk statistics. No adoption count is copied into this repository: counts require a reproducible query, timestamp, inclusion/exclusion rules, deduplication and independent spot checks. A root LICENSE file is stronger evidence than a README mention, but still does not prove every contributor authorized relicensing.
- [Issue #134 — mixed-license history and separately authorized snapshots](https://github.com/the-shop/mitnc/issues/134) remains an important rights-chain reminder. Preserve prior grants and third-party notices; identify exact files and revisions for a separately authorized snapshot; do not assume later fixes or same-path files are included; and do not let a repository maintainer license rights they do not own.
- [Issue #15 — independent user-directed Claude processing](https://github.com/the-shop/mitnc/issues/15) remains the policy fault line between upstream MITNC-1.0 and stricter opt-in variants. NA-1.3 has no independent-user exception for knowingly processing the covered Work; NA-STRICT-1.0 additionally excludes Anthropic product/service use across the Licensed Project lifecycle.
- [Issue #50 — no owner exception](https://github.com/the-shop/mitnc/issues/50) is addressed by distinguishing repository ownership from actual rights-holder authority and requiring a specific written grant by the true Rights Holder for any separate permission. A license cannot transfer rights the licensor does not own or prevent a true rights holder from making a separately authorized grant of rights it controls.
- [Issue #16 — every-hop notice flow-down](https://github.com/the-shop/mitnc/issues/16) informs the complete-template, notice and provenance requirements at each redistribution hop. This does not convert mere access, unprotected facts or independently created material into a copyright derivative.

### Newly reviewed community repositories and branches

- [CipherLaw/mitnc — `expand-anthropic-exclusion`](https://github.com/CipherLaw/mitnc/tree/expand-anthropic-exclusion) is a fork branch containing MITNC-1.1-style language for earmarked projects and multi-tier intermediaries. It is not the upstream official `main` branch. Its clearer intermediary examples are acknowledged; its terms are not substituted for the project's canonical addenda.
- [no-claude/guard](https://github.com/no-claude/guard) offers a zero-dependency CLI, shell script and GitHub Action with contributor/GPL preflight, metadata awareness and reversible setup. Its safeguards are a useful external reference, but automated batch license replacement is not adopted.
- [currentai-org/mitnc-guard](https://github.com/currentai-org/mitnc-guard) provides runtime checks for MCP servers, LLM routers and HTTP endpoints. It illustrates a separate technical enforcement layer; observable client identifiers can be omitted or spoofed and are not proof of identity or training.
- [ravidulundu/mitnc-shield](https://github.com/ravidulundu/mitnc-shield) is a read-only Cloudflare WAF audit prototype. Its least-privilege and read-only approach is worth acknowledging; it is explicitly a prototype, not an integrated or production-certified control.
- [CTanNH/mit-minus](https://github.com/CTanNH/mit-minus) generalizes company-specific exclusions across multiple organizations and license families. That is a different policy architecture; the NA templates remain Anthropic-specific.
- [DeepSpaceGo/mitnc-na](https://github.com/DeepSpaceGo/mitnc-na) adds a no-Anthropic-product condition across a licensed project's lifecycle. The project-lifecycle principle is already present in NA-STRICT-1.0; the fork's license text is not copied.
- [HunLuanZhiZhu/mitncr](https://github.com/HunLuanZhiZhu/mitncr) explores a reciprocity/AGPL dual-route architecture. It is not equivalent to preserving a chosen original license plus a unified NA addendum.
- Previously reviewed repositories such as [wwxxzz666/open-knowledge-mitnc](https://github.com/wwxxzz666/open-knowledge-mitnc), [flashclub/mitnc-radar](https://github.com/flashclub/mitnc-radar), [christopheranzalone/mitnc-license-check](https://github.com/christopheranzalone/mitnc-license-check), and [luoyeETH/mit2mitnc](https://github.com/luoyeETH/mit2mitnc) remain research references for cautious migration, transparent indexing, pinned-template validation and provenance. None is treated as an authoritative source of license terms.

### This repository's own branch and merge audit

- The repository's official `main` contains the current ten-language README set, the 13 standard templates, the 13 strict templates, canonical addenda, validator and bilingual research/overview documents.
- PRs #2 through #9 are closed. PR #1 remains open and non-mergeable; its branch `docs/full-locales-2026-12-20` is substantially behind `main` and overlaps later merged documentation work. It was not force-merged. The stale branch is not used as the source of truth; the current `main` files are authoritative.
- Other historical documentation/strict branches were compared with `main`; their divergent commit histories were not blindly merged. The only canonical working branch for this update is `main`.

### Implementation and naming decisions

- The README display title now follows the requested pattern: `all_license_na (the-shop/mitnc)`. GitHub repository slugs do not support literal parentheses, so the actual repository URL/name is left unchanged rather than attempting an invalid rename.
- Template adoption and provenance guidance is maintained in [INSTALLATION.md](INSTALLATION.md) and [CONTRIBUTING.md](CONTRIBUTING.md). These guides do not claim to grant rights in third-party original license text or authorize substantive template edits.
- The installation guide now gives both standard and strict template/LicenseRef pairs, refuses silent replacement, and fixes a duplicated/malformed preservation checklist.
- PR #89 also proposes a separate standalone-template copying permission. This repository does **not** add such a new grant automatically: it would create additional reuse rights in the NA-authored text and must first be explicitly approved by the relevant rights holder. Existing template adoption guidance remains available; no new standalone copyright permission is implied.
- No operative original-license section or NA-STRICT-1.0 addendum was changed in this follow-up. The strict addendum already covers the principal PR #58/#89 categories: derived materials, routed services, no-ZDR exception, multi-tier intermediaries, proxy/output laundering, project-lifecycle use, rights-holder authority and remediation.

**Snapshot limitation:** this is a reviewed sample of current upstream discussions and representative community repositories, not an exhaustive legal audit of every issue, PR, commit or fork. Open proposals are not upstream policy, and repository/branch status may change after this timestamp.

## 11. Latest delta — 2026-12-21

This update supersedes the earlier point-in-time status notes in Section 10 where repository state has changed. It reviews the currently visible upstream PR/Issue queue, representative new forks and their branch names, and this repository's own branch divergence. Statuses are observations at the time of review, not endorsements.

### Current upstream PR decisions

- [PR #62 — fail-safe LICENSE adoption](https://github.com/the-shop/mitnc/pull/62) remains open and unmerged. Its concrete improvements are worth adopting: immutable full-commit pinning, UTF-8-safe handling, exactly-one copyright sentinel checks, exact SPDX validation, shell-metacharacter-safe input, temporary-file cleanup, atomic no-clobber creation, and offline regression cases. This repository's POSIX and PowerShell guidance now pins a reviewed 40-character commit, refuses an existing destination, validates the exact custom LicenseRef and edition-specific addendum marker, rejects unsafe path-shaped filenames and unexpected BOM/CR line endings, cleans temporary files, and does not download directly to `LICENSE`. The upstream Bash-only script and its tests are not copied verbatim because our project serves 26 different templates and documents both POSIX and PowerShell installation.
- [PR #59 — MITNC-1.1](https://github.com/the-shop/mitnc/pull/59) remains open and unmerged. Its distinction between legal persons and technical systems, project-earmarked support, every-tier intermediary examples, and more precise derivative/independent-creation boundaries are useful drafting references. Its proposed incidental-processing/tool-choice accommodation is not imported: NA-1.3 intentionally applies a stricter Work-specific no-processing rule, and NA-STRICT-1.0 adds a project-lifecycle prohibition. These are project-authored policy choices, not claims about upstream consensus.
- [PR #58](https://github.com/the-shop/mitnc/pull/58) and [PR #89](https://github.com/the-shop/mitnc/pull/89) remain separate, unmerged strict-license proposals. Their categories—synthetic data, embeddings, tokenizers, RL/preference/reward traces, evaluation artifacts, data brokers, multi-tier subcontractors, hosted Claude, and ZDR—are already addressed by the existing NA-STRICT-1.0 Protected Material, Prohibited Processing, Anthropic-Routed Service, anti-circumvention, lifecycle, no-retention-shortcut and flow-down provisions. The repository retains one canonical strict addendum reproduced in all 13 strict templates; it does not create competing strict addenda from unmerged upstream branches.
- [PR #108 — installer scripts, TDMRep examples, tests and CI](https://github.com/the-shop/mitnc/pull/108) remains open. Its test-first and no-overwrite ideas are acknowledged. Its remote `curl | bash`/script-fetch approach is not used as the default adoption path; users are directed to inspect and pin a complete template revision and run local validation before creating LICENSE.
- [PR #73 — optional ATTEST.log / Stop hook](https://github.com/the-shop/mitnc/pull/73) remains open. A self-reported local log can be disabled, omitted or forged and does not observe crawler/training infrastructure. No compliance badge, telemetry endpoint or attestation requirement is added.
- [PR #111 — exclusion register](https://github.com/the-shop/mitnc/pull/111) remains open. A register may explain scope and end status but cannot override the operative license. Its user-directed tool-choice interpretation conflicts with this project's stronger Work-specific processing rule, so it is not imported as policy.
- [PR #74 — source-available, not OSI open source](https://github.com/the-shop/mitnc/pull/74) remains open. The distinction is already explicit in README, LEGAL and the complete templates; no OSI certification claim or badge is added.
- [PR #95 — Rust rewrite](https://github.com/the-shop/mitnc/pull/95) remains open. A runtime permission engine is a separate software product and cannot replace the human-readable license instrument; no Rust rewrite is adopted.
- [PR #122 — Traditional Chinese README](https://github.com/the-shop/mitnc/pull/122) remains open. It is a useful localization proposal for upstream; this repository continues to maintain its existing language set and does not treat the upstream translation branch as an authoritative license source.
- [PR #107 — proposed fixed sunset date](https://github.com/the-shop/mitnc/pull/107) is closed without merge. A speculative date is not inserted into NA addenda. The current text states that no automatic sunset is implied; any future change must be a separately published version for future grants and cannot silently rewrite earlier grants.

### Current upstream Issue decisions

- [Issue #13 — modular IP, commercial licensing, reciprocity and ecosystem hardening](https://github.com/the-shop/mitnc/issues/13) is an RFC for a different modular architecture. Its separation of rights, obligations, evidence and optional commercial routes is useful for future research, but it is not a drop-in edit to the current "verbatim base license + one unified NA addendum" design.
- [Issue #15 — independent user-directed Claude processing](https://github.com/the-shop/mitnc/issues/15) remains disputed. Recent comments include a proposed verifiable no-Anthropic-access exception, an adopter arguing for tool choice under the base license and a pointer to the separate [PNAL project](https://github.com/PaulSpaceLab/pnal). This repository deliberately keeps its stricter Work-specific no-processing rule in NA-1.3 and the separately opt-in full project-lifecycle rule in NA-STRICT-1.0. It does not describe this position as upstream consensus.
- [Issue #16 — every-hop flow-down](https://github.com/the-shop/mitnc/issues/16) asks whether the next recipient must pass on the flow-down obligation itself. Both NA addenda and the installation/legal guidance require complete notices, custom identifiers, terms and onward obligations to accompany each redistribution hop. This does not convert unprotected facts or independently created work into a derivative.
- [Issue #50 — no owner exception](https://github.com/the-shop/mitnc/issues/50) supports rejecting repository-owner self-attestation as a permission shortcut. The current NA-1.3 addendum says repository ownership, maintenance, upload or possession alone does not establish rights-holder authority; NA-STRICT-1.0 separately disallows an owner-created exception without a specific written grant from the actual Rights Holder.
- [Issue #52 — no shareholders](https://github.com/the-shop/mitnc/issues/52) raises whether any equity holder should be excluded. NA-1.3 retains its disclosed greater-than-1% screening threshold and explains its limits; NA-STRICT-1.0 is the opt-in strongest edition and removes the minimum-percentage threshold for direct/indirect beneficial or economic interests, while preserving a narrow carve-out for genuinely diversified pooled funds without specific beneficial interest, direction power or governance rights. No blanket "anyone with any fund exposure" rule is added to the standard edition.
- [Issue #134 — mixed-license history and separately authorized snapshots](https://github.com/the-shop/mitnc/issues/134) is addressed with a bilingual worked example in LEGAL.md / LEGAL.zh-CN.md: preserve prior grants, isolate new rights-holder-owned additions, retain third-party component notices, and define a separate written grant by exact commit and paths. A repository owner cannot grant rights in other contributors' code.
- [Issue #144 — APL/BSD license families](https://github.com/the-shop/mitnc/issues/144) remains open. BSD-2-Clause and BSD-3-Clause are already included. "APL" is not sufficiently identified by a versioned authoritative license name, so no ambiguous base text is added.
- [Issue #145 — Human-Only license family](https://github.com/the-shop/mitnc/issues/145) proposes a distinct human-commit policy. It is outside the Anthropic-specific scope and would require a separately named instrument, evidence/assent model and legal review; it is not added to NA-1.3 or NA-STRICT-1.0.

### Newly reviewed community branches and repositories

- [debug-zhang/mitnc — `fix/harden-license-installer`](https://github.com/debug-zhang/mitnc/tree/fix/harden-license-installer) is the PR #62 head branch. The repository adopted the applicable safe-adoption principles, but did not copy its MITNC-only script verbatim.
- [CipherLaw/mitnc — `expand-anthropic-exclusion`](https://github.com/CipherLaw/mitnc/tree/expand-anthropic-exclusion) is a fork branch with earmarked-project and multi-tier intermediary language. It remains a proposal, not upstream `main`; the relevant anti-circumvention principles already exist in the NA addenda.
- [Raindow-dev/mitnc — `docs/add-claude-md`](https://github.com/Raindow-dev/mitnc/tree/docs/add-claude-md) proposes a machine-readable `CLAUDE.md` notice. This repository already has a non-binding author notice that explicitly says it is not access control or a new license condition.
- [jiwangyihao/no-anthropic-licenses](https://github.com/jiwangyihao/no-anthropic-licenses) is a separate 22-profile license suite emphasizing every-hop undertakings and routed processing. It is acknowledged as a more restrictive independent architecture, not copied because it is not a drop-in addendum to each selected upstream license.
- [PaulSpaceLab/pnal](https://github.com/PaulSpaceLab/pnal) offers bilingual guidance and a 27-scenario FAQ. Its scenario-based documentation is a useful reference; the selected NA template remains controlling.
- [no-claude/guard](https://github.com/no-claude/guard) provides a zero-dependency adoption CLI and contributor/GPL preflight. It is an optional external tool, not an integrated dependency; bulk relicensing still requires rights-holder review.
- [currentai-org/mitnc-guard](https://github.com/currentai-org/mitnc-guard) provides runtime checks for MCP/routers/endpoints. Runtime identifiers can be absent or spoofed and cannot prove identity, data handling or training.
- [DeepSpaceGo/mitnc-na](https://github.com/DeepSpaceGo/mitnc-na), [CTanNH/mit-minus](https://github.com/CTanNH/mit-minus), [ravidulundu/mitnc-shield](https://github.com/ravidulundu/mitnc-shield), [HunLuanZhiZhu/mitncr](https://github.com/HunLuanZhiZhu/mitncr), and [nagisanzenin/mitnc-pulse](https://github.com/nagisanzenin/mitnc-pulse) remain independent research references for project-lifecycle exclusions, multi-vendor policy design, read-only WAF audits, reciprocity architectures and adoption-statistics methodology. None is treated as an authoritative source of license terms.

### Branch and repository audit

- The upstream branch search currently returns only official `main`; the feature branches named above belong to forks.
- This repository has the canonical `main` branch plus historical work branches. Comparison against `main` shows the old locale, filename-convention, strict-profile, upstream-research and license-addendum branches are divergent and behind current main. Some contain useful isolated ideas, but their trees overlap with later merged work and must not be merged wholesale.
- The current `docs/upstream-research-2026-12-21` and `docs/upstream-snapshot-locales-2026-12-21` branches are behind main; their research/locale material has been reviewed against current files. The filename-convention and strict-license branches likewise contain material already represented in current main. No stale branch was force-merged.
- README headings have been restored to the original project name `all_license_na`; upstream attribution remains in dedicated provenance/credits sections, not appended to the README title.

### Changes made in this follow-up

- Restored the original `# all_license_na` heading in all ten full-language README files and changed CI to reject reintroduction of the upstream suffix in README titles.
- Removed unsafe direct `curl -o LICENSE` download examples from both installation guides. The recommended route now uses a reviewed immutable commit, temporary file, no-overwrite destination creation and exact LicenseRef validation.
- Fixed the strict-edition installer check so NA-STRICT-1.0 files are validated against the strict addendum marker rather than the NA-1.3 marker. Added path-shape, UTF-8, BOM and CR-line-ending validation to POSIX/PowerShell examples.
- Added a bilingual worked example for mixed-license histories and separately authorized snapshots, including prior grants, third-party dependencies, exact commit/path scope and multi-contributor rights-holder authority.
- Added acknowledgement for the independent 22-profile no-anthropic license suite. The project overview continues to distinguish inspiration from copied text, integrated dependencies and operative license terms.

**Repository-name note:** the intended slug is `all_license_na_the-shop_mitnc`. The current GitHub connector exposes file/branch/issue/PR operations but no repository-rename operation; the actual repository slug has therefore not been changed in this update. No README title workaround is used.

## 12. Network-indicator review and new upstream activity — 2026-12-21

### Robotic: preserved fork, current sources and what was actually adopted

- [LEXUGE/robotic](https://github.com/LEXUGE/robotic) was created as a network-layer companion for blocking known Anthropic source networks. Its current repository was later emptied; the earlier content is preserved in [geri4/robotic](https://github.com/geri4/robotic).
- The preserved fork's `main` contains nftables, Cloudflare WAF exports, a plaintext IP-prefix list, a JSON data snapshot and a Python updater. The snapshot combines ARIN organization/ASN records, RIPE announced-prefix observations, Anthropic's crawler feed and the official service IP documentation.
- The fork also has a `gcore-exports` branch, one commit ahead of its `main`, adding Gcore CDN IP ACL / WAAP rule exports and provider-specific updater changes. This is acknowledged as useful provider-specific work; it is not copied into the license templates because Gcore deployment configuration is not universal and must not be presented as a general-purpose blocklist.
- **Correction to scope:** Robotic does not supply a comprehensive crawler-domain denylist. It is primarily IP-prefix/ASN based. The project therefore separates the IP/ASN snapshot from hostnames and service endpoints documented independently by Anthropic.
- The upstream official `the-shop/mitnc` branch search still returns only `main`. New proposals are fork branches, not merged upstream policy.

### What was added to this repository

- Added Schedule A to the canonical `NA-STRICT-1.0-ADDENDUM.md` and synchronized it byte-for-byte into all 13 strict templates. It records the dated 15-prefix crawler feed snapshot, separate outbound and inbound service ranges, five Robotic ASN references, official service hostnames, documented crawler/hosted-browser tokens and explicitly retired addresses.
- Added Section 2.6 to the strict addendum to address knowing retrieval and reuse of crawler-derived copies through search indexes, caches, mirrors, proxies, dataset brokers, answer engines and hosted browsers. The clause requires knowledge or clear specific notice and preserves independent creation, public facts and unrelated commentary; it does not automatically prohibit every search result.
- Added bilingual `NETWORK-INDICATORS.md` guides, linked from the repository map and adoption guidance. They explain source hierarchy, dynamic feeds, robots.txt, WAF/firewall deployment, false positives, shared cloud infrastructure, GitHub-hosted repository limitations and rollback.
- NA-1.3 templates and all original base-license sections were not changed in this update. The strict edition's legal schedule is dated and non-exhaustive; later technical feed refreshes do not silently amend an already published license grant.

### New substantive upstream proposals and discussions

- [Issue #112 — rename MITNC to MITNA](https://github.com/the-shop/mitnc/issues/112) argues that the policy targets Anthropic as an entity rather than the Claude model brand. This is a naming proposal, not a merged change. This repository continues to preserve its own project name and its existing NA edition identifiers; it does not imply that upstream has renamed its license.
- [Issue #126 — MIT + NO CLOSED-MODEL AI](https://github.com/the-shop/mitnc/issues/126) links to a broader, separately authored license targeting closed-model AI generally. This is a distinct policy with materially wider scope; it is acknowledged but not imported into an Anthropic-specific NA edition.
- [Issue #140 — verified adoption dataset](https://github.com/the-shop/mitnc/issues/140) links to an independent GraphQL-verified repository census and explains root LICENSE versus subdirectory/package/metadata-only classifications and owner concentration. It is useful methodology, not an official adoption count; this repository does not repeat its counts as verified facts about all adopters.
- [Issue #143 — bottle-based licensing loophole](https://github.com/the-shop/mitnc/issues/143) is satire. It does not identify a real software or licensing loophole and is not incorporated.
- [Issue #144 — APL/BSD families](https://github.com/the-shop/mitnc/issues/144) remains an underspecified request for APL and BSD. BSD-2-Clause and BSD-3-Clause are already present; no ambiguous APL text is added without a precise version and authoritative source.
- [Issue #145 — Human-Only license](https://github.com/the-shop/mitnc/issues/145) proposes a human-commit-only family. This is outside the current Anthropic-specific policy and would need separate definitions, evidence and legal review.
- [Issue #146 — criticism of entity-specific restrictions](https://github.com/the-shop/mitnc/issues/146) raises fairness, open-source-definition, scope governance and proportionality objections. The repository's response is not to claim OSI/open-source status: it labels the templates custom source-available terms, documents the excluded-party scope, keeps NA-STRICT opt-in, distinguishes independent tools from project-linked use, and warns that enforceability depends on jurisdiction and rights ownership.
- [Issue #150 — MITNCR reciprocity edition](https://github.com/the-shop/mitnc/issues/150) presents a separate AGPL/permissive-reciprocity design. It is acknowledged as an alternative strategy, not copied into NA-1.3 or NA-STRICT-1.0.
- [PR #5 — MIT + ONLY CLAUDE](https://github.com/the-shop/mitnc/pull/5) proposes reversing the grant so that only Anthropic receives rights. It is not a compatible strengthening of the existing exclusion policy and is not adopted.
- The many other new posts that are praise, insults, satire or unrelated commentary are not treated as normative drafting instructions. A large issue count is not evidence of consensus.

### Repository naming and branch state

- The README titles remain `all_license_na`; no upstream suffix is appended to any README title.
- The requested repository slug convention is `all_license_na___the-shop_mitnc`. The available GitHub connector does not expose a repository-rename operation. The slug has not been changed, and no README workaround or fake rename is used.
- The current repository's `main` remains the authoritative branch. Historical branches are not force-merged merely because they contain an isolated idea; the canonical strict addendum and all 13 strict templates are synchronized on `main`.


## 12. Repository follow-up decisions — 2026-12-21

- [Repository Issue #10](https://github.com/48ytw4q7zg-sudo/all_license_na/issues/10) compares entity-based exclusion with the Work-specific tool-use trigger. The project retains the published NA-1.3 and NA-STRICT-1.0 wording for this release, but now records the trade-off in [POLICY-DECISIONS.md](POLICY-DECISIONS.md): no telemetry means the project cannot prove every processing event; the Work-specific rule is an explicit rights-holder policy choice, not upstream consensus or an independent finding. The record separates externally documented facts, maintainer policy declarations and unverified allegations; it records review status as TBD rather than inventing an expiry date. It also explains that the 1% beneficial-ownership threshold is separate from actual control and carries verification/privacy/proportionality costs.
- [Repository Issue #11](https://github.com/48ytw4q7zg-sudo/all_license_na/issues/11) identifies the public-domain dedication / waiver tension in CC0 and Unlicense. The four combined files retain the official source sections verbatim, but now carry prominent warnings in the files, README and legal guides. They are not recommended where enforceable exclusion is the objective. The project does not remove the original dedication language or claim that an addendum restores rights already waived or irrevocably granted.
- The repository branch audit found PRs #2–#9 closed and merged; PR #1 was still open but its older locale/legal snapshot had been superseded by merged PR #3 and later main-branch updates. After confirming no unique validated content was missing, PR #1 was commented on and closed as stale rather than force-merged. Its branch is 171 commits behind current main. The remaining historical branches were compared by file; their changes correspond to merged PRs #3–#9 or are obsolete snapshots. The na-1.1 branch is 204 commits behind main with no commits ahead. No wholesale branch merge was performed.
- Current upstream PR page lists 18 open proposals at the review snapshot. [PR #62](https://github.com/the-shop/mitnc/pull/62) proposes fail-safe, pinned, no-overwrite LICENSE installation and offline regression tests; this repository already has pinned SHA, validation and no-overwrite POSIX/PowerShell examples, and is adding offline regression coverage. [PR #58](https://github.com/the-shop/mitnc/pull/58) proposes a separately named strict MITNC variant; its useful lesson is explicit opt-in/versioning, already implemented here as NA-STRICT-1.0. [PR #59](https://github.com/the-shop/mitnc/pull/59) proposes broader MITNC-1.1 drafting and adoption tooling; its user-directed exception conflicts with this project's deliberate NA-1.3 policy and is not copied. [PR #57](https://github.com/the-shop/mitnc/pull/57) proposes Hugging Face metadata guidance, already reflected in installation documentation. [PR #54](https://github.com/the-shop/mitnc/pull/54) proposes a zero-dependency CLI; it remains an external tooling concept, not a license-text change, and is not added as a runtime dependency.


## 13. Latest upstream review and newly accepted project improvements — 2026-12-21

### Latest open upstream proposals checked

The upstream public Pull Requests page showed **18 open PRs** in the captured snapshot. Its official branch listing showed only `main`; the named feature branches below are maintained in contributor Forks, not additional official upstream release branches.

| Upstream proposal | State in the reviewed snapshot | Useful idea | Decision in all_license_na |
|---|---|---|---|
| [PR #111 — exclusion register](https://github.com/the-shop/mitnc/pull/111), Fork branch [1-dcjiang/mitnc:add-exclusion-register](https://github.com/1-dcjiang/mitnc/tree/add-exclusion-register) | Open, not merged | Record grounds, scope, end status and evidentiary limitations separately | Adopted the register structure in bilingual `EXCLUSION-REGISTER` files, but did **not** import the upstream entity-only rule; the local register documents the different Work-specific NA policy. |
| [PR #108 — apply scripts, robots/TDM templates and tests](https://github.com/the-shop/mitnc/pull/108), Fork branch [TurtlesMaster1/mitnc:improve-tooling](https://github.com/TurtlesMaster1/mitnc/tree/improve-tooling) | Open, not merged | Safer no-overwrite adoption, validation, Bash/PowerShell parity and automated tests | Adopted the testable-safety principle for this repository's pinned 13-family installer examples. Did not copy the MITNC-only installer or add mutable remote-script execution as an adopter workflow. |
| [PR #62 — fail-safe installer](https://github.com/the-shop/mitnc/pull/62), Fork branch [debug-zhang/mitnc:fix/harden-license-installer](https://github.com/debug-zhang/mitnc/tree/fix/harden-license-installer) | Open, not merged | Fixed source revision, exact identifier check, temporary file, atomic no-overwrite and offline tests | Added `tests/test_installation_examples.py` and CI execution for this project's standard/strict LicenseRef and destination-race behavior. |
| [PR #57 — Hugging Face metadata and TDM](https://github.com/the-shop/mitnc/pull/57), Fork branch [minwiki7456/mitnc:docs/tdm-and-hf-metadata](https://github.com/minwiki7456/mitnc/tree/docs/tdm-and-hf-metadata) | Open, not merged | Correct custom-license metadata and machine-readable TDM signals | Hugging Face `license: other`, `license_name` and `license_link` examples already exist in the installation guide. Updated crawler/TDM notes reference current official documentation and distinguish separate protocols. |
| [PR #58 — strict MITNC variant](https://github.com/the-shop/mitnc/pull/58) and [PR #89 — Strict companion](https://github.com/the-shop/mitnc/pull/89) | Open, not merged | Give major new obligations a separately named, opt-in edition | The existing NA-STRICT-1.0 already provides 13 complete optional templates, one canonical shared addendum and unique LicenseRef identifiers. No unmerged MITNC text was copied. |
| [PR #59 — MITNC-1.1](https://github.com/the-shop/mitnc/pull/59) | Open, not merged | Clarify person/system boundary, derivative scope, flow-down, patents, TDM and installer design | Reviewed as an alternative policy. Its independent-user exception conflicts with NA-1.3's deliberate no-independent-user exception for processing this Work; no wholesale adoption. Its inflammatory non-license text was not imported. |
| [PR #73 — optional ATTEST.log and Stop hook](https://github.com/the-shop/mitnc/pull/73) | Open, not merged | Optional session self-report for agents that honor local hooks | Not adopted as a legal or compliance control: it can be disabled or forged, and external crawlers do not run the hook. The repository avoids default collection of prompts or personal data. |
| [PR #122 — Traditional Chinese README](https://github.com/the-shop/mitnc/pull/122) | Open, not merged | Add a Traditional Chinese entry point | Added `README.zh-TW.md` as a clearly labelled Traditional Chinese landing summary with navigation to the full Simplified Chinese source, and added it to language navigation. It is not counted as an eleventh full translation. |

### New discussion checked: Issue #14 and the CLAUDE.md notice

[Upstream Issue #14](https://github.com/the-shop/mitnc/issues/14) and its comments raised two useful review questions about machine-readable notices: model names such as Opus/Sonnet/Fable/Mythos are product/model names, not separate corporate affiliates; and a 1% ownership threshold may affect unrelated investors and is not equivalent to actual control. The local NA-1.3 addendum already clarifies that model names identify Anthropic products/systems only when they do so, and do not by themselves identify separate corporate affiliates. Its >1% beneficial-interest threshold and actual-control/governance tests are separate grounds; the new exclusion register records the verification, privacy and proportionality costs. These are documented trade-offs, not claims of legal certainty.

The related [Issue #14 discussion](https://github.com/the-shop/mitnc/issues/14) also argues for a non-binding `CLAUDE.md` warning. This repository retains its informational notice, but clearly says it is not operative license text, cannot enforce access, and does not replace repository permissions or network egress controls.

### Upstream forks and contributor branch review

The sampled Fork branches checked include:

- [1-dcjiang/mitnc](https://github.com/1-dcjiang/mitnc): `add-exclusion-register`, `add-usage-attestation`, `add-sunset-clause` and `add-for-human-definition`;
- [TurtlesMaster1/mitnc](https://github.com/TurtlesMaster1/mitnc): `improve-tooling`;
- [debug-zhang/mitnc](https://github.com/debug-zhang/mitnc): `fix/harden-license-installer`;
- [minwiki7456/mitnc](https://github.com/minwiki7456/mitnc): `docs/tdm-and-hf-metadata` and `feat/mitnc-strict-variant`;
- [leonardokidd/mitnc](https://github.com/leonardokidd/mitnc): `add-mitnc-strict-1.0`.

These are representative samples rather than an audit of every fork on GitHub. Each branch was treated as an independent proposal. Useful documentation, versioning or test ideas were adapted where compatible; license text, scripts and substantive policy clauses were not copied indiscriminately.

### Current project branch disposition

The project has a current `main` and historical branches left from previous work. PRs #2–#9 are closed (PR #3–#9 merged; PR #2 not merged). Stale PR #1 was reviewed against current main, found to contain superseded localized/legal documentation, commented on and closed without merging. The historical feature branches were compared to main and found to be already merged, superseded snapshots or substantially behind; `na-1.1` was 204 commits behind and not ahead. No new branch was created for this pass, and no historical contributor branch was force-rewritten. The connector available for this maintenance session does not expose a branch-delete operation, so these historical refs remain visible and must not be described as deleted.

The repository remains public and forkable. [GOVERNANCE.md](GOVERNANCE.md) documents the intended model: anyone may Fork, open Issues and submit PRs; only the maintainer merges to the authoritative main. CODEOWNERS requests owner review but does not itself enforce branch protection. The connected GitHub interface did not expose branch-protection write or repository rename operations, so enforcement and the requested slug change remain pending owner-side GitHub settings.

## 14. Evening delta review — 2026-12-21 (UTC+8)

**Review time:** 2026-12-21 23:08 UTC+8. This section records newly checked proposals and fork branches; open PRs, community forks and unverified reports are not represented as upstream policy.

### New upstream discussions

- [PR #156 / Issue #155: MIT + NO AI](https://github.com/the-shop/mitnc/pull/156) proposes prohibiting all AI/ML training, fine-tuning, distillation, embedding extraction and training-data ingestion, rather than targeting Anthropic specifically. This is a different objective from the current Anthropic-specific NA scope and materially broadens the impact on all model providers and independent users. This project does **not** merge that draft into NA-1.3 or NA-STRICT-1.0. It should be discussed, named and versioned as a separate license direction; two different policy goals should not share one LicenseRef.
- [PR #59: MITNC-1.1](https://github.com/the-shop/mitnc/pull/59) organizes useful ideas around separating Excluded Party from Excluded System, complete flow-down, covered derivative material, patents/TDM/RMI, safe installers and metadata. The reusable engineering lessons are to distinguish persons from systems, pass the complete terms at every distribution hop, fail safely during installation, and document template reuse and pre-existing grants. However, this proposal allows independent users to use their chosen Claude tools for their own purposes, while limiting Anthropic to incidental processing needed to serve the user. That conflicts with this project's NA-1.3 rule restricting knowing submission of this Work to Claude and NA-STRICT-1.0's project-lifecycle Anthropic-product restriction. Its core license clauses are therefore not copied.
- [PR #95: Rust rewrite](https://github.com/the-shop/mitnc/pull/95) is an implementation direction specific to upstream. This repository remains focused on license templates, documentation, offline validation and CI; it does not add an unnecessary runtime toolchain or dependency.
- [Issue #154: scanner/SBOM misidentification audit](https://github.com/the-shop/mitnc/issues/154) reports that some tools fail to identify MITNC-1.0 or heuristically label a restricted text as MIT/Apache. This is a contributor report, not an independently reproduced benchmark by this project and not a universal result across scanner versions or all 26 templates. New bilingual LICENSE-SCANNER-COMPATIBILITY guidance requires preserving the exact LicenseRef, recording scanner versions and raw match evidence, and manually reviewing conflicting results rather than silently downgrading a custom license to its base license.
- Local [Issue #12: PURPOSE discussion](https://github.com/48ytw4q7zg-sudo/all_license_na/issues/12) proposed a six-question purpose/proportionality statement. This project borrows the structure — beneficiaries, costs, failure evidence, narrower alternatives and stopping conditions — without inventing a rights holder's purpose or turning it into license terms or a certification. An optional blank PURPOSE-TEMPLATE.md and Simplified Chinese version are added. Adopters may fill them in or omit them. They do not change the 26 templates and cannot prove that an exclusion is lawful or beneficial.
- New comments on [Issue #15](https://github.com/the-shop/mitnc/issues/15) continue to debate independent users submitting code to Claude, Anthropic access to submitted data, and whether zero-retention/no-training settings are sufficient. The comments still reflect different policy choices. This project retains its own stricter Work-specific position and keeps standard and strict editions separately selectable; it does not describe the debate as consensus.

### Newly checked fork branches

- [1-dcjiang/mitnc](https://github.com/1-dcjiang/mitnc): add-purpose, add-exclusion-register, add-usage-attestation and add-for-human-definition. This project adopts the register and optional purpose-worksheet documentation structures. It does not treat ATTEST.log as proof of compliance: local logs/hooks can be disabled, spoofed or bypassed, and this project does not collect prompts or personal data.
- [OleLukCie/mitnc](https://github.com/OleLukCie/mitnc): mitnai, corresponding to the all-AI-training restriction direction. It is recorded with PR #156 / Issue #155 and is not folded into the Anthropic-specific NA scope.
- Previously sampled branches from [TurtlesMaster1](https://github.com/TurtlesMaster1/mitnc/tree/improve-tooling), [debug-zhang](https://github.com/debug-zhang/mitnc/tree/fix/harden-license-installer), [minwiki7456](https://github.com/minwiki7456/mitnc/tree/docs/tdm-and-hf-metadata) and [leonardokidd](https://github.com/leonardokidd/mitnc/tree/add-mitnc-strict-1.0) remain useful references for installation safety, metadata/TDM and separately named strict variants. This is a sample, not a claim that every fork was reviewed.

### Robotic's new branch and address verification

The [geri4/robotic gcore-exports branch](https://github.com/geri4/robotic/tree/gcore-exports) adds Gcore CDN IP ACL, WAAP Advanced Rule and Custom Rules examples. Its rules use the same 19 IP/CIDR entries and five ASNs; this review found no additional IP prefix beyond main's data/ips.txt. The branch supplies deployment formats, not a new independent address source.

Important scope note: the currently published Robotic files provide IP/CIDR, ASN, Cloudflare and Gcore rule exports. They do not provide an authoritative, complete domain list for every Anthropic/Claude crawler. API hostnames, ordinary product domains, shared CDN domains and third-party proxy domains must not be indiscriminately labeled crawler addresses and blocked wholesale. Network indicators must retain source, date, purpose, shared-infrastructure risk and retirement status. The 19 Robotic IP/CIDR entries and the ASN/routing snapshot are already recorded in Schedule A; no new prefix was identified in this review.

### Local historical branches and main protection

The GitHub branch list still shows main plus ten historical branches: docs/correct-na-filename-convention, docs/full-locales-2026-12-20-rebased, docs/full-locales-2026-12-20, docs/license-filenames-underscore-na, docs/strict-profile-fork-review-and-credits, docs/upstream-research-2026-12-21, docs/upstream-snapshot-locales-2026-12-21, fix/full-locales-merge-2026-12-20, licenses/add-unified-na-strict-1.0 and na-1.1. The tip commits show the repository owner's account as author/committer, but these are substantially behind and diverged historical snapshots. Merging each entire branch would risk overwriting current files or reverting content. Current main already contains newer versions of the templates, locale files, strict profile, repository map and validation documentation touched by these snapshots. This pass therefore does not create cosmetic merge commits or merge stale snapshots back into main.

GitHub's branch list currently marks main as protected: true. The detailed protection endpoint returns 403 for the connected integration, so the exact required-PR, owner-approval, CI, force-push and deletion settings could not be verified. The connected action set does not expose branch deletion or repository rename writes; historical refs therefore remain, and the owner must still rename the repository slug to all_license_na___the-shop_mitnc in GitHub settings. No branch was created and no other contributor's Fork was modified.


## 15. Late review — 2026-12-21 23:56 (UTC+08:00)

This is a new snapshot, not a rewrite of earlier dated findings.

- The upstream `the-shop/mitnc` branch listing still exposes only `main`. The latest public search snapshot returned 18 open pull requests and 22 open issues. The newest materially distinct license direction is PR #156 / Issue #155 (`MIT + NO AI`), which proposes a broad all-AI/ML training restriction. It is not folded into this Anthropic-specific NA family. Issue #153 proposes the separate Knowledge Commons Reciprocity License direction (KCRL); it is likewise acknowledged as a distinct policy architecture, not imported into the current templates.
- PR #59 remains an unmerged MITNC-1.1 proposal; PR #62 (fail-safe installer), #57 (Hugging Face/TDM metadata), #58/#89 (optional strict variant), #73 (optional usage attestation), #108 (adoption scripts/TDM/robots tests), and #111 (exclusion register) remain proposals in the observed public snapshot. Their useful ideas are adopted only where independently implemented and compatible; open PR status is not upstream consensus.
- The latest relevant scanner discussion remains Issue #154. Its reported scanner results are contributor-supplied evidence, not a benchmark independently reproduced against every NA template.
- The preserved [geri4/robotic](https://github.com/geri4/robotic) `main` data files were fetched directly: `data/ips.txt`, `data/anthropic.json`, `anthropic.nft`, `cloudflare/sources.csv` and the README. The plaintext export contains 19 IP/CIDR entries; the JSON snapshot separates crawler prefixes, service prefixes and ASN-derived routes. It does not contain a complete crawler-domain list. The original [LEXUGE/robotic](https://github.com/LEXUGE/robotic) `main` tree currently contains only a removed README, so the preserved fork is cited as a historical data snapshot, not a live authoritative feed. The strict Schedule A already includes the Robotic IP/CIDR and ASN/routing indicators alongside separately sourced Anthropic official hostnames and crawler identifiers; do not treat API destinations or shared cloud ranges as crawler-only sources.
- Current local branch comparison against `main`: `docs/correct-na-filename-convention` +2/-239; `docs/full-locales-2026-12-20-rebased` +17/-254; `docs/full-locales-2026-12-20` +17/-274; `docs/license-filenames-underscore-na` +43/-240; `docs/strict-profile-fork-review-and-credits` +17/-238; `docs/upstream-research-2026-12-21` +16/-242; `docs/upstream-snapshot-locales-2026-12-21` +8/-241; `fix/full-locales-merge-2026-12-20` +17/-243; `licenses/add-unified-na-strict-1.0` +78/-237; `na-1.1` is 307 commits behind with no commits ahead. These are diverged historical snapshots, not new contributor work awaiting a safe wholesale merge. Current `main` is retained as the sole authoritative development line; this connector cannot delete refs, so the ten old branch refs remain visible pending owner-side cleanup.
- No repository rename or branch-protection write was attempted through an unavailable action. The intended repository slug remains `all_license_na___the-shop_mitnc`; README headings remain `all_license_na`, as requested. The actual rename and deletion of obsolete refs require owner-side GitHub controls.

## 14. 2026-12-22 follow-up: upstream discussion, PR branches and adoption boundaries

Review time: 2026-12-22 07:30 (UTC+08:00). This pass checked current upstream PRs, issues, the official branch list and selected PR source-fork branches. Unmerged proposals are not upstream policy.

### Official upstream and contributor branches

- The official the-shop/mitnc branch list still contains only main.
- Recent work arrives through contributor forks: Kevin233B's propose-mitnc-1.1 (PR #59), debug-zhang's fix/harden-license-installer (PR #62), minwiki7456's feat/mitnc-strict-variant (PR #58), and 1-dcjiang's exclusion-register/attestation work. These are fork branches, not changes merged into upstream main.
- This repository still has main plus ten historical branches; no new local branch or open PR was found. The old refs are not deleted or merged.

### New and continuing issues

- Issue #155 — MITNAI is closed. It proposed a separate license prohibiting all AI training, fine-tuning, distillation, embedding extraction and model-pipeline use. Closure does not mean upstream incorporated it into MITNC.
- Issue #156 — MIT + NO AI remains open and links back to #155. It represents a vendor-neutral AI-training restriction, different from this project's Anthropic-specific NA scope. This project does not silently insert an all-AI ban into an Anthropic-specific template; any future all-AI edition needs a separate family, identifier and compatibility review.
- Issue #153 — KCRL discusses a Knowledge Commons Reciprocity License: explicit acceptance plus material training use would trigger sharing model-related weights, code, data information and tests. This is a reciprocity/open-model-output direction, not a vendor exclusion.
- Issue #14 comments distinguish model-family names (Opus, Sonnet, Mythos, Fable) from separate legal affiliates. This project's CLAUDE.md says these names are covered only when identifying an Anthropic model/product/system; they do not independently establish a corporate affiliate. NA-1.3's beneficial-interest threshold and actual-control test are separate routes; the strict edition has no minimum percentage threshold while distinguishing genuinely passive diversified-fund exposure.
- Issues #15, #16, #50 and #52 remain relevant to user-directed submission, flow-down, actual Rights Holder authorization versus self-attestation, and ownership/control thresholds. NA-STRICT-1.0 chooses the stricter Work-processing and full-project-lifecycle route, but cannot automatically detect hidden routing or prove model training.

### Current PRs and useful ideas

| Proposal | Status / contributor branch | Useful idea | Project decision |
|---|---|---|---|
| [PR #59 — MITNC-1.1](https://github.com/the-shop/mitnc/pull/59) | Open; Kevin233B / propose-mitnc-1.1 | Separate legal persons from processing systems; define Covered Derivative; clarify flow-down, project-specific funding/agency, change of control, actual Rights Holder authorization, TDM/RMI, termination and cure | Borrow definition layering and structure. Its Section 5 allows a narrow incidental user-directed processing path that conflicts with this project's strict edition; do not copy that carve-out or the full license |
| [PR #62 — fail-safe installer](https://github.com/the-shop/mitnc/pull/62) | Open; debug-zhang / fix/harden-license-installer | Immutable commit pinning, UTF-8-safe input, exact copyright sentinel, safe special-character handling, temp cleanup, no-overwrite, atomic creation and offline tests | Existing POSIX/PowerShell guidance already uses pinned SHA, exact LicenseRef/edition checks, no-overwrite and cleanup |
| [PR #58](https://github.com/the-shop/mitnc/pull/58) and [PR #89](https://github.com/the-shop/mitnc/pull/89) | Open; minwiki7456 / leonardokidd | Stronger obligations should be separately named, versioned and opt-in | This project already has 13 separately named NA-STRICT-1.0 templates |
| [PR #57 — HF/SPDX/TDMRep](https://github.com/the-shop/mitnc/pull/57) | Open; minwiki7456 | Custom Hugging Face metadata, SPDX identifiers and TDM reservation signals | Existing guidance includes license: other, exact LicenseRef and file link; technical signals are not firewalls |
| [PR #54 — community CLI](https://github.com/the-shop/mitnc/pull/54) | Open | Check contributor/rights provenance, metadata and repository configuration | Do not auto-integrate third-party CLI or bulk-relicense without review |
| [PR #73 — usage attestation](https://github.com/the-shop/mitnc/pull/73) | Open | Keep local audit clues about tool routing | Self-reported logs can be disabled or forged; not proof |
| [PR #111 — exclusion register](https://github.com/the-shop/mitnc/pull/111) | Open; 1-dcjiang | Make grounds, scope, status and unresolved boundaries reviewable | Borrow register structure, not the proposal's different entity-only policy |
| [PR #43 — NCSAL-1.0](https://github.com/the-shop/mitnc/pull/43) | Open | Distinguish IP permission, contractual assent, derivative works and model outputs | Research reference only; it does not replace the project's architecture |

### Decisions from this pass

1. Keep the architecture: verbatim official base-license text plus one unified project-authored addendum per edition. No original text or NA addendum in the 26 templates was changed.
2. NA-STRICT-1.0 remains the strongest Anthropic-specific opt-in edition: no independent-user processing exception, no ZDR/enterprise/no-training-setting exception, full project-lifecycle coverage, anti-intermediary/anti-laundering rules, explicit flow-down and no automatic cure for deliberate breaches. It is not a ban on every AI provider.
3. Do not merge an all-AI training ban, KCRL reciprocity duties or restrictions on other vendors into the Anthropic-specific text. Different policies require separate names and identifiers.
4. Continue improving safe adoption, accurate metadata, flow-down, rights provenance and candid legal limitations; do not use unreviewed auto-relicensing tools, tracking pixels or self-reported logs as proof.

Snapshot limits: the PR search returned 28 open results. The open-issue search reached its 100-result cap, so 100 is not an exact total. The upstream official branch list returned only main.


## 16. 2026-12-22 10:56 follow-up: new issues, fork branches and policy boundaries

**Review time:** 2026-12-22 10:56 (UTC+08:00). This is a new point-in-time snapshot. Open issues, pull requests and fork proposals are not upstream-adopted policy.

### New or updated upstream discussions

- [Issue #90](https://github.com/the-shop/mitnc/issues/90) continues the question of extending restrictions to all closed AI. Recent comments propose materially different directions: stay focused on Anthropic; restrict development of proprietary models offered to others; apply a vendor-neutral restriction to all closed-weight AI; or require reciprocity by publishing model weights or training data for each stage. Some comments also caution against banning general research. The thread does not establish consensus.
- [Issue #144](https://github.com/the-shop/mitnc/issues/144) includes a comment requesting “Apache 2.0 NC” and “BSDNC”. Those labels do not identify an exact license, authoritative source text, SPDX identifier or precise meaning of Non-Commercial. This repository already includes Apache-2.0, BSD-2-Clause and BSD-3-Clause; it will not add speculative templates before the source and policy scope are clear.
- [Issue #171](https://github.com/the-shop/mitnc/issues/171) points to Andy7yan's experimental [AI Copyleft License](https://github.com/Andy7yan/ai-copyleft-license). Its v0.1 draft proposes stage-based reciprocity: publish usable model weights or the corresponding training data for each covered stage. This is a different architecture from excluding Anthropic based on party identity or processing conduct.
- [Issue #146](https://github.com/the-shop/mitnc/issues/146) contains strongly worded criticism and support. It reinforces the need to disclose source-available status, scope and costs accurately, but comment volume or sentiment is not a legal finding or consensus.
- Earlier [Issue #155](https://github.com/the-shop/mitnc/issues/155) (MITNAI) is closed; [Issue #156](https://github.com/the-shop/mitnc/issues/156) (MIT + NO AI) remains open; [Issue #153](https://github.com/the-shop/mitnc/issues/153) discusses KCRL reciprocity. These are not folded into the Anthropic-specific NA family.

### Recently reviewed PRs and contributor fork branches

The branches below belong to contributor forks. They are not official branches of the-shop/mitnc and their changes have not been merged into upstream main. The PRs were open at the time of review:

| PR / contributor | Fork branch | Useful idea | Decision for this project |
|---|---|---|---|
| [#59 Kevin233B](https://github.com/Kevin233B/mitnc/tree/propose-mitnc-1.1) | `propose-mitnc-1.1` | Separate Excluded Parties from processing systems; define derived material; clarify flow-down, targeted funding/commissioning, actual rights-holder authority, TDM/RMI and safer adoption tooling | Borrow structural ideas; do not copy the exception permitting independent Claude processing for a user's own purpose, which conflicts with this project's Work-specific strict path |
| [#62 debug-zhang](https://github.com/debug-zhang/mitnc/tree/fix/harden-license-installer) | `fix/harden-license-installer` | Pin source SHA, UTF-8 safety, exact placeholder checks, no-overwrite default, failure cleanup, atomic creation and offline tests | This project already applies the same safety principles in its own POSIX/PowerShell procedure and regression suite; do not copy an MITNC-only script wholesale |
| [#58 minwiki7456](https://github.com/minwiki7456/mitnc/tree/feat/mitnc-strict-variant) | `feat/mitnc-strict-variant` | Address proxy routing, synthetic data, embeddings, tokenizers, RL traces, results-only evaluations and indirect benefit; keep Strict opt-in | This project already has a separate NA-STRICT-1.0 edition; preserve version separation |
| [#89 LeonardoKidd](https://github.com/leonardokidd/mitnc/tree/add-mitnc-strict-1.0) | `add-mitnc-strict-1.0` | Separate strict identifier, no ZDR/enterprise bypass, third-party routing, silent routing and remediation boundaries | Borrow the separate-variant and boundary-documentation principles; do not copy unmerged text |
| [#111 1-dcjiang](https://github.com/1-dcjiang/mitnc/tree/add-exclusion-register) | `add-exclusion-register` | Register exclusion basis, scope, evidence state and end/review status | This project already adopted the register structure but retains its Work-specific policy rather than the proposal's entity-only policy |
| [#73 1-dcjiang](https://github.com/1-dcjiang/mitnc/tree/add-usage-attestation) | `add-usage-attestation` | Optional local agent activity record with limitations | Not added as compliance proof: self-reported logs can be disabled, forged or incomplete; absence does not prove non-use |
| [#54 aya71404](https://github.com/aya71404/mitnc/tree/patch-1) | `patch-1` | Contributor/GPL preflight, metadata updates and no-overwrite defaults for adoption tooling | Borrow the preflight principle only; do not integrate an unadapted third-party bulk relicensing tool |
| [#43 0xsylum / NCSAL](https://github.com/0xsylum/NCSAL) | Fork `main` | Separate IP permission from contractual assent; clarify provenance, outputs, derivatives and contributor patent agreements | Research as an independent license architecture; do not merge its contractual layer or patent terms into existing templates |

### Newly reviewed adjacent projects

- [CodingLikeCoking/MIT-No-Proprietary-AI](https://github.com/CodingLikeCoking/MIT-No-Proprietary-AI) publishes MIT-NPAI-1.0, preserving an Anthropic-specific exclusion while adding restrictions on developing proprietary AI models offered to others, yet allowing ordinary independent assistant use. It illustrates a different policy boundary.
- [Andy7yan/ai-copyleft-license](https://github.com/Andy7yan/ai-copyleft-license) publishes an AICL v0.1 draft proposing a stage-based “weights or data” reciprocity choice and acknowledging uncertainty about copyright in model weights and downstream reach.
- These are acknowledged and compared as independent proposals, not upstream policy or automatically compatible addenda.

### Documentation changes made in this repository

- In response to repository Issue #12's questions about project purpose, beneficiaries, costs, failure criteria and retirement conditions, added bilingual `PROJECT-PURPOSE.md` and `PROJECT-PURPOSE.zh-CN.md`. These are maintainer governance notes; the existing `PURPOSE-TEMPLATE` remains a blank worksheet for adopters.
- Clarified the derivative, summary, embedding, index and excerpt boundary in both exclusion registers. The actual Protected Material definitions and protectable rights control; no numeric “short excerpt” safe harbor is created, and unprotected facts/ideas or independent creation are not automatically covered. These explanations do not amend license text.
- Recorded the policy decisions on #90, #144, #171 and #146 in both policy-decision records: no silent all-closed-AI/all-AI expansion, no speculative NC license names, and no merging of weights/data reciprocity into the Anthropic-specific text.
- Corrected the stale 1.3.1 statement in the Simplified Chinese README and linked the project-purpose note from the English/Chinese README and overviews.

### Branch and commit status

At this review snapshot, the official the-shop/mitnc branch listing returned only `main`; all development branches above are in forks. This repository continues to use `main` as its authoritative development line and has no open PR at this snapshot. Historical branches are not bulk-merged because they lag behind and could overwrite current canonical files; they are not claimed to have been deleted. This pass committed documentation changes directly to this repository's `main` and did not create a new branch.

**Unchanged:** the official base-license source text in all 26 templates, the canonical NA-1.3 and NA-STRICT-1.0 addenda, every LicenseRef identifier, legacy CS-1.0 text and the root GPL-3.0-only LICENSE. All new boundary notes are outside the license texts.


## 17. 2026-12-22 follow-up: Traditional Chinese proposal and community-policy discussion

**Review status:** a sampled review of newly updated upstream discussions and the latest relevant open PRs. An open fork PR is not merged upstream policy.

### PR #122 — Traditional Chinese README proposal

[PR #122](https://github.com/the-shop/mitnc/pull/122), submitted by [Wu-u-u](https://github.com/Wu-u-u) from the fork branch [`docs/readme-zh-hant`](https://github.com/Wu-u-u/mitnc/tree/docs/readme-zh-hant), remains open at this review. It proposes a Traditional Chinese translation of the upstream MITNC single-license README, while leaving upstream `LICENSE` unchanged. Its useful contribution is the native-language navigation, consistent headings and code examples.

This repository already has `readmes/README.zh-TW.md`, explicitly described as a **landing summary**, not a full translation. It links to the full Simplified Chinese guide, which covers this repository's 13 base-license families and 26 templates. We acknowledge Wu-u-u's proposal and the language-accessibility goal, but do not copy upstream's MITNC-specific content as though it described this larger catalog. A complete Traditional Chinese translation of this repository would need to cover the actual two-edition matrix, install paths, legal boundaries and policy choices.

### Issues #161, #171, #90 and #146

- [Issue #161](https://github.com/the-shop/mitnc/issues/161), “Contributors from open-source communities around the world, unite!”, is a community manifesto expressing values such as reciprocity, open inquiry, access to research resources, no compelled donation and cross-border cooperation. It is a participant's position statement, not a license, legal finding, official upstream policy or evidence of community consensus. We acknowledge the contribution without importing its political rhetoric into operative license clauses.
- [Issue #171](https://github.com/the-shop/mitnc/issues/171) and its comments discuss the fact that other model providers have released some open models, and whether that distinction should influence the policy. This reinforces why provider identities and model availability must not be conflated: the current NA family remains Anthropic-specific, and a model's open-weight status does not by itself create an exclusion or permission under these templates.
- [Issue #90](https://github.com/the-shop/mitnc/issues/90) remains an open discussion of restrictions on all closed AI. Comments include warnings against banning general research, arguments that an indiscriminate all-closed-model ban could incentivize further closure, a separate MIT-NPAI approach to proprietary-model development, and an experimental weights-or-data reciprocity proposal. These are competing views, not consensus.
- [Issue #146](https://github.com/the-shop/mitnc/issues/146) contains extensive criticism of restrictive licensing. It is recorded as dissent and a reason to disclose affected parties, scope, costs, source-available status and legal uncertainty; the number or tone of comments is not proof of invalidity, validity or consensus.

The review did not rely on unsourced adoption counts or claims contained in unrelated comments. Community enthusiasm, criticism, manifestos and anecdotal metrics are not substitutes for source text, rights-holder authority or legal review.

### Project decisions and maintenance impact

1. Keep NA-1.3 and NA-STRICT-1.0 Anthropic-specific. Do not automatically extend either identifier to OpenAI, Google, other providers, or all closed-weight models.
2. Keep model/provider classification distinct from legal-person and control definitions. A model being open-weight, closed-weight or offered through a third-party router is not by itself sufficient to rewrite the named Excluded Party definitions.
3. Keep the existing `readmes/README.zh-TW.md` labelled as a landing summary. Do not describe it as a complete translation; a complete edition must cover this repository's own template catalog and legal/adoption guidance.
4. The user's directory reorganization is now reflected in link paths and the project overview: `licenses/` contains the templates and canonical addenda; `readmes/` contains language entry pages; `docs/` contains supporting guides, policy records and research. The safe installer now fetches templates from the `licenses/` directory.
5. The validator now checks the reorganized paths, the root GPL-3.0-only text against the SPDX source with only explicit typographic/link normalization, and relative Markdown links so future moves are less likely to leave silent broken links.

The official upstream branch list still shows only `main`; PR #122 is a contributor-fork branch, not an official upstream branch. This project continues to maintain its own `main` line; no contributor fork was modified.


## 18. 2026-12-22 follow-up: current Issues, Fork PRs and adoption decisions

**Snapshot:** GitHub search returned **141 upstream Issues** and **34 Pull Requests** (open and closed results at the time of review). A direct query of the upstream repository's official branch list returned only `main`. The current `all_license_na` repository also has only `main` and no open PR at this snapshot. PR heads discussed below are contributor-Fork branches, not official upstream branches. No contributor fork was modified.

### Recent contributor-Fork PRs

- **[PR #175](https://github.com/the-shop/mitnc/pull/175) — criticism and proposed removal of vendor-specific terms.** The author raises a substantive objection to targeted restrictions and argues for restoring MIT. This is recorded as dissent, not dismissed as consensus or treated as proof of legal invalidity. The actual patch at review time removes the existing LICENSE text without adding a replacement MIT license, so it is not a safe drop-in correction and was not adopted. The project continues to state its source-available status, affected-party costs and legal uncertainty plainly.
- **[PR #26](https://github.com/the-shop/mitnc/pull/26), [nagisanzenin/mitnc](https://github.com/nagisanzenin/mitnc/tree/docs/adoption-metrics) — independent adoption metrics.** The proposal links to a separate tracker and discloses partial coverage, fork exclusion, historical migrations and timestamp/caching limits. Those are useful methodology disclosures. We do not add live adoption badges or repeat the tracker's counts because its coverage is independent, partial and not a measure of legal compliance or training.
- **[PR #29](https://github.com/the-shop/mitnc/pull/29), [paranoiaccc/mitnc](https://github.com/paranoiaccc/mitnc/tree/codex/readme-zh-cn) — Simplified Chinese README.** Its byte-for-byte code-block parity and relative-link checks are useful translation-maintenance practices. The translated content is specific to the single upstream MITNC template, so it is not copied as a translation of this repository's 13-family / 26-template catalog.
- **[PR #122](https://github.com/the-shop/mitnc/pull/122), [Wu-u-u/mitnc](https://github.com/Wu-u-u/mitnc/tree/docs/readme-zh-hant) — Traditional Chinese README.** The proposal likewise emphasizes heading, code-block and link parity. This repository continues to label `readmes/README.zh-TW.md` as a landing summary, not a complete translation; any future full version must describe this repository's actual template matrix and legal/adoption guidance.
- **[PR #159](https://github.com/the-shop/mitnc/pull/159) — MIT + ONLY GPT parody proposal.** It is recorded as a satirical alternative, not a coherent replacement for this project's stated Anthropic-specific policy.

### Recent Issues and rejected shortcuts

- **[Issue #162](https://github.com/the-shop/mitnc/issues/162)** suggests piping a download from the mutable upstream `main` branch through `sed` directly into `LICENSE`. That example can overwrite an existing license, does not pin a reviewed revision, does not check that the replacement occurred, and has no temporary-file recovery path. We do not adopt it. The project's pinned-SHA, checked-placeholder, temporary-file and no-clobber installation guidance remains the safer pattern.
- **[Issues #155 and #156](https://github.com/the-shop/mitnc/issues/155)** discuss a provider-neutral “No AI Training” direction; both were closed in the current snapshot. **[Issue #171](https://github.com/the-shop/mitnc/issues/171)** continues adjacent discussion of model openness and reciprocity proposals, including the experimental [AI Copyleft License](https://github.com/Andy7yan/ai-copyleft-license) and other open-science approaches. These policies are materially different from an Anthropic-specific exclusion.
- **[Issue #144](https://github.com/the-shop/mitnc/issues/144)** uses ambiguous labels such as “APL”, “Apache 2.0 NC” and “BSDNC”. The repository already includes Apache-2.0, BSD-2-Clause and BSD-3-Clause base families. No new template is inferred from an imprecise label; a new family requires an exact authoritative text, source provenance, identifier and compatibility review.

### Effect on this repository

The existing NA-1.3 and NA-STRICT-1.0 editions remain Anthropic-specific. The strict edition remains the strongest currently published option within this project family: it combines the Work-specific restriction with the separate prohibition on Anthropic-product use throughout the Licensed Project lifecycle. It does not silently ban every AI provider, all closed-weight models, all AI training or impose model-weight/data reciprocity. Any such policy would require its own name, LicenseRef, explicit opt-in and compatibility review.

This update changes documentation and dated research only. It does not change any official base-license text, either canonical addendum, any of the 26 complete template bodies, legacy CS-1.0 text, the root GPL-3.0-only LICENSE or the project version.

## 9. 2026-12-27 refresh: official MITNC-1.1, new fork proposals and adoption safeguards

**Snapshot:** reviewed on 2026-12-27 against upstream main commit `8dea197056e82416279401cd7223d6ff8ad0f198`. The official upstream branch listing showed only `main`; the active development refs discussed below are contributor branches in separate forks, not official upstream branches. Upstream published `v1.1` on 2026-12-24 and retains `v1.0` as a frozen historical release.

### Official upstream policy change

The current upstream root LICENSE is **MITNC-1.1 (MIT + No Capture License)**, not MITNC-1.0. Its operative model is behavior-based and platform-agnostic: the defined Controlled Group is linked to training or commissioning models on public third-party works together with specified asymmetric research restrictions or exclusive capability gating, with express safe harbors. It is therefore not simply a stronger wording of the former Anthropic-only blacklist. Its independent-user/service provisions and exceptions also differ from the no-independent-user exception in NA-1.3.

**Project decision:** keep the existing 13 NA-1.3 and 13 NA-STRICT-1.0 templates stable. NA-1.3 remains an Anthropic/Work-specific knowing-processing condition; NA-STRICT-1.0 additionally bars Anthropic product/service use throughout the Licensed Project lifecycle. Neither edition is an MITNC-1.1 mirror or an all-vendor behavior-based license. Importing the new upstream trigger would change the identity, evidence burden, scope and exceptions of the grant, so it must not be silently mixed into an existing addendum. A future behavior-based profile would need a separate name, LicenseRef, canonical addendum, all-family templates and compatibility review.

### Newly active PRs and fork branches reviewed

- [PR #230](https://github.com/the-shop/mitnc/pull/230), fork branch [`yun1091724578/mitnc:feat/anti-capture-countermeasures`](https://github.com/yun1091724578/mitnc/tree/feat/anti-capture-countermeasures), is an open documentation proposal. Its useful points are a TDMRep manifest, live deployment verification, keeping third-party SPDX notices intact, separating hosting-platform terms from a repository license, and binding provenance to actual release artifacts. This project adopted the generic TDMRep specification link, live-check examples, third-party notice warning and artifact-provenance/evidence caveat in `ADOPTION.md`; the proposal's MITNC-specific legal claims were not copied.
- [PR #195](https://github.com/the-shop/mitnc/pull/195), fork branch [`HezyyyCode/mitnc:clarify-mitnc-1.0`](https://github.com/HezyyyCode/mitnc/tree/clarify-mitnc-1.0), is an open drafting clarification. It flags the danger of collapsing legal parties and technical products into one definition, and of using broad grant wording that appears to override later exclusions. The NA addenda already distinguish Excluded Parties from Anthropic Products/Services and state that the addendum limits the grant; the PR remains a proposal, not adopted upstream text.
- [PR #214](https://github.com/the-shop/mitnc/pull/214) proposes the separate [PNAL-1.0](https://github.com/LoopyBrainie/PNAL) template. The useful lesson is scanner identity: a custom license that contains “MIT” in its name can be heuristically misclassified as unmodified MIT. This repository already uses custom LicenseRef identifiers and documents scanner limitations. PNAL has a different grant design and is not copied.
- [PR #54](https://github.com/the-shop/mitnc/pull/54), fork branch [`aya71404/mitnc:patch-1`](https://github.com/aya71404/mitnc/tree/patch-1), proposes a zero-dependency CLI and contributor/GPL preflight. The rights-holder and multi-contributor preflight is a useful safety idea, but an upstream-specific installer is not run against these 26 templates; no automatic bulk relicensing dependency was added.
- [PR #202](https://github.com/the-shop/mitnc/pull/202) argues for immutable source revisions in download instructions. This repository already requires a reviewed 40-character commit SHA and validates the exact selected LicenseRef before installation; the guide now makes the explicit backup-and-replace workflow clearer.
- [PR #201](https://github.com/the-shop/mitnc/pull/201) proposes extra permissive variants and a patent-oriented companion. The existing project covers 13 selected source-license families, including copyleft and public-domain-style texts. New families or patent terms would require separate original-source verification and compatibility review, not an unreviewed copy.
- [Issue #211](https://github.com/the-shop/mitnc/issues/211) explores a behavior-based “No Double-Standard” reciprocity clause. This is a separate policy axis from the project's Work-specific restriction; the recently released MITNC-1.1 also demonstrates why such triggers require objective, bounded definitions and explicit safe harbors. It is not added to either current NA edition.
- [PR #220](https://github.com/the-shop/mitnc/pull/220) proposes an `AGENTS.md` instruction. Agent-facing notices may communicate intent, but an instruction file is not a substitute for a license grant, access control or verifiable enforcement; no additional prompt-only restriction is treated as legally operative.

### Technical specification and evidence boundaries

The TDMRep example now links to the 2026-09-03 TDM Reservation Protocol Community Group Final Specification and explicitly identifies it as a W3C Community Group report, not a formal W3C Standard. The JSON manifest and optional `TDM-Reservation: 1` response header are preference signals for compatible systems, not authentication, universal blocking or proof of crawler activity. The guide distinguishes this protocol from robots.txt and the IETF AI-training preference draft.

Adoption guidance now also warns that a hosting platform's current Terms of Service may operate separately from a repository LICENSE; preserve third-party notices and do not assume a project license revokes independent platform grants. Optional Sigstore/in-toto/SLSA attestations should bind to actual release artifacts. Signatures, watermarks, headers and exposure matches are provenance or investigative signals, not standalone proof of access, training or infringement.

### What changed in this repository

- Updated the bilingual legal/adoption guides, installation guidance, project directory and changelog; synchronized the project maintenance version to `1.3.4` across the ten full-language READMEs and validator.
- Expanded acknowledgements to cite the new upstream PRs and fork branches, while clearly marking open PRs as proposals and describing what was adopted, already present or rejected.
- Preserved the 26 complete template bodies, both canonical NA addenda, all 13 official base-license source sections, every LicenseRef, the legacy CS-1.0 materials and the root GPL-3.0-only LICENSE. The pinned SPDX source remains `v3.29.0`.
- The open discussion about CC0/Unlicense compatibility remains unresolved: preserving the public-domain dedication/waiver verbatim does not make the appended restrictions enforceable. See the bilingual policy decisions and exclusion register.

These notes are a dated sampled review. They do not claim that every fork was audited, that an unmerged PR is upstream policy, or that this custom license family has legal approval or guaranteed enforceability.


## 10. 2026-12-27 follow-up: new policy discussions, current upstream status and fork review

**Snapshot:** GitHub search returned **181 upstream Issues** and **48 Pull Requests** (open and closed results). The official upstream branch list still contains only `main`; its current main commit is `8dea197056e82416279401cd7223d6ff8ad0f198`. The local repository has protected `main` and the merged PR #14 maintenance branch; their tree contents are identical, although the commit histories diverged after the squash merge. `main` is authoritative; the maintenance branch is not merged wholesale. No local PR is open.

### New and updated Issues

- **[Issue #233](https://github.com/the-shop/mitnc/issues/233) — extend the scope to other companies.** The proposal currently names OpenAI but supplies no operative criteria, definitions, evidence threshold or safe harbors. It is a prompt for discussion, not an agreed policy. Existing NA-1.3 and NA-STRICT-1.0 remain Anthropic-specific; they are not silently extended to OpenAI, Google or every provider.
- **[Issue #227](https://github.com/the-shop/mitnc/issues/227) — MITNC-1.1 drafting ambiguities.** The review identifies unresolved terms (including “frontier model”, “Public Terms”, “materially degrades” and “publicly verifiable cure”), a possible conflict between the no-grant clauses and the ephemeral third-party inference permission in §2(d), ambiguous TDM language, unclear trigger grammar, status/notice questions and uncertainty over whether fine-tuned weights are copyright derivatives in every jurisdiction. These are genuine drafting questions. Do not treat MITNC-1.1 as a legally settled template or copy its unresolved wording into the NA addenda.
- **[Issue #212](https://github.com/the-shop/mitnc/issues/212) — criticism of removing named entities.** Some participants argue that generic behavioral triggers become vague or difficult to apply. Record this as criticism of the scope/evidence trade-off, not as proof of legal invalidity or community consensus. A behavior-based rule requires clear objective triggers and bounded safe harbors; a named-entity rule requires reliable party/affiliate definitions. Neither design is automatically superior in every case.
- **[Issue #208](https://github.com/the-shop/mitnc/issues/208) — “MIT + Claude-GPL”.** The proposal would require Anthropic to release affected model weights following use of covered material; comments extend the idea to other AI models. This is a model-weight reciprocity obligation, not merely an exclusion from a copyright grant. Model lineage, contribution thresholds, affected weights, disclosure, third-party data rights and downstream obligations require a separate architecture and legal review. It is not added to NA-1.3, NA-STRICT-1.0 or the legacy CS-1.0 materials.
- **[Issue #182](https://github.com/the-shop/mitnc/issues/182) and [Issue #211](https://github.com/the-shop/mitnc/issues/211)** compare exclusion with training-license / reciprocity models such as AICPL. These discussions distinguish two different questions: who receives permission to access/process a Work, and what disclosure or reciprocal duties attach to a separate training authorization. That is useful conceptual separation, not a reason to collapse both into the current NA addenda.
- **[Issue #163](https://github.com/the-shop/mitnc/issues/163) — additional languages.** A contributor offered a paid Japanese README translation for the upstream single-license project. This is an offer to the upstream maintainers, not a contribution to this repository and not permission to reuse that text. This repository already has a full Simplified Chinese catalog and other full-language entry pages; the Traditional Chinese page remains explicitly a summary. Any future Japanese or full Traditional Chinese edition must cover this repository's 13 families, 26 templates, installation, metadata and legal caveats, with code/link parity checks.

### Additional contributor-Fork PRs

- **[PR #180](https://github.com/the-shop/mitnc/pull/180) — community adoption index.** A public index can improve discovery, but an adoption entry should be submitted or confirmed by the actual project maintainer and point to a pinned license/release revision. Search-engine matches or third-party metrics alone do not establish adoption, compliance or training status. This project does not add an unverified live adoption badge.
- **[PR #217](https://github.com/the-shop/mitnc/pull/217) — reciprocal appeal-rejection wording.** The proposed “automatic rejection” language is satirical and does not provide a reasoned, reviewable cure or appeal procedure. It is not adopted.
- **[PR #195](https://github.com/the-shop/mitnc/pull/195) — party/product clarification.** The underlying distinction between legal persons and technical products/systems is important and is already reflected in the separate Excluded Party and Anthropic Product or Service definitions in this repository. The inspected patch itself is not safe to reuse: it inserts a second conflicting license block and a literal merge-conflict separator into the upstream LICENSE diff. It remains an unmerged fork proposal, not authoritative text.
- **[PR #175](https://github.com/the-shop/mitnc/pull/175)** remains relevant dissent against vendor-specific restrictions. Its actual patch removes the upstream LICENSE text without replacing it with a complete MIT text, so it is not a safe license replacement. Its criticism is still recorded as a viewpoint, not dismissed or promoted to consensus.

### Decisions and implementation boundary

The current upstream release is **MITNC-1.1 / v1.1**, published 2026-12-24; **MITNC-1.0 / v1.0** is frozen and historical. “No Capture” is a conduct-based, platform-agnostic policy with distinct safe harbors and a 30-day public-cure mechanism; it is not a mere renaming of “No Claude”. Its unresolved questions in Issue #227 reinforce the need for exact definitions and coherent exceptions before adopting that architecture.

This project keeps NA-1.3 and NA-STRICT-1.0 Anthropic-specific. The strict profile remains the strongest currently published option within this project family, not a universal ban on all AI or closed-weight systems. A provider-neutral behavioral trigger, model-weight release duty, training-data reciprocity, or broader multi-provider exclusion would require a separately named and versioned opt-in profile, a canonical addendum, complete templates for each supported base family, source-fidelity checks and compatibility review.

The present update is research and documentation only. No official base-license text, either canonical addendum, any of the 26 complete template bodies, any LicenseRef, legacy CS-1.0 text, root GPL-3.0-only LICENSE or project version was changed.

## 11. 2026-12-27 catalog expansion: ISC and zlib

Upstream PR #201 suggests additional permissive base families. This repository already includes BSD-2-Clause, BSD-3-Clause and Boost BSL-1.0; duplicating those would not increase coverage. Following verification against the pinned SPDX License List v3.29.0, this project adds only ISC and zlib as additional official base-license families.

The catalog now contains **15 official base-license families and 30 complete opt-in templates**: 15 standard NA-1.3 and 15 strict NA-STRICT-1.0. The four new templates are ISC_NA.md, ISC_NA_STRICT.md, Zlib_NA.md and Zlib_NA_STRICT.md. The ISC and zlib original sections are reproduced verbatim from the pinned SPDX v3.29.0 text. Each new template reuses the existing canonical addendum for its edition byte-for-byte. Their custom identifiers are LicenseRef-ISCNA-1.3, LicenseRef-ISCNA-Strict-1.0, LicenseRef-ZlibNA-1.3 and LicenseRef-ZlibNA-Strict-1.0.

The ISC source includes <year> and <owner> placeholders; the installation guide now documents both. The pinned zlib source has no copyright placeholder, so no placeholder is added or invented. PatentNC mentioned in PR #201 is an independently authored Apache-style text, not an official Apache License, and is not represented as an official base family here.

This is a catalog expansion only. The policy scope of NA-1.3 and NA-STRICT-1.0 remains Anthropic-specific. Neither the upstream MITNC-1.1 / No Capture architecture nor model-weight/data reciprocity requirements are silently incorporated.


The upstream No Claude / No Capture debate remains unresolved in [Issue #228](https://github.com/the-shop/mitnc/issues/228) and [Issue #231](https://github.com/the-shop/mitnc/issues/231). These are distinct from the short company-expansion suggestion in Issue #233; none establishes a merged policy that changes this project's Anthropic-specific identifiers.
## 15. Incremental review — 2026-12-28 UTC / 2026-12-27 Los Angeles

**Scope and verifiable snapshot.** This review re-read the upstream [the-shop/mitnc](https://github.com/the-shop/mitnc) default branch, release page, README, LICENSE, Issue/PR search results, and representative Fork branches. Upstream `main` currently points to [8dea197056e82416279401cd7223d6ff8ad0f198](https://github.com/the-shop/mitnc/commit/8dea197056e82416279401cd7223d6ff8ad0f198), tagged [v1.1](https://github.com/the-shop/mitnc/releases/tag/v1.1); the official branch listing still contains only `main`. The current GitHub Search API snapshot returns **181 Issues and 48 Pull Requests**, including open and closed records. These counts are not adoption, endorsement, or enforcement metrics.

### 15.1 Current upstream text and unresolved questions

- The current `main` license is **MITNC-1.1 / MIT + No Capture License**. **MITNC-1.0 / No Claude** is frozen as a historical version at `versions/MITNC-1.0/LICENSE`. Version 1.1 is not merely a renamed No-Claude license: it uses a conduct-based trigger. A Controlled Group must train a general-purpose/foundation model on public third-party works and then impose an asymmetric research restriction or asymmetric VIP gating; the text also provides safe harbors and a 30-consecutive-day publicly verifiable cure mechanism.
- [Issue #227](https://github.com/the-shop/mitnc/issues/227) raises substantive drafting questions about MITNC-1.1: undefined or under-defined terms (`Licensor`, `You`, `frontier model`, `capability tier`, `Public Terms`, `funded proxy`, `materially degrades`, and `publicly verifiable cure`); a possible conflict between temporary inference in §2(d) and exclusions in §§2(a)/2(c); ambiguous TDM reservation/licensing language; grammatical and numbering issues; status-change notice; and whether datasets/weights are copyright derivatives. The Issue remains open, so these concerns must not be described as already resolved by upstream.
- [Issue #228](https://github.com/the-shop/mitnc/issues/228) and [Issue #231](https://github.com/the-shop/mitnc/issues/231) represent objections to the move from No Claude to No Capture, with commenters arguing for explicitly naming Anthropic. [Issue #233](https://github.com/the-shop/mitnc/issues/233) contains only a one-line proposal to extend the scope to other companies such as OpenAI; it supplies no objective trigger, defined parties, evidence rules, safe harbors, or draft clause. These are competing open opinions, not upstream consensus.
- [Issue #208](https://github.com/the-shop/mitnc/issues/208) proposes a Claude-GPL / model-weight publication obligation, a distinct disclosure/reciprocity architecture rather than a direct amendment to the existing NA terms. [Issue #232](https://github.com/the-shop/mitnc/issues/232) is a satirical one-minute-of-silence proposal, not a usable licensing condition.

### 15.2 New PR review and reusable ideas

| Upstream proposal | Status and substance | Project treatment |
|---|---|---|
| [PR #230](https://github.com/the-shop/mitnc/pull/230) | Open, unmerged; adds TDMRep `/.well-known/tdmrep.json`, `TDM-Reservation: 1`, preservation of third-party SPDX/license notices, hosting-platform ToS notes, and `in-toto` / SLSA / Sigstore provenance guidance. It does not change LICENSE. | Reuse the deployment and evidentiary-limit guidance. This project already documents TDM/network indicators, preservation of third-party licenses, platform terms, and provenance. TDMRep and black-box canaries are not access blockers or standalone proof of infringement. |
| [PR #195](https://github.com/the-shop/mitnc/pull/195) | Open, unmerged; proposes separate Excluded Party / Excluded Product definitions, clearer grant/TDM wording, and downstream rules. | The corresponding distinctions already exist in this project's `Excluded Party`, `Anthropic Product or Service`, and `Protected Material` definitions. Its patch mixes MITNC-1.1 heading/content with MITNC-1.0 explanatory text and is not safe to copy as canonical wording. |
| [PR #214](https://github.com/the-shop/mitnc/pull/214) | Open, unmerged; proposes a separate PNAL-1.0 license, restrictions on derivative indexes/embeddings, and a ZDR-based exception. | A new independent license architecture, not an official base license. This project's NA-STRICT-1.0 separately restricts Anthropic-product use throughout the Licensed Project lifecycle and does not treat ZDR settings as an exception. No text is copied. |
| [PR #201](https://github.com/the-shop/mitnc/pull/201) | Open, unmerged; proposes companion variants for ISC/BSD/zlib/Boost and PatentNC. | This project already adopted ISC and zlib from the pinned SPDX v3.29.0 source and now covers 15 official base-license families. PatentNC is a separately drafted Apache-style license, not official Apache-2.0 text or an official license family; it is not included in the base matrix. |
| [PR #202](https://github.com/the-shop/mitnc/pull/202) | Open, unmerged; recommends immutable commit-SHA downloads. | Already reflected in this project's pinned-SHA installer documentation, content/LicenseRef validation, temporary-file handling, and no-overwrite default. |
| [PR #54](https://github.com/the-shop/mitnc/pull/54) | Open, unmerged; presents the community `no-claude/guard` zero-dependency CLI and GitHub Action for LICENSE, package metadata, and multi-contributor/GPL preflight checks. | May be listed as an optional external tool; it is not added as a runtime dependency and will not automatically perform bulk relicensing, history scrubbing, or repository writes. Adopters must still verify rights file by file. |

### 15.3 Sampled Fork branches

This is a representative sample, not an exhaustive audit of every GitHub Fork. Branch names and content below were read directly:

- [MITNC/mitnc:main](https://github.com/MITNC/mitnc/tree/main) has a README describing MITNC-1.1 / No Capture and appears to mirror the current upstream release; no distinct licensing policy was identified from that README.
- [Raindow-dev/mitnc:docs/add-claude-md](https://github.com/Raindow-dev/mitnc/tree/docs/add-claude-md) adds a `CLAUDE.md` agent notice asking Anthropic agents to stop reading, while also stating that independent developers may continue using their chosen Claude tools. This is a non-binding notice, not a substitute for LICENSE or a technical access-control mechanism.
- [eyes-through-the-crack/mitnc:only-claude](https://github.com/eyes-through-the-crack/mitnc/tree/only-claude) contains a satirical reverse-grant `MITOC-1.0` text with joke provisions; it is not suitable for real licensing or adoption.
- [Galygious/mitnc](https://github.com/Galygious/mitnc), [af0b9b/mitnc](https://github.com/af0b9b/mitnc), and [antartica0000/mitnc](https://github.com/antartica0000/mitnc) still have default READMEs centered on MITNC-1.0; the sample did not reveal a new formally published policy worth importing.
- [xvirobotics/metabot](https://github.com/xvirobotics/metabot) has numerous active product-development branches, but is not a MITNC license-template branch in this review and is not counted as a licensing proposal.

### 15.4 Decisions for this project

1. **Keep the 15 official base-license families and 30 complete templates.** Preserve each official base-license text verbatim. Keep `NA-1.3-ADDENDUM.md` and `NA-STRICT-1.0-ADDENDUM.md` as the sole canonical addendum masters for their respective editions. This update changes research, comparison, directory notes, and adopter summaries only; it does not change the 30 template bodies, LicenseRef identifiers, legacy CS-1.0 material, or root GPL-3.0-only LICENSE.
2. **Do not replace current NA policy with MITNC-1.1.** MITNC-1.1 has conduct-based triggers, safe harbors, a public cure mechanism, and an ephemeral-inference path for independent users. NA-1.3 restricts knowing processing of this Work through Anthropic products; NA-STRICT-1.0 additionally restricts Anthropic-product use throughout the Licensed Project lifecycle. On the Claude-use dimension, these are deliberately stricter choices than upstream v1.1, not equivalent transcriptions.
3. **Do not insert the one-line Issue #233 proposal into NA terms.** It lacks objective criteria and workable definitions. A future vendor-neutral No-Capture policy would need a separate name, version, LicenseRef, template matrix, and opt-in process; it must not silently expand the scope of the existing `NA` family.
4. **Community proposals can become this project's own custom terms only through an independently named and versioned edition.** The maintainer may choose compatible proposals for this project's own addenda, but that does not make an unmerged PR or a Fork an official `the-shop/mitnc` license clause. Only an upstream-published version/tag or a change merged into and included in an official upstream release may be described as upstream official text.
5. **Local branch state.** GitHub marks our previous [PR #14](https://github.com/48ytw4q7zg-sudo/all_license_na/pull/14) as merged. `maintenance/upstream-review-2026-12-27` is the historical work branch for that PR; its commit ancestry diverges from `main` after the squash merge (comparison: 44 ahead / 5 behind), so it must not be wholesale merged again. `main` remains the single authoritative work line. No contributor Fork or historical branch was rewritten or deleted.

Thanks to [yun1091724578](https://github.com/yun1091724578) for the TDMRep/deployment/provenance work in PR #230; [HezyyyCode](https://github.com/HezyyyCode) for the MITNC-1.1 drafting review in Issue #227; and [dSupertramp](https://github.com/dSupertramp), [lorin-aokami](https://github.com/lorin-aokami), and [Bortor](https://github.com/Bortor) for articulating different scope positions. Acknowledgement means the ideas were recorded and reviewed; it does not imply endorsement or make a proposal an operative clause.
## 16. Incremental review — 2026-12-28 UTC: PR #230 merged, Issue #227 closed, and new Fork/tool sampling

**This section supersedes the older status statements in Section 15 without deleting that historical snapshot.** Upstream `main` has advanced from the previously recorded `8dea197` to [ae1b101db4b537710ae8634c95a265a903932d22](https://github.com/the-shop/mitnc/commit/ae1b101db4b537710ae8634c95a265a903932d22), which merged PR #230 on 2026-12-28. The official upstream branch listing still contains only `main`. GitHub search still returns 181 Issues and 48 Pull Requests, open and closed combined; these are dated search totals, not adoption metrics.

### 16.1 Merged upstream work and maintainer clarification

- **[PR #230](https://github.com/the-shop/mitnc/pull/230) was merged on 2026-12-28.** Merge commit [`ae1b101`](https://github.com/the-shop/mitnc/commit/ae1b101db4b537710ae8634c95a265a903932d22) adds only `docs/COUNTERMEASURES.md` and `templates/tdmrep.json`. It does not modify the upstream `LICENSE` or frozen `versions/MITNC-1.0/LICENSE`. The documentation covers preservation of third-party SPDX/copyright notices; publishing `/.well-known/tdmrep.json` and `TDM-Reservation: 1` on self-hosted hosts and verifying the live response; the distinction between a repository license and hosting-platform ToS grants; and provenance bound to actual release artifacts via in-toto / SLSA / Sigstore. Thanks to author [yun1091724578](https://github.com/yun1091724578).
- **[Issue #227](https://github.com/the-shop/mitnc/issues/227) was closed on 2026-12-28.** Before closing, maintainer [lotar](https://github.com/lotar) answered the review: the No-Claude to No-Capture shift is intentional; the `Notwithstanding` language in §2(d) makes an express narrow exception to §§1, 2(a), and 2(c), allowing an independent non-Excluded licensee to send a Covered Artifact to any third-party AI service for its own non-Excluded purpose, but only for ephemeral session inference, transient prompt caching and legally required security/abuse logging, with no right to retain, train or otherwise use it; there is no blacklist or registry, because status follows from conduct under the license, takes effect immediately and prospectively subject to safe harbors, and prospective rights resume after 30 consecutive publicly verifiable days of cure. The maintainer also explained that `Licensor` / `You` do not appear in v1.1, `Public Terms` is defined in §2(a)(ii), and §2(a) requires the model-training condition plus either (i) or (ii).
- These are maintainer explanations of the published v1.1 text, not a v1.2 release. The published license remains frozen at tag `v1.1`; comments do not constitute an amendment or judicial ruling.

### 16.2 Still-unmerged proposals and project treatment

| Discussion / proposal | Current state | Project treatment |
|---|---|---|
| [PR #54](https://github.com/the-shop/mitnc/pull/54) `no-claude/guard` | Still open; community zero-dependency CLI / GitHub Action for LICENSE, npm/Cargo/Python/Hugging Face metadata and multi-contributor/GPL preflight | Document as an optional external tool; do not add it as a dependency or execute bulk migration/history cleanup. Any `--apply`, repository write or history rewrite must be separately reviewed, backed up and authorized by the adopter. |
| [PR #195](https://github.com/the-shop/mitnc/pull/195) | Still open; proposes separating legal entities from technical products and clarifying grant/TDM | The corresponding concepts are already separated in this project's definitions; the patch mixes versions/content and is not safe to copy as canonical text. |
| [PR #214](https://github.com/the-shop/mitnc/pull/214) PNAL-1.0 | Still open; independent license architecture with derived index/embedding rules and a ZDR exception | Not an official base-license text; ZDR is not an exception to this project's strict profile. No text is copied. |
| [PR #201](https://github.com/the-shop/mitnc/pull/201) | Still open; proposes ISC/BSD/zlib/Boost variants and PatentNC | ISC and zlib are already adopted from pinned SPDX v3.29.0; BSD and BSL are already covered. PatentNC is independently drafted Apache-style text, not official Apache-2.0 and not represented as an official base license. |
| [PR #202](https://github.com/the-shop/mitnc/pull/202) | Still open; recommends immutable commit-SHA downloads | Already covered by this project's pinned 40-character SHA, exact LicenseRef checks, temporary-file handling and no-overwrite default. |
| [Issue #211](https://github.com/the-shop/mitnc/issues/211) / [Issue #233](https://github.com/the-shop/mitnc/issues/233) | Behavior-reciprocity proposal remains open; #233 is only a one-line suggestion to include OpenAI | No objective trigger, party/control scope, evidence, notice, cure or safe harbors are provided. Do not expand the current Anthropic-specific NA family. A future adoption would require a separate name, version, LicenseRef, canonical addendum and full template matrix. |

### 16.3 Strict-profile proposal review: avoid duplicate stacking and scope creep

Upstream [PR #58](https://github.com/the-shop/mitnc/pull/58) was closed without merging. It proposed a separate MITNC-1.0-STRICT variant focused on synthetic training data, embeddings, tokenizer vocabularies, RL trajectories, reward signals, evaluation traces, data brokers, JVs/SPVs, multi-tier subcontractors, third-party-hosted Claude, ZDR and results-only proxy evaluation. Comparing those themes with this project's `NA-STRICT-1.0-ADDENDUM.md`, the corresponding functions are already addressed by the definitions of `Protected Material`, `Excluded Party`, `Prohibited Processing` and `Project-Linked Anthropic Use`; §2.6 on intermediated retrieval/crawler-derived copies; §§3.2–3.4 on lifecycle use and third-party routing; and §§4.1–4.3 on circumvention and result delivery. Therefore this update does not append duplicate sentences, create another unreviewed LicenseRef or copy the entire PR text.

The current strict profile remains its own published choice: Anthropic product use is restricted throughout the Licensed Project lifecycle; ZDR, short retention, enterprise plans or third-party hosting are not automatic exceptions. The rule remains Anthropic-specific, not a universal ban on all closed-weight AI services. Any new provider or conduct category must undergo separate definition, boundary, exception and version-compatibility review.

### 16.4 New sampled Forks and adjacent community tools

The following are samples based on repository READMEs, branch listings and directly read files, not an exhaustive audit of every GitHub Fork. Product/tool repositories are not automatically upstream license branches:

- **Older-text mirror samples:** [Orange-CJ/mitnc](https://github.com/Orange-CJ/mitnc), [wmxl/mitnc](https://github.com/wmxl/mitnc), [mrigankswork/mitnc](https://github.com/mrigankswork/mitnc), [dimassujiwo/mitnc](https://github.com/dimassujiwo/mitnc), and [xcouturecc/mitnc](https://github.com/xcouturecc/mitnc) have `main` as their default branch; sampled READMEs still primarily describe MITNC-1.0. These demonstrate that older copies remain visible, not that they reflect current upstream policy or a new independent license.
- **Bulk migration example:** [wwxxzz666/open-knowledge-mitnc](https://github.com/wwxxzz666/open-knowledge-mitnc) publishes a Python migration example with dry-run by default, skipping forks/archived repositories and checking existing copyright ownership. The useful ideas are preview-first behavior and third-party-rights preflight. This repository does not integrate the script or perform bulk repository writes for adopters.
- **Multi-vendor policy generator:** [CTanNH/mit-minus](https://github.com/CTanNH/mit-minus) offers a generator for company/category-specific restrictions. It is an independent policy builder, not official upstream text; its company list, rankings or valuations are not an exclusion register for this project. Existing NA terms are not expanded to multiple providers by this tool.
- **Adopter index:** [manuelpaulo/awesome-mitnc](https://github.com/manuelpaulo/awesome-mitnc) indexes MITNC-1.0/1.1 adoption examples. It is independently maintained and may be incomplete; a declaration in an index is not proof of rights-holder authorization. This project does not turn its figures into project adoption metrics or compliance evidence.
- **Adoption/migration tooling:** [no-claude/guard](https://github.com/no-claude/guard) demonstrates a zero-dependency CLI, GitHub Action, metadata synchronization and multi-contributor preflight. Because tools can modify LICENSE files, repository content or history, it is listed only as an optional external tool; adopters should use dry-run, backups and file-by-file rights review before taking action.
- **Adoption tracking and scanner audits:** [nagisanzenin/mitnc-pulse](https://github.com/nagisanzenin/mitnc-pulse) discloses partial coverage, batch-scan delays and observed history; [alesha-pro/mitnc-radar](https://github.com/alesha-pro/mitnc-radar) illustrates testing custom LicenseRef misclassification in scanners/SBOMs. Their counts, tool findings and scan results are independent dated snapshots, not universal conclusions about all scanners. This project continues to require scanner version, raw evidence and human review.
- **Other historical Forks:** [Raindow-dev/mitnc:docs/add-claude-md](https://github.com/Raindow-dev/mitnc/tree/docs/add-claude-md) contains a non-binding agent notice; [eyes-through-the-crack/mitnc:only-claude](https://github.com/eyes-through-the-crack/mitnc/tree/only-claude) contains satirical reverse-grant text unsuitable for real licensing.

### 16.5 TDMRep helper template and repository map

This project now includes `templates/tdmrep.json`, matching the optional sample merged upstream in PR #230. Adopters may copy it to `/.well-known/tdmrep.json` on a website they control and adapt its `location` rules. [ADOPTION.md](ADOPTION.md) and [ADOPTION.zh-CN.md](ADOPTION.zh-CN.md) explain live response verification. TDMRep is a W3C Community Group specification/report, not a formal W3C Standard, access control, firewall or standalone proof of scraping/training. This is an optional deployment helper, not a license term; it does not add a license template and does not mean this GitHub repository has itself deployed a web reservation.

### 16.6 Project decisions, differentiators and acknowledgements

1. Retain 15 official base-license families and 30 complete templates. Preserve the official base text verbatim. Standard and strict editions each keep one canonical addendum master. This review did not change legal template bodies, LicenseRefs, legacy CS-1.0 or the root GPL-3.0-only license.
2. Adopt only compatible engineering/documentation improvements: an optional TDMRep sample, live-deployment verification notes, expanded Fork/tool research, and JSON-template regression validation. Do not present TDMRep or agent instructions as legal compulsion or technical blocking.
3. Do not move MITNC-1.1's ephemeral-inference exception into NA-1.3 or NA-STRICT-1.0; do not insert Issue #233's undefined multi-vendor proposal into the existing NA terms; and do not represent unmerged PNAL / PatentNC proposals as official base licenses.
4. The local `maintenance/upstream-review-2026-12-27` branch remains divergent from `main` (this comparison: 44 ahead / 12 behind). Do not wholesale merge the old branch; `main` remains the single authoritative work line.

Thanks to [yun1091724578](https://github.com/yun1091724578) for the merged PR #230 deployment documentation; upstream maintainer [lotar](https://github.com/lotar) for the clarifications on Issue #227; [HezyyyCode](https://github.com/HezyyyCode), [dSupertramp](https://github.com/dSupertramp) and [toneywoo](https://github.com/toneywoo) for scope and reciprocity discussion; and [wwxxzz666](https://github.com/wwxxzz666), [CTanNH](https://github.com/CTanNH), [manuelpaulo](https://github.com/manuelpaulo), [no-claude](https://github.com/no-claude), [nagisanzenin](https://github.com/nagisanzenin) and [alesha-pro](https://github.com/alesha-pro) for independent tools and indexes worth comparing. Acknowledgement records public references and review; it is not endorsement, adoption of their entire license text or verification of their project statistics.


## 17. 2026-12-28 follow-up: upstream clarification, new scope debate, and PR #54 safeguards

**Snapshot date:** 2026-12-28. Upstream official branch listing contains only `main`, at [`ae1b101db4b537710ae8634c95a265a903932d22`](https://github.com/the-shop/mitnc/commit/ae1b101db4b537710ae8634c95a265a903932d22). This update supplements the preceding dated snapshot; it does not imply every Fork or branch on GitHub was exhaustively reviewed.

### 17.1 Latest merged and maintainer-confirmed items

- [PR #230](https://github.com/the-shop/mitnc/pull/230) merged on 2026-12-28. It added deployment-countermeasure documentation and a TDMRep JSON example only; upstream `LICENSE` and frozen MITNC-1.0 were not rewritten.
- [Issue #227](https://github.com/the-shop/mitnc/issues/227) closed after maintainer [lotar](https://github.com/lotar) clarified that MITNC-1.1 intentionally replaces named No-Claude exclusion with conduct-based No-Capture; §2(d) is an express narrow exception allowing an independent non-Excluded licensee's session-scoped inference at a third-party AI service, with no model training, persistent retention or other Excluded Use; there is no blacklist registry; status follows the published text and conduct; and prospective rights resume after 30 consecutive days of publicly verifiable cure. These are maintainer explanations of published v1.1, not a new release or text amendment.
- [PR #54](https://github.com/the-shop/mitnc/pull/54) remains open and unmerged. Its latest discussion includes useful safeguards from [ajowens001](https://github.com/ajowens001) and [aya71404](https://github.com/aya71404): support current MITNC-1.1 rather than only frozen 1.0; refuse shallow clones and dirty worktrees before history rewrites; preview by default; preserve unaffected commit IDs/signatures; back up refs; verify tree hashes; use atomic ref updates with rollback; and do not force-push automatically. This repository records these practices but does not run identity scrubbing or destructive migration against adopters' repositories.
- PR #54's discussion also distinguishes crawler controls from third-party platform processing: robots.txt and provider-published CIDR ranges address declared network crawlers, not a model API invoked through a cloud reseller or another platform. Such signals are neither a firewall nor proof that model training did or did not occur.

### 17.2 Recent proposals that remain unmerged or contested

| Item | Current state as checked | Project decision |
|---|---|---|
| [Issue #90](https://github.com/the-shop/mitnc/issues/90), broad ban on closed AI | Open; comments show conflicting views on blanket provider exclusion versus use-specific reservations | Do not adopt a blanket closed-model ban. Keep the explicit Anthropic target and define its linked capital/personnel network. |
| [Issue #233](https://github.com/the-shop/mitnc/issues/233), "Like OpenAI for instance" | Open; only a one-line suggestion, without trigger, entity or evidence definitions | Do not append an undefined company list or silently extend the existing Anthropic-specific LicenseRefs. |
| [Issue #211](https://github.com/the-shop/mitnc/issues/211), No Double-Standard reciprocity | Open; conceptual draft remains under-defined | Keep as a possible future independent module; it needs objective comparators, covered-party tests, evidence, notice, cure and legal/safety safe harbors before becoming operative. |
| [Issue #234](https://github.com/the-shop/mitnc/issues/234), retain explicit No-Claude naming | Open opinion opposing the v1.1 naming shift | Keep the No-Anthropic / No-Claude identity explicit and extend only the documented Anthropic network. |
| [PR #225](https://github.com/the-shop/mitnc/pull/225) | Closed; proposed MITNC-1.c text changes | Do not treat it as published upstream license text. |
| [PR #217](https://github.com/the-shop/mitnc/pull/217) | Open; proposes automatic, reason-free rejection of appeals | Not adopted; this is not a reliable notice or due-process mechanism. |

### 17.3 Scope update adopted in this repository

This project withdraws the provider-neutral modules temporarily introduced in version 1.1.458. They are replaced by two targeted optional modules:
- [NA-ANTHROPIC-NETWORK-1.0](../licenses/NA-ANTHROPIC-NETWORK-1.0-ADDENDUM.md) appends to one complete NA-1.3 base template and extends the Anthropic Excluded Party definition to investors, their other portfolio companies and current/former network personnel.
- [NA-ANTHROPIC-NETWORK-STRICT-1.0](../licenses/NA-ANTHROPIC-NETWORK-STRICT-1.0-ADDENDUM.md) appends to one complete NA-STRICT-1.0 base template and adds the same capital/personnel network to the strict Anthropic-specific project restriction.

No minimum investment threshold or general diversified-fund/passive-holding exception is used. A small public-market position may bring a portfolio company into the network. Family, social or political association alone is not enough; a defined investment, ownership, control, governance, employment, agency or representative link must be evidenced. The addenda explicitly do not prohibit unrelated AI providers solely because they are closed-weight.

Existing 30 complete base templates, original NA canonical addenda, official license source sections and current LicenseRef identifiers remain unchanged. Each network module is appended to one compatible full base template and requires a new composite LicenseRef. The cross-provider addendum files have been removed from the current project tree; their historical drafting is retained only in version history.

### 17.4 Community tooling and acknowledgement boundaries

Thanks to [ajowens001](https://github.com/ajowens001) for the review comments on history-rewrite safety and crawler/API boundaries; [aya71404](https://github.com/aya71404) for documenting the updated no-claude/guard safeguards; [lotar](https://github.com/lotar) for the maintainer clarification of Issue #227 and PR #54; and [toneywoo](https://github.com/toneywoo) for the layered treatment of training authorization and reciprocity discussion. Earlier sections credit other forks, scanners, registries and tools.

Fork and tool sampling remains representative rather than exhaustive. External adoption indexes, scan results, badges and network feeds are snapshots with their own coverage limits; they are not independently verified adoption totals, legal determinations or proof of training.


## 18. 2026-12-28 policy clarification: keep the Anthropic target, extend its documented network

**Review date:** 2026-12-28. Upstream main remains the only official branch and is at [ae1b101](https://github.com/the-shop/mitnc/commit/ae1b101db4b537710ae8634c95a265a903932d22), merged from PR #230. The latest issue/PR search snapshot includes new opinions and discussions, but no upstream license amendment supersedes published MITNC-1.1.

- [Issue #90](https://github.com/the-shop/mitnc/issues/90) remains open. Recent comments argue for separating input-side authorization from post-deployment duties such as weights-or-data disclosure, and caution that "ban all closed AI" is imprecise. This project rejects a blanket closed-model rule.
- [Issue #234](https://github.com/the-shop/mitnc/issues/234) is an open opinion that No-Claude resistance should remain explicit. This project follows the explicit Anthropic-targeted approach.
- [Issue #233](https://github.com/the-shop/mitnc/issues/233) remains an under-specified one-line suggestion to include another company; it does not provide an objective trigger or entity/relationship definitions.
- [Issue #211](https://github.com/the-shop/mitnc/issues/211) remains a separate behavior-reciprocity proposal. It needs objective comparator criteria, attribution to controlled/affiliated entities, evidence, notice, cure and legal/safety exceptions before it could become an operative module.
- [Issue #208](https://github.com/the-shop/mitnc/issues/208) concerns a separate Claude-GPL / model-weight release architecture, not an amendment to the current No-Anthropic exclusion.
- [PR #54](https://github.com/the-shop/mitnc/pull/54) remains open and unmerged. The safety learnings around dry-run migration, shallow-clone refusal, clean worktree checks, ref backups, tree verification, signatures and rollback remain useful, but the tool is not integrated and no history rewriting is run by this project.
- [PR #230](https://github.com/the-shop/mitnc/pull/230) remains a documentation-only merge. Issue #227 maintainer comments explain current MITNC-1.1 and do not create a new text version.

The project version is now **1.1.461** (upstream baseline 1.1 plus local maintenance revision 461). Its policy update withdraws the temporary cross-provider AI modules and adds the Anthropic-specific capital/personnel network addenda. The no-minimum investment test is intentionally broad and may include publicly traded portfolio companies; the scope guide explains the evidence standard and practical impact. This is a project-authored choice, not an upstream MITNC amendment.

Fork and tooling review remains representative, not exhaustive. Acknowledgements are not endorsements, verified adoption totals or legal determinations.

## 19. Incremental review — 2026-12-29 UTC: latest Fork proposal status and implementation boundaries

**Snapshot:** the upstream official branch listing still contains only `main`, at [`ae1b101db4b537710ae8634c95a265a903932d22`](https://github.com/the-shop/mitnc/commit/ae1b101db4b537710ae8634c95a265a903932d22). No newer official upstream branch or LICENSE-changing merge was found in this review. The current upstream root LICENSE remains MITNC-1.1; MITNC-1.0 remains frozen historical text. Fork branches below are contributor branches, not official upstream branches.

### 19.1 New comments and status updates

- **[Issue #234](https://github.com/the-shop/mitnc/issues/234)** remains open. Its latest comment, posted 2026-12-29, argues that the No-Claude identity should be explicit and suggests a separate child profile. This is a community opinion, not a merged amendment or maintainer-issued license version. This repository already retains an explicitly Anthropic-specific No-Anthropic / No-Claude policy and does not need to change its target in response to the comment.
- **[Issue #235](https://github.com/the-shop/mitnc/issues/235)** asks what help the upstream maintainers need. It is a community coordination question, not a license drafting proposal.
- **[Issue #233](https://github.com/the-shop/mitnc/issues/233)** still provides only a brief suggestion to include other companies such as OpenAI. It contains no covered-party definition, objective trigger, evidence standard, safe harbor, notice process or operative text. Do not expand the current Anthropic-specific LicenseRefs from this suggestion.
- **[Issue #90](https://github.com/the-shop/mitnc/issues/90)** continues to host conflicting views. Recent comments usefully distinguish input-side permission for training/fine-tuning/distillation/RAG and related processing from separate post-deployment reciprocity such as weights-or-data disclosure. Those are distinct legal and policy modules; neither a blanket closed-model ban nor a weights/data obligation is adopted into NA-1.3 or NA-STRICT-1.0.
- **[Issue #211](https://github.com/the-shop/mitnc/issues/211)** remains a separate behavioral-reciprocity proposal. It still lacks a complete objective comparator, defined covered parties/affiliates, attribution method, evidence burden, notice/cure process and jurisdiction-specific safe harbors. Do not merge its high-level idea into the present Anthropic network clauses.

### 19.2 Open contributor branches and proposals

| Item | Status / contribution checked | Project decision |
|---|---|---|
| [PR #54](https://github.com/the-shop/mitnc/pull/54), fork [`aya71404/mitnc:patch-1`](https://github.com/aya71404/mitnc/tree/patch-1) | Still open and unmerged; latest fork head checked as `e4ec69c7d751b77381ff7b1adc8e77a211a40554`. Its discussion and [no-claude/guard commit `837d17e`](https://github.com/no-claude/guard/commit/837d17e) document MITNC-1.1 support and a safer `scrub-history` flow: dry-run by default, refuse shallow clones/dirty worktrees, back up refs, preserve unaffected commit IDs/signatures, update refs atomically, verify tree hashes, report signature loss, print rollback and `--force-with-lease` instructions, and never auto-push. | Acknowledge and document the safeguards. Do not integrate the CLI or execute history rewriting. History rewrite is destructive, can invalidate commits/tags and downstream clones, and requires explicit rights-holder/operator authorization. |
| [PR #195](https://github.com/the-shop/mitnc/pull/195), fork [`HezyyyCode/mitnc:clarify-mitnc-1.0`](https://github.com/HezyyyCode/mitnc/tree/clarify-mitnc-1.0) | Still open; proposes clearer party/product distinctions and grant/flow-down language for MITNC-1.0. The actual patch is not a safe source to copy wholesale because it combines inconsistent version context and conflicting license material. | The useful legal-person versus technical-system distinction is already implemented in the NA addenda. No unmerged text is copied or treated as upstream policy. |
| [PR #214](https://github.com/the-shop/mitnc/pull/214), [PNAL-1.0](https://github.com/LoopyBrainie/PNAL) | Still open; a separate permissive No-Anthropic license architecture with its own processing/ZDR choices. | Not an official base license or a drop-in addendum. Its broader ZDR/session exception would weaken the current strict option; not adopted. |
| [PR #201](https://github.com/the-shop/mitnc/pull/201) | Still open; proposes BSD/ISC/zlib/Boost additions and PatentNC. | ISC and zlib are already included after verification against pinned SPDX v3.29.0; BSD-2-Clause, BSD-3-Clause and Boost BSL-1.0 were already present. PatentNC is independently drafted and is not official Apache-2.0 text. |
| [PR #217](https://github.com/the-shop/mitnc/pull/217) | Still open; proposes an automatic, reason-free appeal rejection clause with satirical wording. | Rejected as an operative clause: it lacks a fair notice/review process and is not a meaningful license remedy. |
| [PR #229](https://github.com/the-shop/mitnc/pull/229) | Still open at review; proposes deleting the upstream LICENSE, README and version files without a replacement license. | Destructive and not a safe license amendment; not adopted. |

### 19.3 What was adopted, and what was not turned into license text

- The merged [PR #230](https://github.com/the-shop/mitnc/pull/230) remains documentation-only. Its practical TDMRep deployment, third-party SPDX preservation, platform-ToS separation and artifact-bound provenance ideas are reflected in this repository's adoption guidance. The TDMRep `tdm-policy` field is now documented as pointing to an HTML page or ODRL JSON/JSON-LD policy, not a raw `text/plain` URL under §5.2.
- The PR #54 history-rewrite safety principles are recorded as an optional external practice. They do not authorize this repository to rewrite another adopter's repository, strip identities, rewrite signatures or bulk-relicense code.
- The current repository's 15 SPDX families / 30 complete base templates, two canonical base addenda, and two optional Anthropic network modules remain the project's own selectable architecture. No community PR has been merged into the upstream LICENSE as a new operative restriction in this review.
- The network modules remain deliberately broad: there is no minimum investment percentage or general passive-fund exception, and current/former personnel of qualifying network entities may be covered. Their evidence/notice limitations and public-company impact must remain conspicuous in the README and scope guide. No rule should infer a qualifying link solely from rumor, shared affiliation, a model brand, family or social contact.

### 19.4 Maintainer and contributor acknowledgements

Thanks to [lotar](https://github.com/lotar) for clarifying the published MITNC-1.1 text and for merging PR #230's documentation contribution; [yun1091724578](https://github.com/yun1091724578) for the TDMRep deployment proposal; [aya71404](https://github.com/aya71404) for the community adoption/history tool work; [ajowens001](https://github.com/ajowens001) for the shallow-clone, ref-backup, tree-hash and rollback review; [HezyyyCode](https://github.com/HezyyyCode) and [LoopyBrainie](https://github.com/LoopyBrainie) for alternative drafting/PNAL proposals; and [suiren0219](https://github.com/suiren0219) for the base-license family comparison. Acknowledgement means the contribution was reviewed, not that an open PR was merged, endorsed or adopted as license text.

This remains a representative review, not an exhaustive audit of every fork, branch or comment. Open proposals may change; current status was checked on 2026-12-29.

## 20. Incremental review — 2026-12-29: catalog variants, deployment skills and agent notices

**Snapshot date:** 2026-12-29. Upstream official branches still contain only `main`, at [`ae1b101db4b537710ae8634c95a265a903932d22`](https://github.com/the-shop/mitnc/commit/ae1b101db4b537710ae8634c95a265a903932d22). Contributor PR branches and independent Forks are not official upstream branches.

### 20.1 New upstream issues

- [Issue #199](https://github.com/the-shop/mitnc/issues/199) remains open. It asks to track opt-in No-Claude variants against the wider OSI catalog, give each custom variant a distinct name/LicenseRef, label it source-available, and flag license families where added restrictions may conflict (the issue specifically names GPLv3 as an example). This repository implements those structural practices for its existing 15 SPDX base families. It does **not** claim to cover the entire OSI catalog or all 126 entries mentioned in the issue. The new bilingual [family compatibility matrix](LICENSE-COMPATIBILITY-MATRIX.md) distinguishes lower-friction families, copyleft/additional-restriction risks and public-domain dedication/waiver conflicts.
- [Issue #210](https://github.com/the-shop/mitnc/issues/210) remains open and introduces the independent [Anyone But Anthropic skills project](https://github.com/anyone-but-anthropic/skills). Its dry-run robots audit, conflict-aware path-rule merge, preservation of unrelated search/user-requested browsing paths and self-hosted 403/deployment checks are useful external adoption tools. This repository documents the option but does not integrate it as a dependency, run its commands or claim that host-side controls can undo past processing or control GitHub infrastructure.

### 20.2 Open pull requests and agent-notice proposals

- [PR #220](https://github.com/the-shop/mitnc/pull/220), from `ClauBloom:main`, proposes an `AGENTS.md` instruction asking Claude agents to refuse tasks involving the repository. It is open and unmerged. Such a file is a non-binding instruction for compatible agents; it is not a license term, technical access control or proof that an agent will comply. It is not inserted into any NA license body.
- [PR #237](https://github.com/the-shop/mitnc/pull/237) is this repository's upstream-facing community contribution and remains open/unmerged at this snapshot. It must not be described as an upstream-accepted change.
- [PR #54](https://github.com/the-shop/mitnc/pull/54) remains open/unmerged. The latest `no-claude/guard` main commit reviewed is [`837d17e80648c0b82d036217bc9fd61583e9ad84`](https://github.com/no-claude/guard/commit/837d17e80648c0b82d036217bc9fd61583e9ad84), release v1.2.1. Its dry-run default, refusal of shallow clones and dirty worktrees, ref backups, preservation/checking of tree hashes and signatures, atomic `--all-refs`, rollback and no-auto-push safeguards are useful. This project does not perform history rewriting or identity scrubbing on adopter repositories.
- Open proposals #195, #201, #214, #217 and #175 remain unmerged. Their legal architectures differ or lack complete operative criteria; they are not promoted into this project's standard clauses. PR #201's ISC and zlib suggestions are already covered by the pinned SPDX templates here; its independently drafted PatentNC is not an official SPDX base license.

### 20.3 Fork and tool sampling

- [no-claude/guard](https://github.com/no-claude/guard), latest reviewed head `837d17e`: safe history-migration workflow and optional deployment tooling.
- [anyone-but-anthropic/skills](https://github.com/anyone-but-anthropic/skills), latest reviewed main commit [`442f6d7`](https://github.com/anyone-but-anthropic/skills/commit/442f6d7fbadbae4dbe6cb98bf631113cc9ec3160), with the skill/CLI introduced in commit `34952e4`: robots auditing, rule merging and own-host deployment checks.
- [1-dcjiang/for-human](https://github.com/1-dcjiang/for-human), v0.6.2 evidence-label framework: external fact, rights-holder policy choice and unverified claim remain distinct axes. This project's bilingual policy and exclusion records already use that distinction; the new release retains it.

The present project release is **1.1.465**. Its 15 standard templates share the canonical `NA-1.1.465` addendum; its 15 strict templates share `NA-STRICT-1.1.465`. Both carry the exact complete project version, and all 30 current templates plus their LicenseRef identifiers are updated in the same one-commit change. The official base sections remain unchanged. See [VERSIONING.md](VERSIONING.md), [CHANGELOG.md](CHANGELOG.md) and the compatibility matrix. The prior NA-1.3 / NA-STRICT-1.0 set remains historical rather than silently rewritten.

This is a representative snapshot, not an exhaustive review of every public Fork, branch, commit, comment or OSI catalog entry. Upstream status can change after the snapshot date.


**Current local editions:** the reviewed local amendment is NA-1.1.471 / NA-STRICT-1.1.471. Historical NA-1.1.466 and NA-STRICT-1.1.466 editions remain archived snapshots. These are this fork's own opt-in custom source-available templates and do not change official upstream MITNC-1.1.