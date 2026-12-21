# Repository Governance and Contribution Model

**Repository:** [48ytw4q7zg-sudo/all_license_na](https://github.com/48ytw4q7zg-sudo/all_license_na)  
**Default branch:** `main`  
**Visibility:** Public  
**Project initiator / maintainer:** `@48ytw4q7zg-sudo`

## 1. Open contributions

This repository is public and accepts community participation. Anyone may:

- read, clone and fork the repository;
- open an Issue to report a defect, propose a policy discussion or request documentation;
- create branches in their own Fork;
- submit Pull Requests from their Fork for review;
- review, discuss and comment on open Pull Requests.

A public repository does not mean every visitor should receive direct write permission to the upstream repository. Direct writes are unnecessary for ordinary contributions and would undermine review and provenance.

## 2. Main is the authoritative release line

`main` is the only authoritative branch for published project content. The project initiator/maintainer is the only person intended to approve and merge changes to `main`. Community contributions should arrive through Issues and Pull Requests from contributors' own Forks.

The `.github/CODEOWNERS` file names `@48ytw4q7zg-sudo` as owner for all paths. CODEOWNERS requests review; **it does not, by itself, prevent direct pushes or enforce a protected branch**. GitHub branch-protection / ruleset settings must separately require Pull Requests, owner approval and passing CI, and prohibit force-push/deletion if those controls are to be technically enforced.

GitHub's current branch-list API marks main as protected=true. The detailed branch-protection endpoint returns 403 to the connected integration, so the exact required-review, status-check, force-push and deletion settings cannot be independently verified. The connected action set does not expose branch deletion or repository rename writes. Therefore:
- no additional branch was created by this maintenance pass;
- historical branches created by earlier work or other contributors were not rewritten or deleted;
- the repository remains publicly forkable and `main` remains the default branch;
- the maintainer must enable the required branch rules in GitHub repository settings to enforce the intended main-only write model.

Do not claim that the repository currently has only one Git branch while historical branches remain visible. A contributor's branch in their own Fork is expected and does not create an additional upstream release branch.

## 3. Review gates

Before a change reaches `main`, review should establish:

1. original license sections remain byte-for-byte identical to the authoritative source;
2. all templates in one edition use the exact common addendum master;
3. SPDX / LicenseRef identifiers and README matrices are correct;
4. documentation does not misstate an upstream proposal as merged or claim legal enforceability without support;
5. CI passes, including offline installer-example regression tests;
6. credits and provenance are retained.

## 4. Branch and naming policy

- Upstream canonical development uses `main`; contributors should use their own Fork branches.
- Do not create new long-lived development branches in this repository for routine work.
- Stale branches should be compared against `main` before any cleanup; never force-merge an old branch merely to increase merge counts.
- The requested repository slug is `all_license_na___the-shop_mitnc`; the actual slug remains unchanged until the owner performs the rename through GitHub repository settings. README titles stay `all_license_na` and must not be used to simulate a repository rename.

## 5. Scope

This is a license-template and documentation project. Repository-only validation scripts, offline tests and CI are in scope when they check template integrity and safe adoption examples. End-user installers, runtime enforcement daemons, crawler blockers and platform deployment integrations are not part of the project.

This document describes intended governance. Actual access control is determined by GitHub repository permissions, protected-branch settings and applicable platform behavior.

 
## 6. Current branch inventory and cleanup boundary

The current upstream branch list contains main plus ten historical branches: docs/correct-na-filename-convention, docs/full-locales-2026-12-20-rebased, docs/full-locales-2026-12-20, docs/license-filenames-underscore-na, docs/strict-profile-fork-review-and-credits, docs/upstream-research-2026-12-21, docs/upstream-snapshot-locales-2026-12-21, fix/full-locales-merge-2026-12-20, licenses/add-unified-na-strict-1.0 and na-1.1. The tip commits show the repository owner's account as author and committer. They are old, diverged snapshots; the current main contains newer versions of the corresponding templates, localized docs, strict addendum, project map and validation files. Merging whole snapshots would risk reverting current work, so they were not merged as a formality. The connected GitHub actions do not expose branch deletion, so these refs remain pending owner-side cleanup.

No new branch was created during this pass. Contributors should continue using branches in their own Forks; main remains the only authoritative release branch.
