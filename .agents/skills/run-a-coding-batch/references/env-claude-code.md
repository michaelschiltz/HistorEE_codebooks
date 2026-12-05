# run-a-coding-batch in Claude Code

Tool calls only. The procedure is `SKILL.md`; nothing here changes a step.

- **Chats.** Each chat in `SKILL.md` is a separate `claude` session with a fresh context (a new session, not `--resume` or `--continue`). Start the operator and application sessions at the codebooks root and add the vault with `--add-dir`. Start the coding session inside the bundle directory and add nothing: no `--add-dir` to the live repo or the real vault.
- **Skills.** Claude Code finds the skills through the `.claude/skills/` symlinks into `.agents/skills/`; a bundle carries both.
- **Questions.** "Which tree, and how far" goes to the maintainer with `AskUserQuestion`.
- **Session record.** Claude Code has no shared project store, so the vault report note is the whole record. Say so in the note.
- **`git`.** Claude Code can run `git`; you do not. Give commit messages in the conversation and leave staging to the maintainer.
