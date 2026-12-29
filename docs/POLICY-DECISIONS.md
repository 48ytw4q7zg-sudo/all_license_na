# Policy Decisions and Open Compatibility Risks

**Review date:** 2026-12-27  
**Scope:** all_license_na NA-1.1.466 / NA-STRICT-1.1.466 current policy design  
**Status:** maintainer policy record; not legal advice and not an operative license.

This record turns current repository and upstream discussions into explicit, auditable decisions. It does not claim that an issue comment establishes law or community consensus.

## Decision 1 — Exclusion should be recorded by basis, scope and review status

**Trigger:** repository Issue #10, which compares an entity-based exclusion with a tool-use-based exclusion and proposes a three-track register.

**Decision:** retain the current NA-1.1.465 and NA-STRICT-1.1.465 operative wording for this release. Do not silently replace the Work-specific processing rule with an entity-only rule. The strict edition remains a separately selected, more restrictive option.

The concern is valid: without telemetry or reliable access to a provider's internal routing, the project cannot independently prove every instance of knowing processing. A license clause is not a detection system. Accordingly:

- The project must distinguish **externally documented facts**, **rights-holder/maintainer policy declarations**, and **unverified allegations or hypotheses**. These labels are not interchangeable.
- The current Anthropic-specific exclusion is a **rights-holder policy choice**, not a finding by a court, regulator, sanctions authority or independent certifier.
- Effective date and review state must be explicit. For the current policy, no automatic sunset is represented; the next review is **TBD**, and this does not mean a fabricated expiry date or an automatic extension of an existing grant.
- A later policy reversal by a company does not automatically rewrite an already issued license. A future revision may change terms only prospectively and only for rights the adopting Rights Holder can license. Existing irrevocable grants remain subject to their own terms and applicable law.
- A licensee's use of Claude on this Work is not equivalent to Anthropic itself being the user. NA-1.1.465 deliberately treats knowing submission of this Work as a Work-specific restriction even for an independent user; NA-STRICT-1.1.465 additionally prohibits Anthropic product/service use in the Licensed Project lifecycle. This broad choice is explicit, not hidden, and is not presented as upstream consensus.

### Ownership and the 1% threshold

NA-1.1.465 retains its defined greater-than-1% beneficial ownership/economic-interest tests and its separate actual-control and project-specific agency tests. The threshold is not proof of control, and control can exist without crossing the percentage threshold. A genuinely passive custodian or fund administrator is not automatically a beneficial owner merely because it holds assets for a pooled vehicle; however, the current text does not create a blanket exemption for every beneficial owner who describes themselves as passive. A person who actually beneficially owns more than the defined threshold remains within the text unless an express exception applies.

This is a deliberate bright-line policy choice with real costs: tracing indirect interests can be difficult, intrusive and disproportionate in some contexts. It should not be described as objectively verified, easy to enforce or legally necessary. The strict edition uses its own separately stated ownership definition and does not import NA-1.1.465's 1% floor.

## Decision 2 — CC0 and Unlicense combinations require a prominent compatibility warning

**Trigger:** repository Issue #11, identifying the tension between additional restrictions and public-domain dedication / copyright waiver language in CC0 and The Unlicense.

**Decision:** preserve the official CC0-1.0 and Unlicense source sections verbatim, as required by this project's source-integrity rule. Do not delete or rewrite the public-domain dedication, waiver, fallback license or disclaimer language to make the additional restrictions appear stronger.

The four combined files remain reference templates, but they are **high-risk compatibility options and are not recommended when the adopter's objective is a reliably enforceable Anthropic exclusion**:

- `CC0-1.0_NA.md`
- `CC0-1.0_NA_STRICT.md`
- `Unlicense_NA.md`
- `Unlicense_NA_STRICT.md`

A rights holder may already have dedicated material to the public domain, waived rights, or granted irrevocable permissions. A later addendum cannot be assumed to restore rights that no longer exist or narrow permissions already granted. The actual effect depends on the rights held, timing, assent, jurisdiction and the precise instrument. The repository therefore does not claim that these four combinations override CC0/Unlicense or guarantee an exclusion.

The warnings are deliberately outside the reproduced official text. The official source sections remain byte-identical. If an adopter needs enforceable restrictions, choose a suitable license for rights they still own and obtain qualified legal review; do not remove the official CC0/Unlicense dedication from the source section and still label it as the unchanged original.

## Adoption guidance

