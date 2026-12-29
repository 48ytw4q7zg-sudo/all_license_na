"""Offline regression tests for the POSIX installer documented in INSTALLATION.md."""
from __future__ import annotations
import os, re, subprocess, tempfile, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GUIDE = ROOT / "docs" / "INSTALLATION.md"
REVISION = "a" * 40
STANDARD_ID = "LicenseRef-MITNA-1.1.471"
STRICT_ID = "LicenseRef-MITNA-Strict-1.1.471"

def installer_script():
    text = GUIDE.read_text(encoding="utf-8")
    section = text.split("## 3. Safer installation", 1)[1].split("PowerShell example:", 1)[0]
    match = re.search(r"~~~bash\n(.*?)\n~~~", section, re.S)
    if not match:
        raise AssertionError("POSIX installer code block was not found")
    return match.group(1).replace(
        'REVISION="<reviewed-40-character-commit-sha>"',
        f'REVISION="{REVISION}"', 1
    )

CURL_STUB = """#!/bin/sh
set -eu
out=""
while [ "$#" -gt 0 ]; do
  if [ "$1" = "-o" ]; then shift; out="$1"; fi
  shift
done
[ -n "$out" ] || exit 90
printf 'called\\n' >> "$CURL_LOG"
cp "$CURL_FIXTURE" "$out"
if [ "${CURL_MODE:-success}" = "race" ]; then printf 'racing writer\\n' > LICENSE; fi
"""

class InstallerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="all-license-na-")
        self.addCleanup(self.temp.cleanup)
        self.work = Path(self.temp.name)
        self.bin = self.work / "bin"
        self.bin.mkdir()
        curl = self.bin / "curl"
        curl.write_text(CURL_STUB, encoding="utf-8")
        curl.chmod(0o755)
        self.fixture = self.work / "fixture"
        self.log = self.work / "curl.log"
        self.script = installer_script()

    def env(self, mode="success"):
        env = os.environ.copy()
        env["PATH"] = str(self.bin) + os.pathsep + env.get("PATH", os.defpath)
        env["CURL_FIXTURE"] = str(self.fixture)
        env["CURL_LOG"] = str(self.log)
        env["CURL_MODE"] = mode
        return env

    def run_script(self, script=None, mode="success"):
        return subprocess.run(["bash", "-c", script or self.script],
            cwd=self.work, env=self.env(mode), text=True,
            capture_output=True, timeout=20)

    def template(self, identifier=STANDARD_ID, marker="NA-1.1.471 Addendum"):
        return (f"SPDX-License-Identifier: {identifier}\n"
            "Author of this NA edition: Qxw\n" f"{marker}\n"
            "Original License Text\n").encode("utf-8")

    def test_success_installs_validated_file_without_network(self):
        self.fixture.write_bytes(self.template())
        result = self.run_script()
        self.assertEqual(result.returncode, 0, result.stderr)
        installed = self.work / "LICENSE"
        self.assertEqual(installed.read_bytes(), self.fixture.read_bytes())
        self.assertEqual(installed.stat().st_mode & 0o777, 0o644)
        self.assertEqual(self.log.read_text(), "called\n")
        self.assertFalse(list(self.work.glob(".license-download.*")))

    def test_existing_license_is_never_overwritten_or_downloaded(self):
        self.fixture.write_bytes(self.template())
        existing = self.work / "LICENSE"
        existing.write_text("keep me", encoding="utf-8")
        result = self.run_script()
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(existing.read_text(), "keep me")
        self.assertFalse(self.log.exists())

    def test_invalid_revision_fails_before_download(self):
        self.fixture.write_bytes(self.template())
        script = self.script.replace(f'REVISION="{REVISION}"', 'REVISION="not-a-sha"', 1)
        result = self.run_script(script)
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse((self.work / "LICENSE").exists())
        self.assertFalse(self.log.exists())

    def test_wrong_license_identifier_is_rejected_and_temp_removed(self):
        self.fixture.write_bytes(self.template("LicenseRef-Wrong"))
        result = self.run_script()
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse((self.work / "LICENSE").exists())
        self.assertFalse(list(self.work.glob(".license-download.*")))

    def test_bom_is_rejected_and_temp_removed(self):
        self.fixture.write_bytes(b"\xef\xbb\xbf" + self.template())
        result = self.run_script()
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse((self.work / "LICENSE").exists())
        self.assertFalse(list(self.work.glob(".license-download.*")))

    def test_invalid_utf8_is_rejected_and_temp_removed(self):
        self.fixture.write_bytes(self.template() + b"\xff")
        result = self.run_script()
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse((self.work / "LICENSE").exists())
        self.assertFalse(list(self.work.glob(".license-download.*")))

    def test_destination_created_during_download_is_not_overwritten(self):
        self.fixture.write_bytes(self.template())
        result = self.run_script(mode="race")
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual((self.work / "LICENSE").read_text(), "racing writer\n")
        self.assertFalse(list(self.work.glob(".license-download.*")))

    def test_strict_template_pair_is_validated_with_strict_marker(self):
        self.fixture.write_bytes(self.template(STRICT_ID, "NA-STRICT-1.1.471 Addendum"))
        script = self.script.replace('FILE="MIT_NA.md"', 'FILE="MIT_NA_STRICT.md"', 1)
        script = script.replace(f'EXPECTED_LICENSE_REF="{STANDARD_ID}"',
            f'EXPECTED_LICENSE_REF="{STRICT_ID}"', 1)
        result = self.run_script(script)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual((self.work / "LICENSE").read_bytes(), self.fixture.read_bytes())

    def test_powershell_example_keeps_no_clobber_and_utf8_guards(self):
        text = GUIDE.read_text(encoding="utf-8")
        self.assertIn("Move-Item -LiteralPath $Temporary -Destination $Destination -NoClobber", text)
        self.assertIn("UTF8Encoding", text)
        self.assertIn("unexpected UTF-8 BOM", text)
        self.assertIn("unexpected CR line endings", text)

if __name__ == "__main__":
    unittest.main()
