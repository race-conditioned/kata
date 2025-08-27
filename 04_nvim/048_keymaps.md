// nvim: practice creating and testing keymaps

### Instructions

1. Open your Neovim config.
2. Create a basic keymap in Lua:

   ```lua
   vim.keymap.set("n", "<leader>e", ":Ex<CR>")
   ```

   - Test it by pressing <leader>e.
   - Create mode-specific keymaps:

3. Insert mode: vim.keymap.set("i", "jj", "<Esc>")

- Visual mode: remap >/< to keep selection.

4. Experiment with options:

- silent = true
- noremap = true
- Buffer-local maps with { buffer = 0 }

5. Stretch goals:

- Add keymaps for Telescope (e.g. <leader>ff for find_files).
- Map LSP commands like rename (<leader>rn) or code actions.
- Organize related keymaps into a Lua table and load them as a module.
