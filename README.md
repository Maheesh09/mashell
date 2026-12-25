# Mashell

**Mashell** is a custom terminal written in Python, made for the SLIIT Mozilla Monthly Coding Challenge (December 2026, theme: *Custom Terminal*).

It has its own pretend file system, a fake downloader with a live progress bar, a small AI helper called **MoxyAI**, and a tribute to SLIIT Mozilla's **MozKit**. It runs in the browser (no install) and in a normal terminal.

**Play it in your browser:** https://YOUR-NAME.itch.io/mashell

## Commands

| Command | What it does |
|---|---|
| `help` | Show all commands |
| `ls [folder]` | List files in a folder |
| `cd [folder]` | Move into another folder (`cd ..` goes up, `cd` goes home) |
| `pwd` | Show which folder you are in |
| `mkdir name...` | Create folders |
| `touch name...` | Create empty files |
| `cat file` | Show what's inside a file |
| `rm file` / `rm -r folder` | Delete a file or a folder |
| `download file` | Pretend to download a file with a live progress bar (Ctrl+C stops it) |
| `moxyai [question]` | Ask MoxyAI. With no question it opens a chat until you type `bye` |
| `mozkit` | Show the MozKit logo and info |
| `echo text` | Print some text |
| `date` | Show the date and time |
| `history` | Show the commands you typed |
| `whoami` | Show your user name |
| `clear` | Clear the screen |
| `exit` | Close Mashell |

Try: `download firefox.exe`, then `ls downloads`, then `cat downloads/firefox.exe`.

## Run it yourself

You need Python 3.10 or newer. No packages to install.

- **In a terminal:** `python main.py`
- **In the browser:** `python serve.py`, then open http://localhost:8000

## How it works

- `main.py` keeps every command in a dictionary called `COMMANDS`. The `@command` decorator adds a function to it, so a new command is just a new function.
- `vfs.py` is the pretend file system: folders are dictionaries inside dictionaries. It is saved to `mashell_disk.json`, so your files are still there next time.
- `download.py` and `moxyai.py` use `\r` to redraw one line again and again, which makes the progress bar and the thinking spinner move.
- `colors.py` and `logo.py` use ANSI escape codes for colours and the violet-to-cyan logo.
- **Browser version:** [Pyodide](https://pyodide.org) runs the same Python files inside the page, and [xterm.js](https://xtermjs.org) draws the terminal. Python runs in a Web Worker, and `input()` waits for your keys through a SharedArrayBuffer. `serve.py` adds the two headers the browser needs for that.

## What I learned

- How a shell works: read a line, split it into a command and arguments, look the command up, run it.
- Python decorators, and storing functions in a dictionary.
- Building a file system out of nested dictionaries, resolving paths like `..` and `.`, and saving it as JSON.
- Why `global` is needed to change a module variable from inside a function (`cd`).
- Terminal tricks: `\r`, `end=""`, `flush=True`, and ANSI colour codes.
- Catching `KeyboardInterrupt` so Ctrl+C stops one command instead of the whole program.
- Running Python in the browser with Pyodide, and why it needs a Web Worker and special server headers.
- Using Git step by step, with one commit for each feature.

## Credits

- **MozKit** by SLIIT Mozilla, which inspired this project: https://github.com/Mozilla-Campus-Club-of-SLIIT/mozkit
- [Pyodide](https://pyodide.org) (MPL-2.0) and [xterm.js](https://xtermjs.org) (MIT)

Made by Maheesha ([Maheesh09](https://github.com/Maheesh09)).
