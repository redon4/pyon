#!/usr/bin/env python3

import sys # for shell and other stuff and import checking

try:
    import curses # for perry class
except ImportError:
    print("If you're on Windows, please run\n\npip install windows-curses")
    sys.exit(1)

from Perry import Perry

def main(stdscr):
    perry = Perry(stdscr)
    perry.text_setup()

    while perry.game:
        perry.draw_screen()

        perry.update_cursor()

        perry.keyboard_input()
        perry.update_scroll()

    if perry.current_file:
        perry.saved_file.positions[perry.current_file] = (perry.y, perry.x, perry.scroll_start)
    perry.saved_file.save()


curses.wrapper(main)
