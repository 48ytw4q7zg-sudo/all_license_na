# Exclusion Register and Scope Record

**Snapshot:** 2026-12-27  
**Status:** Explanatory register only — not an operative license, institutional finding, legal opinion, or amendment.  
**Controlling text:** the complete NA-1.3 or NA-STRICT-1.0 template selected by the actual Rights Holder for the specific Work.

This register records the project's policy choices, their scope, evidence status and review/end state. The E-004 derivative/summary/excerpt boundary note was rechecked on 2026-12-27; it remains explanatory only and does not amend either canonical addendum. It is designed to prevent readers from having to infer whether an item is an externally documented fact, a Rights Holder policy choice, or an unverified hypothesis. These categories must not be conflated.

## 1. Evidence and decision labels

| Label | Meaning | What it does not mean |
|---|---|---|
| **External fact / source record** | A dated statement, public registry record, published feed, official vendor documentation or repository state that can be independently checked. | It does not itself prove a legal violation, the identity of a particular visitor, or use of a Work. |
| **Rights Holder policy choice** | A rule deliberately written into an optional template by the relevant Rights Holder, within rights that person/entity owns or controls. | It is not a court/regulator finding, upstream consensus or proof that the rule is enforceable in every jurisdiction. |
| **Unverified / evidence-limited** | A suspected route, relationship, use, data transfer or allegation that has not been independently corroborated. | It must not be promoted to a factual finding merely because an IP, ASN, User-Agent, hostname or repository comment matches. |

## 2. Registered exclusions and their scope

### E-001 — Anthropic, PBC and the defined Anthropic Group

- **Basis:** the identity and corporate-relationship definitions in the selected complete addendum.
- **NA-1.3 scope:** no grant to the Excluded Party for the Work and rights validly covered by the selected instrument; defined successors, affiliates and control relationships are handled by the exact definitions in NA-1.3.
- **NA-STRICT-1.0 scope:** the same Work-specific reservation, plus the separately defined project-lifecycle restrictions in Section 3 of the strict addendum.
- **Evidence status:** the company identity and public corporate information are externally checkable; whether a particular entity is an affiliate, successor or controlled entity is a fact-specific question and must not be inferred from a model/product name alone.
- **End/review status:** no automatic sunset or expiry date is specified in the current templates. Review date: **TBD**. TBD is not a fabricated expiry date and does not automatically extend, revive or amend any grant.

### E-002 — Defined ownership, beneficial-interest and control relationships

- **NA-1.3 basis:** the text uses a greater-than-1% direct/indirect beneficial-ownership, equity, voting, profit or economic-interest threshold for specified categories, and separate actual-control / governance-right tests. The threshold is not a finding of control. Actual control may exist independently of the percentage threshold.
- **NA-STRICT-1.0 basis:** the strict addendum has no minimum percentage floor for the defined beneficial interests, while retaining a limited distinction for genuinely passive exposure through diversified pooled funds where there is no specific beneficial interest, direction power or governance right.
- **Evidence status:** these relationships require fact-specific evidence. Public filings may be incomplete, indirect holdings may be difficult to trace, and a User-Agent or network indicator cannot prove ownership.
- **Risks:** privacy, proportionality, tracing cost, false positives and jurisdiction-specific definitions. The project does not claim these tests are simple or universally enforceable.
- **End/review status:** no automatic sunset in the current templates; next review date TBD. The full wording and any express carve-out in the selected template control.

### E-003 — Targeted agency, commissioning, funding and intermediaries

- **Basis:** the addenda address persons acting for, on behalf of, at the direction of, or in a project specifically commissioned, directed, procured, funded or earmarked for an Excluded Party, and intermediaries knowingly handling Protected Material for or to an Excluded Party.
- **Scope:** the analysis is tied to the relevant activity and Work. Ordinary supplier/customer, partner, cloud-hosting or general program relationships do not automatically establish targeted agency where the selected text says otherwise.
- **Evidence status:** contracts, project-specific statements of work, earmarked credits/compute, routing configuration and other contemporaneous records may be relevant. Mere association or a generic vendor relationship is not sufficient by itself.
- **End/review status:** no automatic sunset; the actual relationship and activity must be re-evaluated when facts change. Review date TBD.

