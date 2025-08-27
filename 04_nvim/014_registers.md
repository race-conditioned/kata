// nvim: practice working with registers

### Instructions

1. Open `registers_014.txt` in Neovim.
2. Basic drills:
   - Yank a word into a named register: `"ayiw`
   - Paste it somewhere else: `"ap`
   - Overwrite register `a` with another yank and paste again.
3. Explore different registers:
   - `""` → unnamed register (default).
   - `"0` → yank register (last yank).
   - `"*` / `"+` → system clipboard.
   - `"_` → black hole register.
4. Drills:
   - Yank `Alice` into register `a` and paste it after `Bob`.
   - Use the black hole register to delete without affecting the default register.
   - Paste from the system clipboard into the file.
5. Stretch goals:
   - Chain multiple yanks into different registers and paste them in sequence.
   - Combine registers with macros.
   - Inspect register contents with `:registers`.
