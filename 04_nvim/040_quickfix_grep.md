// nvim: practice searching with grep/vimgrep and navigating results in the quickfix list

### Instructions

1. Open Neovim in the directory containing `grep_data_040.txt`.
2. Run a grep search:
   - `:vimgrep /TODO/ grep_data_040.txt`
   - `:grep Alice grep_data_040.txt`
3. Open the quickfix list with `:copen`.
   - Navigate results using `:cnext`, `:cprev`.
   - Close with `:cclose`.
4. Practice jumping directly to matches and editing them.
5. Stretch goals:
   - Search across multiple files: `:vimgrep /ERROR/ *.txt`
   - Use `:cfdo` to apply a command to all quickfix entries.
   - Try `:Telescope quickfix` if available.
