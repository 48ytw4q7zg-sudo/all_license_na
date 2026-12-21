#!/usr/bin/env python3
"""Validate the repository license and distinguish current NA-1.3 from legacy CS-1.0."""

from __future__ import annotations

import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PROJECT_URL = "https://github.com/48ytw4q7zg-sudo/all_license_na"
UPSTREAM_URL = "https://github.com/the-shop/mitnc"
PROJECT_VERSION = "1.3.1"

README_FILES = [
    "README.md", "README.zh-CN.md", "README.hi.md", "README.es.md",
    "README.ar.md", "README.fr.md", "README.bn.md", "README.pt.md",
    "README.id.md", "README.ur.md",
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
}

BASE_MARKERS = [
    "Author of this NA edition: Qxw",
    "NA-1.3 Addendum",
    "5. NOTICE, REDISTRIBUTION AND FLOW-DOWN.",
    "2.3 No owner self-attestation",
    "2.5 Hidden routing",
    "10. LLM PROCESSING NOTICE.",
    "This license restricts the use of Anthropic/Claude systems to access or process the covered material.",
    "Original license text: the corresponding upstream license text is reproduced verbatim from the SPDX License List",
    "NA-1.3 revision:",
]

errors: list[str] = []
warnings: list[str] = []


def fail(message: str) -> None:
    errors.append(message)


def read_text(path: Path) -> str:
    data = path.read_bytes()
    if data.startswith(b"\xef\xbb\xbf"):
        fail(f"{path.relative_to(ROOT)}: UTF-8 BOM found")
    if b"\r\n" in data:
        fail(f"{path.relative_to(ROOT)}: CRLF found; use LF")
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError as exc:
        fail(f"{path.relative_to(ROOT)}: invalid UTF-8: {exc}")
        return ""


def fetch_spdx(spdx_id: str) -> str | None:
    url = (
        "https://raw.githubusercontent.com/spdx/license-list-data/main/text/"
        f"{spdx_id}.txt"
    )
    request = urllib.request.Request(
        url, headers={"User-Agent": "all_license_na-validator"}
    )
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            return response.read().decode("utf-8").rstrip("\n")
    except Exception as exc:
        warnings.append(
            f"could not fetch {spdx_id} from SPDX ({exc}); verbatim check skipped"
        )
        return None


def check_base_license(path: Path, spdx_id: str) -> None:
    text = read_text(path)
    for marker in BASE_MARKERS:
        if marker not in text:
            fail(f"{path.name}: missing NA-1.3 marker {marker!r}")
    identifier = re.search(r"^SPDX-License-Identifier: (LicenseRef-[^\s]+)$", text, re.M)
    if not identifier or not identifier.group(1).endswith("NA-1.3"):
        fail(f"{path.name}: expected a custom SPDX LicenseRef ending in NA-1.3")
    original = fetch_spdx(spdx_id)
    if original is not None and original not in text:
        fail(f"{path.name}: original SPDX text for {spdx_id} is not reproduced verbatim")


def check_readme(path: Path) -> None:
    text = read_text(path)

    minimum_length = 15000 if path.name not in ("README.md", "README.zh-CN.md") else 10000
    if len(text) < minimum_length:
        fail(
            f"{path.name}: {len(text)} characters; expected at least "
            f"{minimum_length} for a full README"
        )

    if PROJECT_VERSION not in text:
        fail(f"{path.name}: missing project version {PROJECT_VERSION}")
    if "GPL-3.0-only" not in text:
        fail(f"{path.name}: missing project GPL-3.0-only statement")
    if "LicenseRef-GPL-3.0NA-1.3" not in text:
        fail(f"{path.name}: missing separate GPL-3.0NA-1.3 custom LicenseRef")
    if "NA-1.3" not in text:
        fail(f"{path.name}: current base-template edition is not documented")

    first = text.splitlines()[0] if text.splitlines() else ""
    for name in README_FILES:
        # The current language is bold text rather than a link to itself on localized pages.
        if name != path.name and name not in first:
            fail(f"{path.name}: first-line language menu missing {name}")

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
            "UPSTREAM.md", "PROJECT-OVERVIEW.zh-CN.md", "STRICT-PROFILE.zh-CN.md",
            "CONTRIBUTING.md", "CHANGELOG.md", "LICENSE", "MITna-cs.md",
            "NA-CS-1.0-addendum.md",
        )
    elif path.name == "README.md":
        required_docs = (
            "INSTALLATION.md", "ADOPTION.md", "LEGAL.md", "UPSTREAM.en.md",
            "PROJECT-OVERVIEW.md", "STRICT-PROFILE.md",
            "CONTRIBUTING.md", "CHANGELOG.md", "LICENSE", "MITna-cs.md",
            "NA-CS-1.0-addendum.md",
        )
    else:
        required_docs = (
            "INSTALLATION.md", "ADOPTION.md", "LEGAL.md", "UPSTREAM.en.md",
            "CONTRIBUTING.md", "CHANGELOG.md", "LICENSE", "MITna-cs.md",
            "NA-CS-1.0-addendum.md",
        )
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
        for marker in (PROJECT_URL, UPSTREAM_URL, "Qxw"):
            if marker not in text:
                fail(f"{path.name}: missing attribution marker {marker!r}")
        if path.name == "README.md" and "two separate licensing tracks" not in text:
            fail("README.md: missing separate GPL/NA licensing explanation")
        if path.name == "README.zh-CN.md" and "两个独立授权轨道" not in text:
            fail("README.zh-CN.md: missing separate GPL/NA licensing explanation")


