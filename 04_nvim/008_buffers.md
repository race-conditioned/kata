// nvim: practice managing buffers

### Instructions

1. Open the helper files into Neovim:
   - `nvim buffer1_008.txt buffer2_008.txt buffer3_008.txt`
2. List open buffers:
   - `:ls` or `:buffers`
3. Navigate between buffers:
   - `:bnext` / `:bn`
   - `:bprev` / `:bp`
   - `:b <num>` → jump to buffer by number.
   - `<C-^>` → toggle between current and alternate buffer.
4. Drills:
   - Delete a buffer with `:bd`.
   - Reopen it from the argument list with `:args`.
   - Switch between buffers while editing.
5. Stretch goals:
   - Configure a plugin like `bufferline.nvim`.
   - Map leader keys for `:bnext` / `:bprev`.
   - Use `:bufdo` to apply changes across buffers.
