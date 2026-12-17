import curses
import keyword
import color_logic

# .x means in this package
from .footer import *
from .cursor import *
from .body   import * 
from .layout import *


def draw_screen(self,
    search=False, search_i=0, search_cnt=0, search_word=""
):
    self.stdscr.erase()

    # Title im Header
    self.stdscr.addstr(0, self.x_middle, self.title)

    # Pyon im Header
    self.stdscr.addstr(0, 1, "Pyon")

    # Main Body
    self.draw_body()

    # Footer
    self.draw_footer()

    if search:
        msg = f"{search_word} |{search_i + 1:{len(str(search_cnt))}d}/{search_cnt}| \"q\" to quit"
        try:
            self.stdscr.addstr(0, self.width // 4 - len(msg), msg)
        except:
            pass


    self.stdscr.refresh()


def update_title(self):
    self.title = (self.current_file or "[No Name]").rsplit("/", 1)[-1]


def text_setup(self):
    # Get pos from save file
    self.y, self.x, self.scroll_start = self.saved_file.positions.get(self.current_file, (0, 0, 0))

    # Position Vars
    self.tabspace = "    "
    self.PRE_TEXT_WIDTH = 5 + self.line_number_len if self.saved_file.settings["line_numbers"] else 2
    self.AFTER_TEXT_WIDTH = 2

    self.buffer_height = self.height - 1 - 1  # header and footer


    # Clamps for the loaded stuff
    self.y = max(0, min(self.y, len(self.text) - 1))
    self.x = max(0, min(self.x, len(self.text[self.y])))

    self.scroll_start = max(0, min(self.scroll_start, max(0, len(self.text) - self.buffer_height)))

    # Shell size (1 / x) * screen
    self.shell_size = self.saved_file.settings["shell_size"]

    #Header
    self.update_title()
    #Init resizing
    self.resize()

    # \|/ is for quitting the editor
    self.game = True

    # Syntax highliting
        # Keywords
    self.keywords = {
        "py":keyword.kwlist,
        "js":["func"],
        "cpp":["if", "for", "while", "do", ""],
    }

        # Patterns for re


    self.patterns = color_logic.patterns(self)
