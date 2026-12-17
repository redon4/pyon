import os
import json # for settings saving

#from collections import Counter # for the pos saving

class save_file:
    def __init__(self):
        self.settings = { # default settings
            "center_scroll":False,
            "show_spaces":True,
            "line_numbers":True,

            "linenumber_filling":" ",
            "linenumber_outline":" ",
            "always_show_staring_line":True,

            "auto_indent":True,

            "python_shell":False,
            "shell_size":3,

            "show_whitespace":True,
            "remove_every_line_whitespaces":True,
            "syntax_color":None
        }

        self.positions = {}

        self.filepath = os.path.abspath(os.path.join(os.path.dirname(__file__), "save_data.json"))

    @classmethod
    def load(clc):
        standard = clc()
        print(standard.filepath if standard.filepath else "No path")
        try:
            with open(standard.filepath , "r") as f:
                data = json.load(f)

                standard.__dict__.update(data)

        except FileNotFoundError:
            #r = standard
            #inp = helper_fns.prompt(stdscr, f"\"{self.filepath}\", type another to change: ")
            #if inp:
            #    r.filepath = os.path.expanduser(inp)
            pass

        except json.JSONDecodeError:
            inp = input("Do you value your save data (settings + pos)(y/N): ")
            if inp == "y":
                print("Then you have a problem")
            else:
                print("Then please delete it")
            raise Exception("Invalid save_data.json")

        return standard

    def save(self):
        d = self.__dict__.copy()
        d.pop("filepath", None)

        try:
            with open(self.filepath , "w", encoding="utf-8") as f:
                json.dump(d, f, indent=2, ensure_ascii=False)

        except AttributeError:
            raise Exception("No filename found")


