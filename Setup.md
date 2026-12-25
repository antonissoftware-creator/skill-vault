# Agent setup
[[Agent Skills/README|Library]] · [[Agent Skills/Work/project-spec/SKILL|Project Spec]]

For a new or existing writable project on macOS or Linux, open its root. Use Python 3.11+ and a trusted absolute Node path if available.

```sh
skill="/Volumes/External_SSD/Companies/Agent Skills/Work/project-spec"
python3 -I "$skill/scripts/install.py" "$PWD" --node /opt/homebrew/bin/node
```

Omit --node if unavailable. The installer creates .spec and project-local UserPromptSubmit hooks for [Codex](https://developers.openai.com/codex/hooks/) and [Claude Code](https://code.claude.com/docs/en/hooks). Existing settings are preserved. Merge the printed event manually if needed. Restart the agent, review Codex /hooks and approve only the expected command. Check Claude Code /hooks and project trust. Exclude machine-specific hook paths from shared commits. Remove just these hook entries to disable. Moving the library or project requires updating absolute paths.

For other agents, add this instruction to the project's existing rules, adapting absolute paths and preserving other instructions.

> Before each coding task run python3 -I "/absolute/path/to/project-spec/scripts/refresh.py" "/absolute/project/root" and read root .spec. Verify service-specific constraints before edits. Refresh after changing manifests. If refresh fails preserve the file and inspect the evidence manually.

The scanner never runs project scripts. It checks common Docker images, basic package constraints, scripts and lockfile presence. It does not resolve every range, variable, CI matrix or installed package. Host Node is separate from deployed Node. Database runtime is unknown by default. Only HomeLab uses --homelab-db for a local read-only PostgreSQL version query. For other servers verify interactively and record dated evidence in project rules. Use --check for a read-only preview (exit 1 for drift). Generated content is checksum protected. Move any existing custom .spec yourself before opting in.
