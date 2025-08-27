// nvim: practice searching within a file using Vim motions

### Instructions

1. Open any text file in Neovim.
2. Practice forward and backward search:
   - `/pattern` to search forward.
   - `?pattern` to search backward.
   - Use `n` and `N` to repeat searches.
3. Search under cursor:
   - `*` to search forward for the word under cursor.
   - `#` to search backward.
4. Use inline search motions:
   - `f<char>` to jump to the next character.
   - `t<char>` to jump just before a character.
   - Repeat with `;` and `,`.
5. Stretch goals:
   - Combine search with operators (`d/foo<CR>` deletes up to “foo”).
   - Use `:g/pattern/` to run a command on all matches.
   - Explore `:Telescope current_buffer_fuzzy_find` if installed.
