// nvim: practice creating and jumping to marks

### Instructions

1. Open `marks_029.txt` in Neovim.
2. Place marks:
   - `ma` to set mark `a` at current cursor position.
   - `mb`, `mc` for other spots in the file.
3. Jump to marks:
   - `'a` jumps to the beginning of the line where `a` is set.
   - `` `a `` jumps to the exact column.
4. Drills:
   - Set marks at the start of each section and jump between them.
   - Delete marks with `:delmarks a`.
   - List all marks with `:marks`.
5. Stretch goals:
   - Use uppercase marks (`MA`) to persist across files.
   - Combine marks with macros to automate edits in multiple places.
