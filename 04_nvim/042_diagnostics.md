// nvim: practice viewing and managing LSP diagnostics

### Instructions

1. Open a code file with your LSP running (preferably one with errors or warnings).
2. Practice diagnostic navigation:
   - `:lua vim.diagnostic.open_float()` to show details under cursor.
   - `[d` and `]d` to jump between diagnostics.
   - `:lua vim.diagnostic.setloclist()` to populate the location list.
3. Explore display options:
   - Toggle virtual text on/off.
   - Show diagnostics as floating windows.
   - View diagnostics in Telescope (`:Telescope diagnostics`).
4. Stretch goals:
   - Configure signs and highlights for errors/warnings.
   - Add a keymap for quick diagnostic navigation.
   - Filter diagnostics (only errors, only current file).
