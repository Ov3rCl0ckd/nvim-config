return {
  "chrishrb/gx.nvim",
  -- This ensures the plugin ONLY loads when you press 'gx'
  -- Startup time impact will be exactly 0ms.
  keys = { { "gx", "<cmd>Browse<cr>", mode = { "n", "x" }, desc = "Open link/file under cursor" } },
  cmd = { "Browse" },
  init = function()
    -- Disables Neovim's default/broken gx handler to prevent conflicts
    vim.g.netrw_nogx = 1
  end,
  dependencies = { "nvim-lua/plenary.nvim" }, 
  -- We just use the default config because it is already optimized 
  -- to detect Windows and use PowerShell's Start-Process automatically.
  config = true,
}
