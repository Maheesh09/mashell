
from colors import rgb, paint, BOLD, GREY, CYAN

MASHELL = [
    "███╗   ███╗ █████╗ ███████╗██╗  ██╗███████╗██╗     ██╗     ",
    "████╗ ████║██╔══██╗██╔════╝██║  ██║██╔════╝██║     ██║     ",
    "██╔████╔██║███████║███████╗███████║█████╗  ██║     ██║     ",
    "██║╚██╔╝██║██╔══██║╚════██║██╔══██║██╔══╝  ██║     ██║     ",
    "██║ ╚═╝ ██║██║  ██║███████║██║  ██║███████╗███████╗███████╗",
    "╚═╝     ╚═╝╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝╚══════╝╚══════╝╚══════╝",
]


def fade(start, end, step, steps):

    t = step / (steps - 1)
    r, g, b = (round(s + (e - s) * t) for s, e in zip(start, end))
    return rgb(r, g, b)


def print_banner():
    violet, cyan = (139, 92, 246), (34, 211, 238)
    for i, line in enumerate(MASHELL):
        print(paint(line, fade(violet, cyan, i, len(MASHELL))))
    print()
    print("Welcome to " + paint("Mashell v1.0", BOLD + CYAN) + ", a custom terminal written in Python.")
    print(paint("Type ", GREY) + paint("help", CYAN) + paint(" to see commands. Try ", GREY)
          + paint("moxyai", CYAN) + paint(" or ", GREY) + paint("download firefox.exe", CYAN) + paint(".", GREY))
    print()