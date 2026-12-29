# License-family compatibility and adoption matrix

**Current template editions:** NA-1.1.467 and NA-STRICT-1.1.467  
**Official base-text snapshot:** SPDX License List v3.29.0

These combinations are not recommended when enforceable exclusion is the objective for high-risk license families. This matrix is an adoption warning, not a certification that a combination is legally compatible in every jurisdiction. Each complete template is a custom, source-available license: it reproduces an official base text unchanged and appends project-authored restrictions. The complete template must be identified by its own `LicenseRef-`, not by the upstream SPDX identifier alone.

## Family-by-family review

| Base family | Current complete templates | Review status | Main adoption caution |
| --- | --- | --- | --- |
| MIT | `MIT_NA.md`, `MIT_NA_STRICT.md` | Lower integration friction; still a custom license | Use only for rights the licensor controls; do not label the combined text simply MIT. |
| BSD-2-Clause / BSD-3-Clause | Corresponding `*_NA.md` and `*_NA_STRICT.md` files | Lower integration friction; still a custom license | Retain all original notices, conditions and disclaimers verbatim. Non-endorsement language remains applicable to BSD-3-Clause. |
| ISC | `ISC_NA.md`, `ISC_NA_STRICT.md` | Lower integration friction; still a custom license | Retain the original notice and disclaimer; use the complete custom LicenseRef. |
| zlib | `Zlib_NA.md`, `Zlib_NA_STRICT.md` | Lower integration friction; still a custom license | Preserve the original altered-source and attribution conditions verbatim. |
| BSL-1.0 | `BSL-1.0_NA.md`, `BSL-1.0_NA_STRICT.md` | Review required | Preserve the original Additional Use Grant and Change Date/Change License mechanics; the custom restrictions are separate and may affect intended use. |
| Apache-2.0 | `Apache-2.0_NA.md`, `Apache-2.0_NA_STRICT.md` | Elevated review | Preserve the patent grant, patent-termination provision, NOTICE requirements and all definitions. Do not suggest the combined text is the standard Apache License or assume every downstream Apache component can be relicensed under it. |
| GPL-2.0-only / GPL-3.0-only / AGPL-3.0-only | Corresponding `*_NA.md` and `*_NA_STRICT.md` files | **High compatibility risk** | Additional restrictions can conflict with the copyleft license's grant, downstream recipient freedoms and no-further-restrictions rules. These are separate custom source-available texts, not GPL/AGPL-compliant substitutes. Do not apply them to third-party GPL/AGPL works without authority over all affected rights and specialist review. |
| LGPL-2.1-only | `LGPL-2.1_NA.md`, `LGPL-2.1_NA_STRICT.md` | **High compatibility risk** | Additional restrictions can interfere with the LGPL's relinking, reverse-engineering and downstream recipient rights. Do not assume ordinary LGPL linking or combined-work compatibility. |
| MPL-2.0 / EPL-2.0 | Corresponding `*_NA.md` and `*_NA_STRICT.md` files | **High compatibility risk** | File-level / component-level copyleft, additional-term provisions and downstream distribution conditions require careful analysis. A combined LicenseRef is not the original MPL/EPL license. |
| CC0-1.0 / Unlicense | `CC0-1.0_NA.md`, `CC0-1.0_NA_STRICT.md`, `Unlicense_NA.md`, `Unlicense_NA_STRICT.md` | **Not recommended for enforceable exclusion** | Public-domain dedication and waiver language remains unchanged. Rights already waived, dedicated or irrevocably granted may not be available for the added restrictions; this project cannot restore them by appending an addendum. |

## Non-negotiable adoption rules

1. **Use only rights you own or are authorized to license.** A repository owner, maintainer, employer, uploader or account holder is not automatically the Rights Holder for every file in a repository.
2. **Do not overwrite third-party or mixed-license material.** Keep existing notices and licenses for vendored code, dependencies, generated files and contributions unless the actual rights holders have authorized a change.
3. **Select one complete current template.** Do not append the canonical addendum a second time, combine NA-1.1.467 with NA-STRICT-1.1.467, or combine either current edition with the historical NA-1.2 + CS-1.0 files.
4. **Preserve every original section verbatim.** The project validator checks the pinned SPDX source section and verifies that all 15 templates in each edition share one byte-identical canonical addendum.
5. **Use the complete custom identifier.** Keep the full `LicenseRef-` printed in the template. Do not report the combined text as the original MIT, Apache, GPL, BSD, CC0, Unlicense, MPL or EPL license.
6. **Understand that strictness is not enforceability.** The stricter text increases the stated contractual restrictions; it cannot restore waived rights, bind people who have not accepted a contract where assent is required, identify every actor, prevent public access or prove model training.

The legacy `MITna-cs.md` and `NA-CS-1.0-addendum.md` files are preserved as historical NA-1.2 + CS-1.0 material. They are not part of the current 30-template matrix and must not be silently upgraded or appended to current templates.

See [LEGAL.md](LEGAL.md), [POLICY-DECISIONS.md](POLICY-DECISIONS.md), [STRICT-PROFILE.md](STRICT-PROFILE.md), and the selected complete template before adoption.


## NA-1.1.466 additional restriction note

The revised common addenda make the result-only / derived-signal anti-circumvention language more explicit across all 30 templates. This does not cure compatibility conflicts in copyleft or public-domain instruments. In particular, the CC0-1.0 and Unlicense source sections remain unchanged, including their dedication/waiver language; an appended custom restriction cannot restore rights already waived or irrevocably granted. Do not adopt those combinations where enforceable exclusion is essential.