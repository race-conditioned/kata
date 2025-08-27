// nvim: practice combining operators with motions

### Instructions

1. Open `operator_motion_004.txt` in Neovim.
2. Practice basic operator + motion combos:
   - `dw` → delete word.
   - `d$` → delete to end of line.
   - `y0` → yank to start of line.
   - `caw` → change a word.
3. Combine with text objects:
   - `dap` → delete a paragraph.
   - `yip` → yank inside paragraph.
   - `ci"` → change inside quotes.
4. Drills:
   - Delete up to a comma with `d,`.
   - Yank from cursor to next occurrence of `foo`.
   - Change the text inside parentheses.
5. Stretch goals:
   - Try chaining with repeat (`.`).
   - Record a macro combining operators and motions.
