return {
  "iamcco/markdown-preview.nvim",
  cmd = { "MarkdownPreviewToggle", "MarkdownPreview", "MarkdownPreviewStop" },
  ft = { "markdown" },
  build = "cd app && npm install",
  keys = {
    { "<leader>mpb", "<cmd>MarkdownPreviewToggle<cr>", mode = "n", desc = "Live Markdown Browser Preview" },
  },
  init = function()
    -- VIMSCRIPT PLUGIN FIX: Set variables before load
    vim.g.mkdp_auto_close = 1 
    vim.g.mkdp_theme = 'dark' 
    vim.g.mkdp_auto_start = 0
    vim.g.mkdp_path_to_nodejs = "node"
  end,
}