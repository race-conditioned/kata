// nvim: practice repeating and varying motions with operators

### Instructions

1. Open `operator_motions_003.txt` in Neovim.
2. Practice repeating motions:
   - `dw` → delete a word, repeat on next with `.`.
   - `d2w` → delete two words.
   - `d3w` → delete three words.
3. Mix operators with different motions:
   - `d}` → delete to end of paragraph.
   - `y)` → yank to end of sentence.
   - `c}` → change until end of paragraph.
4. Drills:
   - Delete the first two words of each line.
   - Yank entire sentences using motion `)` and repeat.
   - Change from the cursor to the end of line using `$`.
5. Stretch goals:
   - Use counts with visual selections (`3j`, then `d`).
   - Chain with macros to apply across multiple lines.