def check_project_support_docs() -> None:
    required_files = (
        "PROJECT-OVERVIEW.md",
        "PROJECT-OVERVIEW.zh-CN.md",
        "STRICT-PROFILE.md",
        "STRICT-PROFILE.zh-CN.md",
        "CLAUDE.md",
    )
    for name in required_files:
        path = ROOT / name
        if not path.is_file():
            fail(f"{name}: required project support document is missing")
            continue
        text = read_text(path)
        if name == "PROJECT-OVERVIEW.md":
            for marker in ("Repository map", "Acknowledgements", "LeonardoKidd", "TurtlesMaster1", "1-dcjiang"):
                if marker not in text:
                    fail(f"{name}: missing project-map/credit marker {marker!r}")
        elif name == "PROJECT-OVERVIEW.zh-CN.md":
            for marker in ("仓库目录说明", "致谢与研究借鉴", "LeonardoKidd", "TurtlesMaster1", "1-dcjiang"):
                if marker not in text:
                    fail(f"{name}: missing project-map/credit marker {marker!r}")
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


def main() -> int:
    version_path = ROOT / "VERSION"
    if not version_path.is_file():
        fail("VERSION: missing")
    else:
        version = read_text(version_path).strip()
        if not re.fullmatch(r"\d+\.\d+\.\d+", version):
            fail("VERSION: expected exactly three dot-separated numeric components")
        if version != PROJECT_VERSION:
            fail(f"VERSION: expected exactly {PROJECT_VERSION}; got {version!r}")

    for name, spdx_id in BASE_LICENSES.items():
        path = ROOT / name
        if not path.is_file():
            fail(f"{name}: missing base NA-1.3 template")
        else:
            check_base_license(path, spdx_id)

    legacy_cs = ROOT / "MITna-cs.md"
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

    cs_addendum = ROOT / "NA-CS-1.0-addendum.md"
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

    license_path = ROOT / "LICENSE"
    if not license_path.is_file():
        fail("LICENSE: missing")
    else:
        license_text = read_text(license_path)
        for marker in (
            "SPDX-License-Identifier: GPL-3.0-only",
            "GNU GENERAL PUBLIC LICENSE",
            "Version 3, 29 June 2007",
            "Copyright (c) 2026 Qxw",
        ):
            if marker not in license_text:
                fail(f"LICENSE: missing {marker!r}")
        if "GNU AFFERO GENERAL PUBLIC LICENSE" in license_text or "Version 3, 19 November 2007" in license_text:
            fail("LICENSE: root project license still contains AGPL-3.0")
        official = fetch_spdx("GPL-3.0-only")
        if official is not None and official not in license_text:
            fail("LICENSE: GPL-3.0-only text is not reproduced verbatim")

    legacy_english = ROOT / "README.en.md"
    if not legacy_english.is_file():
        fail("README.en.md: compatibility entry point is missing")
    elif "README.md" not in read_text(legacy_english):
        fail("README.en.md: compatibility entry point must link to README.md")

    legal_path = ROOT / "LEGAL.md"
    if not legal_path.is_file():
        fail("LEGAL.md: missing")
    else:
        legal_text = read_text(legal_path)
        for marker in (
            "GPL-3.0-only",
            "LicenseRef-GPL-3.0NA-1.3",
            "Sections 7 and 10",
            "cumulative terms that can be stacked without conflict",
            "CS-1.0 is a separately opted-in source-sharing obligation",
        ):
            if marker not in legal_text:
                fail(f"LEGAL.md: missing licensing-boundary marker {marker!r}")

    for name in ("UPSTREAM.md", "UPSTREAM.en.md"):
        path = ROOT / name
        if not path.is_file():
            fail(f"{name}: missing")
        else:
            upstream_text = read_text(path)
            for marker in (
                "#50", "#52", "#53", "#59", "#58", "#54", "#43",
                "#89", "#90", "#108", "#111", "#85", "#92",
            ):
                if marker not in upstream_text:
                    fail(f"{name}: missing upstream review item {marker}")

    for warning in warnings:
        print(f"WARN: {warning}")
    if errors:
        print("\nValidation failed:", file=sys.stderr)
        for error in errors:
            print(f"  - {error}", file=sys.stderr)
        return 1
    print(
        f"OK: {len(BASE_LICENSES)} NA-1.3 base templates, legacy CS-1.0/NA-1.2, "
        f"{len(README_FILES)} full localized READMEs, project guides, strict-profile notes, "
        "upstream research, VERSION and GPL-3.0-only LICENSE validated"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
