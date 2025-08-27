// nvim: practice using the location list

### Instructions

1. Open `locationlist_012.txt` in Neovim.
2. Run a search scoped to the current window and populate the location list:
   - `:lvimgrep /TODO/ %`
   - Open it with `:lopen`, close with `:lclose`.
3. Navigate results:
   - `:lnext`, `:lprev` to move between matches.
   - `:lfirst`, `:llast` to jump to boundaries.
4. Compare with quickfix:
   - `:vimgrep /TODO/ *.txt | copen`
   - Notice quickfix is global, location list is per-window.
5. Drills:
   - Populate location list with `error` matches.
   - Fix each occurrence and verify navigation updates.
6. Stretch goals:
   - Try `:Telescope loclist` if available.
   - Use location lists for compiler errors in a single file.
