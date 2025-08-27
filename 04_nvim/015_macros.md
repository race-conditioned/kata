// nvim: practice recording and executing macros

### Instructions

1. Open `macros_015.txt` in Neovim.
2. Record a macro:
   - `qa` → start recording into register `a`.
   - Perform some edits (e.g., add `// ` at line start).
   - `q` → stop recording.
3. Replay the macro:
   - `@a` → play it once.
   - `@@` → repeat the last macro.
   - `10@a` → repeat 10 times.
4. Drills:
   - Add `TODO:` to the beginning of each line.
   - Convert all words `foo` to `bar` using a macro.
   - Wrap each line in quotes.
5. Stretch goals:
   - Use a macro to join lines and add commas.
   - Nest macros (call one macro from another).
   - Save macros into a register file for reuse.
