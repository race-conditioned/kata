// nvim: practice comparing files in diffmode

### Instructions

1. Open the two sample files in diff mode:
   - `nvim -d diff_a_044.txt diff_b_044.txt`
   - or from inside Neovim: `:e diff_a_044.txt` then `:diffsplit diff_b_044.txt`.
2. Practice navigating diffs:
   - `]c` / `[c` to jump to next/previous change.
   - `:diffget` and `:diffput` to copy changes between files.
3. Resolve differences until both files are identical.
4. Stretch goals:
   - Try `:diffthis` to manually start diff mode in multiple splits.
   - Save the resolved version as a new file.
   - Experiment with `:diffoff!` to exit diff mode.
