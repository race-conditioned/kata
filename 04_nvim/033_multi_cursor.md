// nvim: practice editing with multiple cursors

### Instructions

1. Open `multi_cursor_033.txt` in Neovim.
2. Practice different multi-cursor methods:
   - **vim-visual-multi**: place cursors with `<C-n>`, select all with `<A-n>`.
   - **Native block editing**: `<C-v>` to enter visual block mode, then `I`/`A` to insert across lines.
3. Drills:
   - Add a prefix (`// `) to all TODO lines.
   - Change all instances of `foo` → `bar`.
   - Add a semicolon `;` at the end of every line.
4. Stretch goals:
   - Use regex search with multi-cursor.
   - Combine block mode with macros.
   - Try multi-cursor editing across function arguments.
