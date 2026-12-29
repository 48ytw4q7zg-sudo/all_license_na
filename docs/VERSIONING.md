# Project versioning policy

This document defines the authoritative version-numbering and commit workflow for `all_license_na`.

## Version format

The project version has exactly three numeric components:

```text
X.Y.N
```

- **`X.Y` — upstream baseline:** the major/minor series of the current official upstream MITNC license baseline. The current upstream baseline is MITNC **1.1**, so this project's prefix is `1.1`.
- **`N` — project repository commit count:** the total number of commits reachable from the versioned repository `HEAD`, calculated by `git rev-list --count HEAD`. It counts the complete Git history reachable from this repository, including commits inherited from the fork's upstream ancestry. It is not a release number, date, tag number or manually chosen maintenance counter.

For example, when the versioned commit is the 464th commit reachable from this repository, the project version is `1.1.464`.

The third component is monotonic across upstream baseline changes. If the upstream baseline later moves from `1.1` to `1.2`, the project version becomes `1.2.N`; the commit counter is not reset.

## One commit, one version increment

Every commit that enters `main` must carry the version corresponding to that commit's own history count. Documentation-only, code, test, configuration, metadata and license-catalog maintenance commits all count. No category of project commit is exempt.

To keep the counter unambiguous:

1. **One pull request contains exactly one commit.** Put all files for that change into that single commit; do not stack multiple commits in one PR.
2. **Merge pull requests with squash.** One merged PR must create exactly one new commit on `main`. Do not use merge-commit or rebase merge for this repository's normal contribution path.
3. **Update `docs/VERSION` in the same commit.** If the current base has `C` reachable commits, the one commit in the PR must set `N = C + 1`.
4. **Do not merge a stale or multi-commit PR.** Rebase/update it to the latest `main`, retain one commit, and recalculate the version before merging.
5. **Direct pushes to `main` are also one commit at a time** and must include the corresponding `docs/VERSION` update.

The CI workflow fetches full history, verifies the exact commit count, and rejects a pull request or push that contains anything other than one new commit. The validator compares `docs/VERSION` to `X.Y.(git rev-list --count HEAD)`. The version must not be guessed or incremented independently of Git history.

## Updating the upstream baseline

The `UPSTREAM_VERSION` constant in `.github/scripts/validate.py` records the current official upstream major/minor baseline. When the official upstream license baseline changes, update that constant, this document, current project-version references and `docs/VERSION` together in one single-commit change. Keep `N` equal to the new commit's repository-wide reachable commit count.

A new project version does not claim that upstream has released the same version, and does not by itself create a Git tag or GitHub Release.

## Canonical files

- `docs/VERSION` is the single authoritative current project-version value.
- `docs/CHANGELOG.md` records the reason for each versioned change.
- The root README, localized README pages and project overview pages display the current value.
- `.github/scripts/validate.py` and `.github/workflows/validate.yml` enforce the format and one-commit workflow.

## Initial alignment

Before this policy commit, the main branch had 463 reachable commits while `docs/VERSION` still contained the legacy local counter `1.1.461`. This policy change is the next single commit and therefore uses `1.1.464`. Earlier changelog entries are retained as historical records.
