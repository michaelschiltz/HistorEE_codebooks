# code-a-form in claude.ai (chat linked to the maintainer's computer)

Tool calls only. The procedure is `SKILL.md`; nothing here changes a step.

- **Reaching the repo.** The repos are on the maintainer's Mac and reach the chat through the device bridge. `get_device_info` lists the connected folders. If the folder you need is missing, ask once with `device_request_folder_access`, naming the minimal set. A coding chat asks for the bundle folder and nothing else.
- **Shell.** `device_bash` runs on the device, with each granted folder mounted at `$HOME/mnt/<folder>`. Read, search and run the scripts there. Edit files in place with a python read-modify-write; never re-type a file from tool output, which can be truncated.
- **Files written in the cloud workspace** reach the device only through `device_commit_files`. Prefer writing on the device with `device_bash` where you can.
- **Images and PDF pages you must look at yourself** (page-image checks, offsets read from running heads): stage the file with `device_stage_files`, render the page in the workspace, and read the image there.
- **Model columns.** `coder_model` is the chat's model identifier (e.g. `claude-opus-5-5`); `coder_effort` is the effort the chat runs at.
- **`git`.** The rule in `SKILL.md` holds here without exception: not even `git status`. Read `.git/logs/HEAD` as a file when you need the last commit.
