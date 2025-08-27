// nvim: practice core LSP functionality (definition, references, hover, rename)

### Instructions

1. Open a project file with your LSP running.
2. Practice the following LSP functions:
   - Go to definition: `gd`
   - Go to references: `gr`
   - Go to implementation: `gI`
   - Show hover documentation: `K`
   - Rename symbol: `:lua vim.lsp.buf.rename()`
   - Show signature help: `:lua vim.lsp.buf.signature_help()`
3. Explore Telescope LSP pickers if installed:
   - `:Telescope lsp_definitions`
   - `:Telescope lsp_references`
   - `:Telescope lsp_implementations`
4. Stretch goals:
   - Map leader keys for your most-used LSP actions.
   - Compare LSP behavior across different filetypes.
   - Inspect available LSP capabilities: `:lua =vim.lsp.get_active_clients()[1].server_capabilities`
