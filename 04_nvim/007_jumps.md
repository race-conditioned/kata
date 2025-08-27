// nvim: practice using motions and the jumplist

### Instructions

1. Open `jumps_007.txt` in Neovim.
2. Move around the file with big jumps:
   - `gg` → go to start of file.
   - `G` → go to end of file.
   - Search (`/pattern`) to jump to a match.
   - Use paragraph motions (`{` and `}`).
3. Navigate your jumplist:
   - `<C-o>` → jump back.
   - `<C-i>` → jump forward.
   - Inspect with `:jumps`.
4. Drills:
   - Jump to each section with `/Section`.
   - Practice moving back and forth with `<C-o>` and `<C-i>`.
5. Stretch goals:
   - Use marks (`ma`, `'a`) along with the jumplist.
   - Combine with search to navigate large files quickly.
