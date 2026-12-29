# License Scanner and SBOM Compatibility

**Purpose:** help adopters and auditors identify the exact custom license selected. This guide is informational; it does not alter any license template or guarantee that a scanner recognizes the text correctly.

## 1. Never identify an NA template as its upstream license

The NA files reproduce the corresponding official license text and append additional restrictions. They are therefore custom source-available license texts, not unmodified MIT, Apache-2.0, BSD, GPL, or other standard licenses. The exact `SPDX-License-Identifier: LicenseRef-...` at the top of the selected template is the identifier to preserve.

- Keep the selected complete template as the project's `LICENSE` file.
- Preserve its exact `LicenseRef` identifier in package metadata where the ecosystem supports custom identifiers.
- Do not replace it with `MIT`, `Apache-2.0`, `GPL-3.0-only`, or another base identifier merely because that base text appears inside the custom template.
- Do not use the repository's root `LICENSE` (GPL-3.0-only) as a substitute for one of the NA templates. The root license governs this repository's own code and documentation; it is not an NA adoption template.
- If a package registry cannot express a custom license identifier, point to the exact local license file using that ecosystem's documented mechanism and explain the custom terms in the package metadata. Never publish a false standard-license expression to satisfy a validator.

## 2. Scanner results are evidence, not a legal determination

A community report in [upstream Issue #154](https://github.com/the-shop/mitnc/issues/154) describes tests in which several scanners failed to recognize MITNC-1.0 or heuristically returned permissive MIT/Apache matches. The report is a community audit, not a universal benchmark and not an independently verified result for every tool version or every NA template.

The report is nevertheless a useful warning: scanners that match fragments of a preserved upstream license can misclassify a custom license with additional conditions. A green SBOM result is not proof that the full license was read.

For every release and dependency audit:

1. Record the exact file path, file hash, scanner name/version, database version and scan date.
2. Inspect the scanner's raw evidence and matched text, not only its normalized label.
3. Confirm that the custom `LicenseRef` is retained in the package manifest, SBOM and downstream reports.
4. If the scanner reports a permissive base license or gives conflicting results, mark the result for manual review; do not silently downgrade the custom license to the base license.
5. Where possible, add a project-local license rule or submit a neutral recognition rule to the scanner maintainers. Do not change global thresholds or weaken unrelated license rules.
6. Re-run the scan after scanner/database upgrades and retain the before/after evidence.

## 3. SPDX, REUSE and SBOM guidance

- Use the exact `LicenseRef` from the selected template; do not invent a new identifier or reuse the base license's SPDX ID.
- A custom `LicenseRef` is not automatically recognized by every scanner. Follow the selected tool's documented procedure for registering local license texts or custom license references.
- For REUSE-compatible projects, include the complete custom license text in the location and filename required by the installed REUSE version, and ensure file-level SPDX annotations refer to the same custom identifier. Validate with the actual REUSE CLI version used by the project.
- In SPDX or CycloneDX exports, preserve the custom license reference and the exact license file path. Do not collapse it into the upstream base license.
- Record third-party components separately. An NA template does not relicense dependencies whose rights the adopter does not own.

## 4. Compatibility warning

The original license text is preserved by design, but appended restrictions can conflict with rights or permissions in the original text, especially for public-domain dedications, broad patent grants, copyleft distribution and previously granted licenses. See [LEGAL.md](LEGAL.md) and [POLICY-DECISIONS.md](POLICY-DECISIONS.md). Scanner recognition does not cure a legal incompatibility, and scanner failure does not itself decide enforceability.

## 5. Acknowledgement

Thanks to the contributors discussing custom-license detection in [the-shop/mitnc Issue #154](https://github.com/the-shop/mitnc/issues/154), and to the maintainers of SPDX, REUSE, ScanCode Toolkit and other license-compliance tools. This project does not claim that those projects endorse NA templates.


## 6. New naming risk and additional official base families

Upstream PR #214 discusses PNAL-1.0 and the risk that scanner heuristics may match “MIT” in a custom title and misidentify the entire custom text as ordinary MIT. Treat this as a known heuristic risk. The complete file's exact custom LicenseRef remains authoritative; never map a custom LicenseRef to an unmodified base license just because its title or original-text section contains a familiar license name. PNAL is independently authored custom text, not an official base-license source, and is not copied into this catalog.

The official base-family catalog now also includes ISC and zlib from the pinned SPDX License List v3.29.0. Their new standard and strict identifiers are LicenseRef-ISCNA-1.1.465, LicenseRef-ISCNA-Strict-1.1, LicenseRef-ZlibNA-1.1.465 and LicenseRef-ZlibNA-Strict-1.1.


The current editions are NA-1.1.465 / NA-STRICT-1.1.465. A scanner must identify each complete template by its own `LicenseRef-`; it must not normalize the complete custom license to the base SPDX identifier. See the [license-family compatibility matrix](LICENSE-COMPATIBILITY-MATRIX.md).
