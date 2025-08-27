// nvim: practice managing plugins with lazy.nvim

### Instructions

1. Open your Neovim config where `lazy.nvim` is set up.
2. Add a new plugin:
   - Example: `nvim-treesitter/nvim-treesitter`
   - Configure it with some basic options.
3. Reload your config and run `:Lazy sync` to install.
4. Disable a plugin temporarily (`enabled = false`) and reload.
5. Stretch goals:
   - Configure lazy-loading for a plugin (e.g. `event = "BufRead"`).
   - Add a plugin with dependencies.
   - Explore `:Lazy health`, `:Lazy profile`, `:Lazy clean`.
