# Project Overview, Repository Map and Acknowledgements

**Project:** [all_license_na](https://github.com/48ytw4q7zg-sudo/all_license_na)  
**Maintainer / author of this NA edition:** Qxw  
**Upstream inspiration:** [the-shop/mitnc](https://github.com/the-shop/mitnc)

This guide explains what is in the repository, what the project contributes, and which upstream/community work has informed the research. It is descriptive documentation, not a license grant, legal opinion, endorsement, or claim that every referenced branch has been merged.

## 1. Repository map

```text
all_license_na/
├── README.md / README.zh-CN.md / README.*.md
│   └── Main project introductions in ten languages
├── 13 current NA-1.3 templates
│   ├── MIT_NA.md                 Apache-2.0_NA.md
│   ├── BSD-2-Clause_NA.md        BSD-3-Clause_NA.md
│   ├── BSL-1.0_NA.md             CC0-1.0_NA.md
│   ├── EPL-2.0_NA.md             AGPL-3.0_NA.md
│   ├── GPL-2.0_NA.md             GPL-3.0_NA.md
│   ├── LGPL-2.1_NA.md            MPL-2.0_NA.md
│   └── Unlicense_NA.md
├── LICENSE
│   └── Repository-level GPL-3.0-only license; not the GPL-3.0_NA.md template
├── MITna-cs.md
│   └── Historical, separately named NA-1.2 + CS-1.0 variant
├── NA-CS-1.0-addendum.md
│   └── Historical CS-1.0 addendum; do not append to current NA-1.3 templates
├── VERSION / CHANGELOG.md
│   └── Project version and project-level change history
├── INSTALLATION.md / INSTALLATION.zh-CN.md
│   └── Installation, pinned revisions, placeholders and package metadata
├── ADOPTION.md / ADOPTION.zh-CN.md
│   └── Optional technical controls, TDM signals and their limitations
├── LEGAL.md / LEGAL.zh-CN.md
│   └── License-family boundaries, compatibility cautions and disclaimers
├── UPSTREAM.en.md / UPSTREAM.md
│   └── Upstream issue/PR research, sampled fork comparisons and decisions
├── STRICT-PROFILE.md / STRICT-PROFILE.zh-CN.md
│   └── Proposed strict-policy design guidance; not an operative license
├── PROJECT-OVERVIEW.md / PROJECT-OVERVIEW.zh-CN.md
│   └── This repository map, project differentiators and acknowledgements
├── CLAUDE.md
│   └── Non-binding agent notice; not a technical access-control system
├── CONTRIBUTING.md
│   └── Contribution and provenance requirements
└── .github/
    ├── scripts/validate.py
    │   └── Checks template identity, original license text, notices and docs
    ├── workflows/
    │   └── CI validation
    └── pull_request_template.md
        └── Change-review checklist
```

The ten main-language README files are `README.md`, `README.zh-CN.md`, `README.hi.md`, `README.es.md`, `README.ar.md`, `README.fr.md`, `README.bn.md`, `README.pt.md`, `README.id.md` and `README.ur.md`. `README.en.md` is a compatibility entry point, not an additional full translation.

## 2. What this project is designed to provide

- **Choice across 13 base-license families.** The templates cover permissive, strong-copyleft, weak-copyleft and public-domain-dedication/waiver instruments. Adopters are not forced to start from an MIT-style grant.
- **Consistent NA-1.3 policy layer.** The 13 current templates share the same NA-1.3 addendum, while each retains its corresponding original license text and its own custom `LicenseRef-` identifier.
- **A Work-specific restriction.** The current policy is directed at knowing use of Anthropic/Claude products or services to process the covered Work. It is not a permanent ban on a person merely because that person used Claude on unrelated material.
- **More explicit entity and routing boundaries.** NA-1.3 addresses defined Anthropic-related entities, ownership/control, targeted activities, intermediaries, hidden routing, no owner self-attestation, no pass-through and anti-circumvention. The exact definitions and thresholds in the selected template control.
- **Clear separation of licensing tracks.** Historical NA-1.2 + CS-1.0 materials remain separately named and are not silently combined with the current 13 NA-1.3 templates.
- **Provenance and adoption support.** The repository includes installation instructions, package metadata examples, attribution/flow-down guidance, legal-boundary notes, a validator and GitHub Actions.
- **Multilingual discovery.** Ten full project introductions make the project easier to assess before an adopter selects a license text.
- **Reviewable research and governance.** Upstream discussions, sampled Fork branches, decisions to adopt/reject, and acknowledgements are documented instead of treating community proposals as official upstream rules.

These are design and maintenance strengths, not proof that every restriction is enforceable in every jurisdiction. The project does not claim to be the largest license catalog, universally compatible, technically self-enforcing, or legally “the strictest” in all possible repositories.

## 3. Licensing tracks that must not be confused

1. **Repository license:** root `LICENSE` is standard `GPL-3.0-only`.
2. **Custom template:** `GPL-3.0_NA.md` is a separate custom source-available text identified by `LicenseRef-GPL-3.0NA-1.3`. It is not the same license identifier as the root LICENSE.
3. **Current template family:** the 13 `*_NA.md` files use NA-1.3.
4. **Historical source-sharing variant:** `MITna-cs.md` and `NA-CS-1.0-addendum.md` are NA-1.2 + CS-1.0 legacy materials. Do not append them to NA-1.3 files.

Do not describe root GPL-3.0-only and GPL-3.0_NA as cumulative, conflict-free conditions on the same copy. Review [LEGAL.md](LEGAL.md) and the complete selected template before adoption.

## 4. Acknowledgements and research influences

The project is independently maintained. The references below acknowledge ideas reviewed and public technical discussions; they do not imply endorsement, affiliation, legal approval, or wholesale adoption of another project's code or terms.

| Person / project | Work reviewed | Contribution or useful idea considered | Project decision |
|---|---|---|---|
| **The Shop** — [the-shop/mitnc](https://github.com/the-shop/mitnc) | MITNC-1.0, upstream issues and pull requests | Origin of the MIT + NO CLAUDE licensing approach and the public discussion that informed the NA adaptation | Credited as upstream inspiration; this repository is independently maintained and is not endorsed by upstream |
| **LeonardoKidd** — [MITNC Strict branch](https://github.com/leonardokidd/mitnc/tree/add-mitnc-strict-1.0), [PR #89](https://github.com/the-shop/mitnc/pull/89) | Separately named Strict proposal | Separate version/identifier, explicit routing scope, no ZDR/enterprise shortcut, output-laundering analysis and remediation design | Borrow the separate-version governance principle; do not copy the unmerged license text or silently amend NA-1.3 |
| **TurtlesMaster1** — [tooling branch](https://github.com/TurtlesMaster1/mitnc/tree/improve-tooling), [PR #108](https://github.com/the-shop/mitnc/pull/108) | Bash/PowerShell installers, TDMRep/robots templates and tests | Cross-platform adoption flow, refusing accidental overwrite, validation before writing and testable installer behavior | Use as a design reference; independently harden any implementation with pinned source revisions, strict identity checks, safe temporary files and regression tests |
| **1-dcjiang** — [exclusion-register branch](https://github.com/1-dcjiang/mitnc/tree/add-exclusion-register), [usage-attestation branch](https://github.com/1-dcjiang/mitnc/tree/add-usage-attestation), [sunset branch](https://github.com/1-dcjiang/mitnc/tree/add-sunset-clause) | Exclusion register, optional agent self-attestation and sunset proposal | Explicitly state the grounds, scope, status and limitations of an exclusion; disclose the weakness of self-reported logs | Borrow transparent scope/status documentation. Do not adopt automatic sunset or treat self-attestation as proof; the register's user-permissive reading is not this project's policy |
| **Raindow-dev** — [CLAUDE.md branch](https://github.com/Raindow-dev/mitnc/tree/docs/add-claude-md) | Non-binding agent notice | A visible machine-reader instruction can communicate the author's preference before a human opens the full license | Keep an informational notice aligned with NA-1.3, while stating that it is non-binding and cannot block access |
| **PaulSpaceLab** — [PNAL](https://github.com/PaulSpaceLab/pnal) | Bilingual license guidance and [27-case FAQ](https://github.com/PaulSpaceLab/pnal/blob/main/FAQ.md) | Scenario-based answers for private chat, automatic routing, enterprise/ZDR settings, intermediary use, inadvertent routing and unrelated tools | Use scenario-based documentation as a model; the selected NA-1.3 text remains controlling |
| **Nagisa Nzenin** — [MITNC Pulse](https://github.com/nagisanzenin/mitnc-pulse) | Design and methodology notes | Make metrics inspectable, expose timestamps and records, retain last good snapshots, and disclose incomplete scans | Useful for any future adoption statistics; no unverified adoption counts are claimed here |
| **Ravidulundu** — [MITNC Shield](https://github.com/ravidulundu/mitnc-shield) | Read-only Cloudflare WAF audit proposal | Infrastructure-owner workflow, least-privilege API token and read-only audit rather than silent rule deployment | External optional reference only; Cloudflare cannot protect GitHub-hosted content and User-Agent strings do not prove identity |
| **ProgrammedSoul** — [CIC-NA](https://github.com/ProgrammedSoul/CIC-NA) | CC-inspired licenses for non-code creative works | Shows an adjacent need for drawings, models, schematics and fabrication files | A separate project and licensing architecture; not copied into this software-oriented template family |
| **Community participants** | Upstream [Issue #15](https://github.com/the-shop/mitnc/issues/15), [Issue #52](https://github.com/the-shop/mitnc/issues/52), [Issue #90](https://github.com/the-shop/mitnc/issues/90) and related PR comments | Exposed the user-directed processing gap, shareholder-threshold problem and risk of an indiscriminate ban on all closed AI | Their competing views are recorded in [UPSTREAM.en.md](UPSTREAM.en.md); disagreement is not presented as consensus |
| **SPDX and original license stewards** | [SPDX License List](https://spdx.org/licenses/) and the respective original license texts | Authoritative identification and source texts for the underlying license families | Original copyright and license notices remain with their respective holders; listing does not imply endorsement |

The current upstream PRs #89, #108 and #111 were still open and unmerged when reviewed for this update. Their authors' proposals are acknowledged as proposals, not upstream policy. The current branch snapshot and review date are recorded in [UPSTREAM.en.md](UPSTREAM.en.md).

## 5. Maintainer and reuse acknowledgement

**Author of this NA edition:** Qxw.  
**Upstream source of the NO CLAUDE concept:** The Shop, MITNC-1.0.  
**Project repository:** https://github.com/48ytw4q7zg-sudo/all_license_na

Anyone reusing or adapting the NA template text must preserve the complete attribution and provenance requirements in the selected template, including its custom identifier and applicable flow-down terms. Acknowledging a reference project here does not grant permission to copy its code or license text.

## 6. Limits and legal notice

This repository provides custom source-available license texts. They are not unmodified standard licenses and are not OSI-approved open-source licenses. Adding NA terms to an original license can create compatibility or enforceability questions, especially across different base-license families and jurisdictions. A license is not a firewall, crawler blocker or proof-of-training system.

Use only rights you own or are authorized to license. Review the complete chosen template and seek qualified legal advice for important, commercial or cross-border adoption.
