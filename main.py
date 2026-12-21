COMMANDS = {}

def command(name, help_text):
    def wrap(func):
        COMMANDS[name] = (func, help_text)
        return func
    return wrap

@command("help", "Show all commands")
def help_cmd(args):
    for name, (_, text) in COMMANDS.items():
        print(f"  {name:10} {text}")

@command("exit", "Close Mashell")
def exit_cmd(args):
    raise SystemExit

def main():
    print("Welcome to Mashell! Type 'help' to see commands.")
    while True:
        try:
            line = input("guest@mashell:~$ ").strip()
        except (KeyboardInterrupt, EOFError):
            print()
            break
        if not line:
            continue
        name, *args = line.split()
        if name in COMMANDS:
            COMMANDS[name][0](args)
        else:
            print(f"{name}: command not found")

if __name__ == "__main__":
    main()