// nvim: practice switching between buffers efficiently

### Instructions

1. Open at least 3–4 files in Neovim (`:e file1`, `:e file2`, etc.).
2. Practice buffer navigation:
   - `:ls` to list buffers.
   - `:bN` / `:b <num>` to jump by buffer number.
   - `:bn`, `:bp` to cycle next/previous.
   - `<C-^>` to jump to the alternate file.
3. Try deleting buffers without closing the window: `:bd <num>`.
4. Stretch goals:
   - Map leader shortcuts for `:bnext` / `:bprev`.
   - Combine with Telescope’s `buffers` picker for fuzzy buffer surfing.
