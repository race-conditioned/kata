// nvim: practice using search highlighting and incremental search

### Instructions

1. Open `search_highlighting_025.txt` in Neovim.
2. Enable highlighting:
   - `:set hlsearch` → highlight all matches.
   - `:set incsearch` → highlight matches while typing.
3. Practice:
   - Search for the word `TODO`.
   - Search for `foo` and move with `n` / `N`.
   - Clear highlights with `:noh`.
4. Stretch goals:
   - Toggle hlsearch quickly with `:set hlsearch!`.
   - Map `<leader>h` to clear highlights (`:noh`).
   - Try a regex search like `/foo\|bar`.
