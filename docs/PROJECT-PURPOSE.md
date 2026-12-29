# Project Purpose, Scope and Review Criteria

**Status:** Maintainer-authored project-governance note. This file is not a license, legal opinion, certification, or promise of enforceability. It does not amend any template or grant rights.

## 1. Purpose

all_license_na exists to provide rights holders with a reviewable set of **optional, custom source-available license templates** for works they own or are authorized to license. Each template is built by preserving the corresponding official/original base-license text and appending a separately identifiable, project-maintained addendum. The repository provides 15 standard NA-1.1.466 templates and 15 separately named, opt-in NA-STRICT-1.1.466 templates across 15 base-license families.

The project is intended to make the added terms visible, consistent, versioned, attributable and easier to assess before adoption. It is not intended to represent these combined texts as unchanged MIT, Apache, BSD, GPL, CC0, Unlicense or other standard licenses; nor to represent them as OSI-approved open-source licenses.

## 2. Who may benefit

Potential beneficiaries include rights holders who want to evaluate an Anthropic-specific reservation before licensing their own work; maintainers who need a consistent template rather than independently rewriting the same addendum across license families; downstream recipients who need clear identifiers, notices and flow-down text; and reviewers who need source provenance, adoption guidance and documented compatibility risks.

These are intended use cases, not measured outcomes. The repository does not claim that every adopter benefits, that every restriction is proportionate, or that preventing a particular use necessarily produces a public or human benefit.

## 3. Who may bear costs

The restrictions may burden independent developers, researchers, maintainers, contractors, small teams, downstream distributors, organizations using third-party IDEs or hosted tools, and projects whose workflows route material through services they do not fully control. Custom LicenseRef terms may also create friction for package registries, license scanners, SBOM systems, compliance teams and recipients expecting a standard OSI-approved license.

The project recognizes that a Work-specific no-independent-user exception is broader than an entity-only exclusion. It can affect a person who independently chooses an Anthropic tool to process a covered Work even when that person is not acting for Anthropic. That is a deliberate choice in the published NA templates, not a neutral technical fact or upstream consensus. The project cannot independently observe every such use.

## 4. Why offer a license restriction instead of only narrower tools?

Narrower or complementary measures include robots.txt, TDM reservation signals, repository access controls, authentication, contractual terms with service providers, local-only tools, source-watermarking and provenance records. These may be more suitable in some circumstances, but they are not interchangeable:

- robots.txt and machine-readable preferences depend on the recipient's cooperation and do not bind every recipient;
- access controls can restrict access to systems the operator controls, but may not govern copies already distributed;
- contractual terms depend on valid agreement and the parties' rights;
- watermarks and audit records may help provenance review but do not prove that training occurred;
- entity-only restrictions and vendor-neutral AI reciprocity address different policy objectives from the current Work-specific Anthropic restriction.

The repository offers an optional legal-text approach for rights holders who choose it. It does not claim that the approach is necessarily narrower, more effective, lawful or proportionate than every alternative.

## 5. What would count as project failure?

The following are review triggers and falsifiable quality checks, not claims that the project currently passes every test:

1. **Source fidelity failure:** a template changes, omits or misattributes text from its stated authoritative base license.
2. **Addendum consistency failure:** templates within the same edition diverge from their canonical addendum, or a LicenseRef does not accurately identify the selected edition.
3. **Adoption-safety failure:** an installation example silently overwrites a file, fetches an unpinned moving revision while claiming reproducibility, fails to validate the selected template, or lacks a tested recovery path.
4. **Disclosure failure:** documentation describes a custom source-available text as a standard or OSI-approved open-source license, treats an unmerged proposal as upstream policy, or presents an indicator as proof of identity or training.
5. **Usability failure:** adopters repeatedly misunderstand the difference between the base text, addendum, repository-level license, legacy variants, or the standard and strict options.
6. **Purpose failure:** credible evidence shows that the project imposes material costs on intended or unintended users without achieving the stated objective, or that a narrower alternative achieves the objective with materially fewer costs.

