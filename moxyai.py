
import random
import time


ANSWERS = {
    ("hello", "hi", "hey"): "Hi! I'm MoxyAI, the helper that lives inside Mashell. Ask me about commands, files or Mozilla.",
    ("ls", "list"): "Use `ls` to list the files in a folder. Try `ls downloads` to see what you downloaded.",
    ("mkdir", "folder", "folders"): "Use `mkdir name` to make a new folder. You can make several at once: `mkdir a b c`.",
    ("file", "files", "touch", "cat"): "Make a file with `touch notes.txt`, then read it with `cat notes.txt`.",
    ("download", "downloads"): "Try `download firefox.exe`. Press Ctrl+C if you get bored of waiting.",
    ("mozilla",): "The Mozilla Campus Club of SLIIT is a student-led tech community that focuses on open-source software and hands-on developer workshops",
    ("firefox", "browser"): "Firefox is Mozilla's web browser. It's fast, private, and open source.",
    ("python",): "Mashell is written in Python! Every command is a function in a dictionary called COMMANDS.",
    ("joke", "funny"): "Why do programmers prefer dark mode? Because light attracts bugs.",
    ("who", "you"): "I'm MoxyAI. Honestly, I'm a dictionary of answers with a good acting career.",
}
UNKNOWN = [
    "Hmm, I don't know that one yet. Try asking about files, download, Mozilla or a joke.",
    "My circuits are confused. Could you ask it another way?",
]


def think(seconds=1.5):

    frames = "⠋⠙⠹⠸⠼⠴⠦⠧⠇⠏"
    end = time.time() + seconds
    i = 0
    while time.time() < end:
        print(f"\r{frames[i % len(frames)]} MoxyAI is thinking...", end="", flush=True)
        time.sleep(0.08)
        i += 1
    print("\r" + " " * 30 + "\r", end="")


def type_out(text):

    print("MoxyAI: ", end="")
    for word in text.split(" "):
        print(word, end=" ", flush=True)
        time.sleep(random.uniform(0.03, 0.12))
    print()


def answer(question):

    words = question.lower().replace("?", " ").replace("!", " ").split()
    for keywords, reply in ANSWERS.items():
        for word in words:
            if word in keywords:
                return reply
    return random.choice(UNKNOWN)


def ask(question):

    think(random.uniform(1.0, 2.0))
    type_out(answer(question))


def chat():

    print("MoxyAI chat. Type 'bye' to go back to Mashell.")
    while True:
        question = input("you> ").strip()
        if question.lower() in ("bye", "exit", "quit"):
            print("MoxyAI: Bye! 👋")
            return
        if question:
            ask(question)