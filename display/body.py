import curses
import re

def draw_text_color(self, y, x_draw_start, text, text_start, text_end):
    string_spans = [] # contains all strings
    self.stdscr.addstr(y, x_draw_start, text[text_start:text_end]) # for all not colored stuff


    for i, element in enumerate(self.patterns):
        if curses.color_pair(10) in element:
            if self.search:
                self.patterns[i][0] = re.compile(r"%s" % (self.search_word))
            else:
                self.patterns[i][0] = re.compile(r"")
            break

    for pattern, color in self.patterns:
        for match in pattern.finditer(text):
            start, end = match.span()

            if start >= text_end or end <= text_start: # if word isnt on screen
                continue

            if color == curses.color_pair(2): # if word is string
                string_spans.append((start, end))

            if color == curses.color_pair(4): # if word is comment
                 if any(s <= start < e for s, e in string_spans):
                    continue


            start = max(start, text_start)
            end = min(end, text_end)


            self.stdscr.addstr(y, x_draw_start + (start - text_start), text[start:end], color)



def draw_body(self):
    shell_start_x = self.width - (self.width // self.shell_size)
    if self.saved_file.settings["python_shell"]:
        overflow_position = shell_start_x -2

    else:
        overflow_position = self.width -2

    #if self.saved_file.settings["line_numbers"]:
    #    line_number_len = self.line_number_len
    #    self.PRE_TEXT_WIDTH = 5 + line_number_len
    #else:
    #    self.PRE_TEXT_WIDTH = 2

    #self.textwidth = self.calc_textwidth()
    #if self.x > self.textwidth:
    #    self.PRE_TEXT_WIDTH -= 2
    #    self.textwidth += 2

    start = self.textwidth * (self.x // self.textwidth)
    end = self.textwidth * (self.x // self.textwidth + 1)

    for i in range(self.buffer_height):
        buffer_index = self.scroll_start + i

        if buffer_index >= len(self.text):
            break

        if i + 1 >= self.height:  # <-- prevent drawing off-screen
             break

        line = self.text[buffer_index]

        if self.saved_file.settings["line_numbers"]:
            self.stdscr.addstr(i + 1, 0, f" {self.saved_file.settings['linenumber_outline']}{str(buffer_index + 1):{str(self.saved_file.settings['linenumber_filling'])[0]}>{self.line_number_len}s}{self.saved_file.settings['linenumber_outline']} ", curses.color_pair(self.colors["LINENUMBER"][0]))


        if line[:start] and len(line) > start:
            self.stdscr.addstr(i + 1, self.PRE_TEXT_WIDTH - 2, "<|", curses.color_pair(self.colors["OVERFLOW"][0]))
        elif self.saved_file.settings["line_numbers"] or self.saved_file.settings["always_show_staring_line"]:
            self.stdscr.addstr(i + 1, self.PRE_TEXT_WIDTH - 2, " |", curses.color_pair(self.colors["LINENUMBER"][0]))
        #else:
        #    self.stdscr.addstr(i + 1, self.PRE_TEXT_WIDTH - 2, " |", curses.color_pair(self.colors["LINENUMBER"][0]))

        self.draw_text_color(i + 1, self.PRE_TEXT_WIDTH, line, start, end)

        if self.saved_file.settings["python_shell"]:
            self.stdscr.addstr(i + 1, shell_start_x, "|")
            coming_soon_text = "Coming soon! (or later)"[:self.width // self.shell_size - 2]
            coming_soon_placement = shell_start_x + ((self.width // self.shell_size) // 2 - len(coming_soon_text) // 2)
            self.stdscr.addstr(i + 1, coming_soon_placement, coming_soon_text)
            # sometime later the shell will be here

        self.stdscr.addstr(i + 1, overflow_position, "|>" if line[end:] else "  ", curses.color_pair(7))

