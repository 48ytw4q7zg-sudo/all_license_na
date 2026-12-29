# Strict Policy Profile — NA-STRICT-1.1.471

**Status:** published, opt-in custom license edition  
**Complete templates:** 15 files named `*_NA_STRICT.md`  
**Canonical shared addendum:** [NA-STRICT-1.1.471-ADDENDUM.md](../licenses/NA-STRICT-1.1.471-ADDENDUM.md)  
**Standard edition:** NA-1.1.471 remains available and unchanged  
**Project version:** see [VERSION](VERSION)

This document explains the stricter optional edition now published in 15 complete templates. Each strict template reproduces the corresponding official/original license section without changing its wording and appends the exact same NA-STRICT-1.1.471 Addendum. The canonical addendum file is the project's master copy; it is not a standalone license. Adopters must select one complete `*_NA_STRICT.md` file and must not append the addendum twice or stack it with an NA-1.1.471 template.

This guide itself is **Not an Operative License**. The operative text is one of the 15 complete `*_NA_STRICT.md` templates. The actual legal terms are the complete selected template, not this explanatory summary. NA-STRICT-1.1.471 is a custom source-available instrument, not an unmodified standard license and not an OSI-approved open-source license. No legal-review or universal-enforceability claim is made.

## 1. Policy objective

For a Work deliberately offered under a strict profile, the intended rule is: **no Anthropic Group party, Claude system, or third-party service knowingly configured to route the Work to an Anthropic system may access or process that Work, regardless of who initiates the request or which commercial plan is used.**

The restriction is Work-specific. A person's unrelated use of Claude on unrelated material is not, by itself, a permanent identity-based exclusion from unrelated works.

## 2. Prohibited processing — not just model training

NA-STRICT-1.1.471 expressly makes clear that the restriction is not limited to training or retention. It covers knowing access to or processing of Covered Material for any purpose, including:

- reading, opening, retrieving, crawling, scraping, indexing, caching or loading material into a model context;
- code completion, review, debugging, refactoring, translation, summarization, question answering or generation based on Covered Material;
- embeddings, retrieval indexes, vector stores, agent memory, evaluation harnesses, benchmarks, synthetic-data generation, fine-tuning, distillation or other model improvement;
- processing in private chats, local/desktop/cloud coding agents, APIs, CI jobs, IDE extensions, MCP servers, repository bots, connectors, background indexers or automated fallback routes;
- knowingly arranging such work through a contractor, reseller, cloud marketplace, API router, aggregator, editor, proxy or subcontractor.

A commercial, enterprise, health-sector, zero-data-retention (ZDR), no-training, short-retention or private-workspace setting should **not be treated as permission by itself**. A provider's retention setting is not the same question as whether the provider processes the submitted material. Any exception would need to be stated in a separate written license from the actual Rights Holder, expressly identifying the Work, authorized party, permitted operations and duration.

## 3. Tool and routing scope

A strict profile should name the relevant Anthropic products and systems by function, not rely solely on a static list of brand names. It should include successor, renamed, internal and API-delivered systems where they are operated by or for an Excluded Party.

It should also cover third-party services **to the extent they knowingly transmit or process Covered Material using an Anthropic system**. Examples include cloud AI services, IDEs, code assistants, API routers, model gateways, MCP tools, repository bots, hosted agents and CI services. The brand or hosting provider is not automatically excluded for every unrelated service it offers; the specific Anthropic route and the party's knowledge or direction matter.

Required adopter-side checks should include:

1. inspect model/provider selection and fallback configuration before opening a repository in an AI-enabled editor;
2. disable Anthropic models in coding agents, IDEs, MCP tools, repository bots, connectors and CI;
3. disable background indexing, semantic search and repository ingestion where their provider route cannot be verified;
4. block outbound routes to prohibited endpoints where technically feasible;
5. re-check after software updates, provider changes, workspace imports and organization policy changes.

A tool that merely supports an open protocol is not itself an Anthropic system when it is not connected or configured to transmit Covered Material to Anthropic.

## 4. Covered material and derived outputs

NA-STRICT-1.1.471 applies one common definition of Work and Protected Material across all 15 families. The scope includes the Work, protected portions, copies, substantial portions, modifications, compiled forms, datasets, benchmarks, embeddings, indexes, prompts containing protected expression, and model artefacts actually derived from protected material, subject to the Rights Holder's actual rights.

The drafting must avoid an unlimited claim over facts, ideas, methods, independent work or outputs that do not contain or derive from protected expression. A strict contractual condition may address defined use of material even where copyright does not subsist, but the text must say so expressly and remain subject to applicable law.

