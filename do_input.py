import curses
import curses.ascii # for the curses.ascii.ctrl

import help_fns

def keyboard_input(self):
    start_y = self.y
    start_x = self.x
    start_scroll_start = self.scroll_start


    char = self.stdscr.getch()

    match char:
        case _ if char == curses.ascii.ctrl(ord('q')):  # Ctrl+Q, Quit
            self.game = False

        case _ if char == curses.ascii.ctrl(ord('s')): # Ctrl+S, Save
           self.write_file()

        case _ if char == curses.ascii.ctrl(ord('o')): # Switches the setting for center scroll
            self.saved_file.settings["center_scroll"] = not self.saved_file.settings["center_scroll"]

        case _ if char == curses.ascii.ctrl(ord('l')):
            self.saved_file.settings["show_spaces"] = not self.saved_file.settings["show_spaces"]

        case _ if char == curses.ascii.ctrl(ord('p')):
            self.saved_file.settings["python_shell"] = not self.saved_file.settings["python_shell"]
            self.update_layout()

        case _ if char == curses.ascii.ctrl(ord('h')):
            if self.saved_file.settings["remove_every_line_whitespaces"]:
                self.text = [line.rstrip() for line in self.text]
            else:
                self.text[self.y] = self.text[self.y].rstrip()
            self.x = min(self.x ,len(self.text[self.y]))

        case _ if char == curses.ascii.ctrl(ord("n")):
            self.saved_file.settings["line_numbers"] = not self.saved_file.settings["line_numbers"]
            self.update_layout()

        case _ if char == curses.ascii.ctrl(ord("f")):
            self.do_search()

        case 27: # alt +
            self.stdscr.nodelay(True)
            next_ch = self.stdscr.getch()
            self.stdscr.nodelay(False)

            if next_ch in (127, 8, curses.KEY_BACKSPACE):
                left_part = self.text[self.y][:self.x]
                right_part = self.text[self.y][self.x:]
                del_len = len(self.text[self.y])
                # delete spaces and tabs
                if left_part.endswith((" ", "\t")):
                    self.text[self.y] = left_part.rstrip(" \t") + right_part
                # delte word
                elif re.search(r"\w$", left_part):
                    self.text[self.y] = re.sub(r"\w+$", "", left_part) + right_part
                # delete special characters
                else:
                    self.text[self.y] = re.sub(r"[^\w\s]+$", "", left_part) + right_part

                del_len -= len(self.text[self.y])
                self.x -= del_len

            elif next_ch ==  ord("."):
                    command = help_fns.prompt(self.stdscr, ":")
                    self.do_command(command)

            elif next_ch == ord("k"): # up
                self.y = max(0, self.y - 1)
                self.x = min(self.x, len(self.text[self.y]))



            elif next_ch == ord("j"): # down
                self.y = min(len(self.text) - 1, self.y + 1)
                self.x = min(self.x, len(self.text[self.y]))

            elif next_ch == ord("h"): # Left
                if self.x > 0:
                    self.x -= 1

            elif next_ch == ord("l"): # Right
                if self.x < len(self.text[self.y]):
                    self.x += 1
            elif next_ch == -1:
                self.set_footer("Alt + Escape", 0.01)
            else:
                self.set_footer(f"Alt + {chr(next_ch)}", 0.01)


        case curses.KEY_UP: # Up
            self.y = max(0, self.y - 1)
            self.x = min(self.x, len(self.text[self.y]))



        case curses.KEY_DOWN: # Down
            self.y = min(len(self.text) - 1, self.y + 1)
            self.x = min(self.x, len(self.text[self.y]))

        case curses.KEY_LEFT: # Left
            if self.x > 0:
                self.x -= 1

        case curses.KEY_RIGHT: # Right
            if self.x < len(self.text[self.y]):
                self.x += 1

        case 10 | 13 | curses.KEY_ENTER:  # Enter
            line = self.text[self.y]
            if self.saved_file.settings["auto_indent"]:
                indent = line[:len(line) - len(line.lstrip(" \t"))]

                if self.file_ending== "py":
                    comment = "#"
                else:
                    comment = "//"

                for end_symbol in (":", "(", "[", "{", ","): # add an indent if it should be there
                    if line[:self.x].split(comment, 1)[0].rstrip().endswith(end_symbol):
                        indent += self.tabspace
            else:
                indent = ""



            rest = line[self.x:].lstrip(" \t")

            self.text[self.y] = line[:self.x]

            self.text.insert(self.y + 1, indent + rest)


            self.y += 1

            self.x = min(self.x, len(indent))

            self.update_layout()


        case curses.KEY_BACKSPACE | 127: # Backspace
            if self.x > 0:
                self.text[self.y] = self.text[self.y][:self.x-1] + self.text[self.y][self.x:]
                self.x -= 1
            elif self.y > 0: # Zeilen zusammenfügen
                old_x = len(self.text[self.y-1])
                self.text[self.y-1] += self.text[self.y].lstrip()
                self.text.pop(self.y)
                self.y -= 1
                self.x = old_x
            self.update_layout()

        case curses.KEY_DC: # Delete
            if self.x < len(self.text[self.y]): # if x not at end of line
                self.text[self.y] = self.text[self.y][:self.x] + self.text[self.y][self.x+1:]

            elif self.x == len(self.text[self.y]) and self.y < len(self.text) - 1: # if x at end of line and y isnt the last line
                self.text[self.y] += self.text[self.y + 1].lstrip()
                self.text.pop(self.y + 1)
            self.update_layout()

        case 9: # Tab
            self.text[self.y] = self.text[self.y][:self.x] + self.tabspace + self.text[self.y][self.x:]
            self.x += len(self.tabspace)

        case curses.KEY_BTAB: # BackTab
            for i in self.text[self.y][self.x-4:self.x]:
                if i != " ":
                    break
            else:
                if self.text[self.y][self.x-4:self.x] == self.tabspace:
                    self.text[self.y] = self.text[self.y][:self.x-4] + self.text[self.y][self.x:]
                    self.x -= len(self.tabspace)


        case 544: # ctrl + Home
            self.y = 0
            self.x = 0

        case 539: # ctrl + End
            self.y = len(self.text) - 1
            self.x = len(self.text[-1])
        case curses.KEY_HOME: # Home
            self.x = 0

        case curses.KEY_END: # End
            self.x = len(self.text[self.y])

        case curses.KEY_PPAGE: # Page up
            self.y = max(0, self.y - self.buffer_height + 1) #
            self.scroll_start = max(0, self.scroll_start - self.buffer_height + 1)
            self.x = min(self.x, len(self.text[self.y]))


        case curses.KEY_NPAGE: # Page down
            self.y = min(len(self.text) - 1, self.y + self.buffer_height - 1)
            self.scroll_start = min(len(self.text) - self.buffer_height, self.scroll_start + self.buffer_height - 1)
            self.x = min(self.x, len(self.text[self.y]))

        case curses.KEY_RESIZE:
            self.resize()



        case _ if 32 <= char <= 126:  # Normal Letters
            self.text[self.y] = self.text[self.y][:self.x] + chr(char) + self.text[self.y][self.x:]
            self.x += 1

    if self.search_no_move and not self.search:
        self.y = start_y
        self.x = start_x
        self.scroll_start = start_scroll_start
        self.search_no_move = False


