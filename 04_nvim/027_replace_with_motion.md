// nvim: practice replacing text with motions using exchange or similar plugins

### Instructions

1. Open `replace_motion_027.txt` in Neovim.
2. If you use **vim-exchange**:
   - Place cursor on the first text object → `cxiw`
   - Move to the second text object → `.` to exchange.
3. Drills:
   - Swap the words `foo` and `bar`.
   - Swap entire phrases between lines.
   - Swap arguments in a function call.
4. Stretch goals:
   - Use visual mode with `X` to mark a region for exchange.
   - Practice with other motions (`cxap`, `cxa"`, etc.).
   - Try repeating the exchange with `.`.
