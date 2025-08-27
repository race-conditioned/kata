// nvim: practice working with the argument list

### Instructions

1. Open Neovim and set the argument list:
   - `:args file1_016.txt file2_016.txt file3_016.txt`
2. Navigate the arglist:
   - `:next` → go to the next file.
   - `:prev` → go back.
   - `:first`, `:last` → jump to first/last.
3. Drills:
   - Edit all files in the arglist with `:argdo %s/foo/bar/g | update`.
   - Use `:args` to display the current list.
   - Reset the list with `:args *` or `:args *.txt`.
4. Stretch goals:
   - Combine arglist with quickfix or location lists.
   - Experiment with macros across all files in the arglist.
