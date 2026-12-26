# Skill Vault

A personal library of reusable instructions for AI agents. Each skill lives in its own folder, so you can install just the one you need and read its instructions in GitHub or Obsidian.

[Browse work skills](Work/Index.md) · [Browse everyday skills](Everyday/Index.md) · [Create a skill](Template.md) · [Οδηγός Codex στα ελληνικά](Codex%20Guide%20EL.md)

## Start with Project Spec

[Project Spec](Work/project-spec/SKILL.md) helps an agent check what a project supports before recommending a change. It records details such as runtime versions, dependency constraints and build requirements in a private `.spec` file at the project root.

For example, before upgrading a dependency, you can ask Codex to compare the runtime used for development with the one used in production.

> $project-spec Which Node.js versions do the web build and deployment use? Show me the files that establish each version and flag anything uncertain.

### Install and run

1. Copy the [project-spec folder](Work/project-spec/) into `~/.agents/skills/` for Codex or `~/.claude/skills/` for Claude Code. If you already have a copy or symlink, check where it points before replacing it.
2. Start a new session in the project you want to inspect.
3. Invoke `$project-spec` in Codex or `/project-spec` in Claude Code, followed by your question.

The skill checks the local Git commit and skips synchronization when it hasn’t changed. Uncommitted edits won’t refresh an existing snapshot. See the [setup guide](Setup.md) for automatic invocation, manual freezes and privacy checks.

## Add a skill

1. Choose [Work](Work/Index.md) for professional workflows or [Everyday](Everyday/Index.md) for personal routines.
2. Create a folder with a lowercase, hyphenated name, such as `Everyday/weekly-review/`.
3. Copy the starter from the [skill template](Template.md) into `SKILL.md`. Describe when to use the skill, what it needs and how to verify the result.
4. Link the skill from its category index. Keep any required scripts, references and assets in the same folder.

## Local use

**Obsidian and HomeLab** · Keep the checkout named `Agent Skills` inside your Obsidian vault so existing wiki links resolve. Point HomeLab’s `SKILLS_PATH` at that folder only. Anyone with HomeLab access can read the exposed notes.

**Privacy** · Keep credentials, personal notes and project snapshots outside this repository. When sharing a skill, share only its folder.

---

The library’s organization draws inspiration from [Obsidian Skills](https://github.com/obsidianmd/obsidian-skills) and [Anthropic Skills](https://github.com/anthropics/skills). The skill instructions are original.
