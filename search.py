
def do_search(self, command=[]):
    self.search = True
    self.search_no_move = False
    if command:
        if any(text in ("nm", "no-move", "nomove", "no_move") for text in command):
            self.search_no_move = True

    self.search_word = help_fns.prompt(self.stdscr, "Search for: ")
    if not self.search_word:
        return
    name = self.search_word
    cnt=0
    for line in self.text:
        cnt += line.count(name)
    g=True
    first=True
    while g:
        if first and not (any(text in ("fs", "from-start", "fromstart", "from_start") for text in command)):
            start=[self.y, self.x]
            first = False
        else:
            start=[0,0]
        for i in range(cnt):

            for line_index in range(start[0], len(self.text)):
                line = self.text[line_index]

                if line_index == start[0]:
                    part = line[start[1]:]
                else:
                    part = line
                index = part.find(name)

                if index != -1:
                    self.x = index + (start[1] if line_index == start[0] else 0)

                    start = [line_index, index + 1 + (start[1] if line_index == start[0] else 0)]

                    self.y = line_index

                    self.update_scroll()

                    self.scroll_start = self.y - self.buffer_height // 2

                    self.draw_screen(search=True, search_i=i, search_cnt=cnt, search_word=name)
                    self.update_cursor()
                    break
            enter=False
            while not enter:
                inp = self.stdscr.getkey()
                if inp == "\n":
                    enter = True
                elif inp == "KEY_DC" or inp == "q":
                    self.search = False
                    return
