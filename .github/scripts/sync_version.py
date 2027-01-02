#!/usr/bin/env python3
"""Synchronize a release version across all current license artifacts.

Builds and validates the complete matrix in memory before writing. Original
License Text sections in all complete templates are copied byte-for-byte.
"""
from __future__ import annotations

import argparse
import os
import re
import stat
import tempfile
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
_VERSION = re.compile(r"^\d+\.\d+\.\d+$")


class VersionSyncError(ValueError):
    pass


def _read(path: Path) -> str:
    try:
        return path.read_bytes().decode("utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        raise VersionSyncError(f"{path}: unreadable UTF-8 file: {exc}") from exc


def _read_repo_file(root: Path, path: Path) -> str:
    """Read only regular files whose resolved path remains inside the repository."""
    if path.is_symlink():
        raise VersionSyncError(f"{path}: symbolic-link source is not permitted")
    try:
        resolved = path.resolve(strict=True)
        resolved.relative_to(root)
    except (OSError, ValueError) as exc:
        raise VersionSyncError(f"{path}: source path is missing or escapes the repository") from exc
    if not resolved.is_file():
        raise VersionSyncError(f"{path}: source is not a regular file")
    return _read(resolved)


def _paths(version: str) -> dict[str, str]:
    return {
        "standard": f"licenses/NA-{version}-ADDENDUM.md",
        "strict": f"licenses/NA-STRICT-{version}-ADDENDUM.md",
        "network": f"licenses/NA-ANTHROPIC-NETWORK-{version}-ADDENDUM.md",
        "network_strict": f"licenses/NA-ANTHROPIC-NETWORK-STRICT-{version}-ADDENDUM.md",
    }


def _convert_template(source: str, old: str, new: str, addendum: str, strict: bool, path: Path) -> str:
    edition = "NA-STRICT-" if strict else "NA-"
    original = re.search(r"(?m)^## Original License Text[^\r\n]*\r?\n", source)
    heading = re.search(rf"(?m)^## {re.escape(edition + old)} Addendum[^\r\n]*", source)
    if not original or not heading or original.start() >= heading.start():
        raise VersionSyncError(f"{path}: cannot isolate original license text and addendum")
    header = source[:original.start()]
    original_section = source[original.start():heading.start()]
    if not re.search(r"(?m)^SPDX-License-Identifier: LicenseRef-[^\r\n]*" + re.escape(old) + r"\s*$", header):
        raise VersionSyncError(f"{path}: custom LicenseRef is not on the current version")
    new_header = header.replace(old, new)
    new_addendum = addendum.replace(old, new)
    expected_heading = f"## {edition}{new} Addendum"
    if expected_heading not in new_addendum:
        raise VersionSyncError(f"{path}: canonical addendum is not versioned {new}")
    result = new_header + original_section + new_addendum
    new_original = re.search(r"(?m)^## Original License Text[^\r\n]*\r?\n", result)
    new_heading = re.search(rf"(?m)^## {re.escape(edition + new)} Addendum[^\r\n]*", result)
    if not new_original or not new_heading or result[new_original.start():new_heading.start()] != original_section:
        raise VersionSyncError(f"{path}: original license section changed")
    identifiers = re.findall(r"(?m)^SPDX-License-Identifier: (LicenseRef-[^\r\n]+)$", new_header)
    if len(identifiers) != 1 or not identifiers[0].endswith(new):
        raise VersionSyncError(f"{path}: updated LicenseRef is invalid")
    return result


def build_sync_plan(root: Path, new_version: str, release_date: str) -> dict[str, bytes]:
    root = root.resolve()
    if not _VERSION.fullmatch(new_version):
        raise VersionSyncError("new version must be X.Y.Z")
    try:
        date.fromisoformat(release_date)
    except ValueError as exc:
        raise VersionSyncError("release date must be YYYY-MM-DD") from exc

    old = _read_repo_file(root, root / "docs" / "VERSION").strip()
    if not _VERSION.fullmatch(old) or old == new_version:
        raise VersionSyncError("docs/VERSION is invalid or the target version is unchanged")
    validator = _read_repo_file(root, root / ".github" / "scripts" / "validate.py")
    upstream = re.search(r'^UPSTREAM_VERSION\s*=\s*"(\d+\.\d+)"\s*$', validator, re.M)
    if not upstream or not new_version.startswith(upstream.group(1) + "."):
        raise VersionSyncError("new version must use the validator's current UPSTREAM_VERSION")

    old_paths, new_paths = _paths(old), _paths(new_version)
    canonical: dict[str, str] = {}
    for key, rel in old_paths.items():
        source = root / rel
        target = root / new_paths[key]
        if target.exists():
            raise VersionSyncError(f"{rel}: target already exists")
        text = _read_repo_file(root, source)
        if old not in text:
            raise VersionSyncError(f"{rel}: current version marker missing")
        canonical[key] = text

    licenses = root / "licenses"
    try:
        licenses.resolve(strict=True).relative_to(root)
    except (OSError, ValueError) as exc:
        raise VersionSyncError("licenses directory is missing or escapes the repository") from exc
    if licenses.is_symlink():
        raise VersionSyncError("licenses directory must not be a symbolic link")
    standard = sorted(licenses.glob("*_NA.md"))
    strict = sorted(licenses.glob("*_NA_STRICT.md"))
    if len(standard) != 15 or len(strict) != 15:
        raise VersionSyncError(f"expected 15 standard and 15 strict templates, got {len(standard)} and {len(strict)}")

    plan: dict[str, bytes] = {}
    for path in standard:
        rel = path.relative_to(root).as_posix()
        plan[rel] = _convert_template(_read_repo_file(root, path), old, new_version, canonical["standard"], False, path).encode("utf-8")
    for path in strict:
        rel = path.relative_to(root).as_posix()
        plan[rel] = _convert_template(_read_repo_file(root, path), old, new_version, canonical["strict"], True, path).encode("utf-8")

    for key, rel in old_paths.items():
        generated = canonical[key].replace(old, new_version)
        if old in generated:
            raise VersionSyncError(f"{rel}: old version remains in canonical addendum")
        plan[new_paths[key]] = generated.encode("utf-8")

    # Historical changelog entries remain immutable; current docs and README
    # references are updated from the explicit old version to the new version.
    candidates = [root / "README.md"]
    candidates.extend(sorted((root / "readmes").glob("README*.md")))
    candidates.extend(sorted((root / "docs").glob("*.md")))
    for path in candidates:
        if path.is_file() and path.name != "CHANGELOG.md":
            text = _read_repo_file(root, path)
            if old in text:
                plan[path.relative_to(root).as_posix()] = text.replace(old, new_version).encode("utf-8")

    changelog_path = root / "docs" / "CHANGELOG.md"
    changelog = _read_repo_file(root, changelog_path)
    heading, separator, remainder = changelog.partition("\n")
    if heading.strip() != "# Changelog" or not separator:
        raise VersionSyncError("docs/CHANGELOG.md is missing its canonical heading")
    entry = (
        f"## {new_version} — {release_date} (atomic version synchronization)\n\n"
        "- Synchronized four canonical addenda, all 30 templates, custom LicenseRefs, and current documentation.\n"
        "- Preserved every Original License Text section byte-for-byte; only project-authored material changed.\n"
        "- Project version is explicit and is not derived from Git commit counts.\n"
    )
    plan["docs/CHANGELOG.md"] = (heading + "\n\n" + entry + "\n" + remainder).encode("utf-8")
    plan["docs/VERSION"] = (new_version + "\n").encode("utf-8")
    return plan


def _atomic_write(path: Path, data: bytes, mode: int | None = None) -> None:
    if mode is None:
        mode = stat.S_IMODE(path.stat().st_mode) if path.exists() else 0o644
    fd, temporary = tempfile.mkstemp(prefix=f".{path.name}.", suffix=".tmp", dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        os.chmod(temporary, mode)
        os.replace(temporary, path)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


def apply_sync_plan(root: Path, plan: dict[str, bytes]) -> None:
    root = root.resolve()
    originals: dict[str, bytes | None] = {}
    original_modes: dict[str, int] = {}
    staged: dict[str, tuple[str, Path]] = {}
    replaced: list[str] = []

    try:
        # Stage and validate every destination before replacing any file.
        for rel, data in plan.items():
            candidate = root / rel
            if candidate.is_symlink():
                raise VersionSyncError(f"refusing symbolic-link destination: {rel}")
            try:
                candidate.parent.resolve().relative_to(root)
            except ValueError as exc:
                raise VersionSyncError(f"refusing parent path outside repository: {rel}") from exc
            target = candidate.resolve()
            try:
                target.relative_to(root)
            except ValueError as exc:
                raise VersionSyncError(f"refusing path outside repository: {rel}") from exc
            if target.is_symlink() or (target.exists() and not target.is_file()):
                raise VersionSyncError(f"refusing non-regular destination: {rel}")

            exists = target.exists()
            originals[rel] = target.read_bytes() if exists else None
            original_modes[rel] = stat.S_IMODE(target.stat().st_mode) if exists else 0o644
            fd, temporary = tempfile.mkstemp(
                prefix=f".{target.name}.", suffix=".stage", dir=target.parent
            )
            staged[rel] = (temporary, target)
            with os.fdopen(fd, "wb") as stream:
                stream.write(data)
                stream.flush()
                os.fsync(stream.fileno())
            os.chmod(temporary, original_modes[rel])

        for rel, (temporary, target) in staged.items():
            os.replace(temporary, target)
            replaced.append(rel)

    except Exception as write_error:
        rollback_errors: list[str] = []
        for rel in reversed(replaced):
            target = staged[rel][1]
            original = originals[rel]
            try:
                if original is None:
                    target.unlink(missing_ok=True)
                else:
                    _atomic_write(target, original, original_modes[rel])
            except Exception as rollback_error:
                rollback_errors.append(f"{rel}: {rollback_error}")
        if rollback_errors:
            raise VersionSyncError(
                "version synchronization failed and rollback was incomplete: "
                + "; ".join(rollback_errors)
            ) from write_error
        raise
    finally:
        for temporary, _target in staged.values():
            if os.path.exists(temporary):
                os.unlink(temporary)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--new-version", required=True)
    parser.add_argument("--date", required=True, help="release date YYYY-MM-DD")
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    try:
        plan = build_sync_plan(args.root, args.new_version, args.date)
        if args.dry_run:
            print("\n".join(sorted(plan)))
            print(f"Validated {len(plan)} paths; no files written.")
        else:
            apply_sync_plan(args.root, plan)
            print(f"Synchronized {len(plan)} paths to {args.new_version}. Review and commit as one release change.")
        return 0
    except (VersionSyncError, OSError) as exc:
        parser.exit(2, f"version synchronization refused: {exc}\n")


if __name__ == "__main__":
    raise SystemExit(main())
