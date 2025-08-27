// nvim: practice editing and navigating JSON files

### Instructions

1. Open `editing_json_060.json` in Neovim.
2. Practice the following:
   - Re-indent the whole file with `gg=G`.
   - Fold/unfold JSON objects with `zc`, `zo`, `za`.
   - Jump between `{}` blocks with `%` and `[{` / `]}`.
   - Use visual selection + `=` to reformat only a section.
   - Search for `"active":` and toggle true/false.
3. Stretch goals:
   - Sort the keys in an object manually.
   - Add a new field `"debug": true` under settings.
   - Yank a block of JSON into a new buffer.
