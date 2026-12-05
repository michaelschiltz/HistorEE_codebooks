# run-a-coding-batch in claude.ai (chat linked to the maintainer's computer)

Tool calls only. The procedure is `SKILL.md`; nothing here changes a step.

- **Chats.** Each chat in `SKILL.md` is a separate claude.ai chat. The operator and application chats run inside the HistorEE Project. The coding chat runs **outside** the Project, so that it cannot read the Project's docs, and is granted only the bundle folder.
- **Reaching the trees.** Through the device bridge: `get_device_info` for connected folders, `device_request_folder_access` once for the minimal set, `device_bash` for the shell (folders at `$HOME/mnt/<folder>`), `device_commit_files` for files written in the cloud workspace.
- **Questions.** "Which tree, and how far" goes to the maintainer with `AskUserQuestion`.
- **`frictionless`** is not installed on the device VM. Install it per session with `pip install frictionless`; it lands in `~/.local/bin`, off `PATH`, so call it as `python3 -m frictionless validate …`.
- **Prompts for another chat** (coder, adjudicator, continuation) go to the maintainer one per block, each written out in full and ready to paste; never two prompts in one block, never "as above, with X changed".
- **Commit messages** go in the chat. The maintainer commits in VS Code.
- **Session record.** Besides the vault report note, write the record to the Project as `claude/<slug>-<date>.md` with the Projects tool (`project_write`). The maintainer's next chat reads it from there. Correct a superseded Project doc in place, with a forward pointer, as `SKILL.md` requires of every record.
