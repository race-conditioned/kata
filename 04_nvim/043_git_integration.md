// nvim: practice using Git integration inside Neovim

### Instructions

1. Open any git repository in Neovim.
2. If you use **vim-fugitive**:
   - Run `:Gstatus` to view git status.
   - Use `-` to stage/unstage a file.
   - Run `:Gdiffsplit` to view changes side by side.
   - Commit with `:Gcommit`.
   - Push with `:Gpush`.
3. If you use another plugin (e.g. gitsigns.nvim):
   - Stage and reset hunks.
   - Preview changes with inline signs.
   - Jump between hunks.
4. Stretch goals:
   - Configure keymaps for common git actions.
   - Try `:Gblame` to see line history.
   - Combine with Telescope (`:Telescope git_files`, `:Telescope git_commits`).
