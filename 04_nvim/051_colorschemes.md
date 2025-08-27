// nvim: practice switching and customizing colorschemes

### Instructions

1. Open any file in Neovim.
2. Switch colorschemes with `:colorscheme <name>`.
   - Try built-ins like `default`, `elflord`, `evening`.
   - If you have plugins installed, try `gruvbox`, `tokyonight`, etc.
3. Adjust highlights:
   - Run `:hi Normal` to inspect.
   - Change background with `:hi Normal guibg=#1e1e2e`.
4. Stretch goals:
   - Set up a keymap to cycle through favorite themes.
   - Configure a colorscheme plugin with options (e.g. `require("tokyonight").setup{}`).
   - Explore `:hi` groups with `:Telescope highlights`.
