# SPDX baseline and offline verification

The license validator is intentionally offline. A normal validation run must not contact SPDX, GitHub, a package registry, or any other network endpoint.

## Pinned source

The baseline files in licenses/spdx/v3.29.0/ are copied verbatim from the SPDX License List Data repository tag v3.29.0:

- Source: https://github.com/spdx/license-list-data/tree/v3.29.0/text
- Manifest: licenses/spdx/v3.29.0/SHA256SUMS.json
- The manifest lists the exact UTF-8 SHA-256 digest for every SPDX text file used by the current template matrix and root GPL-3.0-only license.
- .github/scripts/validate.py pins the SHA-256 of the manifest itself. A changed manifest therefore requires an explicit validator change and code review.

## Validation behavior

A missing manifest, changed manifest, missing identifier, unexpected filename, missing file, invalid UTF-8, BOM, CRLF, malformed digest, or text digest mismatch is a hard validation failure. The validator does not warn-and-skip an official text comparison.

The baseline is comparison data, not a source of new license terms. The validator checks the upstream section in each project template; it does not silently rewrite any license or addendum.

## Updating the baseline

1. Choose and review a specific SPDX License List Data release tag.
2. Fetch only the required text/<SPDX-ID>.txt files from that immutable tag.
3. Review every upstream text diff against the currently pinned baseline.
4. Regenerate the manifest from the exact UTF-8 bytes, then update the manifest digest pinned in the validator.
5. Add or update negative fixtures for missing, truncated, altered, malformed, or wrong-version baseline data.
6. Run python3 -m unittest discover -s tests -v and python3 .github/scripts/validate.py offline.
7. Record the source tag and reason for the update in the pull request.

Never fetch floating main or master content during normal validation.
