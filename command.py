
def do_command(self, command):
    command = command.split(" ")
    match command[0]:
        case "settings" | "s":
            if len(command) < 2:
                return
            match command[1]:
                case "toggle" | "t":
                    if len(command) > 2:
                        self.saved_file.settings[command[-1]] = not self.saved_file.settings[command[-1]]
                case "set" | "s":
                    value = command[-1]
                    if value.isdigit():
                        value = int(value)
                    elif value == "True":
                        value = True
                    elif value == "False":
                        value = False

                    self.saved_file.settings[command[-2]] = value
        case "q" | "quit":
            self.game = False
        case "w" | "write" | "save":
            self.write_file()
        case "wq" | "x":
            self.write_file()
            self.game = False
        case "rn" | "rename":
#            dir = os.path.abspath(os.path.dirname(__file__))
#            old_path = os.path.join(dir, self.current_file)

            new_name = help_fns.prompt(self.stdscr, "New name: ")
            new_name = os.path.join(os.path.dirname(self.current_file), new_name)
#            new_path = os.path.join(dir, new_name)
#            subprocess.call(f"mv {self.current_file} {new_name}", shell=True)
            os.rename(self.current_file, new_name)
            self.current_file = new_name
            self.update_title()
        case "search" | "srch":
            self.do_search(command)
