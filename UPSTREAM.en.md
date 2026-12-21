# Upstream Review, Fork Comparison and Acknowledgements

**Reviewed: 2026-12-21**  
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
- [GPL-3.0_NA.md](GPL-3.0_NA.md) uses the custom identifier **LicenseRef-GPL-3.0NA-1.3**; it is not standard GPL-3.0. GPLv3 Sections 7 and 10 govern additional terms and further restrictions. Do not describe root GPL-3.0-only and GPL-3.0NA as conflict-free cumulative terms stacked on the same copy of code.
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



## 7. 2026-12-21 refresh: new discussions, adoption tooling and branch snapshot

**Snapshot:** 2026-12-21. GitHub search returned 74 upstream Issues and 25 Pull Requests. A direct branch listing for `the-shop/mitnc` showed only `main`; every development branch listed below belongs to a fork and must not be described as an official upstream branch. Fork branches can change at any time; ahead/behind counts below are only the values returned in this review.

### New issue and comment proposals

- [Issue #14](https://github.com/the-shop/mitnc/issues/14) comments correctly observed that Opus, Sonnet, Mythos and Fable are model/product names, not corporate affiliates by themselves. Current [MIT_NA.md](MIT_NA.md) already separates **Anthropic Group** from **Anthropic Product or Service**, and says those names are included only when they identify an Anthropic model or product; the names alone do not create a corporate affiliation. **Already covered; no duplicate change is needed.**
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
