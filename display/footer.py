import curses
import time

def set_footer(self, message, duration=3):
    self.footer_message = message
    self.footer_until = time.time() + duration

def draw_footer(self):
    if time.time() < self.footer_until:
        y = self.height - 1

        msg = self.footer_message[:self.width-1]
        x = max(0, self.width - len(self.footer_message))
        try:
            self.stdscr.addstr(y, x, msg)#[:self.width])
        except curses.error:
            pass
