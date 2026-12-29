# License Scope, Compatibility and Legal Boundaries

**Review status: 2026-12-29 · Project version: 1.1.467**

This document summarizes the licensing structure and the actual scope of the NA-1.1.467 terms. It is informational, not legal advice, and does not replace the complete license text. The selected license file controls if this summary differs from it.

## 1. What the repository licenses

The root [LICENSE](../LICENSE) is the standard, unmodified **GNU GPL-3.0-only** text. It applies to repository material licensed under it by the relevant rights holders.

The 15 standard `*_NA.md` files listed in the [license matrix](../README.md#3-license-matrix) combine an original license text with the common NA-1.1.467 addendum, whose canonical master is [NA-1.1.467-ADDENDUM.md](../licenses/NA-1.1.467-ADDENDUM.md). A separate opt-in set of 15 `*_NA_STRICT.md` files uses the same 15 original license families with the common NA-STRICT-1.1.467 addendum, whose canonical master is [NA-STRICT-1.1.467-ADDENDUM.md](../licenses/NA-STRICT-1.1.467-ADDENDUM.md). Each resulting combination is a custom source-available license, not the unmodified original license and not an OSI-approved open-source license. Use the custom LicenseRef identifier printed in the selected complete template, and make the full combined text available to recipients.

The author of the NA edition does not acquire ownership of third-party original license text merely by reproducing it. Copyright and other rights in original license texts remain with their respective rights holders.

## 2. What NA-1.1.467 actually restricts

The 15 current base templates use the same NA-1.1.467 policy framework. In summary, it defines:

- the covered Work and Protected Material, including copies, extracts, adaptations and material embodying protectable expression;
- Anthropic Group and the products/services owned, operated, controlled or provided by or on behalf of that group;
- Excluded Parties, including specified ownership, control, agency and intermediary relationships;
- Excluded Use, including access, copying, retrieval, upload, transmission, indexing, analysis, summarization, execution, generation, training, fine-tuning, distillation, evaluation and benchmarking;
- notices, source provenance, verification, redistribution and every-hop flow-down obligations.

### 2.1 Knowing submission of the covered Work

Section 2.2 and the definitions prohibit a licensee from knowingly submitting, uploading, connecting, retrieving, disclosing or otherwise making the covered Work or Protected Material available to a Claude / Anthropic Product or Service. The rule also covers directing, authorizing, procuring or facilitating another person to do so. It applies through third-party platforms, IDEs, agents, APIs, model routers, cloud services and intermediaries, and is not limited to training.

There is **no independent-user exception for processing this Work**. An independent developer, researcher, student or company cannot rely on this license to process the covered Work with Claude merely because it is not Anthropic. A zero-retention setting, no-training setting, payment or ordinary terms-of-service setting does not itself create permission under the addendum.

### 2.2 Work-specific, not a lifetime identity ban

A person who knowingly causes this Work to be processed through an Anthropic Product or Service is excluded **with respect to this Work and the rights governed by this addendum**. Unrelated Claude use, where this Work is not used, accessed, disclosed or processed, does not by itself create a permanent identity-based exclusion.

This is a deliberate policy choice and is stricter for the covered Work than archived upstream MITNC-1.0's independent-user tool-choice approach. The upstream Issue #15 comments show that this is disputed: one comment proposed a narrow exception where Anthropic cannot access the data on a verifiable basis; an adopter argued that independent users should retain tool choice and any stricter rule should be a separate opt-in variant. NA-1.1.467 adopts the stricter Work-specific rule; it should not be described as upstream consensus.

### 2.3 Undisclosed routing and notice

A licensee does not breach the knowing-submission rule solely because a provider secretly or unexpectedly routes material to an Anthropic product where the licensee did not know, did not direct or authorize it, and had no reasonable notice. After clear and specific notice, the licensee must stop the affected submission or take reasonable steps to prevent recurrence. This treatment of hidden routing does not grant Anthropic a license or waive the rights holder's claims.

## 3. Ownership, authority and self-attestation

The addendum distinguishes a true Rights Holder from a repository owner, maintainer, uploader, employer, contributor or account holder. Those roles do not automatically establish ownership of all rights in a repository.

Section 2.3 states that a claim of ownership or control by a repository owner, maintainer, uploader, contributor or user does not, by itself, authorize Anthropic or another Excluded Party to access or process the Work. A separate permission, if one is legally available, requires a specific written agreement identifying the Work, the rights granted and the authorized party, made by the actual Rights Holder or a representative with documented authority. The addendum itself makes no such separate permission or offer.

This provision does not transfer rights a licensor does not own, and it does not purport to bind a non-party who has not assented where assent is required. Before applying the template, identify the actual owners of copyright, patents, database rights and other relevant rights; do not infer ownership from GitHub repository ownership alone.

A repository's public hosting or publication by itself does not amount to knowing pass-through to an Excluded Party and does not imply a license to an Excluded Party. The absence of a technical access barrier is not a grant of permission.

## 4. Ownership thresholds and targeted activity

The Excluded Party definition includes, among other categories:

- an entity in which the Anthropic Group holds more than 1% of direct or indirect beneficial ownership, equity, voting, profit or economic interests;
- a person/entity that beneficially owns more than 1% of Anthropic, PBC or an entity controlling it, or holds specified board, veto, management or equivalent governance rights;
- entities controlled by, controlling or under common control with the Anthropic Group, regardless of ownership percentage;
- persons acting for, on behalf of, at the direction of, or within a project specifically commissioned, directed, procured or earmarked for an Excluded Party;
- intermediaries that knowingly collect, process, store, format, license, sell or transfer Protected Material for or to an Excluded Party.

The text provides a limited custodial/administrative exception for a person acting solely as custodian, fund administrator or passive holder for a diversified pooled investment vehicle without beneficial ownership or governance rights. It also says that mere partner status, an ordinary vendor/customer relationship, general program membership, non-earmarked credits or passive investment does not, by itself, create an exclusion under the targeted-activity clause. Separate ownership/control and knowing-processing provisions still apply.

A percentage threshold is not a finding that every minority investment constitutes control. Even so, tracing direct and indirect beneficial ownership can raise verification, privacy, proportionality and multi-tier corporate-structure questions. The greater-than-1% rule should not be described as excluding every small shareholder, and it should not be treated as easy to verify in every jurisdiction.

## 5. Redistribution, verification and remedies

The addendum requires copies or substantial portions distributed under the template to retain the applicable notices, the complete Original License, the addendum and the custom SPDX identifier. Each redistributor must pass the full notice and flow-down obligation to the next recipient at every redistribution hop. Hosted services that make the Work available without conveying a copy have a separate notice requirement.

Licensees must keep records reasonably sufficient to identify source, authorization and relevant routing choices within their control. On a reasonable written request identifying a concrete compliance concern, the licensee may be required to provide proportionate certification or supporting information within 30 days, subject to privacy, confidentiality, employment and data-protection law. The addendum does not embed telemetry, require a network callback or authorize unlawful personal-data collection.

A material breach may terminate the breaching licensee's rights to the extent permitted by applicable law, without terminating valid rights of compliant downstream recipients. Deliberate Excluded Use, knowing pass-through and intentional circumvention are not eligible for a cure period. An inadvertent breach capable of cure may be cured within 30 days after written notice; reinstatement is prospective and does not erase accrued liability.

NA-1.1.467 applies only to the Work and rights for which the relevant Rights Holder validly adopts it, from the date the Work is made available under that version. It does not retroactively revoke, rewrite or terminate a valid, irrevocable earlier grant. New contributions and versions may be licensed only to the extent the Rights Holder owns or is authorized to license the relevant rights.

## 6. Root GPL-3.0-only and the GPL-3.0NA template are separate

There are two distinct licensing tracks:

- **Repository:** the root LICENSE is standard GPL-3.0-only for repository material licensed under it.
- **Optional custom template:** [GPL-3.0_NA.md](../licenses/GPL-3.0_NA.md) combines GPL-3.0 text with NA-1.1.467 and uses **LicenseRef-GPL-3.0NA-1.1.467**. It is a custom source-available license option for a work whose Rights Holder separately chooses and is authorized to use it.

Do not state that the root GPL-3.0-only and GPL-3.0NA are cumulative terms that can be stacked without conflict on the same copy. GPLv3 contains conditions governing additional terms and further restrictions, including in Sections 7 and 10. The custom LicenseRef must not be presented as the standard GPL-3.0 identifier.

Both options can exist in the same project ecosystem for different works, separate rights-holder grants or a clearly identified alternative licensing choice. Their presence in one repository does not mean that every recipient must comply with both tracks for the same work. Where a recipient already has rights under standard GPL-3.0, project documentation must not imply that an additional NA notice automatically narrows that standard grant.

Compatibility must be assessed separately for each original base license. Do not assume that adding the same custom restriction to MIT, Apache, GPL, AGPL, LGPL, MPL, EPL, CC0 or Unlicense creates identical legal effects or compatibility. In particular, do not identify a combined NA text solely by the original SPDX ID.

## 7. Legacy CS-1.0 source-sharing scope

CS-1.0 is a separately opted-in source-sharing obligation and is not part of the current 15 NA-1.1.467 base templates. Under the legacy NA-1.2 + CS-1.0 variant, the obligation is triggered only when a licensee knowingly uses Claude or another Anthropic Product or Service to produce a result that incorporates or adapts protected parts of the Work. Before production use, internal deployment or distribution of that result, the licensee must publish the resulting Covered Change and its Preferred Form for Modification under the same CS-1.0 variant, with the required notices and attribution, free of charge and in a form that permits further modification.

Temporary drafts may remain private while publication is prepared, but internal company use is not an exception. If the required material cannot lawfully be published, the licensee must not use Claude for that processing. The obligation does not extend to general advice, independently authored material, unrelated repository content or results that do not incorporate or adapt protected parts of the Work. Publication does not authorize Anthropic or override the underlying NA-1.2 exclusions. See the complete [MITna-cs.md](../licenses/MITna-cs.md) and [NA-CS-1.0-addendum.md](../licenses/NA-CS-1.0-addendum.md) texts.

## 8. Third-party material and source authority

Use a template only for work whose relevant rights you own or are authorized to license. A repository maintainer, uploader, employer or account holder is not automatically the rights holder for every file in a repository.

Do not remove third-party notices or relicense dependencies without authority. Where a project combines components under different licenses, document those boundaries and preserve each component's notices. Material already dedicated to the public domain or rights already irrevocably granted may not be available for new restrictions.

### Worked example: mixed-license history and a separately authorized snapshot

Suppose a project released version 1 under standard MIT, then adopts an NA template for its own new work in version 2, while retaining a third-party dependency and separately authorizing one discarded prototype for a named recipient.

| Material | Required treatment |
|---|---|
| Version 1 already distributed under MIT | Preserve the MIT notices and distinguish those existing copies and grants from later releases. Do not imply that a later NA notice retroactively rewrites an earlier irrevocable grant. |
| New original work in version 2 | Identify the exact files or changes, release/tag/commit, first date of the new grant, and the actual rights holders who authorized the selected NA template. |
| Third-party dependency | Keep its original license and notices. Do not apply the NA addendum to the dependency unless its actual rights holders separately authorize that change. |
| Separately authorized prototype | Record the exact snapshot commit, file paths, recipient, permitted operations, purpose, duration and onward-disclosure terms in a separate written grant from every relevant Rights Holder. A later fix at the same path is not included unless expressly identified. |

A repository owner cannot grant rights in a contributor's code merely by owning the repository. If the prototype includes contributions from multiple rights holders, each relevant holder must authorize the separate grant or the material must be excluded from the snapshot. A later maintainer cannot assume that a same-path file, a later commit, or an entire repository is covered by a narrow snapshot permission.

## 9. A license is not technical enforcement

The license text does not technically stop someone from reading a public repository, downloading files, scraping a website or submitting material to a model. Repository permissions, authentication, network restrictions, deployment isolation, logging and evidence preservation are separate engineering controls.

See [ADOPTION.md](ADOPTION.md) for optional technical practices and their limitations.

## 10. NA-STRICT-1.1.467: separate opt-in, stricter project-lifecycle condition

The repository now provides 15 additional complete `*_NA_STRICT.md` templates, one for each original license family. Each strict template preserves the corresponding original license text without changing its wording and appends the same common [NA-STRICT-1.1.467 Addendum](../licenses/NA-STRICT-1.1.467-ADDENDUM.md). The canonical addendum file is the master copy; an adopter must use one of the complete strict templates, not the addendum by itself.

NA-STRICT-1.1.467 is an opt-in alternative to NA-1.1.467, not a cumulative layer. Select exactly one complete template for a given copy of a Work. Do not append NA-STRICT-1.1.467 to an NA-1.1.467 template, and do not describe both editions as simultaneously governing the same copy.

The strict edition expands the restriction in two directions:
- **Work processing:** no knowing access to or processing of the Work or Protected Material through Anthropic systems, whether the request is user-directed, private, commercial, academic, research, safety-related or otherwise.
- **Licensed Project lifecycle:** no Anthropic product or service may be used in, by, for or in connection with the Licensed Project's development, code review, build, testing, deployment, runtime, hosting, maintenance or support, including as a dependency, API, SDK, plugin, connector, coding assistant or hosted component.

The strict version does not use the NA-1.1.467 greater-than-1% ownership threshold. It addresses any direct or indirect beneficial ownership or economic/voting interest, regardless of percentage, while excluding genuinely passive exposure through diversified pooled funds where the holder has no specific beneficial interest, direction power or governance rights. The complete definitions and limited carve-out in the selected strict template control.

No ZDR, no-training, short-retention, private workspace, enterprise plan or third-party cloud contract is an automatic exception. A person may still use Anthropic products for genuinely unrelated work that does not access, process, contribute to or form part of the Licensed Project.

**Compatibility warning:** the strict edition is a custom source-available license, not the standard Original License and not an OSI-approved open-source license. The additional project-lifecycle condition can conflict with original license permissions and downstream compatibility requirements. This needs particular attention for GPL-family additional restrictions and for CC0/Unlicense public-domain dedication or waiver mechanisms. The actual effect depends on ownership, assent, jurisdiction and facts. Do not assume that preserving the original text makes the combined instrument compatible or enforceable.

## 11. References

- Repository license: [LICENSE](../LICENSE) — standard GPL-3.0-only.
- GPL-3.0NA template: [GPL-3.0_NA.md](../licenses/GPL-3.0_NA.md) — custom LicenseRef-GPL-3.0NA-1.1.467.
- GPL-3.0NA strict template: [GPL-3.0_NA_STRICT.md](../licenses/GPL-3.0_NA_STRICT.md) — custom LicenseRef-GPL-3.0NA-Strict-1.1.467.
- Canonical addenda: [NA-1.1.467-ADDENDUM.md](../licenses/NA-1.1.467-ADDENDUM.md) and [NA-STRICT-1.1.467-ADDENDUM.md](../licenses/NA-STRICT-1.1.467-ADDENDUM.md).
- Current NA-1.1.467 and NA-STRICT-1.1.467 template sets: [README license matrix](../README.md#3-license-matrix).
- Canonical strict addendum: [NA-STRICT-1.1.467-ADDENDUM.md](../licenses/NA-STRICT-1.1.467-ADDENDUM.md).
- Legacy CS materials: [MITna-cs.md](../licenses/MITna-cs.md) and [NA-CS-1.0-addendum.md](../licenses/NA-CS-1.0-addendum.md).
- Upstream issue and fork review: [UPSTREAM.en.md](UPSTREAM.en.md).

**Author:** Qxw. This document is informational, is not legal advice, and does not guarantee enforceability in every jurisdiction.


## 12. Newly recorded policy choices and CC0 / Unlicense risk

The latest repository discussions are recorded in [POLICY-DECISIONS.md](POLICY-DECISIONS.md). NA-1.1.467 deliberately retains a Work-specific knowing-processing restriction even for independent users; NA-STRICT-1.1.467 separately adds the project-lifecycle restriction. This is the project's own policy choice, not an upstream consensus or an independently verified finding. The project has no telemetry capable of proving every processing event.

The NA-1.1.467 greater-than-1% beneficial-ownership/economic-interest threshold and the actual-control / project-specific agency tests are distinct. The percentage threshold is not itself proof of control. A genuine custodial or administrative role is not beneficial ownership solely because assets are held for a pooled vehicle, but the text does not create a universal passive-investor exemption for a person who actually beneficially owns more than the stated threshold. These tests can impose difficult, intrusive and disproportionate fact-finding costs; the project does not claim they are easy to verify.

**CC0-1.0 and Unlicense warning:** the four combined files CC0-1.0_NA.md, CC0-1.0_NA_STRICT.md, Unlicense_NA.md and Unlicense_NA_STRICT.md reproduce original public-domain dedication / waiver language. The additional restrictions cannot be assumed to restore rights already waived or narrow irrevocable grants. The original source text is intentionally preserved verbatim. These four combinations are retained for comparison and transparency, but are **not recommended where enforceable Anthropic exclusion is the objective**. Do not remove or rewrite the original dedication language while claiming to preserve the official text.


## 13. Exclusion register and repository governance

The bilingual [EXCLUSION-REGISTER.md](EXCLUSION-REGISTER.md) records the grounds, Work/project scope, evidence status, review state and limitations for each exclusion category. It is explanatory only and does not replace or amend the selected complete license template. [GOVERNANCE.md](GOVERNANCE.md) describes public Fork/PR contributions and the maintainer-controlled main-branch model; the actual technical enforcement of branch protection depends on GitHub repository settings.


## 14. Current upstream release is a different license model

The upstream repository published **MITNC-1.1** on 2026-12-24 and now preserves MITNC-1.0 as a frozen historical version. MITNC-1.1 is a behavior-based “No Capture” model: its Excluded Party definition focuses on a Controlled Group that trains or commissions models on public third-party works and then applies specified asymmetric research restrictions or exclusive capability gating, subject to express safe harbors. It also contains a limited independent-user path for session-scoped third-party inference. Those are materially different triggers and exceptions from this repository's Work-specific NA-1.1.467 restriction and NA-STRICT-1.1.467 project-lifecycle condition.

The NA templates are not automatic upgrades, mirrors or equivalents of MITNC-1.1. They remain independently versioned custom source-available combinations. Do not replace their addenda with MITNC-1.1 language, mix clauses from the two models, or describe either model as a consensus position. Any future behavior-based option would require a separately named edition, a new canonical addendum, matching template/validator changes and an explicit compatibility review. See [UPSTREAM.en.md](UPSTREAM.en.md) for the dated comparison.


## Optional Anthropic investment-network addenda

The project offers two optional Anthropic-targeted network extensions: [NA-ANTHROPIC-NETWORK-1.1.467](../licenses/NA-ANTHROPIC-NETWORK-1.1.467-ADDENDUM.md) extends the NA-1.1.467 exclusion to Anthropic investors, their other portfolio companies and current/former network personnel; [NA-ANTHROPIC-NETWORK-STRICT-1.1.467](../licenses/NA-ANTHROPIC-NETWORK-STRICT-1.1.467-ADDENDUM.md) does the same when combined with the NA-STRICT-1.1.467 base edition. The modules do not impose a blanket prohibition on closed-weight AI or unrelated providers. A provider is covered only through the objective Anthropic capital, control, portfolio, personnel or agency definitions, or by knowingly routing Work to Anthropic.

These modules are not stand-alone licenses or amendments to existing files. Append the full matching module to one complete compatible base template, preserve the original license section and canonical NA addendum, and use a distinct composite LicenseRef. The no-minimum-investment test may include public portfolio companies and fund participants; assess the network evidence and practical scope before adoption. Only actual Rights Holders may apply the combined terms to rights they own or control. Review [AI scope and investment-network decisions](AI-SCOPE-AND-RECIPROCITY.md) and obtain qualified, jurisdiction-specific advice.


For family-by-family adoption risks, see the [license compatibility matrix](LICENSE-COMPATIBILITY-MATRIX.md). It is a risk guide, not legal advice or a compatibility certification.


## 12. Derived materials and results-only routes in NA-1.1.467

The current addendum expressly addresses knowing arrangements that deliver only downstream artifacts or evaluation signals to an Excluded Party, without transferring the source Work. Examples include synthetic corpora, prompt/response pairs, embeddings, vector/code indexes, tokenizer files, adapters and model weights, RL trajectories, preference/reward signals, benchmark outputs, scores, error analyses, red-team reports, patches, summaries, metadata and training recipes. The rule is tied to a licensee's knowing use, commissioning, funding or arrangement involving the Work or Protected Material; it does not assume that every output is copyrightable or owned by the Rights Holder. Independent facts, ideas, methods, research and separately created material are not automatically captured. The full operative text and applicable law control.