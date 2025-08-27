-- nvim: write a minimal Lua plugin that defines a :Hello command printing "Hello from your plugin!"

-- SOLUTION (check after attempting):
vim.api.nvim_create_user_command("Hello", function(opts)
	if opts.args ~= "" then
		print("Hello, " .. opts.args .. "!")
	else
		print("Hello from your plugin!")
	end
end, { nargs = "?" })
