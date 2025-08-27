// nvim: practice line motions with operators

### Instructions

1. Open `line_motions_002.txt` in Neovim.
2. Practice moving within a line:
   - `0` → jump to start of line.
   - `^` → jump to first non-whitespace.
   - `$` → jump to end of line.
3. Combine with operators:
   - `d0` → delete to start of line.
   - `d^` → delete to first non-whitespace.
   - `d$` → delete to end of line.
   - `y0`, `y^`, `y$` → yank with line motions.
4. Drills:
   - Delete trailing comments using `d$`.
   - Yank everything before indentation with `y0`.
   - Change everything after the cursor with `c$`.
5. Stretch goals:
   - Practice with counts (`3dw`, `2d$`).
   - Mix motions with visual selections (`v0`, `v$`).
