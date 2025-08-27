// nvim: practice search and replace across multiple files

### Instructions

1. Open the helper files with:
   - `:args file1_024.txt file2_024.txt file3_024.txt`
2. Run a global substitution across all files:
   - `:argdo %s/foo/bar/g | update`
3. Practice variations:
   - `:bufdo %s/TODO/DONE/g | update`
   - `:cfdo %s/error/fixed/g | update` (if using quickfix list).
4. Drills:
   - Replace all `foo` with `baz` in all files.
   - Convert all `TODO` to `DONE`.
5. Stretch goals:
   - Use regex to only replace `foo` at line start.
   - Undo across files with `u` in each buffer.
   - Integrate with grep: `:vimgrep /TODO/ *.txt | copen | cfdo %s/TODO/DONE/g | update`
