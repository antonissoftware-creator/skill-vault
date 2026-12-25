---
name: project-spec
description: Synchronize a developer’s private root .spec at project entry or on explicit request. Inventory compatibility evidence once, then follow changes to the checked-out Git commit.
---

# Project Spec

Maintain one local snapshot per checkout. Resolve the intended project root. Respect read-only scope. Never stage, commit, push or share the snapshot.

## Entry check

Read only the first three lines of a regular, nonlinked `.spec` and resolve the full local commit with `git rev-parse --verify HEAD^{commit}`. Never fetch. Disable implicit lazy fetching in partial clones. Use this format with actual values:

```text
schema: project-spec/1
synced_at: <UTC ISO 8601>
head: <full object ID or unborn or no-git>

<scope> | <declared, observed, unknown or conflicting> | <constraint or fact> | <source and observation time if applicable>
```

If the schema and timestamp are valid and the exact commit matches, stop synchronization immediately. No scans, probes, ignore edits or timestamp writes. Branch names and elapsed time do not matter. Read relevant saved facts separately when needed.

## Before any write

Preserve unrelated files, links, user notes and unsupported formats. Stop on ambiguous ownership or invalid metadata. In Git, check `git ls-files --stage -- .spec` and the current commit tree if present. If indexed or committed, stop and flag the privacy issue. Never untrack automatically. If unignored, append only `/.spec` to the local file resolved by `git rev-parse --git-path info/exclude`. Preserve existing rules. Verify with `git check-ignore -v -- .spec` and require a successful exclusion. If the rule is negated or protection fails, leave the snapshot untouched.

## Synchronize

- **Missing snapshot or first commit after a provisional snapshot.** Build a focused inventory from the selected commit. Follow the project's own structure to find compatibility constraints, versions, interfaces and dependencies that matter to each component. Use committed trees and blobs, never staged or working copies.
- **Different commit.** Require the recorded ID to be full-length hexadecimal before using it as a revision. Verify its local commit object. Compare both endpoint trees with `git diff --name-status -M <old> <new> --`, including for rollbacks, switches, rebases and divergent branches. Inspect only relevant changed blobs and directly affected evidence at those IDs. Remove obsolete claims, follow renames and preserve unaffected facts. Never substitute a merge base or an upstream branch.
- **Missing history.** If the old commit is unavailable, rebuild from the current committed tree. If required objects are unavailable or comparison fails, leave the previous snapshot intact.
- **No commit.** Confirm an unborn branch or absence of Git independently of command failures. Use `unborn` or `no-git` respectively. For a private local folder, inventory available files once as provisional evidence. Without Git, warn that no exclusion is possible. While the same state persists, skip automatic rescans. Refresh provisional evidence only on request. When Git appears, secure the exclusion before continuing. On transition to an unborn branch retain provisional facts and update the state only.

Cite relative sources. Separate declarations from directly observed facts, date observations and keep uncertainties or disagreements explicit. Omit secrets, private endpoints and raw environment values. Never infer running versions from declarations.

After successful reconciliation, recheck the selected HEAD and that the destination has not changed. Save facts and metadata together atomically, even for an irrelevant commit or identical trees. On failure or concurrent change, preserve the prior snapshot and report the gap.
