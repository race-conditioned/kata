// nvim: practice moving quickly around large files

### Instructions

1. Open a large file (code, logs, or any long text).
2. Practice the following motions:
   - `gg` (top), `G` (bottom), `{`/`}` (paragraphs).
   - `w`, `e`, `b`, `ge` (word motions).
   - `}`/`{` to jump blocks of text.
3. Search navigation:
   - `/pattern` then `n`, `N`.
   - `*` and `#` to jump to word under cursor.
   - `f<char>`, `t<char>`, `;`, `,` to move within a line.
4. Jump list:
   - `<C-o>`, `<C-i>` to go back/forward in jump history.
   - Marks: `ma`, then `'a`/`` `a ``.
5. Stretch goals:
   - Combine searches with motions (`d/foo<CR>`).
   - Use Telescope’s `current_buffer_fuzzy_find` for instant jumps.
