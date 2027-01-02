#!/usr/bin/env python3
"""Validate every current template against the project-versioned canonical addenda."""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[2]
DOCS = ROOT / "docs"
LICENSES = ROOT / "licenses"
READMES = ROOT / "readmes"
PROJECT_URL = "https://github.com/48ytw4q7zg-sudo/all_license_na"
UPSTREAM_URL = "https://github.com/the-shop/mitnc"
UPSTREAM_VERSION = "1.1"
PROJECT_VERSION: str | None = None
SPDX_LIST_VERSION = "v3.29.0"
SPDX_BASELINE_DIR = LICENSES / "spdx" / SPDX_LIST_VERSION
SPDX_BASELINE_MANIFEST = SPDX_BASELINE_DIR / "SHA256SUMS.json"
SPDX_BASELINE_MANIFEST_SHA256 = "c06302e1292de87bc0f21b33e3a4b8636565cf8c937b7cde8133f47310ed713c"

README_FILES = [
    "README.md",
    "readmes/README.zh-CN.md", "readmes/README.hi.md",
    "readmes/README.es.md", "readmes/README.ar.md",
    "readmes/README.fr.md", "readmes/README.bn.md",
    "readmes/README.pt.md", "readmes/README.id.md",
    "readmes/README.ur.md",
]

BASE_LICENSES = {
    "Apache-2.0_NA.md": "Apache-2.0",
    "AGPL-3.0_NA.md": "AGPL-3.0-only",
    "MIT_NA.md": "MIT",
    "BSD-2-Clause_NA.md": "BSD-2-Clause",
    "BSD-3-Clause_NA.md": "BSD-3-Clause",
    "BSL-1.0_NA.md": "BSL-1.0",
    "CC0-1.0_NA.md": "CC0-1.0",
    "EPL-2.0_NA.md": "EPL-2.0",
    "GPL-3.0_NA.md": "GPL-3.0-only",
    "GPL-2.0_NA.md": "GPL-2.0-only",
    "LGPL-2.1_NA.md": "LGPL-2.1-only",
    "MPL-2.0_NA.md": "MPL-2.0",
    "Unlicense_NA.md": "Unlicense",
    "ISC_NA.md": "ISC",
    "Zlib_NA.md": "Zlib",
}

BASE_MARKERS = [
    "Author of this NA edition: Qxw",
    "5. NOTICE, REDISTRIBUTION AND FLOW-DOWN.",
    "2.3 No owner self-attestation",
    "2.5 Hidden routing",
    "10. LLM PROCESSING NOTICE.",
    "This license restricts the use of Anthropic/Claude systems to access or process the covered material.",
    "Original license text: the corresponding upstream license text is reproduced verbatim from the SPDX License List",
]

errors: list[str] = []
warnings: list[str] = []


def fail(message: str) -> None:
    errors.append(message)


def read_text(path: Path) -> str:
    try:
        data = path.read_bytes()
    except OSError as exc:
        fail(f"{path}: cannot read required file: {exc}")
        return ""
    if data.startswith(b"\xef\xbb\xbf"):
        fail(f"{path.relative_to(ROOT)}: UTF-8 BOM found")
    if b"\r\n" in data:
        fail(f"{path.relative_to(ROOT)}: CRLF found; use LF")
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError as exc:
        fail(f"{path.relative_to(ROOT)}: invalid UTF-8: {exc}")
        return ""


def check_tdmrep_template() -> None:
    """Validate the optional, non-license TDMRep deployment example."""
    path = ROOT / "templates" / "tdmrep.json"
    if not path.is_file():
        fail("templates/tdmrep.json: optional TDMRep manifest template is missing")
        return
    try:
        rules = json.loads(read_text(path))
    except json.JSONDecodeError as exc:
        fail(f"templates/tdmrep.json: invalid JSON: {exc}")
        return
    expected = [{"location": "/", "tdm-reservation": 1}]
    if rules != expected:
        fail(
            "templates/tdmrep.json: expected the documented site-wide "
            "reservation example; do not add repository-specific host data"
        )


def check_anthropic_network_addenda() -> None:
    """Validate current optional Anthropic-only network modules against project version."""
    if PROJECT_VERSION is None:
        fail("VERSION: cannot validate versioned Anthropic network addenda")
        return
    requirements = {
        f"NA-ANTHROPIC-NETWORK-{PROJECT_VERSION}-ADDENDUM.md": (
            "Anthropic Investor",
            "Investor Portfolio Entity",
            "Anthropic Network Personnel",
            "No percentage or passive-investment safe harbor",
            "Other AI providers are not categorically excluded",
            "not a stand-alone license",
            f"NA-{PROJECT_VERSION}",
        ),
        f"NA-ANTHROPIC-NETWORK-STRICT-{PROJECT_VERSION}-ADDENDUM.md": (
            "Anthropic Investor",
            "Investor Portfolio Entity",
            "Anthropic Network Personnel",
            "Strict Anthropic-only project condition",
            "Other AI providers remain outside this restriction",
            "not a stand-alone license",
            f"NA-STRICT-{PROJECT_VERSION}",
        ),
    }
    for filename, markers in requirements.items():
        path = LICENSES / filename
        if not path.is_file():
            fail(f"{filename}: current project-versioned network addendum is missing")
            continue
        text = read_text(path)
        for marker in markers:
            if marker not in text:
                fail(f"{filename}: missing Anthropic-network marker {marker!r}")
        if "SPDX-License-Identifier:" in text:
            fail(f"{filename}: addendum must not advertise a stand-alone SPDX identifier")
        if "NA-edition author:** Qxw" not in text or "Upstream concept" not in text:
            fail(f"{filename}: missing project provenance / author attribution")

    for obsolete in (
        "NA-AI-RESERVATION-1.0-ADDENDUM.md",
        "NA-AI-STRICT-1.0-ADDENDUM.md",
    ):
        if (LICENSES / obsolete).exists():
            fail(f"{obsolete}: obsolete provider-neutral addendum must be removed")

    for filename in ("AI-SCOPE-AND-RECIPROCITY.md", "AI-SCOPE-AND-RECIPROCITY.zh-CN.md"):
        path = DOCS / filename
        if not path.is_file():
            fail(f"{filename}: Anthropic scope decision guide is missing")

