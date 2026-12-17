#!/usr/bin/env python3

import sys # for shell and other stuff

try:
    import curses # for perry class
except ImportError:
    print("If you're on Windows, please run\n\npip install windows-curses")
    sys.exit(1)

import argparse # for the file arguments
import os.path # for the pathnorming of the opened file

# Currently not needed imports
#from io import StringIO # for the shell
#import code # for the shell
#import subprocess # for the command running

# Local files / Modules
import do_input
import help_fns
import save_data
import color_logic
import display

class Perry:
    def __init__(self, stdscr):
        self.stdscr = stdscr

        self.colors = color_logic.arr()

        # Argument Manager
        parser = argparse.ArgumentParser(prog="Pyon", description="A text editor")


        parser.add_argument("filename", nargs="?", help="The name of the file to load")
        parser.add_argument("-n", "--aldsj", help="A testing stuff")


        args = parser.parse_args()

        # Load Args/Filename
        self.current_file = os.path.normpath(os.path.abspath(args.filename)) if args.filename else ""
        if self.current_file:
            if "." in self.current_file:
                self.file_ending = self.current_file.rsplit(".", 1)[-1] if self.current_file else "txt"
            else:
                self.file_ending = "txt"
        else:
            self.file_ending = "txt"
        # Load positions/settings
        self.saved_file = save_data.save_file.load()

        # curses settings
        curses.noecho()
        curses.cbreak()
        curses.raw()
        stdscr.keypad(True)

        # curses colors
        curses.start_color()
        curses.use_default_colors()

        #for i in range(0, min(curses.COLORS, curses.COLOR_PAIRS - 1)):
        #    curses.init_pair(i + 1, i, -1)

        # Color setup
        for name, content in self.colors.items():
            curses.init_pair(content[0], content[1], content[2])

        # text loading
        self.text = [""]  # Liste von Zeilen (Text-Buffer)
        if self.current_file:
            try:
                with open(self.current_file, "r") as f:
                    self.text = f.read().splitlines()
                if not self.text:
                    self.text = [""]
            except FileNotFoundError:
                self.text = [""]


        commands = {
            "toggle show_whitespace": lambda: not self.saved_file.settings["show_whitespace"]
        }

        # for command in commands:
        #     if inp == command[:len(inp)]:
        #        autocomplete.append(command)

        self.footer_message = ""
        self.footer_until = 0

        self.height, self.width = self.stdscr.getmaxyx()

        # search things
        self.search = False
        self.search_word = ""
        self.search_no_move = False


    # LAYOUT
    def resize(self):
        display.resize(self)

    def update_layout(self):
        display.update_layout(self)

    def update_title(self):
        display.update_title(self)

    @property
    def line_number_len(self):
        return len(str(len(self.text)))

    def text_setup(self):
        display.text_setup(self)

    def draw_text_color(self, y, x_draw_start, text, text_start, text_end):
        display.draw_text_color(self, y, x_draw_start, text, text_start, text_end)

    def draw_body(self):
        display.draw_body(self)


    def set_footer(self, message, duration=3):
        display.set_footer(self, message, duration)

    def draw_footer(self):
        display.draw_footer(self)


    def draw_screen(self, search=False, search_i=0, search_cnt=0, search_word=""):
        display.draw_screen(self, search, search, search_cnt, search_word)


    def update_scroll(self):
        display.update_scroll(self)

    def update_cursor(self):
        display.update_cursor(self)



    def write_file(self):
        if not self.current_file:
            self.current_file = help_fns.prompt(self.stdscr, "Save as: ")
            self.update_title()
        self.set_footer("Saved!", 0.01)

        with open(self.current_file, "w") as f:
            f.write("\n".join(self.text))


    def keyboard_input(self):
        do_input.keyboard_input(self)

    def get_search_word(self):
        return self.search_word

    def do_search(self, command=[]):
        search.do_search(self, command)

    def do_command(self, command):
        command.do_command(self, command)

def main(stdscr):
    perry = Perry(stdscr)
    perry.text_setup()


    #console = CaptureConsole()
    #pyshell = PythonShell(console)

    while perry.game:
        perry.draw_screen()

        perry.update_cursor()

        perry.keyboard_input()
        perry.update_scroll()

    if perry.current_file:
        perry.saved_file.positions[perry.current_file] = (perry.y, perry.x, perry.scroll_start)
    perry.saved_file.save()


curses.wrapper(main)
