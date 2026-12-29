# Installation and Migration Guide

This guide explains how to adopt one all_license_na template. It does not replace the selected license text or legal review.

## 1. Choose one template

Choose the original license family that matches the rights and distribution model of your project. Before adoption, review the [license-family compatibility matrix](LICENSE-COMPATIBILITY-MATRIX.md), especially the high-risk GPL/LGPL/MPL/EPL and CC0/Unlicense boundaries. The 15 standard NA-1.1.467 templates and 15 optional NA-STRICT-1.1.467 alternatives are listed in [README.md](../README.md).

Do not combine multiple template files into one LICENSE. Choose one applicable license for the work or clearly document separately licensed components.

For each original license family, the repository offers two separate complete editions: standard NA-1.1.467 (`*_NA.md`) and optional stricter NA-STRICT-1.1.467 (`*_NA_STRICT.md`). Choose exactly one edition and one base-license family for a given copy. The download and safe-install examples below demonstrate the standard NA-1.1.467 files only. To adopt the strict edition, copy the matching complete `*_NA_STRICT.md` template listed in the [README matrix](../README.md#3-license-matrix) as your `LICENSE`; do not append the standalone addendum a second time.

## 2. Download the selected file

Do not rely on a moving main branch for an auditable adoption. Review the exact source commit, verify the selected complete template and record its full 40-character commit SHA; Section 3 enforces that pin.

The v1.3.0 tag is historical and points to the earlier NA-1.2 generation. Do not use it as a pinned reference for the current NA-1.1.467 templates. The repository VERSION file currently states 1.1.467; this is a project documentation/maintenance version, not proof that a v1.1.467 Git tag or GitHub Release exists.

Do not download directly to `LICENSE` with `curl -o LICENSE`: that can truncate or replace an existing file. Use the fail-safe installer in Section 3 instead. In that installer, select exactly one filename from the [standard matrix](../README.md#3-license-matrix) or the [strict matrix](../README.md#3-license-matrix), and set the matching exact custom `LicenseRef-` shown beside it. The installer refuses existing destinations, pins a reviewed full commit SHA, validates the downloaded file and edition marker, and creates the destination only after validation.


## 3. Safer installation without silently replacing an existing file

For POSIX-compatible shells, this example downloads to a temporary file in the destination directory and uses a hard link to create LICENSE only if it does not already exist:

~~~bash
set -eu

REVISION="<reviewed-40-character-commit-sha>"  # Pin the exact commit you reviewed
case "$REVISION" in
  *[!0-9a-f]*|'') echo "REVISION must be a full lowercase hexadecimal commit SHA." >&2; exit 1 ;;
esac
if [ "${#REVISION}" -ne 40 ]; then
  echo "REVISION must contain exactly 40 hexadecimal characters." >&2
  exit 1
fi

BASE="https://raw.githubusercontent.com/48ytw4q7zg-sudo/all_license_na/$REVISION/licenses"
# Choose exactly one pair. Standard edition:
FILE="MIT_NA.md"
EXPECTED_LICENSE_REF="LicenseRef-MITNA-1.1.467"

# Or choose the stricter edition instead (do not stack both):
# FILE="MIT_NA_STRICT.md"
# EXPECTED_LICENSE_REF="LicenseRef-MITNA-Strict-1.1.467"
case "$FILE" in
  ""|*/*|*\\*|*..*)
    echo "FILE must be a plain template filename, not a path." >&2
    exit 1
    ;;
  *_NA.md|*_NA_STRICT.md) ;;
  *)
    echo "FILE must name one complete NA template." >&2
    exit 1
    ;;
esac

DEST="LICENSE"        # Or LICENSE.md

if [ -e "$DEST" ] || [ -L "$DEST" ]; then
  echo "Refusing to overwrite existing $DEST" >&2
  exit 1
fi

TMP="$(mktemp "./.license-download.XXXXXX")"
trap 'rm -f "$TMP"' EXIT

curl -fsSL "$BASE/$FILE" -o "$TMP"
python3 - "$TMP" "$EXPECTED_LICENSE_REF" <<'PY'
from pathlib import Path
import re
import sys

path = Path(sys.argv[1])
expected = sys.argv[2]
if not expected.startswith("LicenseRef-") or any(ch.isspace() for ch in expected):
    raise SystemExit("Expected LicenseRef must be a non-empty custom identifier.")
raw = path.read_bytes()
if raw.startswith(b"\xef\xbb\xbf") or b"\r" in raw:
    raise SystemExit("Downloaded template has an unexpected BOM or CRLF line endings.")
try:
    text = raw.decode("utf-8")
except UnicodeDecodeError as exc:
    raise SystemExit(f"Downloaded template is not valid UTF-8: {exc}")

identifiers = re.findall(
    r"^SPDX-License-Identifier:\s*(\S+)\s*$", text, flags=re.MULTILINE
)
if identifiers != [expected]:
    raise SystemExit(
        f"Expected exactly one SPDX identifier {expected!r}; found {identifiers!r}."
    )
edition_marker = (
    "NA-STRICT-1.1.467 Addendum"
    if expected.endswith("Strict-1.1.467")
    else "NA-1.1.467 Addendum"
)
for marker in ("Author of this NA edition: Qxw", edition_marker):
    if marker not in text:
        raise SystemExit(f"Downloaded file is missing required marker: {marker}")
PY
chmod 644 "$TMP"

if ln "$TMP" "$DEST"; then
  rm -f "$TMP"
  trap - EXIT
  echo "Installed $FILE as $DEST"
else
  echo "Could not create $DEST; it may already exist or hard links may be unavailable." >&2
  exit 1
fi
~~~

If hard links are unavailable in your environment, download to a separate temporary path, verify it, check that the destination does not exist, and move it into place using the non-overwrite behavior supported by your operating system.

PowerShell example:

~~~powershell
$REVISION = "<reviewed-40-character-commit-sha>"
if ($REVISION -notmatch '^[0-9a-f]{40}$') {
    throw "REVISION must be a full 40-character lowercase hexadecimal commit SHA."
}
$Base = "https://raw.githubusercontent.com/48ytw4q7zg-sudo/all_license_na/$REVISION/licenses"
$File = "MIT_NA.md"
$ExpectedLicenseRef = "LicenseRef-MITNA-1.1.467"
# For the strict edition, change BOTH values:
# $File = "MIT_NA_STRICT.md"
# $ExpectedLicenseRef = "LicenseRef-MITNA-Strict-1.1.467"
$Destination = "LICENSE"

if ($File -notmatch '^[A-Za-z0-9.-]+_NA(_STRICT)?\.md$') {
    throw "File must be a plain complete-template filename, not a path."
}
if ($ExpectedLicenseRef -notmatch '^LicenseRef-[A-Za-z0-9.-]+$') {
    throw "ExpectedLicenseRef must be a custom LicenseRef identifier."
}
if (Test-Path -LiteralPath $Destination) {
    throw "Refusing to overwrite existing $Destination"
}

$Temporary = Join-Path $PWD (".license-download-" + [guid]::NewGuid().ToString("N") + ".tmp")
try {
    Invoke-WebRequest -Uri "$Base/$File" -OutFile $Temporary
    $Bytes = [System.IO.File]::ReadAllBytes($Temporary)
    if ($Bytes.Length -ge 3 -and $Bytes[0] -eq 0xEF -and $Bytes[1] -eq 0xBB -and $Bytes[2] -eq 0xBF) {
        throw "Downloaded template has an unexpected UTF-8 BOM."
    }
    if ([Array]::IndexOf($Bytes, [byte]13) -ge 0) {
        throw "Downloaded template has unexpected CR line endings."
    }
    $StrictUtf8 = [System.Text.UTF8Encoding]::new($false, $true)
    $TemplateText = $StrictUtf8.GetString($Bytes)
    $Ids = [regex]::Matches($TemplateText, '(?m)^SPDX-License-Identifier:\s*(\S+)\s*$')
    if ($Ids.Count -ne 1 -or $Ids[0].Groups[1].Value -ne $ExpectedLicenseRef) {
        throw "Downloaded file does not contain the expected single SPDX LicenseRef."
    }
    $ExpectedAddendum = if ($ExpectedLicenseRef -match 'Strict-1\.1\.467$') { "NA-STRICT-1.1.467 Addendum" } else { "NA-1.1.467 Addendum" }
    if ($TemplateText -notlike "*Author of this NA edition: Qxw*" -or $TemplateText -notlike "*$ExpectedAddendum*") {
        throw "Downloaded file is missing the expected NA edition markers."
    }
    if (Test-Path -LiteralPath $Destination) {
        throw "Destination appeared during download; refusing to overwrite."
    }
    Move-Item -LiteralPath $Temporary -Destination $Destination -NoClobber
}
finally {
    if (Test-Path -LiteralPath $Temporary) {
        Remove-Item -LiteralPath $Temporary
    }
}
~~~

## 4. Replace copyright placeholders

Replace placeholders only where the original license text requires them.

- MIT, BSD-2-Clause and BSD-3-Clause: replace the applicable year and copyright-holder placeholders.
- Apache-2.0: replace the appendix placeholders for the year and copyright owner.
- ISC: replace the `<year>` and `<owner>` placeholders in the original license section.
- zlib: the pinned official text has no copyright placeholder; preserve it exactly as published.
- GPL, AGPL, LGPL, EPL, MPL, BSL, CC0 and Unlicense: follow the specific file's instructions; if no placeholder is present, add your own copyright notice only where you have the rights to do so.

For UTF-8-safe editing with Python:

~~~python
from pathlib import Path

path = Path("LICENSE")
text = path.read_text(encoding="utf-8")

replacements = {
    "<year>": "2026",
    "<owner>": "YOUR NAME OR ORGANIZATION",
    "<copyright holders>": "YOUR NAME OR ORGANIZATION",
    "[yyyy]": "2026",
    "[name of copyright owner]": "YOUR NAME OR ORGANIZATION",
}
changed = False
for placeholder, replacement in replacements.items():
    if placeholder in text:
        text = text.replace(placeholder, replacement)
        changed = True

if not changed:
    print("No recognized placeholder was found; no replacement was necessary.")

path.write_text(text, encoding="utf-8")
~~~

Placeholder names differ by license. Inspect the selected file before using a replacement script; do not assume every template contains the same tokens.

## 5. Preserve the complete license and provenance

### Replace the project's LICENSE only after rights review

Adopting a template is an explicit license-selection and replacement decision, not an instruction to append the NA addendum to an existing LICENSE. After confirming that you own or are authorized to license the relevant rights, select exactly one complete template and use that complete file as the license for the covered work. Make a dated backup of the previous project LICENSE and record the migration decision before replacing it. The repository's safe installer intentionally refuses to overwrite an existing LICENSE; move the old file to your backup location first, then install the reviewed template. Do not delete or overwrite third-party, vendored, forked or separately licensed component notices and LICENSE files. For multi-author or mixed-license projects, obtain the necessary contributor permissions and preserve each component's original licensing boundary; do not assume repository ownership grants all rights.

Do not remove or rewrite:

- the complete original license text;
- the complete addendum for the selected edition (NA-1.1.467 or NA-STRICT-1.1.467);
- the exact custom LicenseRef identifier printed in that complete template;
- the LLM PROCESSING NOTICE;
- author and upstream attribution;
- provenance and flow-down notices.

If you use the legacy CS-1.0 variant, preserve its entire separate text and notice. Do not append the legacy NA-CS-1.0 addendum to a current NA-1.1.467 base template.

Use the template only for work whose rights you own or are authorized to license. Do not remove or replace notices attached to third-party dependencies.

## 6. Package metadata

These templates are custom licenses. Do not put a standard SPDX identifier such as MIT or GPL-3.0-only into metadata as though the complete custom template were that standard license. The examples in this section show the standard MIT NA-1.1.467 identifier. For NA-STRICT-1.1.467, use the exact `LicenseRef-...Strict-1.1.467` printed at the top of the selected strict template; do not reuse the NA-1.1.467 identifier.

### npm / Node.js / TypeScript — package.json

~~~json
{
  "license": "SEE LICENSE IN LICENSE"
}
~~~

### Rust — Cargo.toml

~~~toml
license-file = "LICENSE"
~~~

Remove the license field if you use license-file; Cargo treats these as mutually exclusive.

### Python — pyproject.toml (PEP 639)

~~~toml
license = "LicenseRef-MITNA-1.1.467"
license-files = ["LICENSE"]
~~~

Replace the identifier with the selected template's exact LicenseRef value.

### Maven — pom.xml

~~~xml
<licenses>
  <license>
    <name>MITNA-1.1.467</name>
    <url>https://github.com/48ytw4q7zg-sudo/all_license_na/blob/main/licenses/MIT_NA.md</url>
  </license>
</licenses>
~~~

Replace the name and URL for the template you selected.

### Hugging Face Hub — model cards

Hugging Face model cards support custom license metadata. Use `other` for a custom license, then provide the complete custom name and a link to the license file:

~~~yaml
---
license: other
license_name: LicenseRef-MITNA-1.1.467
license_link: LICENSE
---
~~~

Replace `LicenseRef-MITNA-1.1.467` with the exact identifier and name of the selected template, and make sure `LICENSE` in that Hub repository contains the complete selected custom license. Do not label the full NA template as plain `mit`, `apache-2.0`, or another upstream SPDX license: the custom NA terms are part of the complete license. See the [Hugging Face model-card license metadata guide](https://huggingface.co/docs/hub/en/model-cards#specifying-a-license).

### Go and other ecosystems

Keep the complete LICENSE file in the source distribution and state the full custom license name and LicenseRef identifier in the project's documentation. Follow the ecosystem's current metadata conventions.

## 7. Optional badge

Example for MITNA-1.1.467:

~~~markdown
[![License: MITNA-1.1.467](https://img.shields.io/badge/License-MITNA--1.1.467-red.svg)](https://github.com/48ytw4q7zg-sudo/all_license_na/blob/main/licenses/MIT_NA.md)
~~~

A badge is a navigation aid, not a substitute for the actual license file or accurate package metadata.

## 8. Review before release

Before publishing:

1. Verify that the selected base template matches the intended licensing model.
2. Read the full original text and NA addendum.
3. Check that you own or can license every covered right.
4. Check package metadata, notices and third-party dependencies.
5. Record the reviewed commit SHA used to obtain the file.
6. Have qualified counsel review important or commercial deployments.

For optional self-hosted TDM notices and other technical practices, see [ADOPTION.md](ADOPTION.md). For scope and compatibility boundaries, see [LEGAL.md](LEGAL.md).
) { "NA-STRICT-1.1.467 Addendum" } else { "NA-1.1.467 Addendum" }
    if ($TemplateText -notlike "*Author of this NA edition: Qxw*" -or $TemplateText -notlike "*$ExpectedAddendum*") {
        throw "Downloaded file is missing the expected NA edition markers."
    }
    if (Test-Path -LiteralPath $Destination) {
        throw "Destination appeared during download; refusing to overwrite."
    }
    Move-Item -LiteralPath $Temporary -Destination $Destination -NoClobber
}
finally {
    if (Test-Path -LiteralPath $Temporary) {
        Remove-Item -LiteralPath $Temporary
    }
}
~~~

## 4. Replace copyright placeholders

Replace placeholders only where the original license text requires them.

- MIT, BSD-2-Clause and BSD-3-Clause: replace the applicable year and copyright-holder placeholders.
- Apache-2.0: replace the appendix placeholders for the year and copyright owner.
- GPL, AGPL, LGPL, EPL, MPL, BSL, CC0 and Unlicense: follow the specific file's instructions; if no placeholder is present, add your own copyright notice only where you have the rights to do so.

For UTF-8-safe editing with Python:

~~~python
from pathlib import Path

path = Path("LICENSE")
text = path.read_text(encoding="utf-8")

replacements = {
    "<year>": "2026",
    "<owner>": "YOUR NAME OR ORGANIZATION",
    "<copyright holders>": "YOUR NAME OR ORGANIZATION",
    "[yyyy]": "2026",
    "[name of copyright owner]": "YOUR NAME OR ORGANIZATION",
}
changed = False
for placeholder, replacement in replacements.items():
    if placeholder in text:
        text = text.replace(placeholder, replacement)
        changed = True

if not changed:
    print("No recognized placeholder was found; no replacement was necessary.")

path.write_text(text, encoding="utf-8")
~~~

Placeholder names differ by license. Inspect the selected file before using a replacement script; do not assume every template contains the same tokens.

## 5. Preserve the complete license and provenance

Do not remove or rewrite:

- the complete original license text;
- the complete addendum for the selected edition (NA-1.1.467 or NA-STRICT-1.1.467);
- the exact custom LicenseRef identifier printed in that complete template;
- the LLM PROCESSING NOTICE;
- author and upstream attribution;
- provenance and flow-down notices.

If you use the legacy CS-1.0 variant, preserve its entire separate text and notice. Do not append the legacy NA-CS-1.0 addendum to a current NA-1.1.467 base template.

Use the template only for work whose rights you own or are authorized to license. Do not remove or replace notices attached to third-party dependencies.

## 6. Package metadata

These templates are custom licenses. Do not put a standard SPDX identifier such as MIT or GPL-3.0-only into metadata as though the complete custom template were that standard license. The examples in this section show the standard MIT NA-1.1.467 identifier. For NA-STRICT-1.1.467, use the exact `LicenseRef-...Strict-1.1.467` printed at the top of the selected strict template; do not reuse the NA-1.1.467 identifier.

### npm / Node.js / TypeScript — package.json

~~~json
{
  "license": "SEE LICENSE IN LICENSE"
}
~~~

### Rust — Cargo.toml

~~~toml
license-file = "LICENSE"
~~~

Remove the license field if you use license-file; Cargo treats these as mutually exclusive.

### Python — pyproject.toml (PEP 639)

~~~toml
license = "LicenseRef-MITNA-1.1.467"
license-files = ["LICENSE"]
~~~

Replace the identifier with the selected template's exact LicenseRef value.

### Maven — pom.xml

~~~xml
<licenses>
  <license>
    <name>MITNA-1.1.467</name>
    <url>https://github.com/48ytw4q7zg-sudo/all_license_na/blob/main/licenses/MIT_NA.md</url>
  </license>
</licenses>
~~~

Replace the name and URL for the template you selected.

### Hugging Face Hub — model cards

Hugging Face model cards support custom license metadata. Use `other` for a custom license, then provide the complete custom name and a link to the license file:

~~~yaml
---
license: other
license_name: LicenseRef-MITNA-1.1.467
license_link: LICENSE
---
~~~

Replace `LicenseRef-MITNA-1.1.467` with the exact identifier and name of the selected template, and make sure `LICENSE` in that Hub repository contains the complete selected custom license. Do not label the full NA template as plain `mit`, `apache-2.0`, or another upstream SPDX license: the custom NA terms are part of the complete license. See the [Hugging Face model-card license metadata guide](https://huggingface.co/docs/hub/en/model-cards#specifying-a-license).

### Go and other ecosystems

Keep the complete LICENSE file in the source distribution and state the full custom license name and LicenseRef identifier in the project's documentation. Follow the ecosystem's current metadata conventions.

## 7. Optional badge

Example for MITNA-1.1.467:

~~~markdown
[![License: MITNA-1.1.467](https://img.shields.io/badge/License-MITNA--1.1.467-red.svg)](https://github.com/48ytw4q7zg-sudo/all_license_na/blob/main/licenses/MIT_NA.md)
~~~

A badge is a navigation aid, not a substitute for the actual license file or accurate package metadata.

## 8. Review before release

Before publishing:

1. Verify that the selected base template matches the intended licensing model.
2. Read the full original text and NA addendum.
3. Check that you own or can license every covered right.
4. Check package metadata, notices and third-party dependencies.
5. Record the reviewed commit SHA used to obtain the file.
6. Have qualified counsel review important or commercial deployments.

For optional self-hosted TDM notices and other technical practices, see [ADOPTION.md](ADOPTION.md). For scope and compatibility boundaries, see [LEGAL.md](LEGAL.md).
) {
        throw "File must be a plain complete-template filename, not a path."
    }
    $Bytes = [System.IO.File]::ReadAllBytes($Temporary)
    if ($Bytes.Length -ge 3 -and $Bytes[0] -eq 0xEF -and $Bytes[1] -eq 0xBB -and $Bytes[2] -eq 0xBF) {
        throw "Downloaded template has an unexpected UTF-8 BOM."
    }
    $RawAscii = [System.Text.Encoding]::ASCII.GetString($Bytes)
    if ($RawAscii.Contains("`r")) {
        throw "Downloaded template has unexpected CR line endings."
    }
    $StrictUtf8 = New-Object System.Text.UTF8Encoding($false, $true)
    $TemplateText = $StrictUtf8.GetString($Bytes)
    $Ids = [regex]::Matches($TemplateText, '(?m)^SPDX-License-Identifier:\s*(\S+)\s*$')
    if ($Ids.Count -ne 1 -or $Ids[0].Groups[1].Value -ne $ExpectedLicenseRef) {
        throw "Downloaded file does not contain the expected single SPDX LicenseRef."
    }
    $ExpectedAddendum = if ($ExpectedLicenseRef -match 'Strict-1\.0    if (Test-Path -LiteralPath $Destination) {
        throw "Destination appeared during download; refusing to overwrite."
    }
    Move-Item -LiteralPath $Temporary -Destination $Destination -NoClobber
}
finally {
    if (Test-Path -LiteralPath $Temporary) {
        Remove-Item -LiteralPath $Temporary
    }
}
~~~

## 4. Replace copyright placeholders

Replace placeholders only where the original license text requires them.

- MIT, BSD-2-Clause and BSD-3-Clause: replace the applicable year and copyright-holder placeholders.
- Apache-2.0: replace the appendix placeholders for the year and copyright owner.
- GPL, AGPL, LGPL, EPL, MPL, BSL, CC0 and Unlicense: follow the specific file's instructions; if no placeholder is present, add your own copyright notice only where you have the rights to do so.

For UTF-8-safe editing with Python:

~~~python
from pathlib import Path

path = Path("LICENSE")
text = path.read_text(encoding="utf-8")

replacements = {
    "<year>": "2026",
    "<owner>": "YOUR NAME OR ORGANIZATION",
    "<copyright holders>": "YOUR NAME OR ORGANIZATION",
    "[yyyy]": "2026",
    "[name of copyright owner]": "YOUR NAME OR ORGANIZATION",
}
changed = False
for placeholder, replacement in replacements.items():
    if placeholder in text:
        text = text.replace(placeholder, replacement)
        changed = True

if not changed:
    print("No recognized placeholder was found; no replacement was necessary.")

path.write_text(text, encoding="utf-8")
~~~

Placeholder names differ by license. Inspect the selected file before using a replacement script; do not assume every template contains the same tokens.

## 5. Preserve the complete license and provenance

Do not remove or rewrite:

- the complete original license text;
- the complete addendum for the selected edition (NA-1.1.467 or NA-STRICT-1.1.467);
- the exact custom LicenseRef identifier printed in that complete template;
- the LLM PROCESSING NOTICE;
- author and upstream attribution;
- provenance and flow-down notices.

If you use the legacy CS-1.0 variant, preserve its entire separate text and notice. Do not append the legacy NA-CS-1.0 addendum to a current NA-1.1.467 base template.

Use the template only for work whose rights you own or are authorized to license. Do not remove or replace notices attached to third-party dependencies.

## 6. Package metadata

These templates are custom licenses. Do not put a standard SPDX identifier such as MIT or GPL-3.0-only into metadata as though the complete custom template were that standard license. The examples in this section show the standard MIT NA-1.1.467 identifier. For NA-STRICT-1.1.467, use the exact `LicenseRef-...Strict-1.1.467` printed at the top of the selected strict template; do not reuse the NA-1.1.467 identifier.

### npm / Node.js / TypeScript — package.json

~~~json
{
  "license": "SEE LICENSE IN LICENSE"
}
~~~

### Rust — Cargo.toml

~~~toml
license-file = "LICENSE"
~~~

Remove the license field if you use license-file; Cargo treats these as mutually exclusive.

### Python — pyproject.toml (PEP 639)

~~~toml
license = "LicenseRef-MITNA-1.1.467"
license-files = ["LICENSE"]
~~~

Replace the identifier with the selected template's exact LicenseRef value.

### Maven — pom.xml

~~~xml
<licenses>
  <license>
    <name>MITNA-1.1.467</name>
    <url>https://github.com/48ytw4q7zg-sudo/all_license_na/blob/main/licenses/MIT_NA.md</url>
  </license>
</licenses>
~~~

Replace the name and URL for the template you selected.

### Hugging Face Hub — model cards

Hugging Face model cards support custom license metadata. Use `other` for a custom license, then provide the complete custom name and a link to the license file:

~~~yaml
---
license: other
license_name: LicenseRef-MITNA-1.1.467
license_link: LICENSE
---
~~~

Replace `LicenseRef-MITNA-1.1.467` with the exact identifier and name of the selected template, and make sure `LICENSE` in that Hub repository contains the complete selected custom license. Do not label the full NA template as plain `mit`, `apache-2.0`, or another upstream SPDX license: the custom NA terms are part of the complete license. See the [Hugging Face model-card license metadata guide](https://huggingface.co/docs/hub/en/model-cards#specifying-a-license).

### Go and other ecosystems

Keep the complete LICENSE file in the source distribution and state the full custom license name and LicenseRef identifier in the project's documentation. Follow the ecosystem's current metadata conventions.

## 7. Optional badge

Example for MITNA-1.1.467:

~~~markdown
[![License: MITNA-1.1.467](https://img.shields.io/badge/License-MITNA--1.1.467-red.svg)](https://github.com/48ytw4q7zg-sudo/all_license_na/blob/main/licenses/MIT_NA.md)
~~~

A badge is a navigation aid, not a substitute for the actual license file or accurate package metadata.

## 8. Review before release

Before publishing:

1. Verify that the selected base template matches the intended licensing model.
2. Read the full original text and NA addendum.
3. Check that you own or can license every covered right.
4. Check package metadata, notices and third-party dependencies.
5. Record the reviewed commit SHA used to obtain the file.
6. Have qualified counsel review important or commercial deployments.

For optional self-hosted TDM notices and other technical practices, see [ADOPTION.md](ADOPTION.md). For scope and compatibility boundaries, see [LEGAL.md](LEGAL.md).
) { "NA-STRICT-1.1.467 Addendum" } else { "NA-1.1.467 Addendum" }
    if ($TemplateText -notlike "*Author of this NA edition: Qxw*" -or $TemplateText -notlike "*$ExpectedAddendum*") {
        throw "Downloaded file is missing the expected NA edition markers."
    }
    if (Test-Path -LiteralPath $Destination) {
        throw "Destination appeared during download; refusing to overwrite."
    }
    Move-Item -LiteralPath $Temporary -Destination $Destination -NoClobber
}
finally {
    if (Test-Path -LiteralPath $Temporary) {
        Remove-Item -LiteralPath $Temporary
    }
}
~~~

## 4. Replace copyright placeholders

Replace placeholders only where the original license text requires them.

- MIT, BSD-2-Clause and BSD-3-Clause: replace the applicable year and copyright-holder placeholders.
- Apache-2.0: replace the appendix placeholders for the year and copyright owner.
- GPL, AGPL, LGPL, EPL, MPL, BSL, CC0 and Unlicense: follow the specific file's instructions; if no placeholder is present, add your own copyright notice only where you have the rights to do so.

For UTF-8-safe editing with Python:

~~~python
from pathlib import Path

path = Path("LICENSE")
text = path.read_text(encoding="utf-8")

replacements = {
    "<year>": "2026",
    "<owner>": "YOUR NAME OR ORGANIZATION",
    "<copyright holders>": "YOUR NAME OR ORGANIZATION",
    "[yyyy]": "2026",
    "[name of copyright owner]": "YOUR NAME OR ORGANIZATION",
}
changed = False
for placeholder, replacement in replacements.items():
    if placeholder in text:
        text = text.replace(placeholder, replacement)
        changed = True

if not changed:
    print("No recognized placeholder was found; no replacement was necessary.")

path.write_text(text, encoding="utf-8")
~~~

Placeholder names differ by license. Inspect the selected file before using a replacement script; do not assume every template contains the same tokens.

## 5. Preserve the complete license and provenance

Do not remove or rewrite:

- the complete original license text;
- the complete addendum for the selected edition (NA-1.1.467 or NA-STRICT-1.1.467);
- the exact custom LicenseRef identifier printed in that complete template;
- the LLM PROCESSING NOTICE;
- author and upstream attribution;
- provenance and flow-down notices.

If you use the legacy CS-1.0 variant, preserve its entire separate text and notice. Do not append the legacy NA-CS-1.0 addendum to a current NA-1.1.467 base template.

Use the template only for work whose rights you own or are authorized to license. Do not remove or replace notices attached to third-party dependencies.

## 6. Package metadata

These templates are custom licenses. Do not put a standard SPDX identifier such as MIT or GPL-3.0-only into metadata as though the complete custom template were that standard license. The examples in this section show the standard MIT NA-1.1.467 identifier. For NA-STRICT-1.1.467, use the exact `LicenseRef-...Strict-1.1.467` printed at the top of the selected strict template; do not reuse the NA-1.1.467 identifier.

### npm / Node.js / TypeScript — package.json

~~~json
{
  "license": "SEE LICENSE IN LICENSE"
}
~~~

### Rust — Cargo.toml

~~~toml
license-file = "LICENSE"
~~~

Remove the license field if you use license-file; Cargo treats these as mutually exclusive.

### Python — pyproject.toml (PEP 639)

~~~toml
license = "LicenseRef-MITNA-1.1.467"
license-files = ["LICENSE"]
~~~

Replace the identifier with the selected template's exact LicenseRef value.

### Maven — pom.xml

~~~xml
<licenses>
  <license>
    <name>MITNA-1.1.467</name>
    <url>https://github.com/48ytw4q7zg-sudo/all_license_na/blob/main/licenses/MIT_NA.md</url>
  </license>
</licenses>
~~~

Replace the name and URL for the template you selected.

### Hugging Face Hub — model cards

Hugging Face model cards support custom license metadata. Use `other` for a custom license, then provide the complete custom name and a link to the license file:

~~~yaml
---
license: other
license_name: LicenseRef-MITNA-1.1.467
license_link: LICENSE
---
~~~

Replace `LicenseRef-MITNA-1.1.467` with the exact identifier and name of the selected template, and make sure `LICENSE` in that Hub repository contains the complete selected custom license. Do not label the full NA template as plain `mit`, `apache-2.0`, or another upstream SPDX license: the custom NA terms are part of the complete license. See the [Hugging Face model-card license metadata guide](https://huggingface.co/docs/hub/en/model-cards#specifying-a-license).

### Go and other ecosystems

Keep the complete LICENSE file in the source distribution and state the full custom license name and LicenseRef identifier in the project's documentation. Follow the ecosystem's current metadata conventions.

## 7. Optional badge

Example for MITNA-1.1.467:

~~~markdown
[![License: MITNA-1.1.467](https://img.shields.io/badge/License-MITNA--1.1.467-red.svg)](https://github.com/48ytw4q7zg-sudo/all_license_na/blob/main/licenses/MIT_NA.md)
~~~

A badge is a navigation aid, not a substitute for the actual license file or accurate package metadata.

## 8. Review before release

Before publishing:

1. Verify that the selected base template matches the intended licensing model.
2. Read the full original text and NA addendum.
3. Check that you own or can license every covered right.
4. Check package metadata, notices and third-party dependencies.
5. Record the reviewed commit SHA used to obtain the file.
6. Have qualified counsel review important or commercial deployments.

For optional self-hosted TDM notices and other technical practices, see [ADOPTION.md](ADOPTION.md). For scope and compatibility boundaries, see [LEGAL.md](LEGAL.md).


## 9. Optional Anthropic investment-network addenda

The existing 30 complete base templates remain unchanged. Rights Holders may optionally append one Anthropic-network extension to its matching base edition:

- [NA-ANTHROPIC-NETWORK-1.1.467](../licenses/NA-ANTHROPIC-NETWORK-1.1.467-ADDENDUM.md) must be appended to one complete NA-1.1.467 template.
- [NA-ANTHROPIC-NETWORK-STRICT-1.1.467](../licenses/NA-ANTHROPIC-NETWORK-STRICT-1.1.467-ADDENDUM.md) must be appended to one complete NA-STRICT-1.1.467 template.

The modules target Anthropic, its direct/indirect investors, those investors' other portfolio companies, and defined current/former personnel. There is no minimum investment percentage or general passive-fund exception. They do not prohibit unrelated AI providers merely because they are closed-weight.

Adoption procedure:

1. Download and review one complete compatible base template at a pinned commit SHA.
2. Download the full matching Anthropic Network Addendum from the same reviewed commit. Append it after the entire base template; do not edit the official Original License text or existing canonical NA addendum.
3. Replace the base template's single SPDX-License-Identifier value with a distinct composite LicenseRef. For example: LicenseRef-MITNA-1.1.467-ANTHROPIC-NETWORK-1.1.467 or LicenseRef-MITNA-Strict-1.1.467-ANTHROPIC-NETWORK-STRICT-1.1.467. Use the same identifier in package metadata and notices.
4. Retain all copyright notices, third-party license notices, provenance and flow-down information. Apply the combined terms only to rights you own or are authorized to license.
5. Review the no-minimum investment test carefully: a small interest in a public portfolio company can cause it to be included. Check contributor authority, copyleft additional-restriction rules, CC0/Unlicense conflicts, and downstream terms. Obtain qualified jurisdiction-specific legal review.

Do not stack both network modules. The standard module supplements NA-1.1.467; the strict module supplements NA-STRICT-1.1.467. Neither is a stand-alone license or a ban on all closed AI. Read the [scope and investment-network guide](AI-SCOPE-AND-RECIPROCITY.md) before adoption.


## 12. Replacing an existing project LICENSE safely

The repository offers complete files that adopters may copy into their own projects; it does not remotely change the adopter's repository. Before replacing an existing `LICENSE`, preserve a version-controlled copy and inspect its history, current notices, contributors, vendored code, dependencies and separately licensed directories. Confirm that the adopting Rights Holder owns or is authorized to license every affected right. Do not mass-relicense third-party dependencies, contributor material, generated artifacts or mixed-license repositories merely because you administer the repository.

Choose exactly one complete template from `licenses/` (standard or strict, one base family). Copy it to a new temporary filename such as `LICENSE.new`, inspect the entire diff, and only then replace the project `LICENSE` in a separate reviewed commit. Never download directly over an existing file; use the pinned, no-clobber installer above or another atomic workflow that refuses an existing destination. Change only the copyright-holder placeholders that the original license actually requires and the custom metadata fields expressly intended for adopters. Do not edit the official/original license section or the shared addendum. Preserve third-party copyright notices and license files. Update package metadata, SBOMs and documentation with the full custom `LicenseRef-` from the chosen template; do not identify the combined text only by the upstream SPDX ID.