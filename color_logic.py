import curses
import re

def patterns(self):
    patterns = []
    if self.file_ending != "txt":
        patterns.append((
            re.compile(r"\b\d+\b"),
            curses.color_pair(1)
        ))  # Numbers

        if self.file_ending in self.keywords.keys():
            patterns.append((
                re.compile(r"\b(%s)\b" % "|".join(map(re.escape, self.keywords[self.file_ending]))),
                curses.color_pair(1)
            ))  # Keywords
        
        if self.file_ending == "py":
            patterns.append((
                re.compile(r"\bself\b"),
                curses.color_pair(8)
            )) # Self in python

        patterns.append((
            re.compile(r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\''),
            curses.color_pair(2)
        ))  # Strings

        if self.file_ending == "py":
            patterns.append((
                re.compile(r'#.*'),
                curses.color_pair(4)
            ))  # Comments
    if self.saved_file.settings["show_spaces"]:
        patterns.append((
            re.compile(r"[ \t]+$"),
            curses.color_pair(5)
        ))  # Trailing whitespace
    patterns.append([
        re.compile(r"%s" % (self.get_search_word())),
        curses.color_pair(10)
    ])

    return patterns

def arr():
    # Color indexes
    colors = {
        "KEYWORD":[
            1, curses.COLOR_BLUE, -1
        ],
        "STRING":[
            2, curses.COLOR_GREEN, -1
        ],
        "NUMBER":[
            3, curses.COLOR_MAGENTA, -1
        ],
        "COMMENT":[
            4, curses.COLOR_RED, -1
        ],
        "SPACE":[
            5, curses.COLOR_WHITE, curses.COLOR_GREEN
        ],
        "FUNCTION":[
            6, curses.COLOR_CYAN, -1
        ],
        "OVERFLOW":[
            7, curses.COLOR_CYAN, -1
        ],
        "SELF":[
            8, curses.COLOR_MAGENTA, -1
        ],
        "LINENUMBER":[
            9, curses.COLOR_MAGENTA, -1
        ],
        "SEARCH":[
            10, -1, curses.COLOR_GREEN
        ]}
    return colors
