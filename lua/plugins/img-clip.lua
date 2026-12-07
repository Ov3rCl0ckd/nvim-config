return {
  "HakonHarnes/img-clip.nvim",
  event = "VeryLazy",
  opts = {
    default = {
      dir_path = "images", -- Directory where screenshots will be saved (relative to the file)
      use_absolute_path = false,
      insert_mode_after_paste = false,
    }
  },
  keys = {
    -- We are binding this to <leader>p (in normal mode)
    { "<leader>p", "<cmd>PasteImage<cr>", desc = "Paste image from system clipboard" },
  },
}
