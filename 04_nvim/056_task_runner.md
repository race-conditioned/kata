// nvim: practice running tasks and external commands inside Neovim

### Instructions

1. Open any project or file.
2. Practice running shell commands:
   - `:!ls` or `:!make`
   - Use `:read !date` to insert command output into the buffer.
3. Explore Neovim’s `:make` integration:
   - Set `:set makeprg=echo\ Building...`
   - Run `:make` and check the quickfix list.
4. If you use a plugin (like `overseer.nvim` or `asynctasks.vim`), practice:
   - Defining a simple build task.
   - Running it from within Neovim.
5. Stretch goals:
   - Map a leader shortcut to run your most common build/test command.
   - Pipe errors into the quickfix list and navigate them with `:copen`, `:cnext`, `:cprev`.
