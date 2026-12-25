"""Colours for the terminal, using ANSI escape codes."""
import os

os.system("")   # a Windows trick: this turns on colour support in old consoles

RESET = "\033[0m"
BOLD = "\033[1m"
GREY = "\033[90m"
RED = "\033[91m"
GREEN = "\033[92m"


def rgb(r, g, b):

    return f"\033[38;2;{r};{g};{b}m"


VIOLET = rgb(139, 92, 246)
CYAN = rgb(34, 211, 238)
WHITE = rgb(255, 255, 255)
ORANGE = rgb(255, 113, 57)


def paint(text, colour):

    return colour + text + RESET