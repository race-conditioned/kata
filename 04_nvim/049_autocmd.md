// nvim: practice creating and testing autocmds

### Instructions

1. Open your Neovim config.
2. Create a simple autocmd:
   - Print a message when entering a buffer:  
     `autocmd BufEnter * echo "Entered buffer!"`
3. Create a filetype-specific autocmd:
   - For example, set tab width for Python files:  
     `autocmd FileType python setlocal tabstop=4 shiftwidth=4`
4. Practice group management:
   - Define an augroup with `augroup MyGroup | autocmd! | ... | augroup END`
   - Clear or redefine autocmds inside.
5. Stretch goals:
   - Run a shell command automatically on file save.
   - Highlight yanked text with an autocmd (`TextYankPost`).
   - Auto-trim trailing whitespace on save.
