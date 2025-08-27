// nvim: practice searching for the word under cursor

### Instructions

1. Open `search_under_cursor_026.txt` in Neovim.
2. Place the cursor on a word and press:
   - `*` → search forward for that word.
   - `#` → search backward for that word.
   - `g*` → search forward for that word, even as a substring.
   - `g#` → search backward for that word, even as a substring.
3. Drills:
   - Jump between all occurrences of `error`.
   - Use `n` and `N` to navigate search results.
   - Compare difference between `*` vs `g*` when on `err`.
4. Stretch goals:
   - Combine with substitution: `:%s//FIXME/g`.
   - Try in multiple buffers and jump around.
