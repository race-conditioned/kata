// nvim: practice using registers in search and replace

### Instructions

1. Open `search_replace_register_022.txt` in Neovim.
2. Yank a word into a register:
   - Move over `Alice` and type `"ayiw` to yank it into register `a`.
3. Run a substitution using that register:
   - `:%s/Bob/\=@a/g`
   - This replaces all `Bob` with whatever is in register `a`.
4. Drills:
   - Replace `Bob` with `Alice` using a register.
   - Yank `Charlie` into register `b` and replace `Dana` with it.
   - Combine with macros to repeat substitutions.
5. Stretch goals:
   - Use the default register (`""`) in substitutions.
   - Try using the system clipboard register (`"+`).
   - Explore using expressions (`:s/foo/\=toupper(submatch(0))/g`).
