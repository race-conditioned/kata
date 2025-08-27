// nvim: use LSP rename to refactor a function name across this file

### Instructions

1. Open `lsp_refactor_sample_065.ts` in Neovim with LSP enabled (tsserver, for example).
2. Navigate to the `greet` function name.
3. Trigger LSP rename (default: `<leader>rn` in many setups, or `:lua vim.lsp.buf.rename()`).
4. Rename `greet` → `sayHello`.
5. Verify that _all references_ in the file update automatically.
