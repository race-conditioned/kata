// nvim: practice formatting code using LSP

### Instructions

1. Open `format_sample_054.ts` in Neovim with your TypeScript LSP running.
2. Practice formatting:
   - Run `:lua vim.lsp.buf.format()` to auto-format the whole file.
   - Format only a visual selection.
   - Check indentation and spacing changes.
3. Stretch goals:
   - Add a keymap for formatting (`<leader>f`).
   - Configure format on save for this filetype.
   - Compare LSP formatting with `prettier` or `eslint --fix`.
