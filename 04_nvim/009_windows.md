// nvim: practice working with window splits

### Instructions

1. Open any file in Neovim.
2. Create splits:
   - `:split` (or `:sp`) → horizontal split.
   - `:vsplit` (or `:vsp`) → vertical split.
   - `:new` → open an empty buffer in a split.
3. Navigate between windows:
   - `<C-w>h`, `<C-w>j`, `<C-w>k`, `<C-w>l` → move left, down, up, right.
   - `<C-w>w` → cycle through windows.
4. Resize windows:
   - `<C-w>=` → equalize all.
   - `<C-w>+` / `<C-w>-` → adjust height.
   - `<C-w><` / `<C-w>>` → adjust width.
5. Drills:
   - Open three splits, navigate and resize them.
   - Close one with `:q` or `<C-w>c`.
6. Stretch goals:
   - Use `:only` to keep the current split.
   - Map leader keys for quick split creation.
