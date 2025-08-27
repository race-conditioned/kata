// nvim: practice using LSP code actions

### Instructions

1. Open a file with your LSP running and a warning or error present.
2. Trigger a code action:
   - `:lua vim.lsp.buf.code_action()`
   - or your mapped keybinding (often `<leader>ca`).
3. Apply suggested fixes, such as:
   - Adding missing imports.
   - Implementing interface stubs.
   - Removing unused variables.
4. Stretch goals:
   - Try range-based code actions (select code in visual mode, then trigger).
   - Compare actions suggested by different LSP servers.
   - Explore `:Telescope lsp_code_actions` if available.
