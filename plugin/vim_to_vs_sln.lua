-- Ensure the plugin is only loaded once
if vim.g.loaded_vim_to_vs_sln == 1 then
    return
end
vim.g.loaded_vim_to_vs_sln = 1

-- Create a Neovim command so the user can just type :ExportToVS
vim.api.nvim_create_user_command('ExportToVS', function()
    require('vim_to_vs_sln').open_floating_prompt()
end, {})

-- Map <leader>ll to the floating prompt directly
vim.keymap.set('n', '<leader>ll', function()
    require('vim_to_vs_sln').open_floating_prompt()
end, { desc = "Export current C/C++ files to a Visual Studio Solution" })