### E-004 — Knowing submission or processing of the covered Work by an independent user

- **Basis:** a deliberate NA-1.3 policy choice, retained in NA-STRICT-1.0.
- **Scope:** there is no independent-user exception for knowingly submitting this Work or Protected Material to an Anthropic Product or Service. The restriction is specific to the Work and rights governed by the selected template; unrelated Claude use on unrelated material does not by itself create a lifetime identity ban.
- **Additional strict scope:** NA-STRICT-1.0 separately prohibits Project-Linked Anthropic Use across planning, development, build, test, deployment, runtime, hosting, maintenance and support, even where a user believes no source text was placed in a prompt.
- **Policy trade-off:** this is broader than an entity-only approach that permits an independent user to use Claude on the Work for their own purpose. The project deliberately selects the stricter Work-specific approach and does not describe it as upstream consensus.
- **Evidence status:** without telemetry or access to provider-internal routing, the project cannot independently prove every processing event. Clear notice, explicit tool choice, enabled integrations and routing configuration can be relevant to whether use was knowing; they do not make every suspected event proven.
- **End/review status:** no automatic sunset or automatic policy reversal is defined. Review date TBD. Future policy changes require a separately identified revision and cannot be assumed to rewrite valid earlier irrevocable grants.

#### E-004 boundary note — derivatives, summaries and excerpts

This paragraph explains the existing definitions; it does not amend them.

- Under NA-1.3, a fork, patch, adaptation, extract or other derivative is within Protected Material only to the extent it contains, reproduces, adapts or materially embodies protectable expression or other rights in the Work. Independent additions and unprotected ideas, facts, methods, functionality, styles or mathematical concepts do not become protected merely through exposure to or influence from the Work.
- NA-STRICT-1.0 expressly enumerates additional representations such as substantial portions, translations, summaries, prompts, embeddings and indexes. Its definition still disclaims ownership of unprotected facts, ideas, methods, functionality, style, mathematical concepts and independently created material merely because they are similar to or informed by the Work.
- There is no numeric or automatic “short excerpt” safe harbor in this register. A small excerpt may still reproduce protectable expression; whether it does depends on the actual material, rights and applicable law. Conversely, mere conceptual influence or independent creation does not automatically make material protected.
- A summary that reproduces or embodies protected expression may be treated differently from a high-level description of unprotected facts or ideas. The exact selected template controls. This register is not a case-specific legal determination and creates no new permission or exception.

### E-005 — Crawler-derived copies and intermediated retrieval (NA-STRICT-1.0)

- **Basis:** strict addendum Section 2.6.
- **Scope:** a licensee must not knowingly retrieve, ingest, import, index, embed, summarize, evaluate or otherwise use an identifiable copy or representation of the Work that it knows, or has received clear specific notice, was obtained, copied, cached, mirrored, indexed or transformed through Prohibited Processing by or for an Excluded Party. The clause names search indexes, archives, proxies, mirrors, dataset brokers, answer engines and hosted browsers as possible intermediaries.
- **Limits:** the mere fact that a general-purpose search engine returns a result does not automatically trigger the restriction. The relevant Work or Protected Material must be identifiable and the specified knowledge/notice threshold must be met. Independent creation, public facts and commentary that does not reproduce or disclose Protected Material are not automatically covered.
- **Evidence status:** a domain, IP prefix, ASN, crawler token or search result is an indicator for review, not conclusive proof that a particular copy was obtained through prohibited processing.
- **End/review status:** no automatic sunset; review date TBD. The dated Schedule A is not silently amended when a companion network guide is updated.

