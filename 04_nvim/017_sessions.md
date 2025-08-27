// nvim: practice creating and restoring sessions

### Instructions

1. Open a project in Neovim and create a session:
   - `:mksession mysession.vim`
   - or `:mks!` to overwrite if it already exists.
2. Close Neovim and restore the session:
   - `nvim -S mysession.vim`
   - or from inside Neovim: `:source mysession.vim`
3. Drills:
   - Create a session with multiple splits and buffers.
   - Restore it and confirm layout is preserved.
4. Stretch goals:
   - Configure auto-session management with a plugin.
   - Save sessions in a central directory.
   - Experiment with multiple sessions for different projects.
