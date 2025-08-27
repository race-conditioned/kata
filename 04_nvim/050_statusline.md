// nvim: practice customizing the statusline

### Instructions

1. Open your Neovim config.
2. If you don’t use a plugin:
   - Set a basic statusline manually:  
     `:set statusline=%f\ %y\ %m\ %r\ %=%l,%c`
   - Experiment with showing file name, type, modified flag, cursor position.
3. If you use `lualine.nvim`:
   - Install and configure it with `require("lualine").setup()`.
   - Add sections: mode, branch, diagnostics, file encoding.
4. Stretch goals:
   - Add a component that shows LSP status.
   - Customize separators and icons.
   - Toggle between minimal and full statusline.
