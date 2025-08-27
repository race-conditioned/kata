// nvim: practice substitutions with :s

### Instructions

1. Open `substitute_018.txt` in Neovim.
2. Practice single-line substitutions:
   - `:s/foo/bar/` → replace first "foo" on the current line.
   - `:s/foo/bar/g` → replace all "foo" on the current line.
3. Practice multi-line substitutions:
   - `:%s/foo/bar/g` → replace in the whole file.
   - `:1,5s/foo/bar/g` → replace only in lines 1–5.
4. Use confirmation:
   - `:%s/foo/bar/gc` → confirm each replacement.
5. Drills:
   - Replace all `foo` with `baz`.
   - Replace all `Alice` with `Bob`, confirm each.
6. Stretch goals:
   - Use regex patterns (`:%s/\<foo\>/bar/g`).
   - Combine with registers or expressions.
