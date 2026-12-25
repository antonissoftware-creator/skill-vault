# Using Project Spec
[[Agent Skills/README|Library]] · [[Agent Skills/Work/project-spec/SKILL|Project Spec]]

Copy just the `project-spec` folder into your agent’s personal skills directory. Its only file is `SKILL.md`. Common locations are `~/.agents/skills/project-spec/` and `~/.claude/skills/project-spec/`. A link to the original folder also works on clients that support symlinks. Avoid replacing an existing installation.

Start a new session. Invoke `$project-spec` in Codex or `/project-spec` in Claude Code. For recurring use, add this sentence to the project instructions your agent reads at entry:

> At project entry use project-spec once, then consult relevant local .spec facts before coding. Never share the snapshot.

Discovery and instruction following depend on the client. There is no background process or guaranteed automatic trigger. If skills are unsupported, provide SKILL.md as instructions.

## Privacy and sync
Each developer creates a separate root `.spec`. Share only the skill folder. Verify local protection with `git check-ignore -v -- .spec` and confirm `git ls-files --stage -- .spec` is empty. Exclusions cannot protect a tracked file, forced staging or external sync tools. Keep the checkout private and exclude the file from other exports. Without Git, set up protection before the first add.

The same commit skips synchronization even with local edits. New commits update affected facts. New folders use provisional evidence until the first commit. A timestamp records the last successful synchronization, not the last visit.
