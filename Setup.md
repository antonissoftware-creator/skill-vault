# Using Project Spec
[[Agent Skills/README|Library]] · [[Agent Skills/Work/project-spec/SKILL|Project Spec]] · [[Agent Skills/Codex Guide EL|Οδηγός Codex στα ελληνικά]]

Copy just the `project-spec` folder into your agent’s personal skills directory. Its only file is `SKILL.md`. Common locations are `~/.agents/skills/project-spec/` and `~/.claude/skills/project-spec/`. A link to the original folder also works on clients that support symlinks. Avoid replacing an existing installation.

Start a new session. Invoke `$project-spec` in Codex or `/project-spec` in Claude Code. For recurring use, add this sentence to the project instructions your agent reads at entry:

> Apply $project-spec once before every project request, including questions. Initialize a missing snapshot even when no code edits are requested. Respect explicit no-write instructions, exclusions and locks. Keep only project-wide technical compatibility evidence independent of the question. Never share the snapshot.

Discovery and instruction following depend on the client. There is no background process or guaranteed automatic trigger. If skills are unsupported, provide SKILL.md as instructions.

## Freeze a snapshot
In your local `.spec`, manually change the fourth line from `locked: false` to `locked: true`. The agent keeps using those facts without checking Git or updating the file. Only you can change the setting. To resume from the saved head, edit the line back to `locked: false` and invoke the skill. Leave the timestamp and head intact.

Older three-line headers remain unlocked. To freeze one, insert `locked: true` directly below `head`, before the blank line. Resolve duplicate or invalid lock entries manually.

## Privacy and sync
Each developer creates a separate root `.spec`. Share only the skill folder. Verify local protection with `git check-ignore -v -- .spec` and confirm `git ls-files --stage -- .spec` is empty. Exclusions cannot protect a tracked file, forced staging or external sync tools. Keep the checkout private and exclude the file from other exports. Without Git, set up protection before the first add.

The same commit skips synchronization even with local edits. New commits update affected facts. New folders use provisional evidence until the first commit. A timestamp records the last successful synchronization, not the last visit.
