// nvim: practice navigating projects efficiently

### Instructions

1. Open a project with multiple files and folders.
2. Practice navigation with different methods:
   - **netrw**: `:Ex`, move around with `hjkl`.
   - **oil.nvim** or **nvim-tree** if installed.
   - **Telescope**:
     - `:Telescope find_files`
     - `:Telescope live_grep`
     - `:Telescope buffers`
     - `:Telescope help_tags`
3. Try switching between buffers (`:ls`, `:b <num>`, `<C-^>`).
4. Explore tags (if you have ctags): `:tag <symbol>`, `<C-]>` and `<C-t>`.
5. Stretch goals:
   - Map leader keys for `find_files` and `live_grep`.
   - Use `Telescope git_files` in a git project.
   - Configure project root detection (e.g. `.git` directory).
