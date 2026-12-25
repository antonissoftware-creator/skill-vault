---
name: project-spec
description: Check the developer’s private root .spec before every project request, including informational questions. Maintain project-wide compatibility facts independently of the current task.
---

# Project Spec

Run once before investigating or answering any project question, even when no code changes are requested. A read-only question still triggers normal initialization and sync. The only permitted maintenance writes are the private root `.spec` and its local Git exclusion. Honor explicit no-write instructions, read-only environments and project exclusions. Never stage, commit, push or share the snapshot.

## What belongs in the snapshot

Use the request only to identify the checkout and permission boundaries. Select evidence across the whole project independently of the prompt. Apply the same test to initial and incremental sync: would this fact still constrain compatible software across unrelated tasks if the conversation disappeared? Keep durable technical requirements such as supported versions, toolchains and interoperability constraints, scoped by component. Exclude business rules, feature behavior, customer data, calculations, task-specific constants, prompts, answers and investigation notes, even when found in committed code. Finish synchronization before task research. Never append findings from the answer.

## Entry check

Before any Git check, sync, migration or write, locate the root without Git and read the existing `.spec` header through its first blank line. Stop if the file is linked, irregular or unreadable. New snapshots start with:

```text
schema: project-spec/1
synced_at: <UTC ISO 8601>
head: <full object ID or unborn or no-git>
locked: false

<component and environment> | <declared, observed, inferred, unknown or conflicting> | <technical constraint and caveat> | <relative sources and observation time if applicable>
```

Only the human owner may manually toggle `locked`. Evaluate it before schema or freshness checks.

- `locked: true` — use the frozen facts and stop. Preserve every byte, including head and time, across commits, branches, schema changes and explicit refresh requests. Skip all Git checks and writes for this skill.
- Duplicate, malformed or ambiguous lock — stop without Git or writes and flag it for human review.
- `locked: false` — continue from the saved head, including after manual unlock. A valid legacy three-line header without the field behaves as unlocked. Add the default on its next necessary write or explicit migration only.

Resolve the full local commit with `git rev-parse --verify HEAD^{commit}`. Never fetch, including implicit lazy fetching. If schema and timestamp are valid and the exact commit matches, stop synchronization. No scans, probes or writes. Read saved facts separately as needed.

## Before any write

Preserve unrelated files, links, user notes and unsupported formats. Stop on ambiguous ownership or invalid metadata. In Git, check `git ls-files --stage -- .spec` and the current commit tree if present. If indexed or committed, stop and flag the privacy issue. Never untrack automatically. If unignored, append only `/.spec` to the local file resolved by `git rev-parse --git-path info/exclude`. Preserve existing rules. Verify with `git check-ignore -v -- .spec` and require a successful exclusion. If the rule is negated or protection fails, leave the snapshot untouched.

## Synchronize

- **Missing snapshot or first commit after a provisional snapshot.** Build a focused inventory from the selected commit. Follow the project's own structure to find compatibility constraints, versions, interfaces and dependencies that matter to each component. Use committed trees and blobs, never staged or working copies.
- **Different commit.** Require the recorded ID to be full-length hexadecimal before using it as a revision. Verify its local commit object. Compare both endpoint trees with `git diff --name-status -M <old> <new> --`, including for rollbacks, switches, rebases and divergent branches. Inspect only relevant changed blobs and directly affected evidence at those IDs. Remove obsolete claims, follow renames and preserve unaffected facts. Never substitute a merge base or an upstream branch.
- **Missing history.** If the old commit is unavailable, rebuild from the current committed tree. If required objects are unavailable or comparison fails, leave the previous snapshot intact.
- **No commit.** Confirm an unborn branch or absence of Git independently of command failures. Use `unborn` or `no-git` respectively. For a private local folder, inventory available files once as provisional evidence. Without Git, warn that no exclusion is possible. While the same state persists, skip automatic rescans. Refresh provisional evidence only on request. When Git appears, secure the exclusion before continuing. On transition to an unborn branch retain provisional facts and update the state only.

## Resolve gaps before saving

During inventory or reconciliation of affected facts only, make a targeted second pass before reporting a missing or uncertain requirement:

1. Follow references beyond the main manifest. Check component and workspace configuration, version pins, editor launch profiles, build and test jobs, deployment definitions and setup notes. Search for relevant keys and version strings across likely tracked files. Cross-check that referenced scripts and targets exist.
2. Separate development, build, test and deployment. Keep a useful scoped answer even when another environment is unknown. A launch profile pins a debug target. A missing referenced script weakens that evidence. Neither establishes the running server version.
3. If no direct answer exists, compare resolved dependency requirements and other independent constraints. Record the narrowest defensible range or candidates as **inferred**, with sources, reasoning and limitations. A dependency minimum alone cannot identify the project's exact runtime. Retain conflicting evidence rather than picking a winner.
4. Mark only the remaining gap **unknown**. Briefly identify what evidence would settle it. Avoid guesses, filler and search logs.

Cite relative paths and keys or lines. Date direct observations and distinguish local evidence from committed requirements. Never infer a running version from configuration, the host default or a client library. Omit secrets, private endpoints and raw environment values.

Before saving, recheck the header first. Abort on a new lock or any concurrent change. Confirm the selected HEAD and save facts and metadata atomically, preserving the lock field even for irrelevant commits or identical trees. On failure preserve the original and report the gap.