NA-STRICT-1.1.471 prohibits knowingly laundering Covered Material through encoded fragments, summaries, translations, synthetic rewrites, third-party datasets, clean-room intermediaries or result-only delivery to an Excluded Party. It also restricts distribution of defined patches or modifications knowingly generated by prohibited processing. **It does not claim that every output of a model is automatically a copyright derivative.**

## 5. Excluded entities, funding and intermediaries

The policy should separately define:

- the named legal entity and its successors;
- affiliates by ownership and actual control;
- personnel, contractors and agents when acting for or on behalf of an Excluded Party;
- automated systems operated, controlled or configured for that party;
- multi-tier intermediaries and subcontractors knowingly participating in a prohibited supply or processing chain;
- work commissioned, procured, jointly developed or specifically funded/resourced for an Excluded Party, including project-earmarked compute, data, model access or personnel;
- results-only arrangements where the Excluded Party receives scores, metrics, evaluations or deliverables instead of source material.

Ordinary vendor, customer, partner or investor status alone should not automatically exclude an otherwise independent party. Existing NA-1.1.471 uses a greater-than-1% beneficial-interest test and independent actual-control criteria. A rule that captures every indirect fractional interest can sweep in passive fund investors, index-fund beneficiaries and employee equity that cannot reasonably be verified. A strict but administrable design should close control and nominee loopholes without pretending that every small indirect holding can be reliably identified.

## 6. No self-attestation and rights-holder authority

A repository owner, maintainer, uploader, employee, employer or account holder is not automatically the Rights Holder for every file. NA-STRICT-1.1.471 rejects self-attested authority by a person who cannot establish ownership or written agency authority.

Any separate permission for an Excluded Party should be in a specific written agreement signed by the actual Rights Holder or an authorized representative, and should identify the work, scope, duration, permitted processing, onward disclosure and deletion/retention obligations. One contributor cannot grant rights in another contributor's material without authority.

No wording can transfer rights the licensor does not hold or retroactively cancel a valid, irrevocable grant that already exists. Existing third-party notices and independent rights must be preserved.

## 7. Flow-down, response and remediation

For each redistribution hop, preserve the complete selected license, required notices, custom `LicenseRef-`, attribution and reasonably available provenance. A downstream recipient must not receive weaker terms for Covered Material where the selected license requires full flow-down.

For a deliberate prohibited submission, pass-through or circumvention, the intended strict response is immediate cessation and no contractual cure period where the selected license so provides.

For genuinely undisclosed routing or an unwitting downstream contribution, the process should be strict but evidence-conscious:

1. stop further submissions immediately once the route or issue is discovered;
2. disable the route and quarantine affected outputs and versions;
3. request deletion from relevant services where available, without claiming that a request proves deletion;
4. preserve only proportionate facts needed to investigate (for example timestamps, version IDs and routing configuration), not unnecessary prompts or personal data;
5. correct or replace the affected contribution within the cure period actually stated in the applicable license;
6. preserve unaffected originals and corrected versions.

A remediation period for an inadvertent incident is not permission to continue prohibited processing. Nor does cure erase accrued liability where the license and applicable law preserve it.

## 8. Technical measures are a separate layer

Use private repositories, least-privilege accounts, short-lived scoped tokens, network egress allow-lists, process isolation, DLP controls and explicit approvals when source must not be exposed. For websites controlled by the Rights Holder, robots.txt, TDM reservation files and response headers can communicate policy to compatible crawlers.

