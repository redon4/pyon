import curses

def resize(self):
    curses.update_lines_cols()
    self.height, self.width = self.stdscr.getmaxyx()

    self.update_layout()

    self.buffer_height = self.height - 2
    self.x_middle = self.width // 2 - len(self.title) // 2

    self.scroll_start = max(0, min(self.scroll_start, max(0, len(self.text) - self.buffer_height)))

def update_layout(self):
    if self.saved_file.settings["line_numbers"]:
        self.PRE_TEXT_WIDTH = 5 + self.line_number_len
    else:
        self.PRE_TEXT_WIDTH = 2
    self.AFTER_TEXT_WIDTH = 2

    shell_width = self.width // self.shell_size if self.saved_file.settings["python_shell"] else 0

    self.textwidth = self.width - self.PRE_TEXT_WIDTH - self.AFTER_TEXT_WIDTH - shell_width
