"""Tests for the fail-closed project version synchronizer."""
from __future__ import annotations

import importlib.util
import os
import stat
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / ".github" / "scripts" / "sync_version.py"
SPEC = importlib.util.spec_from_file_location("atomic_version_sync", SCRIPT)
assert SPEC is not None and SPEC.loader is not None
sync = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(sync)


class AtomicVersionSyncTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory(prefix="atomic-version-sync-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for directory in (".github/scripts", "docs", "licenses", "readmes"):
            (self.root / directory).mkdir(parents=True, exist_ok=True)
        (self.root / ".github/scripts/validate.py").write_text(
            'UPSTREAM_VERSION = "1.1"\n', encoding="utf-8"
        )
        (self.root / "docs/VERSION").write_text("1.1.471\n", encoding="utf-8")
        (self.root / "docs/CHANGELOG.md").write_text(
            "# Changelog\n\n## 1.1.471 — old entry\n\nHistorical entry.\n", encoding="utf-8"
        )
        (self.root / "README.md").write_text("Current edition NA-1.1.471.\n", encoding="utf-8")
        (self.root / "readmes/README.zh-CN.md").write_text("当前版本 1.1.471。\n", encoding="utf-8")
        self.original = "## Original License Text (official)\nOFFICIAL SOURCE BODY -- KEEP EXACT.\n"
        self.standard = "## NA-1.1.471 Addendum — standard\n\nProject-authored standard 1.1.471.\n"
        self.strict = "## NA-STRICT-1.1.471 Addendum — strict\n\nProject-authored strict 1.1.471.\n"
        addenda = {
            "NA-1.1.471-ADDENDUM.md": self.standard,
            "NA-STRICT-1.1.471-ADDENDUM.md": self.strict,
            "NA-ANTHROPIC-NETWORK-1.1.471-ADDENDUM.md":
                "# NA-ANTHROPIC-NETWORK-1.1.471\n\nProject extension 1.1.471.\n",
            "NA-ANTHROPIC-NETWORK-STRICT-1.1.471-ADDENDUM.md":
                "# NA-ANTHROPIC-NETWORK-STRICT-1.1.471\n\nProject extension 1.1.471.\n",
        }
        for name, content in addenda.items():
            (self.root / "licenses" / name).write_text(content, encoding="utf-8")

        for index in range(15):
            stem = f"Family{index:02d}"
            standard = (
                f"# {stem} NA-1.1.471\n"
                f"SPDX-License-Identifier: LicenseRef-{stem}-1.1.471\n"
                "Project preface 1.1.471.\n\n"
                + self.original + "\n" + self.standard
            )
            strict = (
                f"# {stem} NA-STRICT-1.1.471\n"
                f"SPDX-License-Identifier: LicenseRef-{stem}-Strict-1.1.471\n"
                "Project preface 1.1.471.\n\n"
                + self.original + "\n" + self.strict
            )
            (self.root / "licenses" / f"{stem}_NA.md").write_text(standard, encoding="utf-8")
            (self.root / "licenses" / f"{stem}_NA_STRICT.md").write_text(strict, encoding="utf-8")

    def test_synchronizes_all_templates_and_preserves_original_text_exactly(self) -> None:
        plan = sync.build_sync_plan(self.root, "1.1.472", "2027-01-01")
        self.assertEqual(sum(path.startswith("licenses/Family") for path in plan), 30)
        sync.apply_sync_plan(self.root, plan)

        self.assertEqual((self.root / "docs/VERSION").read_text(encoding="utf-8"), "1.1.472\n")
        for name in (
            "NA-1.1.472-ADDENDUM.md",
            "NA-STRICT-1.1.472-ADDENDUM.md",
            "NA-ANTHROPIC-NETWORK-1.1.472-ADDENDUM.md",
            "NA-ANTHROPIC-NETWORK-STRICT-1.1.472-ADDENDUM.md",
        ):
            self.assertTrue((self.root / "licenses" / name).is_file())
        self.assertTrue((self.root / "licenses/NA-1.1.471-ADDENDUM.md").is_file())
        changelog = (self.root / "docs/CHANGELOG.md").read_text(encoding="utf-8")
        self.assertIn("## 1.1.472 — 2027-01-01", changelog)
        self.assertIn("Historical entry.", changelog)
        self.assertIn("NA-1.1.472", (self.root / "README.md").read_text(encoding="utf-8"))
        self.assertIn("1.1.472", (self.root / "readmes/README.zh-CN.md").read_text(encoding="utf-8"))

        for index in range(15):
            stem = f"Family{index:02d}"
            standard = (self.root / "licenses" / f"{stem}_NA.md").read_bytes().decode("utf-8")
            strict = (self.root / "licenses" / f"{stem}_NA_STRICT.md").read_bytes().decode("utf-8")
            self.assertIn(self.original, standard)
            self.assertIn(self.original, strict)
            self.assertIn("## NA-1.1.472 Addendum", standard)
            self.assertIn("## NA-STRICT-1.1.472 Addendum", strict)
            self.assertIn(f"LicenseRef-{stem}-1.1.472", standard)
            self.assertIn(f"LicenseRef-{stem}-Strict-1.1.472", strict)
            self.assertNotIn("1.1.471", standard)
            self.assertNotIn("1.1.471", strict)

    def test_incomplete_matrix_fails_before_writing_anything(self) -> None:
        (self.root / "licenses/Family14_NA_STRICT.md").unlink()
        before = (self.root / "docs/VERSION").read_bytes()
        with self.assertRaises(sync.VersionSyncError):
            sync.build_sync_plan(self.root, "1.1.472", "2027-01-01")
        self.assertEqual((self.root / "docs/VERSION").read_bytes(), before)
        self.assertFalse((self.root / "licenses/NA-1.1.472-ADDENDUM.md").exists())

    def test_rejects_wrong_upstream_prefix_and_invalid_date(self) -> None:
        with self.assertRaises(sync.VersionSyncError):
            sync.build_sync_plan(self.root, "1.2.472", "2027-01-01")
        with self.assertRaises(sync.VersionSyncError):
            sync.build_sync_plan(self.root, "1.1.472", "not-a-date")

    def test_refuses_existing_target_addendum_without_overwriting_it(self) -> None:
        target = self.root / "licenses/NA-1.1.472-ADDENDUM.md"
        target.write_text("occupied\n", encoding="utf-8")
        with self.assertRaises(sync.VersionSyncError):
            sync.build_sync_plan(self.root, "1.1.472", "2027-01-01")
        self.assertEqual(target.read_text(encoding="utf-8"), "occupied\n")




    def test_apply_preserves_existing_modes_and_uses_readable_mode_for_new_files(self) -> None:
        standard_path = self.root / "licenses/Family00_NA.md"
        version_path = self.root / "docs/VERSION"
        os.chmod(standard_path, 0o640)
        os.chmod(version_path, 0o604)

        plan = sync.build_sync_plan(self.root, "1.1.472", "2027-01-01")
        sync.apply_sync_plan(self.root, plan)

        self.assertEqual(stat.S_IMODE(standard_path.stat().st_mode), 0o640)
        self.assertEqual(stat.S_IMODE(version_path.stat().st_mode), 0o604)
        self.assertEqual(
            stat.S_IMODE((self.root / "licenses/NA-1.1.472-ADDENDUM.md").stat().st_mode),
            0o644,
        )
        self.assertFalse(list(self.root.rglob("*.stage")))
        self.assertFalse(list(self.root.rglob("*.tmp")))

    def test_build_sync_plan_rejects_symlinked_source_before_reading_outside_repository(self) -> None:
        outside = self.root.parent / (self.root.name + "-source-outside.txt")
        outside.write_text("external content must never be read", encoding="utf-8")
        self.addCleanup(lambda: outside.unlink(missing_ok=True))
        source = self.root / "licenses/Family00_NA.md"
        source.unlink()
        try:
            source.symlink_to(outside)
        except (OSError, NotImplementedError) as exc:
            self.skipTest(f"symlinks unavailable on this platform: {exc}")

        with self.assertRaisesRegex(sync.VersionSyncError, "symbolic-link source"):
            sync.build_sync_plan(self.root, "1.1.472", "2027-01-01")
        self.assertEqual(outside.read_text(encoding="utf-8"), "external content must never be read")
        self.assertTrue(source.is_symlink())

    def test_apply_rejects_symlink_destinations_without_touching_external_target(self) -> None:
        # Build the valid plan first; replace a planned destination with a hostile
        # symlink only after preflight so the apply phase itself is exercised.
        plan = sync.build_sync_plan(self.root, "1.1.472", "2027-01-01")
        outside = self.root.parent / (self.root.name + "-outside.txt")
        outside.write_text("outside must remain unchanged", encoding="utf-8")
        self.addCleanup(lambda: outside.unlink(missing_ok=True))
        link = self.root / "licenses/Family00_NA.md"
        link.unlink()
        try:
            link.symlink_to(outside)
        except (OSError, NotImplementedError) as exc:
            self.skipTest(f"symlinks unavailable on this platform: {exc}")

        with self.assertRaises(sync.VersionSyncError):
            sync.apply_sync_plan(self.root, plan)

        self.assertEqual(outside.read_text(encoding="utf-8"), "outside must remain unchanged")
        self.assertTrue(link.is_symlink())
        self.assertEqual((self.root / "docs/VERSION").read_bytes(), b"1.1.471" + bytes([10]))
        self.assertFalse((self.root / "licenses/NA-1.1.472-ADDENDUM.md").exists())


    def test_apply_rolls_back_bytes_and_modes_when_mid_commit_replace_fails(self) -> None:
        paths = ["licenses/Family00_NA.md", "licenses/Family01_NA.md", "licenses/Family02_NA.md"]
        before = {rel: (self.root / rel).read_bytes() for rel in paths}
        modes = {rel: 0o600 + index for index, rel in enumerate(paths)}
        for rel, mode in modes.items():
            os.chmod(self.root / rel, mode)

        plan = sync.build_sync_plan(self.root, "1.1.472", "2027-01-01")
        original_replace = sync.os.replace
        replacement_count = {"value": 0}

        def fail_on_third_replace(source, destination):
            replacement_count["value"] += 1
            if replacement_count["value"] == 3:
                raise OSError("synthetic disk-full during publish")
            return original_replace(source, destination)

        from unittest.mock import patch
        with patch.object(sync.os, "replace", side_effect=fail_on_third_replace):
            with self.assertRaisesRegex(OSError, "synthetic disk-full"):
                sync.apply_sync_plan(self.root, plan)

        for rel in paths:
            path = self.root / rel
            self.assertEqual(path.read_bytes(), before[rel], rel)
            self.assertEqual(stat.S_IMODE(path.stat().st_mode), modes[rel], rel)
        self.assertEqual((self.root / "docs/VERSION").read_bytes(), b"1.1.471" + bytes([10]))
        self.assertFalse((self.root / "licenses/NA-1.1.472-ADDENDUM.md").exists())
        self.assertFalse(list(self.root.rglob("*.stage")))

    def test_current_repository_matrix_passes_read_only_preflight_preserving_original_sections(self) -> None:
        project_root = sync.ROOT
        current = (project_root / "docs" / "VERSION").read_text(encoding="utf-8").strip()
        major, minor, patch = (int(part) for part in current.split("."))
        next_version = f"{major}.{minor}.{patch + 1}"

        plan = sync.build_sync_plan(project_root, next_version, "2027-01-01")
        standard = sorted((project_root / "licenses").glob("*_NA.md"))
        strict = sorted((project_root / "licenses").glob("*_NA_STRICT.md"))
        self.assertEqual(len(standard), 15)
        self.assertEqual(len(strict), 15)

        for template in standard + strict:
            rel = template.relative_to(project_root).as_posix()
            original_bytes = template.read_bytes()
            self.assertIn(b"## Original License Text", original_bytes)
            if template.name.endswith("_NA_STRICT.md"):
                old_heading = f"## NA-STRICT-{current} Addendum".encode("utf-8")
                new_heading = f"## NA-STRICT-{next_version} Addendum".encode("utf-8")
            else:
                old_heading = f"## NA-{current} Addendum".encode("utf-8")
                new_heading = f"## NA-{next_version} Addendum".encode("utf-8")
            original_start = original_bytes.index(b"## Original License Text")
            old_addendum_start = original_bytes.index(old_heading, original_start)
            expected_original_section = original_bytes[original_start:old_addendum_start]

            generated = plan[rel]
            generated_start = generated.index(b"## Original License Text")
            generated_addendum_start = generated.index(new_heading, generated_start)
            self.assertEqual(
                generated[generated_start:generated_addendum_start],
                expected_original_section,
                f"official Original License Text changed in {rel}",
            )

        self.assertEqual(
            sum(path.startswith("licenses/") and path.endswith(("_NA.md", "_NA_STRICT.md"))
                for path in plan),
            30,
        )
        self.assertIn(f"licenses/NA-{next_version}-ADDENDUM.md", plan)
        self.assertIn(f"licenses/NA-STRICT-{next_version}-ADDENDUM.md", plan)
        self.assertIn(f"licenses/NA-ANTHROPIC-NETWORK-{next_version}-ADDENDUM.md", plan)
        self.assertIn(f"licenses/NA-ANTHROPIC-NETWORK-STRICT-{next_version}-ADDENDUM.md", plan)
        self.assertEqual(
            (project_root / "docs" / "VERSION").read_text(encoding="utf-8").strip(),
            current,
            "the preflight must not mutate the actual release version",
        )


if __name__ == "__main__":
    unittest.main()
