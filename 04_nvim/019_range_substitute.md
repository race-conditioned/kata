// nvim: practice search and replace within line ranges

### Instructions

1. Open `range_substitute_019.txt` in Neovim.
2. Practice substitutions with explicit ranges:
   - `:1,3s/foo/bar/g` → replace in lines 1–3 only.
   - `:.,$s/TODO/DONE/g` → replace from current line to end.
   - `:%s/Alice/Bob/g` → replace in the whole file.
3. Use marks as ranges:
   - Set marks `a` and `b` (`ma`, move, `mb`).
   - `:'a,'bs/error/fixed/g` → substitute only between marks.
4. Drills:
   - Replace `TODO` with `DONE` in the first section only.
   - Replace `foo` with `baz` in lines 5–7.
5. Stretch goals:
   - Use regex with ranges (e.g. `:1,10s/\<foo\>/bar/g`).
   - Combine with confirmation (`:s/foo/bar/gc`).