A passing validator checks repository consistency; it does not determine legal validity, actual provider conduct, proportionality, training history or enforceability.

## 6. Review and possible retirement

Review this project when any of the following occurs: the upstream MITNC text or its central policy changes; an adopted base-license source or SPDX identifier changes; relevant law or authoritative guidance materially changes; a material new routing or model-service category appears; a recurring compatibility or adoption failure is documented; or evidence indicates that a narrower approach would better meet the stated purpose.

**Next review date: TBD. No automatic sunset is specified.** TBD is an explicit unresolved review date, not a promised expiry date and not an automatic extension of any grant. A future revision must be separately identified and documented. It cannot be assumed to retroactively withdraw or rewrite valid prior grants, rights not owned by the adopting party, or permissions that are irrevocable under the applicable instrument and law.

Retirement may mean stopping new releases, recommending a different license architecture, or publishing a new prospective edition. It does not by itself change existing copies or grants.

## 7. Boundaries

- The purpose of this repository is not a justification that automatically validates any exclusion.
- A restriction does not, by itself, prove that people benefit.
- A policy declaration is not an external finding, a court ruling, a regulator's decision, or an independent certification.
- This repository is not a crawler blocker, firewall, telemetry system, training detector or technical access-control mechanism.
- The rights holder adopting a template remains responsible for verifying rights ownership, third-party contributions, prior grants, compatibility and local law.
- All 30 published template bodies are controlled by their respective official-text and canonical-addendum integrity checks. This purpose note is explanatory only and must not be inserted into or treated as part of a license.

## 8. Related documents

- [NA-1.1.466 canonical addendum](../licenses/NA-1.1.466-ADDENDUM.md)
- [NA-STRICT-1.1.466 canonical addendum](../licenses/NA-STRICT-1.1.466-ADDENDUM.md)
- [Optional adopter purpose worksheet](PURPOSE-TEMPLATE.md)
- [Policy decisions and compatibility risks](POLICY-DECISIONS.md)
- [Exclusion register](EXCLUSION-REGISTER.md)
- [Legal and license-family boundaries](LEGAL.md)
- [Upstream and contributor-branch review](UPSTREAM.en.md)

**Maintainer:** all_license_na. This document is an accountable statement of intended purpose and review criteria, not legal advice.


## 9. Review of the 2026-12-27 upstream release

The upstream policy-change review trigger in Section 6 occurred when `the-shop/mitnc` published MITNC-1.1 on 2026-12-24. This repository reviewed the new text and the related fork proposals. The current decision is to keep the existing NA-1.3 and NA-STRICT-1.0 editions unchanged because the new behavior-based No Capture model has materially different triggers, safe harbors and independent-user provisions. This is a documented scope decision, not a claim that the upstream model is inferior or that the current NA policy is legally required.

The review also resulted in clearer adoption instructions, TDMRep deployment notes, platform-terms separation, release-provenance cautions and additional acknowledgements. The next review date remains TBD; the upstream change does not automatically amend existing grants or create a new license version.


## 10. Review after community Issue #12 and version 1.1.466

The optional adopter worksheet in `PURPOSE-TEMPLATE.md` implements the useful six-question structure discussed in repository Issue #12. It remains blank and optional so each adopting Rights Holder—not this repository—defines its intended beneficiaries, burdens, failure tests, alternatives and review/exit criteria. It is not part of any license, not an endorsement or certification, and cannot be used as proof that an exclusion benefits the public.

Version 1.1.466 additionally makes results-only and derived-signal anti-circumvention examples more explicit. That change is a drafting clarification on known conduct involving the Work, not a claim that every generated artifact is owned or copyrightable. Issue #211's general behavioral reciprocity idea remains deferred because objective triggers, proof standards and exceptions are not yet sufficiently specified for the core license.