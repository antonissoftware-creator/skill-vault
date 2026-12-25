---
name: project-spec
description: Check the developer’s private root .spec before every project request, including informational questions. Maintain project-wide technical compatibility facts independently of the current task.
---

# Project Spec

Apply once before investigating a project request. An ordinary question still initializes a missing snapshot. Respect excluded projects, explicit no-write scope and access limits. Skip unrelated chats. Never stage, publish or copy a private snapshot elsewhere. For explicit local review only, leave originals intact and create private drafts outside the source checkout. Before writing, verify safe new destinations and, in any enclosing repository, that they are untracked and ignored. Never change that repository’s rules for a review.

## Entry and fast path

Identify one intended checkout without Git. Stop if uncertain. Before Git or writes, inspect only the root `.spec` header through its first blank line if present. Reject links, nonregular files, multiple hard links and unreadable or ambiguous headers. Use this format:

```text
schema: project-spec/1
synced_at: <UTC ISO 8601>
head: <full local commit ID, unborn or no-git>
locked: false

<component and environment> | <declared, observed, inferred, conflicting or unknown> | <constraint and qualification> | <relative sources>
```

1. Check the lock before schema or freshness. Only the human owner toggles it. With `locked: true`, use frozen facts and stop, even on explicit refresh or schema change. No Git, migration or writes. For malformed or duplicate locks stop and flag. Treat a valid legacy three-line header as unlocked, adding the default only on a necessary write. After manual unlock resume from the saved head.
2. Preserve unsupported formats, unrelated files, edits and notes. Stop on invalid metadata. In explicitly read-only scope consult saved facts only.
3. Resolve `git rev-parse --verify HEAD^{commit}` at the root. Disable lazy fetch and optional Git writes. Never fetch. Distinguish a confirmed unborn branch or non-repository from permission or object errors. If the exact ID or provisional state matches, stop sync immediately. No scans, probes, exclusion checks or writes. Read relevant facts as needed. Only an explicit request to re-inventory or generate review drafts bypasses freshness, never the lock.

## Select evidence

- **Initial, explicit rebuild or first commit.** Map independently built or deployed components from entry points, manifests and build boundaries. Use the selected commit’s trees and blobs, excluding staged and working changes. If a valid old ID is genuinely unavailable, rebuild from the current commit. Stop on incomplete evidence due to Git errors.
- **Changed head.** Validate the old full hex ID as a commit. Compare endpoint trees directly, even across branches, rewinds and rebases. Use `git diff --no-ext-diff --no-textconv --name-status -z --no-renames <old> <new> --`. Treat moves as deletion plus addition. Read only changed relevant blobs and directly affected sources, including newly introduced components. Drop invalidated claims and preserve unaffected facts. Advance metadata after success even for irrelevant changes or identical trees.
- **No commit.** Use `unborn` or `no-git`. Inventory local files once, clearly provisional. Skip symlinks, special files and paths outside the root. Warn when Git protection is unavailable. For an unborn branch secure the exclusion before writing. Retain provisional evidence only from no-git to unborn. From a committed head to either provisional state, rebuild from current local files. Never pass a state label to Git as a revision.

## Decide what matters

Use the same criteria regardless of prompt. Keep facts that change compatibility choices across unrelated tasks. Exclude business behavior, customer data, question-specific values, answers and investigation logs. Finish sync before task research.

For each component, check applicable boundaries: runtime and language level, build and test environment, deployment platform, framework and dependency resolution, storage and protocol compatibility, native or external requirements. Include only material findings. Separate development from production, clients from servers, host tools from target runtimes and optional or development dependencies from required ones.

Follow direct bootstrap and launch references, including directory changes, required loaders and spawned processes. Identify which runtime actually loads each native dependency. Start with targeted filenames and keys. Read only relevant lock entries and source excerpts. For gaps or conflicts follow one bounded second pass through referenced pins, launch profiles, build jobs, setup notes and actual imports. Confirm that named scripts and targets exist and consumers match the interface provided. Avoid recursive content scans, generated or installed trees, bulk lock dumps, network access, installations, project execution and service probes.

- **Declared** records exact pins, ranges or locked resolutions with their roles. **Observed** records direct evidence with scope and observation date. Local observations never establish committed or deployed versions.
- **Inferred** states a defensible bound or candidate, its premises and limits. Intersect constraints only within the same environment and applicable dependency set. Never claim tested support from an intersection.
- **Conflicting** preserves both sources, their practical consequence and what would settle the choice. **Unknown** identifies only a material remaining gap and the evidence needed. Never hide a partial answer behind a blanket unknown.

Use one concise row per independent finding. Cite paths plus keys or lines. Check meaningful gaps, stale references and contradictory resolutions before saving. Omit filler, secrets, private endpoints and raw environment values.

## Save safely

Only write the local snapshot and necessary Git exclusion during normal sync. Before writes recheck the lock and destination for concurrent changes. In Git check `git ls-files --stage -- .spec` and the selected tree when available. Stop if indexed or committed. Never untrack. If needed append only `/.spec` to the local file from `git rev-parse --git-path info/exclude`, preserving existing rules and rejecting unsafe links. Verify a successful, non-negated `git check-ignore -v -- .spec`. Stop if protection fails.

Recheck the header, selected state and destination immediately before saving. Atomically replace only an unchanged owned snapshot or create without clobbering. Preserve the lock and user notes. Set sync time and head together only after reconciliation. On failure or concurrent change leave the prior snapshot intact and report the gap.
