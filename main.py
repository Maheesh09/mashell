import vfs
import download
import moxyai
import logo
from colors import paint, GREEN, BOLD, RED, VIOLET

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

@command("ls", "List files in the current folder")
def ls_cmd(args):
    path = args[0] if args else "."
    node = vfs.get(path)
    if node is None:
        print(f"ls: {path}: No such file or directory")
        return
    if node["type"] == "file":
        print(path)
        return
    names = []
    for name, child in sorted(node["children"].items()):
        if child["type"] == "dir":
            name += "/"
            names.append(name)
        else:
            names.append(name)
    print("  ".join(names))

@command("mkdir", "Create a new folder")
def mkdir_cmd(args):
    if not args:
        print("mkdir: missing folder name")
        return
    for path in args:
        try:
            vfs.mkdir(path)
        except vfs.FSError as e:
            print(f"mkdir: {e}")    

@command("touch", "Create an empty file")
def touch_cmd(args):
    if not args:
        print("touch: missing file name")
        return
    for path in args:
        try:
            vfs.touch(path)
        except vfs.FSError as e:
            print(f"touch: {e}")

@command("cat", "Show what's inside a file")
def cat_cmd(args):
    if not args:
        print("cat: missing file name")
        return
    for path in args:
        try:
            print(vfs.read(path), end="")
        except vfs.FSError as e:
            print(f"cat: {e}")

@command("download", "Pretend to download a file")
def download_cmd(args):
    if not args:
        print("download: missing file name")
        return
    name = args[0].rstrip("/").split("/")[-1]
    download.download(name)

@command("moxyai", "Ask MoxyAI a question")
def moxyai_cmd(args):
    if not args:
        moxyai.chat()
        return
    question = " ".join(args)
    moxyai.ask(question)

def main():

    vfs.load()
    logo.print_banner()
    prompt = paint("guest@mashell:~$ ", GREEN + BOLD) + ":" + paint("~", VIOLET) + "$ "
    while True:
        try:
            line = input(prompt)
        except (KeyboardInterrupt, EOFError):
            print()
            break
        if not line:
            continue
        name, *args = line.split()
        if name in COMMANDS:
            try:
                COMMANDS[name][0](args)
            except KeyboardInterrupt:
                print("\n^C Stopped")    
        else:
            print(paint(f"{name}: command not found", RED))

if __name__ == "__main__":
    main()