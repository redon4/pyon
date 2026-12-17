import curses

def prompt(stdscr, message):
    curses.echo()
    stdscr.addstr(stdscr.getmaxyx()[0]-1, 0, message)
    stdscr.clrtoeol()
    name = stdscr.getstr().decode()
    curses.noecho()
    return name
