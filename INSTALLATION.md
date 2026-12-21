# Installation and Migration Guide

This guide explains how to adopt one all_license_na template. It does not replace the selected license text or legal review.

## 1. Choose one template

Choose the original license family that matches the rights and distribution model of your project. The 13 standard NA-1.3 templates and 13 optional NA-STRICT-1.0 alternatives are listed in [README.md](README.md).

Do not combine multiple template files into one LICENSE. Choose one applicable license for the work or clearly document separately licensed components.

For each original license family, the repository offers two separate complete editions: standard NA-1.3 (`*_NA.md`) and optional stricter NA-STRICT-1.0 (`*_NA_STRICT.md`). Choose exactly one edition and one base-license family for a given copy. The download and safe-install examples below demonstrate the standard NA-1.3 files only. To adopt the strict edition, copy the matching complete `*_NA_STRICT.md` template listed in the [README matrix](README.md#3-license-matrix) as your `LICENSE`; do not append the standalone addendum a second time.

## 2. Download the selected file

The examples below use the current main branch. main is mutable. For a reproducible adoption, review the relevant commit and replace main with its full commit SHA.

The v1.3.0 tag is historical and points to the earlier NA-1.2 generation. Do not use it as a pinned reference for the current NA-1.3 templates. The repository VERSION file currently states 1.3.1; do not treat that version string as proof that a v1.3.1 Git tag exists.

Set the base URL once:

~~~bash
BASE="https://raw.githubusercontent.com/48ytw4q7zg-sudo/all_license_na/main"
~~~

Choose exactly one file:

~~~bash
# Apache License 2.0
curl -fsSL "$BASE/Apache-2.0_NA.md" -o LICENSE

# GNU General Public License v3.0
curl -fsSL "$BASE/GPL-3.0_NA.md" -o LICENSE

# MIT License
curl -fsSL "$BASE/MIT_NA.md" -o LICENSE

# BSD 2-Clause
curl -fsSL "$BASE/BSD-2-Clause_NA.md" -o LICENSE

# BSD 3-Clause
curl -fsSL "$BASE/BSD-3-Clause_NA.md" -o LICENSE

# Boost Software License 1.0
curl -fsSL "$BASE/BSL-1.0_NA.md" -o LICENSE

# Creative Commons Zero 1.0
curl -fsSL "$BASE/CC0-1.0_NA.md" -o LICENSE

# Eclipse Public License 2.0
curl -fsSL "$BASE/EPL-2.0_NA.md" -o LICENSE

# GNU Affero General Public License v3.0
curl -fsSL "$BASE/AGPL-3.0_NA.md" -o LICENSE

# GNU General Public License v2.0
curl -fsSL "$BASE/GPL-2.0_NA.md" -o LICENSE

# GNU Lesser General Public License v2.1
curl -fsSL "$BASE/LGPL-2.1_NA.md" -o LICENSE

# Mozilla Public License 2.0
curl -fsSL "$BASE/MPL-2.0_NA.md" -o LICENSE

# The Unlicense
curl -fsSL "$BASE/Unlicense_NA.md" -o LICENSE
~~~

The commands above are alternatives. Running them all in sequence would overwrite LICENSE repeatedly.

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

BASE="https://raw.githubusercontent.com/48ytw4q7zg-sudo/all_license_na/$REVISION"
FILE="MIT_NA.md"       # Change to exactly one selected template
EXPECTED_LICENSE_REF="LicenseRef-MITNA-1.3"  # Match the selected file's exact identifier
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
raw = path.read_bytes()
if raw.startswith(b"\xef\xbb\xbf") or b"\r\n" in raw:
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
for marker in ("Author of this NA edition: Qxw", "NA-1.3 Addendum"):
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
REVISION="<reviewed-40-character-commit-sha>"
if ($REVISION -notmatch '^[0-9a-f]{40}$') {
    throw "REVISION must be a full 40-character lowercase hexadecimal commit SHA."
}
$Base = "https://raw.githubusercontent.com/48ytw4q7zg-sudo/all_license_na/$REVISION"
$File = "MIT_NA.md"
$ExpectedLicenseRef = "LicenseRef-MITNA-1.3"
$Destination = "LICENSE"

if (Test-Path -LiteralPath $Destination) {
    throw "Refusing to overwrite existing $Destination"
}

$Temporary = Join-Path $PWD (".license-download-" + [guid]::NewGuid().ToString("N") + ".tmp")
try {
    Invoke-WebRequest -Uri "$Base/$File" -OutFile $Temporary
    $TemplateText = [System.IO.File]::ReadAllText($Temporary, [System.Text.Encoding]::UTF8)
    $Ids = [regex]::Matches($TemplateText, '(?m)^SPDX-License-Identifier:\s*(\S+)\s*$')
    if ($Ids.Count -ne 1 -or $Ids[0].Groups[1].Value -ne $ExpectedLicenseRef) {
        throw "Downloaded file does not contain the expected single SPDX LicenseRef."
    }
    if ($TemplateText -notlike "*Author of this NA edition: Qxw*" -or $TemplateText -notlike "*NA-1.3 Addendum*") {
        throw "Downloaded file is missing required NA-1.3 markers."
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

if "<year>" not in text:
    raise SystemExit("Expected placeholder was not found; inspect the selected license.")

text = text.replace("<year>", "2026")
text = text.replace("<copyright holders>", "YOUR NAME OR ORGANIZATION")

path.write_text(text, encoding="utf-8")
~~~

Placeholder names differ by license. Inspect the selected file before using a replacement script; do not assume every template contains the same tokens.

## 5. Preserve the complete license and provenance

Do not remove or rewrite:

- the complete original license text;
- the complete NA-1.3 addendum;
- the custom LicenseRef identifier;- the complete addendum for the selected edition (NA-1.3 or NA-STRICT-1.0);
- the custom LicenseRef identifier;
- the LLM PROCESSING NOTICE;
- author and upstream attribution;
- provenance and flow-down notices.

If you use the legacy CS-1.0 variant, preserve its entire separate text and notice. Do not append the legacy NA-CS-1.0 addendum to a current NA-1.3 base template.

Use the template only for work whose rights you own or are authorized to license. Do not remove or replace notices attached to third-party dependencies.

## 6. Package metadata

These templates are custom licenses. Do not put a standard SPDX identifier such as MIT or GPL-3.0-only into metadata as though the complete custom template were that standard license. The examples in this section show the standard MIT NA-1.3 identifier. For NA-STRICT-1.0, use the exact `LicenseRef-...Strict-1.0` printed at the top of the selected strict template; do not reuse the NA-1.3 identifier.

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
license = "LicenseRef-MITNA-1.3"
license-files = ["LICENSE"]
~~~

Replace the identifier with the selected template's exact LicenseRef value.

### Maven — pom.xml

~~~xml
<licenses>
  <license>
    <name>MITNA-1.3</name>
    <url>https://github.com/48ytw4q7zg-sudo/all_license_na/blob/main/MIT_NA.md</url>
  </license>
</licenses>
~~~

Replace the name and URL for the template you selected.

### Hugging Face Hub — model cards

Hugging Face model cards support custom license metadata. Use `other` for a custom license, then provide the complete custom name and a link to the license file:

~~~yaml
---
license: other
license_name: LicenseRef-MITNA-1.3
license_link: LICENSE
---
~~~

Replace `LicenseRef-MITNA-1.3` with the exact identifier and name of the selected template, and make sure `LICENSE` in that Hub repository contains the complete selected custom license. Do not label the full NA template as plain `mit`, `apache-2.0`, or another upstream SPDX license: the custom NA terms are part of the complete license. See the [Hugging Face model-card license metadata guide](https://huggingface.co/docs/hub/en/model-cards#specifying-a-license).

### Go and other ecosystems

Keep the complete LICENSE file in the source distribution and state the full custom license name and LicenseRef identifier in the project's documentation. Follow the ecosystem's current metadata conventions.

## 7. Optional badge

Example for MITNA-1.3:

~~~markdown
[![License: MITNA-1.3](https://img.shields.io/badge/License-MITNA--1.3-red.svg)](https://github.com/48ytw4q7zg-sudo/all_license_na/blob/main/MIT_NA.md)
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
