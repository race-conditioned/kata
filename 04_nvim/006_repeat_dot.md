// nvim: practice repeating edits with the dot command

### Instructions

1. Open `repeat_dot_006.txt` in Neovim.
2. Make an edit on the first line (e.g., change `foo` → `bar` with `cwbar`).
3. Use `.` to repeat that exact edit on the next occurrence.
4. Drills:
   - Change all `foo` into `bar` using one manual change + `.`.
   - Add a semicolon to the end of each line with `A;` and `.`.
   - Delete a word (`dw`) and repeat with `.`.
5. Stretch goals:
   - Combine `.` with searches (`/foo` + `n` + `.`).
   - Use visual mode edits and repeat with `.`.
   - Chain with macros for powerful bulk edits.