## 3. Network indicators are evidence aids, not a closed exclusion list

The strict addendum's Schedule A records a dated, non-exhaustive set of crawler prefixes, service ranges, ASNs, hostnames and User-Agent tokens. Its purpose is to support review and defensive configuration on systems the operator controls. It does not redefine every IP/ASN/hostname as an Excluded Party, and it does not direct operators to block unrelated customers or shared infrastructure.

The independent [Robotic project](https://github.com/geri4/robotic) primarily publishes IP-prefix and ASN-derived firewall exports. It does **not** provide a comprehensive crawler-domain denylist. Anthropic's hostnames and its dynamic SAIL hosted-browser feed are separately sourced from Anthropic documentation. See [NETWORK-INDICATORS.md](NETWORK-INDICATORS.md) for provenance, date, deployment boundaries and false-positive warnings.

A missing indicator does not prove a request is permitted; a matching indicator does not alone prove the identity, intent, data handling or legal status of the requester.

## 4. No automatic sunset; no retroactive rewrite

The current NA-1.3 and NA-STRICT-1.0 templates do not contain an automatic sunset clause for the Anthropic exclusion. This register therefore records the end date as **TBD / no automatic sunset specified**, not as a made-up date.

The templates also state that a later version does not automatically revoke, rewrite or terminate a valid, irrevocable earlier grant. A Rights Holder may decide to publish a future version for rights they own or control, but the effect on prior copies and grants must be assessed under the actual instrument and applicable law. A change in an organization's public policy does not itself rewrite a license that has already been granted.

## 5. Relationship to upstream discussion

[Upstream PR #111](https://github.com/the-shop/mitnc/pull/111) proposes a register for the upstream MITNC-1.0 exclusion, whose entity-based boundary differs from this project's Work-specific NA-1.3 / NA-STRICT-1.0 policy. This project borrows the useful recordkeeping structure only; it does not import the upstream register's substantive policy or claim that the two instruments have the same result.

[Repository Issue #10](https://github.com/48ytw4q7zg-sudo/all_license_na/issues/10) records the competing entity-based and tool-use-based approaches. The actual policy decision and trade-offs are in [POLICY-DECISIONS.md](POLICY-DECISIONS.md).

**Maintainer:** all_license_na. This register is informational and not legal advice.


## E-006 — Anthropic investment, portfolio-company and personnel network

- **Basis:** optional project-authored modules NA-ANTHROPIC-NETWORK-1.0 and NA-ANTHROPIC-NETWORK-STRICT-1.0, read together with the selected complete base template.
- **Covered network:** Anthropic Group; direct/indirect investors in Anthropic or an investment vehicle holding an Anthropic investment; other portfolio entities in which those investors have held a qualifying investment/equity/economic/governance interest; parent/subsidiary/common-control entities; and current/former personnel in the defined network.
- **Threshold:** no minimum percentage or investment amount, and no general diversified-fund/passive-investment exception. A small public-market holding may cause a portfolio company to be included. A qualifying relationship remains relevant after divestment or departure.
- **Not covered by association alone:** family/kinship, friendship, nationality, political views, common education, social contact, or unrelated professional contact. A defined investment, ownership, control, governance, employment, agency or representative relationship must be established.
- **Evidence status:** use public filings, official company/fund records, audited statements, investor/portfolio announcements, regulator/court records, authorized disclosures or written admissions. Rumor, brand/name similarity or an unverified database is not enough by itself.
- **Other AI providers:** no blanket closed-AI or all-AI ban is created. An unrelated provider is not excluded merely because its model is closed-weight; it is covered only if it independently meets the Anthropic-network definition or knowingly routes the Work to Anthropic.
- **Review / compatibility:** this is a Rights Holder policy choice and not an institutional or legal finding. The broad no-threshold test can include public portfolio companies and is difficult to audit; check actual ownership authority, contributor consent, copyleft restrictions, public-domain dedications and applicable law before adoption.