def load_spdx_text(spdx_id: str) -> str | None:
    """Load pinned SPDX text locally; a normal validation run never uses the network."""
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9.-]*", spdx_id):
        fail(f"SPDX baseline: invalid license identifier {spdx_id!r}")
        return None

    try:
        manifest_bytes = SPDX_BASELINE_MANIFEST.read_bytes()
    except OSError as exc:
        fail(f"SPDX baseline: manifest is missing or unreadable: {exc}")
        return None

    actual_manifest_hash = hashlib.sha256(manifest_bytes).hexdigest()
    if actual_manifest_hash != SPDX_BASELINE_MANIFEST_SHA256:
        fail(
            "SPDX baseline: SHA256SUMS.json does not match the validator's "
            f"pinned digest (expected {SPDX_BASELINE_MANIFEST_SHA256}, "
            f"got {actual_manifest_hash})"
        )
        return None

    try:
        manifest = json.loads(manifest_bytes.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        fail(f"SPDX baseline: invalid UTF-8 JSON manifest: {exc}")
        return None

    if not isinstance(manifest, dict) or manifest.get("spdx_list_version") != SPDX_LIST_VERSION:
        fail(f"SPDX baseline: expected manifest version {SPDX_LIST_VERSION!r}")
        return None

    files = manifest.get("files")
    entry = files.get(spdx_id) if isinstance(files, dict) else None
    if not isinstance(entry, dict):
        fail(f"SPDX baseline: {spdx_id} is missing from the pinned manifest")
        return None

    expected_name = f"{spdx_id}.txt"
    if entry.get("file") != expected_name:
        fail(f"SPDX baseline: {spdx_id} must map to the exact file {expected_name!r}")
        return None

    expected_hash = entry.get("sha256")
    if not isinstance(expected_hash, str) or not re.fullmatch(r"[0-9a-f]{64}", expected_hash):
        fail(f"SPDX baseline: {spdx_id} has an invalid SHA-256 entry")
        return None

    baseline_root = SPDX_BASELINE_DIR.resolve()
    source_path = (SPDX_BASELINE_DIR / expected_name).resolve()
    try:
        source_path.relative_to(baseline_root)
    except ValueError:
        fail(f"SPDX baseline: {spdx_id} resolves outside the pinned baseline directory")
        return None

    try:
        source_bytes = source_path.read_bytes()
    except OSError as exc:
        fail(f"SPDX baseline: {expected_name} is missing or unreadable: {exc}")
        return None

    actual_hash = hashlib.sha256(source_bytes).hexdigest()
    if actual_hash != expected_hash:
        fail(
            f"SPDX baseline: {expected_name} failed SHA-256 verification "
            f"(expected {expected_hash}, got {actual_hash})"
        )
        return None

    if source_bytes.startswith(b"\xef\xbb\xbf"):
        fail(f"SPDX baseline: {expected_name} must not contain a UTF-8 BOM")
        return None
    if b"\r\n" in source_bytes:
        fail(f"SPDX baseline: {expected_name} must use LF line endings")
        return None

    try:
        source_text = source_bytes.decode("utf-8")
    except UnicodeDecodeError as exc:
        fail(f"SPDX baseline: {expected_name} is not valid UTF-8: {exc}")
        return None

    return source_text.rstrip("\n")


def load_project_version() -> str | None:
    """Read the explicit project version; Git commit count is not a release version."""
    global PROJECT_VERSION

    if not re.fullmatch(r"\d+\.\d+", UPSTREAM_VERSION):
        fail(f"UPSTREAM_VERSION: invalid upstream X.Y value {UPSTREAM_VERSION!r}")
        PROJECT_VERSION = None
        return None

    version_path = DOCS / "VERSION"
    if not version_path.is_file():
        fail("VERSION: missing")
        PROJECT_VERSION = None
        return None

    version = read_text(version_path).strip()
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        fail("VERSION: expected exactly three dot-separated numeric components")
        PROJECT_VERSION = None
        return None

    if ".".join(version.split(".")[:2]) != UPSTREAM_VERSION:
        fail(
            f"VERSION: major/minor prefix must match UPSTREAM_VERSION "
            f"{UPSTREAM_VERSION!r}; got {version!r}"
        )
        PROJECT_VERSION = None
        return None

    PROJECT_VERSION = version
    return PROJECT_VERSION

def normalize_license_for_comparison(text: str) -> str:
    """Normalize known GPL-3.0 notice/link variants and whitespace only."""
    normalized = re.sub(r"\s+", " ", text).strip()
    normalized = normalized.replace(
        "Copyright (C) 2007 Free Software Foundation, Inc. <https://fsf.org/>",
        "Copyright © 2007 Free Software Foundation, Inc. <https://fsf.org/>",
    )
    normalized = re.sub(r'"([^"]+)"', lambda match: "“" + match.group(1) + "”", normalized)
    normalized = normalized.replace(
        "https://www.gnu.org/licenses/why-not-lgpl.html",
        "https://www.gnu.org/philosophy/why-not-lgpl.html",
    )
    return normalized


def check_base_license(path: Path, spdx_id: str) -> None:
    text = read_text(path)
    if PROJECT_VERSION is None:
        fail(f"{path.name}: project version is unavailable")
        return
    markers = (
        *BASE_MARKERS,
        f"NA-{PROJECT_VERSION} Addendum",
        "2.7 No retention, plan, or session-mode exception",
        f"NA-{PROJECT_VERSION} revision:",
    )
    for marker in markers:
        if marker not in text:
            fail(f"{path.name}: missing current-template marker {marker!r}")
    standard_addendum_path = LICENSES / f"NA-{PROJECT_VERSION}-ADDENDUM.md"
    if not standard_addendum_path.is_file():
        fail(f"{standard_addendum_path.name}: current canonical standard addendum is missing")
    else:
        canonical_addendum = read_text(standard_addendum_path)
        if f"NA-{PROJECT_VERSION} Addendum" not in canonical_addendum:
            fail(f"{standard_addendum_path.name}: wrong project-version heading")
        if not text.endswith(canonical_addendum):
            fail(f"{path.name}: standard addendum differs from {standard_addendum_path.name}")
    identifier = re.search(r"^SPDX-License-Identifier: (LicenseRef-[^\s]+)$", text, re.M)
    if not identifier or not identifier.group(1).endswith(f"NA-{PROJECT_VERSION}"):
        fail(f"{path.name}: expected a custom SPDX LicenseRef ending in NA-{PROJECT_VERSION}")
    check_original_license_section(path, text, spdx_id)


def check_original_license_section(path: Path, text: str, spdx_id: str) -> None:
    """Require the complete original-license section to equal the pinned SPDX text."""
    original = load_spdx_text(spdx_id)
    if original is None:
        return

    heading = re.search(r"(?m)^## Original License Text[^\n]*\n", text)
    addendum = re.search(r"(?m)^## NA-\d+\.\d+\.\d+ Addendum", text)
    if not heading or not addendum or heading.end() >= addendum.start():
        fail(f"{path.name}: cannot isolate the original SPDX license section")
        return

    original_section = text[heading.end():addendum.start()]
    original_section = re.sub(r"\n\s*---\s*$", "", original_section).strip()
    if original_section != original.strip():
        fail(
            f"{path.name}: original SPDX text for {spdx_id} is not an exact match "
            "for the pinned official source"
        )


def check_strict_templates() -> None:
    """Check all strict templates against official source sections and current canonical addendum."""
    if PROJECT_VERSION is None:
        fail("VERSION: cannot validate strict templates without a project version")
        return
    strict_addendum_path = LICENSES / f"NA-STRICT-{PROJECT_VERSION}-ADDENDUM.md"
    standard_addendum_path = LICENSES / f"NA-{PROJECT_VERSION}-ADDENDUM.md"
    if not strict_addendum_path.is_file():
        fail(f"{strict_addendum_path.name}: current canonical strict addendum is missing")
        return
    if not standard_addendum_path.is_file():
        fail(f"{standard_addendum_path.name}: current canonical standard addendum is missing")
        return

    strict_addendum = read_text(strict_addendum_path)
    standard_addendum = read_text(standard_addendum_path)
    if not standard_addendum:
        fail(f"{standard_addendum_path.name}: canonical standard addendum is empty")
    if f"NA-STRICT-{PROJECT_VERSION}" not in strict_addendum:
        fail(f"{strict_addendum_path.name}: does not carry the complete project version")

    for standard_name in BASE_LICENSES:
        strict_name = standard_name.replace("_NA.md", "_NA_STRICT.md")
        standard_path = LICENSES / standard_name
        strict_path = LICENSES / strict_name
        if not standard_path.is_file():
            fail(f"{standard_name}: missing current standard template")
            continue
        if not strict_path.is_file():
            fail(f"{strict_name}: missing current strict template")
            continue

        standard_text = read_text(standard_path)
        strict_text = read_text(strict_path)
        if not standard_text.endswith(standard_addendum):
            fail(
                f"{standard_name}: standard addendum differs from the canonical "
                f"{standard_addendum_path.name} text"
            )
        for marker in (
            "Author of this NA edition: Qxw",
            f"NA-STRICT-{PROJECT_VERSION} Addendum",
            f"NA-STRICT-{PROJECT_VERSION}",
            "Original License Text",
        ):
            if marker not in strict_text:
                fail(f"{strict_name}: missing strict-template marker {marker!r}")

        identifier = re.search(
            r"^SPDX-License-Identifier: (LicenseRef-[^\s]+)$",
            strict_text,
            re.M,
        )
        if not identifier or not identifier.group(1).endswith(f"Strict-{PROJECT_VERSION}"):
            fail(f"{strict_name}: expected a custom SPDX LicenseRef ending in Strict-{PROJECT_VERSION}")

        if not strict_text.endswith(strict_addendum):
            fail(
                f"{strict_name}: strict addendum differs from the canonical "
                f"{strict_addendum_path.name} text"
            )

        standard_start = standard_text.find("## Original License Text")
        strict_start = strict_text.find("## Original License Text")
        standard_end = standard_text.find(f"## NA-{PROJECT_VERSION} Addendum")
        strict_end = strict_text.find(f"## NA-STRICT-{PROJECT_VERSION} Addendum")
        if min(standard_start, strict_start, standard_end, strict_end) < 0:
            fail(f"{strict_name}: cannot locate original-license/addendum boundaries")
            continue
        standard_original = standard_text[standard_start:standard_end].rstrip()
        strict_original = strict_text[strict_start:strict_end].rstrip()
        if standard_original != strict_original:
            fail(
                f"{strict_name}: original license section differs from "
                f"{standard_name}; official source text must remain byte-identical"
            )

def check_readme(path: Path) -> None:
    text = read_text(path)
    if PROJECT_VERSION is None:
        fail(f"{path.name}: project version is unavailable")
        return

    minimum_length = 15000 if path.name not in ("README.md", "README.zh-CN.md") else 10000
    if len(text) < minimum_length:
        fail(
            f"{path.name}: {len(text)} characters; expected at least "
            f"{minimum_length} for a full README"
        )

    standard_id = f"NA-{PROJECT_VERSION}"
    strict_id = f"NA-STRICT-{PROJECT_VERSION}"
    network_id = f"NA-ANTHROPIC-NETWORK-{PROJECT_VERSION}"
    network_strict_id = f"NA-ANTHROPIC-NETWORK-STRICT-{PROJECT_VERSION}"
    if PROJECT_VERSION not in text:
        fail(f"{path.name}: missing computed project version {PROJECT_VERSION}")
    if standard_id not in text or strict_id not in text:
        fail(f"{path.name}: missing current standard/strict addendum versions")
    if network_id not in text or network_strict_id not in text:
        fail(f"{path.name}: missing current Anthropic network addenda")
    if path.name == "README.zh-CN.md":
        if f"VERSION 文件当前记录 **{PROJECT_VERSION}**" not in text:
            fail(f"README.zh-CN.md: current VERSION {PROJECT_VERSION} claim is missing")
    if "MITNC-1.1" not in text:
        fail(f"{path.name}: missing current upstream MITNC-1.1 status note")
    if "GPL-3.0-only" not in text:
        fail(f"{path.name}: missing project GPL-3.0-only statement")
    if f"LicenseRef-GPL-3.0NA-{PROJECT_VERSION}" not in text:
        fail(f"{path.name}: missing current custom GPL LicenseRef")
    if "# all_license_na" not in text:
        fail(f"{path.name}: original project title is missing")
    if "# all_license_na (the-shop/mitnc)" in text:
        fail(f"{path.name}: upstream attribution must not be appended to the README project title")

    first = text.splitlines()[0] if text.splitlines() else ""
    for name in README_FILES:
        display_name = Path(name).name
        if display_name != path.name and display_name not in first:
            fail(f"{path.name}: first-line language menu missing {display_name}")

    section_numbers = set(re.findall(r"^##\s+([1-7])\.", text, re.M))
    if section_numbers != set("1234567"):
        missing = sorted(set("1234567") - section_numbers)
        fail(f"{path.name}: expected all seven README sections; missing {missing}")

    for name in BASE_LICENSES:
        if name not in text:
            fail(f"{path.name}: license matrix is missing {name}")

    if path.name == "README.zh-CN.md":
        required_docs = (
            "INSTALLATION.zh-CN.md", "ADOPTION.zh-CN.md", "LEGAL.zh-CN.md",
            "UPSTREAM.md", "PROJECT-OVERVIEW.zh-CN.md", "PROJECT-PURPOSE.zh-CN.md", "STRICT-PROFILE.zh-CN.md",
            "POLICY-DECISIONS.zh-CN.md", "EXCLUSION-REGISTER.zh-CN.md", "GOVERNANCE.md",
            "CONTRIBUTING.md", "CHANGELOG.md", "LICENSE", "MITna-cs.md",
            "NA-CS-1.0-addendum.md", "AI-SCOPE-AND-RECIPROCITY.zh-CN.md",
            f"NA-ANTHROPIC-NETWORK-{PROJECT_VERSION}-ADDENDUM.md",
            f"NA-ANTHROPIC-NETWORK-STRICT-{PROJECT_VERSION}-ADDENDUM.md",
            "LICENSE-COMPATIBILITY-MATRIX.zh-CN.md",
        )
    elif path.name == "README.md":
        required_docs = (
            "INSTALLATION.md", "ADOPTION.md", "LEGAL.md", "UPSTREAM.en.md",
            "PROJECT-OVERVIEW.md", "PROJECT-PURPOSE.md", "STRICT-PROFILE.md",
            "POLICY-DECISIONS.md", "EXCLUSION-REGISTER.md", "GOVERNANCE.md",
            "CONTRIBUTING.md", "CHANGELOG.md", "LICENSE", "MITna-cs.md",
            "NA-CS-1.0-addendum.md", "AI-SCOPE-AND-RECIPROCITY.md",
            f"NA-ANTHROPIC-NETWORK-{PROJECT_VERSION}-ADDENDUM.md",
            f"NA-ANTHROPIC-NETWORK-STRICT-{PROJECT_VERSION}-ADDENDUM.md",
            "LICENSE-COMPATIBILITY-MATRIX.md",
        )
    else:
        required_docs = (
            "INSTALLATION.md", "ADOPTION.md", "LEGAL.md", "UPSTREAM.en.md",
            "CONTRIBUTING.md", "CHANGELOG.md", "LICENSE", "MITna-cs.md",
            "NA-CS-1.0-addendum.md", "AI-SCOPE-AND-RECIPROCITY.md",
            f"NA-ANTHROPIC-NETWORK-{PROJECT_VERSION}-ADDENDUM.md",
            f"NA-ANTHROPIC-NETWORK-STRICT-{PROJECT_VERSION}-ADDENDUM.md",
        )
    for marker in (network_id, network_strict_id, "AI-SCOPE-AND-RECIPROCITY"):
        if marker not in text:
            fail(f"{path.name}: missing optional AI scope documentation marker {marker!r}")
    for link in required_docs:
        if link not in text:
            fail(f"{path.name}: documentation/legacy link missing {link}")
    if "UPSTREAM.md" not in text and "UPSTREAM.en.md" not in text:
        fail(f"{path.name}: upstream review link missing")

    if path.name not in ("README.md", "README.zh-CN.md"):
        attribution = "Based on all_license_na: " + PROJECT_URL
        if attribution not in text:
            fail(f"{path.name}: missing canonical project attribution")
        tail = text[-6000:]
        if "Qxw" not in tail or "the-shop/mitnc" not in tail:
            fail(f"{path.name}: final acknowledgements must credit Qxw and upstream")

    if path.name in ("README.md", "README.zh-CN.md"):
        for marker in (PROJECT_URL, UPSTREAM_URL, "Qxw", "LICENSE-COMPATIBILITY-MATRIX"):
            if marker not in text:
                fail(f"{path.name}: missing attribution/compatibility marker {marker!r}")
        if path.name == "README.md" and "two separate licensing tracks" not in text:
            fail("README.md: missing separate GPL/NA licensing explanation")
        if path.name == "README.zh-CN.md" and "两个独立授权轨道" not in text:
            fail("README.zh-CN.md: missing separate GPL/NA licensing explanation")

def check_project_support_docs() -> None:
    required_files = (
        "PROJECT-OVERVIEW.md",
        "PROJECT-OVERVIEW.zh-CN.md",
        "PROJECT-PURPOSE.md",
        "PROJECT-PURPOSE.zh-CN.md",
        "EXCLUSION-REGISTER.md",
        "EXCLUSION-REGISTER.zh-CN.md",
        "POLICY-DECISIONS.md",
        "POLICY-DECISIONS.zh-CN.md",
        "GOVERNANCE.md",
        "NETWORK-INDICATORS.md",
        "NETWORK-INDICATORS.zh-CN.md",
        "STRICT-PROFILE.md",
        "STRICT-PROFILE.zh-CN.md",
        "CLAUDE.md",
        "AI-SCOPE-AND-RECIPROCITY.md",
        "AI-SCOPE-AND-RECIPROCITY.zh-CN.md",
        "VERSIONING.md",
        "VERSIONING.zh-CN.md",
        "LICENSE-COMPATIBILITY-MATRIX.md",
        "LICENSE-COMPATIBILITY-MATRIX.zh-CN.md",
    )
    for name in required_files:
        path = DOCS / name
        if not path.is_file():
            fail(f"{name}: required project support document is missing")
            continue
        text = read_text(path)
        if name == "PROJECT-OVERVIEW.md":
            for marker in ("Repository map", "Acknowledgements", "LeonardoKidd", "TurtlesMaster1", "1-dcjiang", "NETWORK-INDICATORS.md", "1.1.465", "LICENSE-COMPATIBILITY-MATRIX.md"):
                if marker not in text:
                    fail(f"{name}: missing project-map/credit marker {marker!r}")
            for marker in ("no-claude/guard", "currentai-org", "CipherLaw", "CTanNH", "debug-zhang", "jiwangyihao/no-anthropic-licenses"):
                if marker not in text:
                    fail(f"{name}: missing current community credit {marker!r}")
        elif name == "PROJECT-OVERVIEW.zh-CN.md":
            for marker in ("仓库目录说明", "致谢与研究借鉴", "LeonardoKidd", "TurtlesMaster1", "1-dcjiang", "NETWORK-INDICATORS.zh-CN.md", "1.1.465", "LICENSE-COMPATIBILITY-MATRIX.zh-CN.md"):
                if marker not in text:
                    fail(f"{name}: missing project-map/credit marker {marker!r}")
            for marker in ("no-claude/guard", "currentai-org", "CipherLaw", "CTanNH", "debug-zhang", "jiwangyihao/no-anthropic-licenses"):
                if marker not in text:
                    fail(f"{name}: missing current community credit {marker!r}")
        elif name == "AI-SCOPE-AND-RECIPROCITY.md":
            markers = (f"NA-ANTHROPIC-NETWORK-{PROJECT_VERSION}", f"NA-ANTHROPIC-NETWORK-STRICT-{PROJECT_VERSION}", "#90", "#211")
            if PROJECT_VERSION is not None:
                markers = (*markers, PROJECT_VERSION)
            for marker in markers:
                if marker not in text:
                    fail(f"{name}: missing AI-scope decision marker {marker!r}")
        elif name == "AI-SCOPE-AND-RECIPROCITY.zh-CN.md":
            markers = (f"NA-ANTHROPIC-NETWORK-{PROJECT_VERSION}", f"NA-ANTHROPIC-NETWORK-STRICT-{PROJECT_VERSION}", "#90", "#211")
            if PROJECT_VERSION is not None:
                markers = (*markers, PROJECT_VERSION)
            for marker in markers:
                if marker not in text:
                    fail(f"{name}: missing AI-scope decision marker {marker!r}")
        elif name == "VERSIONING.md":
            for marker in ("X.Y.Z", "`docs/VERSION` is the authoritative source", "Each pull request contains exactly one commit", "squash", "UPSTREAM_VERSION", "Unified addendum versioning", "the complete project version"):
                if marker not in text:
                    fail(f"{name}: missing versioning-policy marker {marker!r}")
        elif name == "VERSIONING.zh-CN.md":
            for marker in ("X.Y.Z", "docs/VERSION", "每个 Pull Request 只能包含一个提交", "squash", "UPSTREAM_VERSION", "三、统一附加条款版本号", "本项目完整版本号"):
                if marker not in text:
                    fail(f"{name}: missing versioning-policy marker {marker!r}")
        elif name == "LICENSE-COMPATIBILITY-MATRIX.md":
            for marker in ("NA-1.1.466", "GPL-3.0-only", "LGPL-2.1-only", "MPL-2.0", "EPL-2.0", "CC0-1.0", "Unlicense", "not recommended"):
                if marker not in text:
                    fail(f"{name}: missing family compatibility marker {marker!r}")
        elif name == "LICENSE-COMPATIBILITY-MATRIX.zh-CN.md":
            for marker in ("NA-1.1.466", "GPL-3.0-only", "LGPL-2.1-only", "MPL-2.0", "EPL-2.0", "CC0-1.0", "Unlicense", "不建议"):
                if marker not in text:
                    fail(f"{name}: missing family compatibility marker {marker!r}")
        elif name == "PROJECT-PURPOSE.md":
            for marker in ("## 1. Purpose", "Who may benefit", "Next review date: TBD", "not a license", "does not amend any template"):
                if marker not in text:
                    fail(f"{name}: missing project-purpose marker {marker!r}")
        elif name == "PROJECT-PURPOSE.zh-CN.md":
            for marker in ("## 1. 项目目的", "预期受益对象", "下次复审日期：TBD", "不是许可证", "不修改任何模板"):
                if marker not in text:
                    fail(f"{name}: missing project-purpose marker {marker!r}")
        elif name == "STRICT-PROFILE.md":
            for marker in ("Not an Operative License", "zero-data-retention", "automatically a copyright derivative"):
                if marker not in text:
                    fail(f"{name}: missing strict-profile boundary marker {marker!r}")
        elif name == "STRICT-PROFILE.zh-CN.md":
            for marker in ("并非现行许可证", "零数据留存", "不得声称模型产生的每一个输出都自动构成"):
                if marker not in text:
                    fail(f"{name}: missing strict-profile boundary marker {marker!r}")
        elif name == "CLAUDE.md":
            for marker in ("non-binding author notice", "zero-data-retention", "cannot technically guarantee"):
                if marker not in text:
                    fail(f"{name}: missing non-binding access-notice marker {marker!r}")
        elif name == "GOVERNANCE.md":
            for marker in ("Default branch:", "Anyone may", "initiator/maintainer is the only person intended", "CODEOWNERS", "does not, by itself, prevent direct pushes"):
                if marker not in text:
                    fail(f"{name}: missing governance marker {marker!r}")
        elif name == "EXCLUSION-REGISTER.md":
            for marker in ("External fact / source record", "Rights Holder policy choice", "Unverified / evidence-limited", "## E-005", "no automatic sunset specified"):
                if marker not in text:
                    fail(f"{name}: missing exclusion-register marker {marker!r}")
        elif name == "EXCLUSION-REGISTER.zh-CN.md":
            for marker in ("外部事实 / 来源记录", "权利人政策选择", "未经核实 / 证据受限", "E-005", "E-006", "未规定自动日落"):
                if marker not in text:
                    fail(f"{name}: missing exclusion-register marker {marker!r}")
        elif name == "POLICY-DECISIONS.md":
            for marker in ("entity-based exclusion", "Work-specific", "without telemetry", "high-risk compatibility options"):
                if marker not in text:
                    fail(f"{name}: missing policy-decision marker {marker!r}")
        elif name == "POLICY-DECISIONS.zh-CN.md":
            for marker in ("按主体排除", "针对具体作品", "没有遥测", "CC0 与 Unlicense"):
                if marker not in text:
                    fail(f"{name}: missing policy-decision marker {marker!r}")
        elif name == "GOVERNANCE.md":
            for marker in ("Default branch:", "`main`", "Anyone may", "initiator/maintainer is the only person intended", "CODEOWNERS"):
                if marker not in text:
                    fail(f"{name}: missing governance marker {marker!r}")


def check_markdown_local_links() -> None:
    """Fail CI when a relative Markdown link/image points to a missing repository path."""
    link_pattern = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
    fence_pattern = re.compile(r"(?ms)^\s*(?:\x60{3}|~~~).*?^\s*(?:\x60{3}|~~~)\s*$")
    for path in ROOT.rglob("*.md"):
        if ".git" in path.parts:
            continue
        markdown = read_text(path)
        markdown = fence_pattern.sub("", markdown)
        for match in link_pattern.finditer(markdown):
            raw_target = match.group(1).strip()
            if raw_target.startswith("<") and ">" in raw_target:
                target = raw_target[1:raw_target.index(">")]
            else:
                target = raw_target.split()[0] if raw_target else ""
            if not target or target.startswith("#"):
                continue
            if re.match(r"^(?:https?:|mailto:|tel:|data:|//)", target, re.I):
                continue
            local_path = urlsplit(target).path
            if not local_path:
                continue
            candidate = (path.parent / unquote(local_path)).resolve()
            try:
                candidate.relative_to(ROOT.resolve())
            except ValueError:
                fail(f"{path.relative_to(ROOT)}: local link escapes repository: {target!r}")
                continue
            if not candidate.exists():
                fail(f"{path.relative_to(ROOT)}: broken local link {target!r}")


def main() -> int:
    global PROJECT_VERSION
    load_project_version()

    for name, spdx_id in BASE_LICENSES.items():
        path = LICENSES / name
        if not path.is_file():
            fail(f"{name}: missing current standard template")
        else:
            check_base_license(path, spdx_id)

    check_strict_templates()

    legacy_cs = LICENSES / "MITna-cs.md"
    if not legacy_cs.is_file():
        fail("MITna-cs.md: missing legacy CS-1.0 variant")
    else:
        cs_text = read_text(legacy_cs)
        for marker in (
            "LicenseRef-MITNA-CS-1.0",
            "NA-1.2 Addendum",
            "CS-1.0 Addendum",
            "LLM RESEARCH NOTICE",
            "This project involves LLM research",
        ):
            if marker not in cs_text:
                fail(f"MITna-cs.md: missing legacy marker {marker!r}")

    cs_addendum = LICENSES / "NA-CS-1.0-addendum.md"
    if not cs_addendum.is_file():
        fail("NA-CS-1.0-addendum.md: missing")
    else:
        cs_text = read_text(cs_addendum)
        for marker in ("LicenseRef-NA-CS-1.0", "NA-1.2", "CS-1.0 Addendum"):
            if marker not in cs_text:
                fail(f"NA-CS-1.0-addendum.md: missing marker {marker!r}")

    for name in README_FILES:
        path = ROOT / name
        if not path.is_file():
            fail(f"{name}: missing")
        else:
            check_readme(path)

    check_project_support_docs()

    # Traditional Chinese landing summary is intentionally not counted as a full translation.
    zh_tw = READMES / "README.zh-TW.md"
    if not zh_tw.is_file():
        fail("README.zh-TW.md: Traditional Chinese landing summary is missing")
    else:
        zh_tw_text = read_text(zh_tw)
        for marker in (
            "# all_license_na", "README.zh-CN.md", f"NA-{PROJECT_VERSION}",
            f"NA-STRICT-{PROJECT_VERSION}", "EXCLUSION-REGISTER.zh-CN.md",
            "GOVERNANCE.md", "source-available", PROJECT_VERSION or "",
            f"NA-ANTHROPIC-NETWORK-{PROJECT_VERSION}",
            f"NA-ANTHROPIC-NETWORK-STRICT-{PROJECT_VERSION}",
            "不設最低比例", "不會只因閉源而被禁止",
        ):
            if marker not in zh_tw_text:
                fail(f"README.zh-TW.md: missing landing-summary marker {marker!r}")
        if len(zh_tw_text) < 1500:
            fail("README.zh-TW.md: landing summary is unexpectedly short")
    en_pointer = READMES / "README.en.md"
    if not en_pointer.is_file():
        fail("README.en.md: English compatibility entry point is missing")
    else:
        en_text = read_text(en_pointer)
        for marker in (
            PROJECT_VERSION or "", "../README.md", "AI-SCOPE-AND-RECIPROCITY.md",
            f"NA-ANTHROPIC-NETWORK-{PROJECT_VERSION}",
        ):
            if marker not in en_text:
                fail(f"README.en.md: missing compatibility-entry marker {marker!r}")
    tests_path = ROOT / "tests" / "test_installation_examples.py"
    if not tests_path.is_file():
        fail("tests/test_installation_examples.py: offline installer regression suite is missing")
    else:
        tests_text = read_text(tests_path)
        for marker in ("test_existing_license_is_never_overwritten_or_downloaded",
                       "test_destination_created_during_download_is_not_overwritten",
                       "test_strict_template_pair_is_validated_with_strict_marker"):
            if marker not in tests_text:
                fail(f"tests/test_installation_examples.py: missing test {marker!r}")

    for name in ("CC0-1.0_NA.md", "CC0-1.0_NA_STRICT.md",
                 "Unlicense_NA.md", "Unlicense_NA_STRICT.md"):
        path = LICENSES / name
        if not path.is_file():
            fail(f"{name}: missing high-risk reference template")
        else:
            template_text = read_text(path)
            if "Public-domain compatibility warning" not in template_text:
                fail(f"{name}: missing public-domain compatibility warning")
            if "not recommended" not in template_text.lower():
                fail(f"{name}: missing not-recommended status for enforceable exclusion")

    if PROJECT_VERSION is None:
        fail("VERSION: cannot validate the current strict network-indicator schedule")
    else:
        current_strict_addendum = f"NA-STRICT-{PROJECT_VERSION}-ADDENDUM.md"
        requirements = {
            current_strict_addendum: (
                "2.6 **No knowing use of crawler-derived copies",
                "9.3 **Network indicators are evidentiary aids",
                "Schedule A — Dated network and service indicators (2026-12-21)",
                "216.73.216.0/22", "AS4167", "209.249.57.0/24",
                "2607:6bc0:11::/48", "claude.googleapis.com",
                "34.162.46.92/32", "https://claude.com/.well-known/sail",
                "__usage_ai-training",
            ),
        }
        for name, markers in requirements.items():
            path = LICENSES / name
            if not path.is_file():
                fail(f"{name}: missing")
                continue
            support_text = read_text(path)
            for marker in markers:
                if marker not in support_text:
                    fail(f"{name}: missing network-scope marker {marker!r}")

    for name, markers in {
        "NETWORK-INDICATORS.md": (
            "What Robotic actually contains", "does not contain a comprehensive list",
            "geri4/robotic", "robots.txt", "false positives", "GitHub-hosted repository",
        ),
        "NETWORK-INDICATORS.zh-CN.md": (
            "Robotic 项目实际包含什么", "并没有提供完整的爬虫网站域名清单",
            "geri4/robotic", "robots.txt", "误报", "GitHub 托管仓库",
        ),
    }.items():
        path = DOCS / name
        if not path.is_file():
            fail(f"{name}: missing")
            continue
        support_text = read_text(path)
        for marker in markers:
            if marker not in support_text:
                fail(f"{name}: missing network-scope marker {marker!r}")
    for name, markers in {
        "ADOPTION.md": (
            "User-agent: ClaudeBot", "User-agent: Claude-User",
            "User-agent: Claude-SearchBot", "__usage_ai-training",
            "Claude-Agent", "SAIL feed", "IETF draft",
        ),
        "ADOPTION.zh-CN.md": (
            "User-agent: ClaudeBot", "User-agent: Claude-User",
            "User-agent: Claude-SearchBot", "__usage_ai-training",
            "Claude-Agent", "SAIL Feed", "IETF 草案",
        ),
        "GOVERNANCE.md": ("public and accepts community participation", "`main`", "CODEOWNERS"),
    }.items():
        path = DOCS / name
        if not path.is_file():
            fail(f"{name}: missing")
            continue
        text_value = read_text(path)
        for marker in markers:
            if marker not in text_value:
                fail(f"{name}: missing current governance/adoption marker {marker!r}")
    for name, markers in {
        "LEGAL.md": ("Worked example: mixed-license history", "Separately authorized prototype", "exact snapshot commit"),
        "LEGAL.zh-CN.md": ("示例：混合许可证历史与单独授权的快照", "单独授权的原型", "准确快照 Commit"),
        "UPSTREAM.en.md": ("## 11. Latest delta", "PR #62", "Issue #52", "fix/harden-license-installer"),
        "UPSTREAM.md": ("## 11. 最新更新", "PR #62", "Issue #52", "fix/harden-license-installer"),
    }.items():
        path = DOCS / name
        if not path.is_file():
            fail(f"{name}: missing")
            continue
        support_text = read_text(path)
        for marker in markers:
            if marker not in support_text:
                fail(f"{name}: missing current review marker {marker!r}")

    if PROJECT_VERSION is None:
        fail("VERSION: cannot validate installer edition markers")
    else:
        strict_label = f"NA-STRICT-{PROJECT_VERSION}"
        strict_heading = f"{strict_label} Addendum"
        strict_ref = f"LicenseRef-MITNA-Strict-{PROJECT_VERSION}"
        installer_requirements = {
            "INSTALLATION.md": (
                "MIT_NA_STRICT.md", "Move-Item", "NoClobber",
                "Do not download directly to `LICENSE`",
                "FILE must be a plain template filename",
            ),
            "INSTALLATION.zh-CN.md": (
                "MIT_NA_STRICT.md", "Move-Item", "NoClobber",
                "不要使用 `curl -o LICENSE`", "FILE 必须是模板文件名",
            ),
        }
        for name, extra_markers in installer_requirements.items():
            path = DOCS / name
            if not path.is_file():
                fail(f"{name}: missing")
                continue
            install_text = read_text(path)
            markers = (*extra_markers, strict_ref, strict_heading, f'expected.endswith("Strict-{PROJECT_VERSION}")')
            for marker in markers:
                if marker not in install_text:
                    fail(f"{name}: missing safe strict-install marker {marker!r}")
            if re.search(r"^\s*curl\s+.*\s-o\s+LICENSE\s*$", install_text, re.M):
                fail(f"{name}: unsafe direct download command to LICENSE must not be documented")
    license_path = ROOT / "LICENSE"
    if not license_path.is_file():
        fail("LICENSE: missing")
    else:
        license_text = read_text(license_path)
        for marker in (
            "GNU GENERAL PUBLIC LICENSE",
            "Version 3, 29 June 2007",
            "Copyright (C) 2007 Free Software Foundation, Inc.",
        ):
            if marker not in license_text:
                fail(f"LICENSE: missing {marker!r}")
        if "GNU AFFERO GENERAL PUBLIC LICENSE" in license_text or "Version 3, 19 November 2007" in license_text:
            fail("LICENSE: root project license still contains AGPL-3.0")
        official = load_spdx_text("GPL-3.0-only")
        if official is not None and normalize_license_for_comparison(license_text) != normalize_license_for_comparison(official):
            fail("LICENSE: GPL-3.0-only text differs from official SPDX text beyond the explicitly normalized notice/link variants")

    legacy_english = READMES / "README.en.md"
    if not legacy_english.is_file():
        fail("README.en.md: compatibility entry point is missing")
    elif "README.md" not in read_text(legacy_english):
        fail("README.en.md: compatibility entry point must link to README.md")

    legal_path = DOCS / "LEGAL.md"
    if not legal_path.is_file():
        fail("LEGAL.md: missing")
    else:
        legal_text = read_text(legal_path)
        for marker in (
            "GPL-3.0-only",
            f"LicenseRef-GPL-3.0NA-{PROJECT_VERSION}",
            "Sections 7 and 10",
            "cumulative terms that can be stacked without conflict",
            "CS-1.0 is a separately opted-in source-sharing obligation",
        ):
            if marker not in legal_text:
                fail(f"LEGAL.md: missing licensing-boundary marker {marker!r}")

    # Main project governance is discoverable from the primary entry pages.
    for name, markers in {
        "README.md": ("GOVERNANCE.md", "EXCLUSION-REGISTER.md", "POLICY-DECISIONS.md", "PROJECT-PURPOSE.md"),
        "README.zh-CN.md": ("GOVERNANCE.md", "EXCLUSION-REGISTER.zh-CN.md", "POLICY-DECISIONS.zh-CN.md", "PROJECT-PURPOSE.zh-CN.md"),
        ".github/pull_request_template.md": ("GOVERNANCE.md", "python3 -m unittest discover -s tests -v"),
        ".github/CODEOWNERS": ("@48ytw4q7zg-sudo",),
    }.items():
        path = (
            ROOT / name if name.startswith(".github/") or name == "README.md"
            else READMES / name if name == "README.zh-CN.md"
            else ROOT / name
        )
        if not path.is_file():
            fail(f"{name}: missing")
            continue
        text_value = read_text(path)
        for marker in markers:
            if marker not in text_value:
                fail(f"{name}: missing governance entry marker {marker!r}")

    for name in ("UPSTREAM.md", "UPSTREAM.en.md"):
        path = DOCS / name
        if not path.is_file():
            fail(f"{name}: missing")
        else:
            upstream_text = read_text(path)
            for marker in (
                "#50", "#52", "#53", "#59", "#58", "#54", "#43",
                "#89", "#90", "#108", "#111", "#85", "#92",
                "#62", "#73", "#57", "#74", "#95", "#122", "#156", "#154", "#155",
                "#143", "#145", "#144", "#140", "#134", "#15", "#16",
                "gcore-exports", "PURPOSE-TEMPLATE", "LICENSE-SCANNER-COMPATIBILITY",
                "PROJECT-PURPOSE", "#171", "#146", "MIT-No-Proprietary-AI", "ai-copyleft-license",
                "MITNC-1.1", "No Capture", "#233", "#227", "#212", "#208", "#182",
                "#211", "#234", "#163", "#180", "#217", "#195", "#175", "#220", "#201", "#214", "#230", "#202", "#231", "#228", "PNAL", "ISC_NA.md", "Zlib_NA.md",
                "ae1b101", "2026-12-28", "2026-12-29", "TDMRep", "templates/tdmrep.json", "#234", "#235", "837d17e", "ajowens001", "NA-ANTHROPIC-NETWORK-1.0", "NA-ANTHROPIC-NETWORK-STRICT-1.0", "## 18.", "## 19.", "## 20.", "#199", "#210", "#220", "#237", "anyone-but-anthropic/skills", "NA-1.1.466", "NA-STRICT-1.1.466", "LICENSE-COMPATIBILITY-MATRIX.md",
                "CTanNH/mit-minus", "wwxxzz666/open-knowledge-mitnc",
                "manuelpaulo/awesome-mitnc", "no-claude/guard",
                "nagisanzenin/mitnc-pulse", "alesha-pro/mitnc-radar",
            ):
                if marker not in upstream_text:
                    fail(f"{name}: missing upstream review item {marker}")

    for name, markers in {
        "ADOPTION.md": ("TDMRep", "ODRL JSON/JSON-LD", "text/plain", "no-claude/guard", "scrub-history", "cloud reseller"),
        "ADOPTION.zh-CN.md": ("TDMRep", "ODRL JSON/JSON-LD", "text/plain", "no-claude/guard", "scrub-history", "云转售商"),
        "LICENSE-SCANNER-COMPATIBILITY.md": (
            "exact", "LicenseRef", "Issue #154", "scanner", "SBOM", "PNAL", "ISC", "zlib",
        ),
        "LICENSE-SCANNER-COMPATIBILITY.zh-CN.md": (
            "LicenseRef", "Issue #154", "扫描器", "SBOM", "PNAL", "ISC", "zlib",
        ),
        "PURPOSE-TEMPLATE.md": (
            "Who is expected to benefit", "What evidence would count as failure",
            "does not change the operative terms", "optional blank worksheet",
        ),
        "PURPOSE-TEMPLATE.zh-CN.md": (
            "预期谁会受益", "什么证据可以说明项目失败", "不是任何许可证模板的一部分",
        ),
        "PROJECT-PURPOSE.md": (
            "## 1. Purpose", "Who may benefit", "Next review date: TBD",
            "does not amend any template",
        ),
        "PROJECT-PURPOSE.zh-CN.md": (
            "## 1. 项目目的", "预期受益对象", "下次复审日期：TBD",
            "不修改任何模板",
        ),
    }.items():
        path = DOCS / name
        if not path.is_file():
            fail(f"{name}: missing")
            continue
        guide_text = read_text(path)
        for marker in markers:
            if marker not in guide_text:
                fail(f"{name}: missing adopter-guide marker {marker!r}")

    check_tdmrep_template()
    check_anthropic_network_addenda()
    check_markdown_local_links()

    for warning in warnings:
        print(f"WARN: {warning}")
    if errors:
        print("\nValidation failed:", file=sys.stderr)
        for error in errors:
            print(f"  - {error}", file=sys.stderr)
        return 1
    print(
        f"OK: {len(BASE_LICENSES)} standard and {len(BASE_LICENSES)} strict project-versioned templates, legacy CS-1.0/NA-1.2, "
        f"{len(README_FILES)} full localized READMEs, project guides, strict-profile notes, "
        f"upstream research, TDMRep manifest, {PROJECT_VERSION} addenda, VERSION and GPL-3.0-only LICENSE validated"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
