"""Fail-closed and offline regression tests for the SPDX validator."""
from __future__ import annotations

import hashlib
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import urllib.request

SCRIPT = Path(__file__).resolve().parents[1] / ".github" / "scripts" / "validate.py"
SPEC = importlib.util.spec_from_file_location("license_validator", SCRIPT)
assert SPEC is not None and SPEC.loader is not None
validator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validator)


class SPDXBaselineTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory(prefix="spdx-baseline-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.baseline = self.root / "licenses" / "spdx" / "v3.29.0"
        self.baseline.mkdir(parents=True)
        validator.ROOT = self.root
        validator.DOCS = self.root / "docs"
        validator.SPDX_BASELINE_DIR = self.baseline
        validator.SPDX_BASELINE_MANIFEST = self.baseline / "SHA256SUMS.json"
        validator.SPDX_BASELINE_MANIFEST_SHA256 = ""
        validator.PROJECT_VERSION = None
        validator.UPSTREAM_VERSION = "1.1"
        validator.errors.clear()
        validator.warnings.clear()

    def write_manifest(
        self,
        source: bytes,
        *,
        version: str = "v3.29.0",
        file_name: str = "MIT.txt",
        identifier: str = "MIT",
        digest: str | None = None,
    ) -> None:
        if digest is None:
            digest = hashlib.sha256(source).hexdigest()
        payload = {
            "spdx_list_version": version,
            "source": "fixture",
            "files": {identifier: {"file": file_name, "sha256": digest}},
        }
        raw = (json.dumps(payload, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
        validator.SPDX_BASELINE_MANIFEST.write_bytes(raw)
        validator.SPDX_BASELINE_MANIFEST_SHA256 = hashlib.sha256(raw).hexdigest()

    def rejected(self) -> None:
        self.assertTrue(validator.errors, "invalid baseline must produce a hard error")

    def test_valid_baseline_loads_exact_text_without_network(self) -> None:
        source = "MIT License\n\nCopyright © 2026 Example\n".encode("utf-8")
        (self.baseline / "MIT.txt").write_bytes(source)
        self.write_manifest(source)
        with patch.object(urllib.request, "urlopen", side_effect=AssertionError("network access forbidden")):
            result = validator.load_spdx_text("MIT")
        self.assertEqual(result, source.decode("utf-8").rstrip("\n"))
        self.assertEqual(validator.errors, [])

    def test_template_original_section_matches_full_spdx_text(self) -> None:
        source = b"MIT License\n"
        (self.baseline / "MIT.txt").write_bytes(source)
        self.write_manifest(source)
        template = (
            "## Original License Text\n"
            + source.decode("utf-8")
            + "\n---\n\n## NA-1.1.471 Addendum\nproject terms\n"
        )
        validator.check_original_license_section(Path("MIT_NA.md"), template, "MIT")
        self.assertEqual(validator.errors, [])

    def test_template_with_spdx_text_plus_unapproved_suffix_fails(self) -> None:
        source = b"MIT License\n"
        (self.baseline / "MIT.txt").write_bytes(source)
        self.write_manifest(source)
        template = (
            "## Original License Text\n"
            + source.decode("utf-8")
            + "UNAPPROVED EXTRA TEXT\n\n---\n\n## NA-1.1.471 Addendum\n"
        )
        validator.check_original_license_section(Path("MIT_NA.md"), template, "MIT")
        self.rejected()

    def test_template_with_missing_original_section_boundary_fails(self) -> None:
        source = b"MIT License\n"
        (self.baseline / "MIT.txt").write_bytes(source)
        self.write_manifest(source)
        template = "## Original License Text\n" + source.decode("utf-8")
        validator.check_original_license_section(Path("MIT_NA.md"), template, "MIT")
        self.rejected()

    def test_missing_manifest_fails_closed(self) -> None:
        self.assertIsNone(validator.load_spdx_text("MIT"))
        self.rejected()

    def test_manifest_digest_mismatch_fails_closed(self) -> None:
        source = b"MIT License\n"
        (self.baseline / "MIT.txt").write_bytes(source)
        self.write_manifest(source)
        validator.SPDX_BASELINE_MANIFEST.write_bytes(b"{}\n")
        self.assertIsNone(validator.load_spdx_text("MIT"))
        self.rejected()

    def test_invalid_manifest_json_fails_closed(self) -> None:
        raw = b"{not-json}\n"
        validator.SPDX_BASELINE_MANIFEST.write_bytes(raw)
        validator.SPDX_BASELINE_MANIFEST_SHA256 = hashlib.sha256(raw).hexdigest()
        self.assertIsNone(validator.load_spdx_text("MIT"))
        self.rejected()

    def test_wrong_spdx_release_fails_closed(self) -> None:
        source = b"MIT License\n"
        (self.baseline / "MIT.txt").write_bytes(source)
        self.write_manifest(source, version="v3.28.0")
        self.assertIsNone(validator.load_spdx_text("MIT"))
        self.rejected()

    def test_missing_identifier_fails_closed(self) -> None:
        source = b"MIT License\n"
        (self.baseline / "MIT.txt").write_bytes(source)
        self.write_manifest(source, identifier="Apache-2.0")
        self.assertIsNone(validator.load_spdx_text("MIT"))
        self.rejected()

    def test_manifest_cannot_redirect_to_another_filename(self) -> None:
        source = b"MIT License\n"
        (self.baseline / "MIT.txt").write_bytes(source)
        self.write_manifest(source, file_name="../README.md")
        self.assertIsNone(validator.load_spdx_text("MIT"))
        self.rejected()

    def test_invalid_digest_format_fails_closed(self) -> None:
        source = b"MIT License\n"
        (self.baseline / "MIT.txt").write_bytes(source)
        self.write_manifest(source, digest="not-a-sha256")
        self.assertIsNone(validator.load_spdx_text("MIT"))
        self.rejected()

    def test_missing_source_file_fails_closed(self) -> None:
        source = b"MIT License\n"
        self.write_manifest(source)
        self.assertIsNone(validator.load_spdx_text("MIT"))
        self.rejected()

    def test_changed_source_text_fails_closed(self) -> None:
        source = b"MIT License\n"
        (self.baseline / "MIT.txt").write_bytes(source + b"tampered")
        self.write_manifest(source)
        self.assertIsNone(validator.load_spdx_text("MIT"))
        self.rejected()

    def test_utf8_bom_fails_closed_even_with_matching_digest(self) -> None:
        source = b"\xef\xbb\xbfMIT License\n"
        (self.baseline / "MIT.txt").write_bytes(source)
        self.write_manifest(source)
        self.assertIsNone(validator.load_spdx_text("MIT"))
        self.rejected()

    def test_crlf_fails_closed_even_with_matching_digest(self) -> None:
        source = b"MIT License\r\n"
        (self.baseline / "MIT.txt").write_bytes(source)
        self.write_manifest(source)
        self.assertIsNone(validator.load_spdx_text("MIT"))
        self.rejected()

    def test_invalid_utf8_fails_closed_even_with_matching_digest(self) -> None:
        source = b"MIT License\n\xff"
        (self.baseline / "MIT.txt").write_bytes(source)
        self.write_manifest(source)
        self.assertIsNone(validator.load_spdx_text("MIT"))
        self.rejected()

    def test_invalid_identifier_cannot_escape_baseline_directory(self) -> None:
        self.assertIsNone(validator.load_spdx_text("../../README"))
        self.rejected()

    def test_project_version_comes_from_authoritative_file_not_git_count(self) -> None:
        validator.DOCS.mkdir()
        (validator.DOCS / "VERSION").write_text("1.1.471\n", encoding="utf-8")
        self.assertEqual(validator.load_project_version(), "1.1.471")
        self.assertEqual(validator.errors, [])

    def test_project_version_rejects_wrong_upstream_prefix(self) -> None:
        validator.DOCS.mkdir()
        (validator.DOCS / "VERSION").write_text("1.2.0\n", encoding="utf-8")
        self.assertIsNone(validator.load_project_version())
        self.rejected()

    def test_project_version_rejects_non_semver(self) -> None:
        validator.DOCS.mkdir()
        (validator.DOCS / "VERSION").write_text("1.1.latest\n", encoding="utf-8")
        self.assertIsNone(validator.load_project_version())
        self.rejected()


if __name__ == "__main__":
    unittest.main()
