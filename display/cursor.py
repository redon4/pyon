import curses

def update_scroll(self):
    if self.saved_file.settings["center_scroll"]:
        self.scroll_start = self.y - self.buffer_height // 2
        self.scroll_start = max(0, min(self.scroll_start, max(0, len(self.text) - self.buffer_height)))
    else:
        if self.y < self.scroll_start:
            self.scroll_start = self.y
        elif self.y >= (self.scroll_start + self.buffer_height):
            self.scroll_start = self.y - self.buffer_height + 1

def update_cursor(self):
    relative_y = self.y - self.scroll_start
    self.stdscr.move(relative_y + 1, self.x % self.textwidth + self.PRE_TEXT_WIDTH)
