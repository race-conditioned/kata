// nvim: practice manual refactoring in TypeScript using multicursor, macros, and search/replace

### Instructions

1. Open `refactor_sample_062.ts` in Neovim.
2. Refactor tasks to practice:
   - Rename the `getUserData` function to `fetchUserData` (update definition + calls).
   - Change every `var` to `let`.
   - Convert `console.log` statements to `logger.info`.
3. Use:
   - Multicursor / visual-multi (`<C-n>`) to edit multiple occurrences.
   - Global substitute (`:%s/.../.../g`) for repetitive changes.
   - Macros (`q`, `@`) to apply the same edit across lines.
4. Undo (`u`) after each refactor to try different techniques.
