// nvim: practice using the quickfix list

### Instructions

1. Open `quickfix_011.txt` in Neovim.
2. Run a search across the file and populate the quickfix list:
   - `:vimgrep /TODO/ %`
   - Open with `:copen`, close with `:cclose`.
3. Navigate results:
   - `:cnext`, `:cprev` to jump between matches.
   - `:cfirst`, `:clast` to go to boundaries.
4. Compare with location list (`:lvimgrep`).
5. Drills:
   - Populate quickfix with `error` matches and fix them.
   - Use `:cfdo %s/error/fixed/g | update` to batch-edit all entries.
6. Stretch goals:
   - Integrate with external tools (grep, compiler errors).
   - Try `:Telescope quickfix` if available.
