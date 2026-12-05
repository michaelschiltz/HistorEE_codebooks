# code-a-form in Claude Code

Tool calls only. The procedure is `SKILL.md`; nothing here changes a step.

- **Where to start the session.** For a coding pass, start `claude` inside the bundle directory, and add no other directory (no `--add-dir`, no `/add-dir`). The bundle carries `.claude/skills/`, so the skills load from the bundle's own copy, which is the copy the manifest hashed.
- **Shell and files.** Work directly with the Bash, Read and Edit tools. Edit in place; never re-type a file from tool output.
- **Questions to the maintainer.** Use `AskUserQuestion`.
- **Model columns.** `coder_model` is the session's model identifier (as `/model` reports it); `coder_effort` is the effort setting the session runs at.
- **`git`.** The rule in `SKILL.md` holds here too. Claude Code can run `git`; you do not. Do not add `git` commands to the session's allowed tools.
