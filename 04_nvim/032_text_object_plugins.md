// nvim: practice extended text objects with plugins

### Instructions

1. Open `text_objects_032.txt` in Neovim.
2. Practice using plugin-provided text objects:
   - **vim-surround**: change/delete/add surroundings (`cs"`, `ds(`, `ysiw'`).
   - **targets.vim**: operate inside/around nested delimiters (`da)`, `ci]`, etc.).
   - **vim-textobj-\* plugins**: e.g. `af` for a function, `ac` for a class (if installed).
3. Drills:
   - Change all quotes from `"` → `'`.
   - Delete inside parentheses while keeping the parentheses.
   - Add HTML tags around a word with vim-surround.
4. Stretch goals:
   - Create your own custom text object.
   - Combine text objects with macros for batch edits.
