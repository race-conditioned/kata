// nvim: practice debugging a Python program with nvim-dap

### Instructions

1. Open `dap_sample_055.py` in Neovim.
2. Configure `nvim-dap` with the Python adapter (if not already).
   - Adapter: `debugpy` (install with `pip install debugpy`).
3. Practice the following:
   - Set breakpoints (`:lua require'dap'.toggle_breakpoint()`).
   - Run the program under debugger (`:lua require'dap'.continue()`).
   - Step over / step into / step out.
   - Inspect variables (`:lua require'dap.ui.widgets'.hover()`).
   - Continue execution and watch output.
4. Stretch goals:
   - Fix the bug (it calculates the wrong sum).
   - Add a watch expression for a variable.
   - Try conditional breakpoints.
