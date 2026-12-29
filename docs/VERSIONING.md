# Project versioning and unified addendum policy

This is the authoritative versioning policy for `all_license_na`.

## 1. Project version format

The project version has exactly three numeric components:

```text
X.Y.N
```

- **`X.Y` is the current official upstream major.minor baseline.** It follows the official MITNC license baseline maintained by `the-shop/mitnc`. The currently reviewed upstream baseline is `1.1`.
- **`N` is this repository's complete reachable Git commit count.** It is calculated by `git rev-list --count HEAD`. It counts the full history reachable from the versioned commit, including inherited upstream ancestry. It is not an independently maintained counter, date, tag, release number or count of only local changes.

The current main branch baseline before this change is `1.1.465`. This change is exactly one commit after it, so the project version for this change is **`1.1.466`**.

When upstream moves from `1.1` to `1.2`, the first two components become `1.2`; the third component continues to be the full reachable commit count and is never reset.

## 2. Every commit increments the project version

Every commit that enters `main` must update `docs/VERSION` in that same commit. If the parent commit has `N` reachable commits, the new commit must write `X.Y.(N+1)`.

This applies to every kind of change: license text, documentation, translations, tests, scripts, metadata, workflows, configuration and repository maintenance. No commit category is exempt.

To make the rule deterministic:

1. Each pull request contains exactly one commit.
2. Each pull request is merged with **squash**. Do not use merge commits or rebase merge for the normal contribution path.
3. The pull request must be based on the latest `main`; stale or multi-commit pull requests must be refreshed and reduced to one commit.
4. Direct pushes to `main`, if permitted by repository settings, must also be one commit at a time and must include the version update.
5. CI fetches the full Git history, checks the one-commit rule and rejects any `docs/VERSION` value that differs from `UPSTREAM_VERSION + git rev-list --count HEAD`.

A project version does not imply a Git tag, GitHub Release or matching upstream release.

## 3. Unified addendum versioning

The complete project version is also the version of **every current project-authored addendum**. The version suffix is always the complete project version, with no independent per-addendum counter. Addenda must not have independent minor or patch counters.

For project version `X.Y.N`, the current editions are named:

- Standard profile: `NA-X.Y.N`
- Strict profile: `NA-STRICT-X.Y.N`
- Optional standard Anthropic network extension: `NA-ANTHROPIC-NETWORK-X.Y.N`
- Optional strict Anthropic network extension: `NA-ANTHROPIC-NETWORK-STRICT-X.Y.N`

For this release, the four canonical files are:

- `licenses/NA-1.1.465-ADDENDUM.md`
- `licenses/NA-STRICT-1.1.465-ADDENDUM.md`
- `licenses/NA-ANTHROPIC-NETWORK-1.1.465-ADDENDUM.md`
- `licenses/NA-ANTHROPIC-NETWORK-STRICT-1.1.465-ADDENDUM.md`

The standard and strict profiles remain separate opt-in alternatives. They use the same project version, but they are not stacked on one copy of a Work. The optional network extension is a separate additional module and must be paired only with its corresponding current base profile.

## 4. Mandatory atomic synchronization on every commit

Every project commit must update all affected version references in one commit. In particular, a release-version change must synchronize:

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

`.github/scripts/validate.py` contains `UPSTREAM_VERSION`, which records the official upstream `X.Y` baseline. Change it only after checking the official upstream license source and current release status. When it changes, update this policy and every current project-version reference in the same one-commit change; keep `N` equal to the reachable repository commit count.

## 7. Authoritative files and enforcement

- `docs/VERSION`: the one authoritative current project version.
- `docs/VERSIONING.md` and `docs/VERSIONING.zh-CN.md`: this policy in English and Simplified Chinese.
- `licenses/NA-X.Y.N-ADDENDUM.md` and `licenses/NA-STRICT-X.Y.N-ADDENDUM.md`: canonical standard and strict addenda for the current version.
- `.github/scripts/validate.py`: validates commit-count versioning, all 30 templates, exact canonical addendum copies, LicenseRefs, upstream source text and documentation.
- `.github/workflows/validate.yml`: fetches full history and enforces one commit per change.

This policy is binding on the repository's maintenance process. It is not itself a license grant or a legal opinion.
