# Anthropic Scope, Investment-Network Exclusion and Policy Decisions

**Project version:** 1.1.466  
**Review snapshot:** 2026-12-28  
**Upstream baseline:** the-shop/mitnc MITNC-1.1; upstream main at [ae1b101db4b537710ae8634c95a265a903932d22](https://github.com/the-shop/mitnc/commit/ae1b101db4b537710ae8634c95a265a903932d22).

## 1. Scope decision

This project is explicitly and exclusively targeted at **Anthropic, PBC and the objectively defined people and entities connected to its corporate, capital-investment, portfolio and personnel network**. It does not impose a general ban on all closed-weight AI, all proprietary models, all commercial AI providers, or AI use in general.

The 1.1.461 update replaces the provider-neutral AI modules previously drafted in project version 1.1.458. Those cross-provider modules are withdrawn from this repository and are not operative project options. Their files have been removed. The current optional modules are:

- [NA-ANTHROPIC-NETWORK-1.1.466](../licenses/NA-ANTHROPIC-NETWORK-1.1.466-ADDENDUM.md): appends to one complete NA-1.1.466 template. It expands the existing Anthropic-specific Excluded Party definition to include Anthropic investors, those investors' other portfolio companies, and current/former personnel in the defined network.
- [NA-ANTHROPIC-NETWORK-STRICT-1.1.466](../licenses/NA-ANTHROPIC-NETWORK-STRICT-1.1.466-ADDENDUM.md): appends to one complete NA-STRICT-1.1.466 template. It applies the same extended capital/personnel network and retains the strict prohibition on using Anthropic products/services in the Licensed Project lifecycle.

Neither module is a stand-alone license. Append exactly one applicable module after the complete compatible base template; retain the complete Original License and existing NA addendum unchanged; replace the single base SPDX-License-Identifier value with a distinct composite LicenseRef; and use the same identifier in package metadata. Example identifiers are:

- LicenseRef-MITNA-1.1.466-ANTHROPIC-NETWORK-1.1.466
- LicenseRef-MITNA-Strict-1.1.466-ANTHROPIC-NETWORK-STRICT-1.1.466

The composite is a custom, source-available license text, not the unmodified base license and not an OSI-approved open-source license. Only the actual Rights Holder, or an authorized representative, may adopt it for rights they own or control.

## 2. How the Anthropic network is defined

The extension uses explicit relationship categories rather than an AI-provider blacklist:

1. **Anthropic Group:** Anthropic, PBC, entities under direct or indirect control/common control, and successors or entities acquiring substantially all relevant business/assets.
2. **Anthropic Investors:** every direct or indirect investor in Anthropic or in a vehicle holding an Anthropic investment. The definition includes investment funds, SPVs, beneficial owners, GP/managing members, fund managers/advisers/sponsors, LPs or participants with an economic interest in the Anthropic investment, and co-investors whose capital is pooled or syndicated into it.
3. **Investor Portfolio Entities:** any company or legal entity in which an Anthropic Investor has ever held any direct or indirect investment, equity, beneficial, voting, profit, distribution, economic or governance interest. This includes the investor's other portfolio companies and their parent/subsidiary/common-control entities.
4. **Network Personnel:** current and former owners, beneficial owners, partners, directors, board members, officers, executives, employees, interns, contractors, consultants, advisers, agents and representatives of the defined network entities, including board appointees of Anthropic Investors.

There is **no minimum investment percentage** and no general safe harbor for diversified funds, passive holdings, public-market shares, small investments, former employment, divestment or retirement. A qualifying link remains relevant even after it ends. Accordingly, a venture investor with a small holding in a public company may cause that public company to fall within the defined network. A pooled vehicle's participants may also be covered to the extent they have a beneficial or economic interest in the Anthropic investment.

The scope is deliberately broad because the requested policy is network-wide. It is not an unlimited theory of guilt by association: family or kinship, friendship, nationality, politics, shared education, common customers, suppliers or social contacts do not alone establish a connection. A person or entity must meet a defined investment, ownership, control, governance, employment, agency or representation test. The relationship relied on must be supported by Publicly Verifiable Evidence or other lawfully available records.

## 3. Other AI providers and ordinary research

A company is **not** excluded merely because it develops a closed-weight model, keeps its datasets private, operates commercially, or offers a hosted AI service. Open-weight/local models are not automatically exempt either: they are treated like any other provider, and are affected only if they independently meet the Anthropic-network definitions or knowingly route the Work to Anthropic.

Examples:
- A closed-weight model provider with no defined Anthropic capital, control, personnel or agency link is not excluded by these modules.
- A local open-weight model unrelated to Anthropic is not excluded by these modules.
- A portfolio company in which an Anthropic Investor holds any qualifying investment interest is excluded even if it is not an AI company and has no product integration with Anthropic.
- A third-party model router is covered only when it knowingly routes the Work to Anthropic or acts for a Network Excluded Party.

Unrelated AI use, independent criticism, public-interest research, security auditing, benchmarking or commentary about Anthropic is not prohibited merely because it concerns AI or Anthropic, provided it does not involve an Excluded Use of the Work or project-specific work for a Network Excluded Party. The existing NA-1.1.466 rule against knowingly processing the covered Work through an Anthropic Product or Service remains in force.

## 4. Upstream discussion and project decision

The latest upstream discussion does not establish a community consensus for banning every closed model:

- [Issue #90](https://github.com/the-shop/mitnc/issues/90), "Maybe ban all closed ai?", remains an open proposal. The latest comments include a more precise distinction between input-side authorization and optional post-deployment reciprocity, and caution against the loose phrase "ban them all." The project therefore does not adopt a blanket closed-model ban.
- [Issue #233](https://github.com/the-shop/mitnc/issues/233) remains a one-line suggestion to extend to another company. It does not define covered entities, thresholds, evidence, notice or cure.
- [Issue #234](https://github.com/the-shop/mitnc/issues/234) explicitly argues that No-Claude should remain clearly named. The project preserves the Anthropic-specific target and makes the expanded relationship network explicit.
- [Issue #211](https://github.com/the-shop/mitnc/issues/211) proposes conduct-based "No Double-Standard" reciprocity. Its comparator, scope, evidence and safe-harbor details remain under-defined; it is not made an automatic trigger in the NA templates.
- [PR #54](https://github.com/the-shop/mitnc/pull/54) remains open and unmerged. Its latest discussion documents useful safeguards for migration/history tooling: dry-run first, refuse shallow clones and dirty worktrees, preserve unaffected commit IDs/signatures, back up refs, verify tree hashes, use rollback and never push rewritten history automatically. This repository documents those safeguards but does not run destructive migration on adopters' repositories.
- [PR #230](https://github.com/the-shop/mitnc/pull/230) merged documentation and a TDMRep manifest only; it did not amend the upstream license text. The maintainer's [Issue #227 clarification](https://github.com/the-shop/mitnc/issues/227) explains the published MITNC-1.1 text and is not a new release.

## 5. Legal, evidence and compatibility boundaries

1. The addenda define who receives no public grant under the combined license. They do not declare that every covered person has committed wrongdoing, infringed copyright or violated a law.
2. The Rights Holder must own or control the rights in each covered contribution. Repository ownership, employment, upload access or maintainership alone does not confer relicensing authority over third-party material.
3. Public filings, company/fund records, audited financial statements, investor announcements and authorized disclosures can support a relationship determination. Rumor, model name similarity, social relationships or unverified database records are not enough by themselves.
4. No kinship-only exclusion is imposed. Family members are covered only if they independently satisfy an investment, ownership, control, governance, employment, agency or representative test.
5. The restrictions do not claim ownership over facts, ideas, methods, functionality or every model output. Statutory exceptions, fair use, TDM rules, non-waivable rights and other mandatory law remain applicable.
6. The very broad no-threshold investment test may include publicly traded portfolio companies and fund participants. That is a deliberate consequence of the requested policy, not a statement that the rule is easy to audit or enforce. It may make the combined license unsuitable for projects whose users, dependencies or distribution channels include broad institutional investors.
7. These modules may conflict with copyleft additional-restriction rules, public-domain dedications, contributor agreements or downstream obligations. In particular, CC0 and Unlicense combinations remain high-risk. Obtain qualified, jurisdiction-specific legal review before adoption.

## 6. Adoption instructions

1. Choose one complete NA-1.1.466 base template for the standard network extension, or one complete NA-STRICT-1.1.466 template for the strict extension.
2. Append the full matching Anthropic Network Addendum after the complete base template. Do not remove or rewrite the official source license text or the existing canonical NA addendum.
3. Replace the base template's single SPDX-License-Identifier with the correct composite LicenseRef and use it consistently in the package metadata, notices and repository documentation.
4. Retain all original notices, third-party license notices, provenance and downstream flow-down terms.
5. Apply the combined license only to rights the adopting Rights Holder owns or is authorized to license. Do not relicense vendored or multi-contributor components without the necessary permissions.
6. Keep technical controls separate. Robots.txt, TDMRep, HTTP headers, CIDR lists and watermarks are supplementary notices/signals, not firewalls or proof that model training occurred.

---

**Maintained by:** all_license_na · **NA-edition author:** Qxw · **Upstream concept:** The Shop / MITNC.


## Current project-version alignment — 1.1.466

The two Anthropic network extensions now carry the same project version: `NA-ANTHROPIC-NETWORK-1.1.466` and `NA-ANTHROPIC-NETWORK-STRICT-1.1.466`. Append them only to one complete `NA-1.1.466` or `NA-STRICT-1.1.466` base template respectively. Every project commit must update the canonical masters, network modules, all 30 templates, LicenseRefs and `docs/VERSION` together. Earlier 1.0 network modules and old base editions remain historical snapshots.


## 2026-12-29 community proposal review — result-only routes and reciprocity

The 1.1.466 base addenda now state a more explicit restriction on knowing output-only arrangements and derived evaluation signals. This adopts the useful anti-laundering structure discussed in upstream PRs #58 and #89—synthetic corpora, embeddings, tokenizers, RL trajectories, preference/reward signals, evaluation traces, scores, error analyses, training recipes, intermediaries and results-only proxies—while expressly limiting the clause to knowing conduct involving the Work or Protected Material and rights the Rights Holder owns or controls. It does not claim ownership of every model output or unprotected information.

Upstream Issue #211's behavior-based reciprocity concept was reviewed but not added to the core license. Its trigger would need objective criteria for actual model use, comparable outside-access restrictions, evidence, notice, cure, exceptions and affected-rights scope. A vague rule based on whether any provider's policy is restrictive could unintentionally turn this Anthropic-specific project into a provider-neutral or unrelated-corporate-policy blacklist. It should be considered only as a separately named optional rider after precise drafting and legal review. Issue #233's suggestion to add other vendors is likewise not adopted. Issue #234's request for explicit No-Claude naming is consistent with the project scope, but remains community discussion rather than upstream policy.

Upstream PR #237 (submitted from this repository) is still an open proposal, not a merged upstream release. PR #89 and PR #58 were closed unmerged; only selected drafting ideas—not their proposed license files—were adapted locally. No unmerged upstream proposal is represented as an official MITNC term.