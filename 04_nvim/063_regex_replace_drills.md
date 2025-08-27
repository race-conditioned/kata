// nvim: practice regex-based substitutions with :%s and ranges

### Instructions

1. Open `regex_data_063.txt` in Neovim.
2. Practice the following substitutions:
   - Replace all numbers with `###`.
   - Replace every email address with `[redacted]`.
   - Replace `TODO:` with `✔ DONE:`.
   - Swap `Last, First` into `First Last`.
   - Normalize multiple spaces into a single space.
3. After each substitution, **undo** (`u`) and try the next one.
4. Stretch goal: limit replacements to a range (e.g. lines 5–10 only).
