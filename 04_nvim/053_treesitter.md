// nvim: practice using Treesitter for syntax awareness and navigation

### Instructions

1. Open any code file with Treesitter enabled (or use `treesitter_sample_053.ts`).
2. Practice:
   - Incremental selection (`<C-n>`, `<C-p>` if mapped).
   - Jumping between functions/blocks with Treesitter motions (`]m`, `[m`, etc.).
   - Highlight captures with `:TSHighlightCapturesUnderCursor`.
   - Inspect syntax tree with `:TSPlaygroundToggle` (if installed).
3. Stretch goals:
   - Configure a Treesitter text object (e.g. `af` for “around function”).
   - Try folding by syntax tree (`:set foldmethod=expr` + `nvim_treesitter#foldexpr()`).
   - Use Treesitter-based refactor or rename plugin if you have one.
