// nvim: practice using the global command (:g and :v)

### Instructions

1. Open `global_command_020.txt` in Neovim.
2. Practice basic global commands:
   - `:g/TODO/p` → print all lines containing TODO.
   - `:v/TODO/p` → print all lines not containing TODO.
3. Apply edits:
   - `:g/error/d` → delete all lines with "error".
   - `:v/ok/s/foo/bar/g` → substitute only on lines without "ok".
4. Drills:
   - Delete all lines with `DEBUG`.
   - Replace all `Alice` with `Bob` only in lines containing `TODO`.
5. Stretch goals:
   - Combine with ranges (`:10,20g/TODO/d`).
   - Use `:g//normal @q` to replay a macro on matching lines.
   - Write a complex filter using regex.
