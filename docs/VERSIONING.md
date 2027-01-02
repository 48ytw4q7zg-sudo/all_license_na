# Project versioning and unified addendum policy

This is the authoritative versioning policy for `all_license_na`. `docs/VERSION` is the authoritative source for the current project version.

## 1. Project version format

The project version has exactly three numeric components:

```text
X.Y.Z
```

- **`X.Y` is the current official upstream major.minor baseline.** It follows the official MITNC license baseline maintained by `the-shop/mitnc`. The currently reviewed upstream baseline is `1.1`.
- **`Z` is an explicitly maintained patch/release component.** It is not derived from Git commit counts, timestamps, branch names, or the number of commits. Internal maintenance commits do not automatically change the published project version.

The current project version is recorded in `docs/VERSION` (**`1.1.471`**). Validator, test, and documentation maintenance commits do not automatically change the published license version.

When the upstream baseline moves from `1.1` to `1.2`, the first two components follow that baseline; the patch component is selected explicitly for the next project release and is not derived from Git history.

## 2. Version updates and commit policy

A project version changes when a project release is prepared, not on every Git commit. Update `docs/VERSION` for a release, then run `.github/scripts/sync_version.py --new-version X.Y.Z --date YYYY-MM-DD`. The tool preflights the four canonical addenda and all 30 templates, preserves Original License Text sections, and prepares current documentation updates. Review the entire diff and commit the complete matrix in one release commit. Internal validator, test, translation, and documentation maintenance does not automatically require a project-version bump.

Release-version synchronization applies to every current template and language when a release changes the version; ordinary maintenance commits are not release events.

To make the rule deterministic:

1. Each pull request contains exactly one commit.
2. Each pull request is merged with **squash**. Do not use merge commits or rebase merge for the normal contribution path.
3. The pull request must be based on the latest `main`; stale or multi-commit pull requests must be refreshed and reduced to one commit.
4. Direct pushes to `main`, if permitted by repository settings, must also be one commit at a time; update `docs/VERSION` only when making a release.
5. CI checks that `docs/VERSION` is a valid three-component version and that its major/minor prefix matches `UPSTREAM_VERSION`. Each pull request contains exactly one commit; the commit-count policy is independent from release versioning.

A project version does not imply a Git tag, GitHub Release or matching upstream release.

## 3. Unified addendum versioning

The complete project version is also the version of **every current project-authored addendum**. The version suffix is always the complete project version, with no independent per-addendum counter. Addenda must not have independent minor or patch counters.

For project version `X.Y.Z`, the current editions are named:

- Standard profile: `NA-X.Y.Z`
- Strict profile: `NA-STRICT-X.Y.Z`
- Optional standard Anthropic network extension: `NA-ANTHROPIC-NETWORK-X.Y.Z`
- Optional strict Anthropic network extension: `NA-ANTHROPIC-NETWORK-STRICT-X.Y.Z`

For this release, the four canonical files are:

- `licenses/NA-1.1.471-ADDENDUM.md`
- `licenses/NA-STRICT-1.1.471-ADDENDUM.md`
- `licenses/NA-ANTHROPIC-NETWORK-1.1.471-ADDENDUM.md`
- `licenses/NA-ANTHROPIC-NETWORK-STRICT-1.1.471-ADDENDUM.md`

The standard and strict profiles remain separate opt-in alternatives. They use the same project version, but they are not stacked on one copy of a Work. The optional network extension is a separate additional module and must be paired only with its corresponding current base profile.

## 4. Mandatory atomic synchronization on every version change

Every project version change must update all affected version references in one commit. In particular, a release-version change must synchronize:

- `docs/VERSION` and the changelog;
- both canonical base addendum files and their versioned filenames;
- both optional Anthropic network addenda and their versioned filenames;
- all 15 standard and all 15 strict complete template files;
- every affected `SPDX-License-Identifier: LicenseRef-...` value;
- README files in every supported language, project overview, legal/adoption/strict-profile/scope documentation and installation instructions;
- shell and PowerShell installer examples, expected identifiers and addendum-heading checks;
- validator code and tests.

All 15 standard templates must contain the standard canonical addendum byte-for-byte. All 15 strict templates must contain the strict canonical addendum byte-for-byte. The validator must reject a missing template, a mixed version, a mismatched LicenseRef, or a template whose original official license section differs from the pinned SPDX source.

Do not update only the MIT template or one language README. A release is incomplete until the whole 30-template matrix and all references are synchronized.

## 5. Official source text versus project-authored text

The upstream/original license section in each complete template must remain verbatim. Only the project-authored addendum may be changed when the project version advances. Keep the two layers visibly separated and attribute the original license to its respective steward.

Versioned canonical addendum master files are retained in the repository. Older complete template contents remain recoverable from Git history; do not rewrite old commits or claim that a newer version retroactively changes an earlier grant.

## 6. Updating the upstream baseline

`.github/scripts/validate.py` contains `UPSTREAM_VERSION`, which records the official upstream `X.Y` baseline. Change it only after checking the official upstream license source and current release status. When it changes, update this policy and every current project-version reference in the same one-commit change; do not derive project versions from Git commit counts.

## 7. Authoritative files and enforcement

- `docs/VERSION`: the one authoritative current project version.
- `docs/VERSIONING.md` and `docs/VERSIONING.zh-CN.md`: this policy in English and Simplified Chinese.
- `licenses/NA-X.Y.Z-ADDENDUM.md` and `licenses/NA-STRICT-X.Y.Z-ADDENDUM.md`: canonical standard and strict addenda for the current version.
- `.github/scripts/validate.py`: validates the explicit `docs/VERSION` source, all 30 templates, exact canonical addendum copies, LicenseRefs, upstream source text and documentation.
- `.github/workflows/validate.yml`: fetches full history and enforces one commit per change.

This policy is binding on the repository's maintenance process. It is not itself a license grant or a legal opinion.
