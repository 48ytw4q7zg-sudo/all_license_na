# AI Scope, Provider Neutrality, and Optional Strict Addenda

**Project version:** 1.1.458  
**Review snapshot:** 2026-12-28  
**Current upstream baseline:** the-shop/mitnc MITNC-1.1, upstream `main` at [ae1b101db4b537710ae8634c95a265a903932d22](https://github.com/the-shop/mitnc/commit/ae1b101db4b537710ae8634c95a265a903932d22).

## 1. Decision

The project keeps its published `NA-1.3` and `NA-STRICT-1.0` canonical addenda and all 30 complete templates unchanged. Existing custom license texts and their LicenseRef identifiers are compatibility-sensitive; a scope expansion must not silently rewrite a version that adopters may already have copied.

To extend coverage beyond Anthropic without confusing different policy choices, this project now maintains two **official, optional, provider-neutral addenda**:

- [`NA-AI-RESERVATION-1.0`](../licenses/NA-AI-RESERVATION-1.0-ADDENDUM.md): reserves model-development and persistent model-directed uses across **all AI providers and model types**. It covers training, fine-tuning, post-training, distillation, model-improvement evaluation, synthetic training data, embeddings, persistent retrieval indexes, and AI knowledge bases. It permits only a narrow, verified, session-scoped user-assistance path where the provider's actual terms/settings prohibit training and persistent retention. It does not override a stricter Anthropic-specific prohibition already present in the selected NA template.
- [`NA-AI-STRICT-1.0`](../licenses/NA-AI-STRICT-1.0-ADDENDUM.md): the most restrictive optional module. It prohibits **any AI System use in the Licensed Project lifecycle**, whether the system is local or remote, open-weight or closed-weight, paid or free, and whether or not it retains prompts or trains on them. It still permits unrelated AI use that does not involve the Work or Licensed Project.

These modules are appended to one complete base template. They are not stand-alone licenses and do not increase the count of the repository's 30 complete base templates. The full Base License and chosen addendum must be included in the adopter's own LICENSE file. The composite must receive its own `LicenseRef-` identifier; for example, `LicenseRef-MITNA-1.3-AI-RESERVATION-1.0` or `LicenseRef-MITNA-Strict-1.0-AI-STRICT-1.0`. Preserve the official base-license portion exactly. Do not replace the original license text, strip third-party notices, or apply the combined terms to material the adopter does not own or have authority to relicense.

## 2. Why not simply ban every closed AI model?

Upstream Issue [#90](https://github.com/the-shop/mitnc/issues/90) proposed prohibiting systems with closed weights, datasets, and training methodologies. The discussion contained materially different views: some contributors supported broad restrictions; others warned that a blanket ban could target unrelated research and give every closed-model provider an incentive to impose the same restrictions. Issue [#233](https://github.com/the-shop/mitnc/issues/233), saying only "Like OpenAI for instance", did not specify an objective trigger or covered entities.

The project therefore chose a stronger and more operationally precise boundary: **the reservation follows the use of the Work, not a provider blacklist or the mere closed/open label of a model**. The baseline addendum reserves training and persistent model-directed uses from every provider, including open-weight providers. A conventional, transient AI-assistance request is allowed only under the explicit conditions in the addendum and only where the selected Base License does not prohibit it. A rights holder who wants the maximum restriction can choose the strict module, which prohibits all AI involvement in the Licensed Project.

This approach responds to the broad-scope concern without making "closed AI" a vague legal category. It also retains the original Anthropic-specific NA policy for adopters who specifically want that named exclusion.

## 3. Reciprocity proposal: considered, not merged as an automatic trigger

[Issue #211](https://github.com/the-shop/mitnc/issues/211) proposed a behavior-based "No Double-Standard" reciprocity rule for entities that benefit from a work while imposing asymmetrical restrictions on external research. The concept may be useful as a separate future option, but its current draft does not yet define sufficiently objective thresholds for comparable restrictions, attribution across affiliates, admissible evidence, notice, cure, and mandatory safety/legal exceptions. A public terms-of-service page alone should not automatically terminate every license held by every related entity.

This project therefore does **not** make Issue #211's unfinished reciprocity trigger an automatic condition of the existing NA templates. The provider-neutral addenda instead reserve concrete uses of the licensed Work. A future reciprocity module should have its own name, LicenseRef, notice procedure, evidence standard, cure path, safe harbors, and versioned canonical text.

## 4. Upstream status and community implementation ideas

As checked on 2026-12-28:

- Upstream `main` contains only the `main` branch and points to commit [`ae1b101`](https://github.com/the-shop/mitnc/commit/ae1b101db4b537710ae8634c95a265a903932d22).
- [PR #230](https://github.com/the-shop/mitnc/pull/230) merged documentation and a TDMRep manifest; it did not change the upstream license text.
- [Issue #227](https://github.com/the-shop/mitnc/issues/227) closed after maintainer [lotar](https://github.com/lotar) clarified that the No-Claude-to-No-Capture shift in MITNC-1.1 is intentional; §2(d) is a narrow, express exception for session-scoped inference by an independent user; status follows conduct under the text without a blacklist registry; and public cure is based on 30 consecutive days of verifiable remediation. These are maintainer explanations of the published v1.1 text, not a new release or amendment.
- [PR #54](https://github.com/the-shop/mitnc/pull/54) remains an open community CLI / GitHub Action proposal. Its discussion now documents useful safeguards for any history-rewrite tool: dry-run by default, refuse shallow clones and dirty worktrees, preserve unaffected commit IDs/signatures, back up refs, verify rewritten trees, and never push automatically. This repository documents those practices but does not run history scrubbing or integrate a destructive migration tool.
- The same PR discussion emphasizes that robots.txt and published CIDR blocks cover only declared network crawlers; they do not stop a cloud AI API being invoked through another hosting platform. Machine-readable reservations are signals, not firewalls or proof of training.

## 5. Compatibility, consent, and legal boundaries

1. A new addendum applies only when a Rights Holder knowingly adopts the complete combined text for rights it owns or controls. It does not retroactively revoke irrevocable permissions already granted under an earlier version.
2. A repository may contain third-party, vendored, generated, or multi-contributor material. The repository maintainer cannot necessarily relicense every file. Keep upstream notices and obtain the required contributor / rights-holder permissions.
3. The added restrictions may conflict with the permissions, additional-restriction rules, patent grants, downstream terms, or public-domain mechanisms of a chosen base license. Compatibility must be reviewed for the actual project and jurisdiction. A complete combined text is a custom, source-available license, not the unmodified base license and not an OSI-approved open-source license.
4. The addenda do not claim that every model weight, output, embedding, parameter, or learned fact is automatically a copyright derivative. Contractual restrictions apply only to conduct within the scope of a valid agreement and only to the extent applicable law permits.
5. TDMRep, robots.txt, HTTP headers, watermarks, and network indicators are complementary notices or evidentiary aids. None guarantees technical prevention, complete coverage, or proof of model training.

## 6. Versioning

The repository maintenance version `1.1.458` uses the first two components to track the upstream baseline series (`1.1`) and the third component as this project's independent maintenance revision counter. It is not an upstream release number, a Git commit SHA, a Git tag, or a statement that upstream adopted these addenda. The custom license edition identifiers remain independent and are shown in each complete template or optional addendum.

---

**Maintained by:** all_license_na · **NA-edition author:** Qxw · **Upstream concept:** The Shop / MITNC.