1. Identify the actual rights holders and the exact files/versions covered.
2. Check prior public-domain dedications, waivers, third-party contributions and irrevocable grants before applying any NA template.
3. Select one complete template only; do not stack NA-1.1.465 and NA-STRICT-1.1.465.
4. Treat CC0/Unlicense combinations as high-risk reference options, not the recommended path for exclusion enforcement.
5. Keep legal terms, machine-readable notices and technical access controls separate. None proves that a crawler or model has or has not processed a work.

## Discussion sources

- [Repository Issue #10 — entity-based vs tool-based exclusion](https://github.com/48ytw4q7zg-sudo/all_license_na/issues/10)
- [Repository Issue #11 — CC0 / Unlicense public-domain conflict](https://github.com/48ytw4q7zg-sudo/all_license_na/issues/11)
- [Upstream the-shop/mitnc](https://github.com/the-shop/mitnc)

**Maintainer:** all_license_na. This document records project policy, not legal advice.


## Decision 3 — Do not fold an all-closed-AI or all-AI rule into the Anthropic-specific family

**Trigger:** upstream Issue #90 (updated 2026-12-22) and the related open/closed discussions around Issues #155–#156 and #171.

**Decision:** keep NA-1.1.465 and NA-STRICT-1.1.465 Anthropic-specific. The discussion includes materially different positions: a narrower focus on Anthropic; restrictions on development of proprietary AI models offered to others; a vendor-neutral rule for all closed-weight or all AI systems; and reciprocal approaches that require sharing weights or training data. These are not the same policy.

The independent MIT-NPAI-1.0 project (CodingLikeCoking) focuses on proprietary AI model development while retaining ordinary independent tool use. Andy7yan's experimental AICL draft proposes stage-based reciprocity (publish usable weights or the relevant training data). Issue #90 comments also caution against banning general research or every closed-model provider. These are useful comparisons, not adopted upstream policy or community consensus.

A future all-AI or proprietary-model restriction must be a separately named, versioned, opt-in license family with its own scope definitions, compatibility analysis, identifiers and adoption guide. “Closed weights” alone is not a sufficiently precise operative test: availability, use rights, redistribution, commercial restrictions, training stages and the model's intended availability would all require explicit definitions. Do not silently expand an Anthropic-specific LicenseRef.

## Decision 4 — Do not add ambiguous “APL”, “Apache 2.0 NC” or “BSDNC” templates yet

**Trigger:** upstream Issue #144, which proposes APL and BSD variants; its comment asks for “Apache 2.0 NC” and “BSDNC”.

**Decision:** no new templates are added from those labels alone. This repository already contains Apache-2.0, BSD-2-Clause and BSD-3-Clause base families. “APL” and “NC” can refer to different instruments or additional conditions; the exact authoritative text, SPDX identifier (if one exists), rights holder, non-commercial definition and relationship to the underlying standard license must be established before a new template is considered.

Do not invent a supposed official “Apache 2.0 NC” or “BSDNC” text, and do not relabel an existing Apache/BSD text as a new standard license. Any new custom variant must remain visibly custom, preserve the exact source text it claims to reproduce, and receive a separate compatibility review.

## Decision 5 — Clarify derivative and excerpt boundaries without changing the operative addenda

**Trigger:** repository Issue #12 feedback on whether submitting a fork, derivative, summary or excerpt counts as processing the Work; upstream PR #59 and #43 also discuss derivatives, outputs and provenance.

**Decision:** keep the existing definitions and add an explanatory boundary note in the exclusion register only. Under NA-1.1.465, a copy, extract, adaptation or modification is within Protected Material only to the extent it contains, reproduces, adapts or materially embodies protectable expression or other rights in the Work. NA-STRICT-1.1.465 expressly lists further representations such as summaries, prompts, embeddings and indexes, but does not claim rights over unprotected facts, ideas, methods, functionality or independently created material merely because it was exposed to or influenced by the Work.

No numeric “short excerpt” safe harbor is created by this note. A small extract may still contain protectable expression, depending on the material and applicable law; conversely, mere exposure, conceptual influence, facts or independently created additions do not automatically become Protected Material. The selected template's definitions and applicable law control. This explanatory note does not amend the operative text or decide an individual case.

## Decision 6 — Keep criticism visible; do not turn controversy into a legal conclusion

**Trigger:** upstream Issue #146 and its highly contentious comments.

**Decision:** retain precise disclosure that the combined templates are custom source-available texts, not standard unmodified licenses or OSI-approved open-source licenses. Criticism about openness, proportionality, targeting or fairness is not a finding of legal invalidity, and support from other commenters is not proof of legal validity or consensus. The project will state scope, policy choices, affected parties, evidence limits and alternatives plainly, without importing personal attacks or presenting an emotional reaction as a factual basis.

## Additional discussion sources

- [Upstream Issue #90 — whether to extend restrictions to closed AI](https://github.com/the-shop/mitnc/issues/90)
- [Upstream Issue #144 — proposed APL / BSD variants](https://github.com/the-shop/mitnc/issues/144)
- [Upstream Issue #171 — AI copyleft proposal](https://github.com/the-shop/mitnc/issues/171)
- [Upstream Issue #146 — criticism of restrictive licensing](https://github.com/the-shop/mitnc/issues/146)
- [Independent MIT-NPAI-1.0 project](https://github.com/CodingLikeCoking/MIT-No-Proprietary-AI)
- [Experimental AI Copyleft License](https://github.com/Andy7yan/ai-copyleft-license)


## Review update — 2026-12-22

- **Dissent remains visible.** Upstream [PR #175](https://github.com/the-shop/mitnc/pull/175) argues against vendor-targeted restrictions. Record the argument as dissent and a reason to keep costs and policy scope disclosed. Do not treat it as a legal finding or consensus; the patch itself deletes the current LICENSE without supplying replacement MIT text.
- **Adoption figures are not evidence of compliance.** [PR #26](https://github.com/the-shop/mitnc/pull/26) proposes independently maintained metrics with partial coverage and timestamp limitations. Do not display those values as this project's adoption count, legal compliance or training evidence.
- **Language parity is a maintenance practice, not license policy.** [PR #29](https://github.com/the-shop/mitnc/pull/29) and [PR #122](https://github.com/the-shop/mitnc/pull/122) provide useful code-block, heading and relative-link checks for upstream Simplified / Traditional Chinese translations. Their single-license wording is not copied into this repository's multi-family catalog.
- **Do not weaken installation safety for fewer shell commands.** [Issue #162](https://github.com/the-shop/mitnc/issues/162) suggests direct download-and-write via a mutable branch. It lacks pinned-source verification, overwrite protection, checked replacement and failure recovery; the existing tested no-clobber installer remains preferred.
- **Keep policy families separate.** [Issues #155 and #156](https://github.com/the-shop/mitnc/issues/155) (closed at this snapshot) and [Issue #171](https://github.com/the-shop/mitnc/issues/171) discuss all-AI training bans, model openness and reciprocity. Those directions do not become part of the Anthropic-specific NA identifiers. The ambiguous license labels in [Issue #144](https://github.com/the-shop/mitnc/issues/144) still do not identify authoritative new base texts.

No operative license wording, canonical addendum, LicenseRef or project version changes as a result of this review.


## Decision 5 — Keep official MITNC-1.1 separate from the existing NA editions

**Trigger:** the upstream `the-shop/mitnc` repository published MITNC-1.1 on 2026-12-24, replacing its current root license while preserving MITNC-1.0 as a frozen historical version; see the dated comparison in [UPSTREAM.en.md](UPSTREAM.en.md).

**Decision:** do not replace the NA-1.1.465 or NA-STRICT-1.1.465 addenda with MITNC-1.1 text, and do not combine their rules. MITNC-1.1 uses a behavior-based Controlled Group trigger with defined safe harbors and a limited independent-user service path. NA-1.1.465 deliberately targets knowing Anthropic processing of the covered Work, while NA-STRICT-1.1.465 additionally imposes a project-lifecycle condition. These are different policy models, not sequential patch versions of one text.

A future behavior-based edition would require a separate name, LicenseRef, canonical addendum, full set of base-family templates, validator rules, compatibility review and adopter-facing migration notes. It must not silently change rights in the existing versions.

## Decision 6 — Keep technical reservations and provenance as supplementary layers

**Trigger:** upstream PR #230 and the 2026-09-03 TDM Reservation Protocol Community Group Final Specification.

**Decision:** provide generic TDMRep and live-deployment guidance for adopters who control their own hosts, while explicitly stating that the Community Group report is not a formal W3C Standard and the signals do not authenticate visitors, block all access or prove crawler conduct. Keep robots.txt, TDMRep, training-preference tokens, network rules and license conditions distinct.

Preserve third-party and vendored license notices, and review hosting-platform Terms of Service separately from a repository LICENSE. Optional signatures/provenance should be bound to delivered release artifacts. None of these technical or provenance measures is described as proof of training, infringement or universal prevention.


## Review update — 2026-12-27

- **Keep current NA scope explicit.** [Issue #233](https://github.com/the-shop/mitnc/issues/233) asks to extend the policy to other companies, naming OpenAI but offering no operative criteria. Do not append a provider name or broaden NA-1.1.465 / NA-STRICT-1.1.465 without precise entity, control, product, knowledge and evidence definitions. The current identifiers remain Anthropic-specific.
- **Do not adopt unresolved MITNC-1.1 drafting as operative text.** [Issue #227](https://github.com/the-shop/mitnc/issues/227) identifies undefined central terms, a possible collision between §2(d)'s ephemeral inference route and the no-grant provisions, TDM ambiguity, status/notice questions and uncertainty over model weights as derivatives. These concerns should be resolved in the upstream text before it is used as a template. This project does not silently copy that draft.
- **Keep reciprocal model duties separate.** [Issue #208](https://github.com/the-shop/mitnc/issues/208) proposes release of affected model weights after use of licensed material; [Issues #182 and #211](https://github.com/the-shop/mitnc/issues/182) discuss broader training authorization / reciprocity architectures. They concern disclosure and downstream obligations for separate model-training permissions, not the existing Anthropic Work-specific exclusion. Any such option needs an independent license family and legal/rights review.
- **Do not treat adoption indexes or agent prompts as compliance proof.** [PR #180](https://github.com/the-shop/mitnc/pull/180) motivates maintainer-confirmed, revision-pinned adoption records. [PR #220](https://github.com/the-shop/mitnc/pull/220) proposes an agent-facing AGENTS.md refusal prompt; self-identification instructions neither authenticate a model provider nor amend the license grant. No live metrics or prompt-only enforcement claim is added.
- **Respect translation rights and scope.** [Issue #163](https://github.com/the-shop/mitnc/issues/163) includes a paid Japanese README translation offer to upstream. It is not a contribution or reuse license for this repository. Future translations must cover the actual 13-family / 26-template catalog and its adoption/legal guidance, not simply translate a single-license README.
- **Reject defective or satirical patches.** [PR #195](https://github.com/the-shop/mitnc/pull/195) has a useful party-versus-product distinction but the inspected diff adds a conflicting second license block and a literal merge-conflict marker; it is not safe to reuse. [PR #217](https://github.com/the-shop/mitnc/pull/217) proposes satirical automatic appeal rejection, not a reviewable remedy mechanism. [PR #175](https://github.com/the-shop/mitnc/pull/175) remains a recorded dissent, not a legal finding or consensus.

No current license wording, canonical addendum, LicenseRef, template body or project version changes as a result of this review.

## Decision 7 — Add only verified official base-license texts

**Trigger:** upstream PR #201, which suggests ISC, BSD-2, BSD-3, zlib, Boost and a custom Apache-style PatentNC text.

**Decision:** add ISC and zlib because each has an identifiable official SPDX License List entry and a source text that can be pinned and validated. The catalog already contains BSD-2-Clause, BSD-3-Clause and BSL-1.0 (Boost), so these are not duplicated. The new ISC and zlib templates use the pinned SPDX v3.29.0 text and reuse the existing canonical addenda without edits. PatentNC is separately authored Apache-style text, not an official Apache license, and is excluded from this official-base-family catalog.

The four new complete templates have distinct LicenseRef identifiers and are included in the validator, README matrices and adoption guidance. The ISC <year> / <owner> placeholders are documented; zlib has no such placeholder and its notice must remain intact. This decision expands catalog choice but does not change the Anthropic-specific policy scope.


## Decision 8 — Preserve the named Anthropic target and extend only its documented network

**Trigger:** upstream Issues [#90](https://github.com/the-shop/mitnc/issues/90), [#233](https://github.com/the-shop/mitnc/issues/233), [#234](https://github.com/the-shop/mitnc/issues/234), [#211](https://github.com/the-shop/mitnc/issues/211), and the current disagreement over named No-Claude versus platform-neutral No-Capture.

**Decision:** withdraw the provider-neutral AI modules that were temporarily introduced in project version 1.1.461. Do not ban every closed-weight AI provider or every AI system. Keep the project specifically Anthropic-targeted and extend only the defined Anthropic corporate, capital-investment, portfolio and personnel network.

Two optional append-only modules are maintained:
- NA-ANTHROPIC-NETWORK-1.1.466 supplements one complete NA-1.1.465 template. It includes direct/indirect investors in Anthropic or an investment vehicle holding Anthropic, those investors' other portfolio companies, and the current/former personnel of those network entities.
- NA-ANTHROPIC-NETWORK-STRICT-1.1.466 supplements one complete NA-STRICT-1.1.465 template. It applies the same network exclusion while retaining the strict Anthropic-only project-lifecycle restriction.

There is no minimum investment percentage or generic diversified-fund/passive-holding exception. A covered investor's small public-market position may bring that portfolio company into the network. Relationships persist after divestment or departure. This is intentionally broad and may include large publicly traded portfolio companies; adopters must consider that consequence before use. Kinship, friendship, politics, nationality, common education or social association alone is not enough; the network connection must meet a defined investment, ownership, control, governance, employment, agency or representative test and be supported by verifiable evidence.

A provider is not excluded merely because its models are closed-weight, commercial or trained using undisclosed data. An unrelated provider remains outside the restriction unless it independently meets the Anthropic-network definitions or knowingly routes the Work to Anthropic. Independent criticism, research, safety review or ordinary use of unrelated AI on unrelated material is not prohibited merely because it concerns AI or Anthropic.

The complete base text and existing canonical addenda remain unchanged. Each appended module requires a new composite LicenseRef, preservation of all original notices, and adoption only by the actual Rights Holder for rights it owns or controls. This remains custom source-available licensing and may conflict with base license conditions, copyleft additional-restriction rules, contributor permissions, public-domain dedications or mandatory law. CC0/Unlicense and multi-contributor projects remain high-risk.

This decision supersedes the earlier Decision 3 text below only to the extent it described cross-provider modules as current project options. The earlier discussion remains part of the historical policy record. See [AI scope and investment-network guide](AI-SCOPE-AND-RECIPROCITY.md) and [中文说明](AI-SCOPE-AND-RECIPROCITY.zh-CN.md).


## 12. 2026-12-29 version-sync decision: all addenda follow the full project version

**Decision:** this repository will no longer maintain separate version counters for the standard base addendum, strict base addendum, or Anthropic network extensions. Every current project-authored addendum uses the exact complete project version in `docs/VERSION`.

The current version is **1.1.465**, corresponding to:
- Standard canonical master: `NA-1.1.465-ADDENDUM.md`
- Strict canonical master: `NA-STRICT-1.1.465-ADDENDUM.md`
- Standard network extension: `NA-ANTHROPIC-NETWORK-1.1.466-ADDENDUM.md`
- Strict network extension: `NA-ANTHROPIC-NETWORK-STRICT-1.1.466-ADDENDUM.md`

All 15 standard templates and all 15 strict templates have been synchronized with their one canonical master, and their custom LicenseRef suffixes have been updated. Every future project commit must synchronize `docs/VERSION`, both canonical base masters, network extensions, all 30 templates, LicenseRefs, installer examples, all current READMEs, project/legal/adoption guides, validator and changelog. Updating only one license file is an incomplete change and CI must reject it.

The old NA-1.1.465 / NA-STRICT-1.1.465 canonical base masters and 1.0 network extensions remain historical versions. Earlier complete template contents are retained in Git history; do not rewrite earlier commits or claim that the newer project version retroactively changes existing grants.


## Decision 13 — Make results-only and derived-signal circumvention explicit in 1.1.466

**Triggers:** upstream PR #58's strict-profile proposal; PR #89's later strict proposal; Issue #211's behavior-based reciprocity discussion; and the existing local anti-pass-through provisions.

**Decision:** add explicit examples of synthetic corpora, prompt/response pairs, embeddings and indexes, tokenizer files, adapters and model weights, reinforcement-learning trajectories, preference/reward signals, evaluation traces, benchmark results, scores, error analyses, ablation results, red-team reports, patches, summaries, metadata and training recipes. Apply the restriction to a licensee that knowingly uses, commissions, funds, arranges or accepts processing involving the Work or Protected Material for an Excluded Party or Prohibited Processing, including cases where only metrics or results are delivered.

**Boundary:** do not treat every output as a copyright derivative or property of the Rights Holder. The clause is framed as a condition on the licensee's knowing conduct, applies only to rights controlled by the Rights Holder and remains subject to applicable law. Independent facts, ideas, methods, research and independently created material are not automatically captured.

**Deferred:** Issue #211's general behavior-based reciprocity clause and Issue #233's multi-vendor expansion are not part of the core terms. They lack sufficiently precise triggers, evidence rules, exceptions and scope safeguards for a universal license condition. Any future exploration must be a separately named opt-in rider, not an implicit amendment to this Anthropic-specific edition.

PR #89 and PR #58 were closed unmerged. Their selected drafting concepts are locally adapted; neither PR's license text is upstream policy. Upstream PR #237 is open and unmerged as of this review; it has no effect on the official upstream license. Issue #234's call for explicit No-Claude naming is noted as community support, not consensus.