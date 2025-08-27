// nvim: practice configuring Neovim with init.lua

### Instructions

1. If you don’t already, create ~/.config/nvim/init.lua.
2. Add some basic settings in Lua:

```lua
vim.opt.number = true
vim.opt.relativenumber = true
vim.opt.expandtab = true
vim.opt.shiftwidth = 4
vim.opt.tabstop = 4
```

3. Create a simple keymap:

```lua
vim.keymap.set("n", "<leader>w", ":w<CR>", { silent = true })
```

4. Practice splitting your config:

- Create a lua/ folder inside your config directory.
- Move settings into lua/settings.lua and require it in init.lua.

5. Stretch goals:

- Add a plugin manager (lazy.nvim, packer, etc.).
- Configure one plugin in init.lua.
- Document your config with comments.
