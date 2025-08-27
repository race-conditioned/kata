// nvim: practice navigating code with ctags and the :tag command

### Instructions

1. Install `ctags` if you don’t have it (e.g. `brew install ctags` or `sudo apt install exuberant-ctags`).
2. Open `tags_sample_038.ts` in Neovim.
3. Run `!ctags -R .` in the project directory to generate a `tags` file.
4. Practice:
   - Move the cursor to `add` and press `<C-]>` to jump to its definition.
   - Use `<C-t>` to jump back.
   - Try `:tag multiply` to jump to that function.
   - Explore `:ts` to list matching tags.
5. Stretch goals:
   - Generate tags for multiple files and navigate across them.
   - Use `:tjump` to handle multiple matches.
   - Integrate with Telescope (`:Telescope tags`) if available.
