// nvim: practice case-sensitive and case-insensitive search

### Instructions

1. Open `case_sensitive_021.txt` in Neovim.
2. Practice different search modes:
   - `:set ignorecase` → makes searches case-insensitive.
   - `:set noignorecase` → restores case sensitivity.
   - `:set smartcase` → ignore case unless pattern contains uppercase.
3. Drills:
   - Search for `foo` and note it matches both `foo` and `Foo` when ignorecase is on.
   - Search for `Foo` with `smartcase` enabled to match only `Foo`.
   - Toggle case sensitivity and repeat.
4. Stretch goals:
   - Map `<leader>c` to toggle case sensitivity quickly.
   - Combine with substitution (`:%s/foo/bar/g`).
   - Try searching for regex patterns with case control (`\c` ignore, `\C` match case).