These signals, watermarks, `CLAUDE.md`, hooks and access logs are supplementary. They do not prevent every request, identify every actor, prove copying or prove model training. Read-only infrastructure audits such as [MITNC Shield](https://github.com/ravidulundu/mitnc-shield) may be considered for a self-hosted Cloudflare site, but cannot control GitHub-hosted repository access.

Optional agent-session logs are self-reported and may be disabled or forged. They must not be mandatory by default, collect prompts or personal data, or be presented as proof of compliance or breach.

## 9. Scope decision: do not silently ban every closed model

The current project objective is a targeted Anthropic/Claude restriction. A blanket prohibition on every closed-weight AI provider would be a separate policy, with different competition, compatibility, user-impact and enforcement questions. Issue #90 shows that this point is contested upstream. Do not silently extend NA-1.1.471 to all closed AI systems. A vendor-neutral variant, if ever desired, must be separately named and explicitly adopted.

## 10. Adoption checklist

- [ ] Confirm that the adopting party owns or is authorized to license every covered right.
- [ ] Select the correct base-license family and read its complete compatibility conditions.
- [ ] Select a distinct strict-version identifier; do not relabel an existing NA-1.1.471 file.
- [ ] Define Covered Material, Excluded Parties, Excluded Systems, Prohibited Tooling and Prohibited Uses consistently.
- [ ] Include no-ZDR/no-enterprise-shortcut wording if that is the adopted policy.
- [ ] Cover indirect routing, multi-tier intermediaries, project-earmarked resources and output-laundering fact patterns.
- [ ] Preserve lawful independent criticism, unrelated works, original third-party licenses and prior irrevocable grants.
- [ ] State exact stop, cure, termination, notice, privacy and deletion mechanics.
- [ ] Update the Markdown license matrix, attribution and explanatory documentation whenever the edition is revised.
- [ ] Have qualified counsel review each base-license combination and target jurisdiction before publication.

## 11. Current legal status

NA-STRICT-1.1.471 is available as 15 complete opt-in templates, one for each original license family. The 15 original license sections are preserved verbatim and the project-authored addendum is identical across all 15 strict templates. NA-1.1.471 remains a separate, less expansive option. The applicable terms are only those in the complete file validly selected and adopted by the actual Rights Holder. The result is custom source-available licensing, not an OSI-approved open-source license. Strict wording does not guarantee enforceability, actual access prevention or successful recovery of evidence. Review the complete selected template and obtain qualified legal advice before use.


## 9. Public-domain dedication compatibility warning

The CC0-1.0 and Unlicense strict combinations reproduce public-domain dedication / waiver language. A later NA-STRICT-1.1.471 addendum cannot be assumed to restore rights already waived or narrow irrevocable permissions. The original text is intentionally preserved verbatim. The files CC0-1.0_NA_STRICT.md and Unlicense_NA_STRICT.md are retained for comparison, but are **not recommended when enforceable Anthropic exclusion is the objective**. See [POLICY-DECISIONS.md](POLICY-DECISIONS.md) and [LEGAL.md](LEGAL.md).


## 10. Exclusion register and review status

See [EXCLUSION-REGISTER.md](EXCLUSION-REGISTER.md) for the recorded exclusion grounds, Work/project scope, evidence labels, review/end status and verification limits. It is an explanatory record only; the selected complete `*_NA_STRICT.md` file remains the operative text. See [POLICY-DECISIONS.md](POLICY-DECISIONS.md) for the policy trade-offs and the CC0/Unlicense compatibility warning.


## Optional strict Anthropic investment-network extension

Rights Holders who want the NA-STRICT-1.1.471 restriction to include Anthropic's capital and personnel network may append [NA-ANTHROPIC-NETWORK-STRICT-1.1.471-ADDENDUM.md](../licenses/NA-ANTHROPIC-NETWORK-STRICT-1.1.471-ADDENDUM.md) to one complete NA-STRICT-1.1.471 template. It covers Anthropic investors, those investors' other portfolio companies, and current/former personnel of the defined network, without a minimum investment percentage or passive-fund safe harbor. It retains the strict prohibition on Anthropic product/service use in the Licensed Project lifecycle.

This is **not** a ban on every AI provider or closed-weight model. Unrelated providers remain outside the restriction unless they independently meet the Anthropic-network definitions or knowingly route the Work to Anthropic. Append the complete module, preserve the official base text and existing strict addendum, and use a new composite LicenseRef. Review the [Anthropic scope and investment-network guide](AI-SCOPE-AND-RECIPROCITY.md) and its legal/compatibility warnings before adoption.


## 6. Results-only proxies and derived signals

NA-STRICT-1.1.471 expressly prohibits knowingly arranging output-only processing through data brokers, joint ventures or special-purpose vehicles, cloud marketplaces, hosted IDEs, model routers, evaluation contractors, multi-tier subcontractors and clean-room services. Examples include synthetic training corpora, prompt/response pairs, embeddings, vector/code indexes, tokenizer files or vocabularies, adapters, fine-tuned/distilled/quantized weights, reinforcement-learning trajectories, preference/reward signals, evaluation traces, benchmark results, scores, rankings, error analyses, ablation results, red-team reports, patches, summaries, metadata and training recipes. The prohibition still applies where Anthropic receives only metrics or evaluation results rather than source material.

This is a restriction on a licensee's knowing project conduct; it does not presume every output is a copyright derivative or claim ownership of unprotected facts, ideas, methods or independently created material, and remains subject to applicable law.