// nvim: practice code folding methods

### Instructions

1. Open `folding_031.ts` in Neovim.
2. Practice different fold methods:
   - `:set foldmethod=manual` → create folds with `zf`, open/close with `zo`/`zc`.
   - `:set foldmethod=indent` → folds by indentation level.
   - `:set foldmethod=syntax` (if syntax available).
   - `:set foldmethod=expr` with Treesitter (if configured).
3. Drills:
   - Create a manual fold around a function body.
   - Cycle through folds with `za`.
   - Close all folds with `zM`, open all with `zR`.
4. Stretch goals:
   - Write a fold expression (e.g. based on comment markers).
   - Configure persistent folds (`:set foldenable foldlevelstart=1`).
