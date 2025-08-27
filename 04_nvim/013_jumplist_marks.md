// nvim: practice navigating with the jumplist and marks

### Instructions

1. Open `jumplist_marks_013.txt` in Neovim.
2. Move around the file with searches (`/pattern`) and jumps (`gg`, `G`).
3. Practice jumplist navigation:
   - `<C-o>` → jump back.
   - `<C-i>` → jump forward.
   - Inspect jumplist with `:jumps`.
4. Practice marks:
   - Set a mark: `ma` at a location.
   - Jump to it: `'a` (line) or `` `a `` (exact column).
   - List all marks with `:marks`.
5. Drills:
   - Jump between sections with marks.
   - Practice combining jumplist with marks to navigate efficiently.
6. Stretch goals:
   - Use uppercase marks (`MA`) across files.
   - Record macros starting at marks.
