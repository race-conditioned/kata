// nvim: practice recording and replaying macros across lines

### Instructions

1. Open `macro_data_057.txt` in Neovim.
2. Practice the following with macros:
   - Record a macro (`q a ... q`) to add a semicolon `;` at the end of a line, then replay it on the rest (`@a`, `@@`).
   - Record a macro that wraps each word in quotes → `"word"`.
   - Record a macro that transforms `name: value` into `"name": "value",`.
3. Apply macros with:
   - `@a` (play macro in register `a`).
   - `@@` (repeat last macro).
   - `10@a` (apply macro 10 times).
   - Visual select + `:normal @a` (apply macro to block).
4. Stretch goals:
   - Nest macros (call one macro inside another).
   - Save a useful macro to a capital register (e.g. `qA`) to persist across sessions.
