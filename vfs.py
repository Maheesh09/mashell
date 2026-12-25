import json
import os

HOME = "/home/guest"   # the folder Mashell starts in
CWD = HOME
SAVE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "mashell_disk.json")

ROOT = {"type": "dir", "children": {
    "home": {"type": "dir", "children": {
        "guest": {"type": "dir", "children": {
            "documents": {"type": "dir", "children": {}},
            "downloads": {"type": "dir", "children": {}},
            "readme.txt": {"type": "file", "content": "Welcome to Mashell!\n"},
        }},
    }},
}}


class FSError(Exception):
    """Raised when something is wrong with a path (missing, already exists...)."""


def resolve(path):

    if path.startswith("/"):
        parts = []                          # absolute path: start from the top
    else:
        parts = CWD.strip("/").split("/")  # relative path
    for part in path.split("/"):
        if part in ("", "."):
            continue                        # skip "//" and "." (this folder)
        elif part == "..":
            if parts:
                parts.pop()                 # ".." = go up one folder
        else:
            parts.append(part)              # a name = go into that folder
    return "/" + "/".join(parts)


def get(path):

    node = ROOT
    for part in resolve(path).strip("/").split("/"):
        if part == "":
            continue                        # the path was just "/"
        if node["type"] != "dir" or part not in node["children"]:
            return None
        node = node["children"][part]
    return node


def parent_of(path):

    full = resolve(path)
    parent_path, name = full.rsplit("/", 1)
    parent = get(parent_path or "/")
    if parent is None or parent["type"] != "dir":
        raise FSError(f"{path}: the folder it goes in doesn't exist")
    if not name:
        raise FSError(f"{path}: can't create the top folder")
    return parent, name


def mkdir(path):

    parent, name = parent_of(path)
    if name in parent["children"]:
        raise FSError(f"{path}: already exists")
    parent["children"][name] = {"type": "dir", "children": {}}
    save()


def touch(path):

    parent, name = parent_of(path)
    if name not in parent["children"]:
        parent["children"][name] = {"type": "file", "content": ""}
        save()

def write(path, content):

    parent, name = parent_of(path)
    old = parent["children"].get(name)
    if old is not None and old["type"] == "dir":
        raise FSError(f"{path}: is a folder, not a file")
    parent["children"][name] = {"type": "file", "content": content}
    save()

def rm(path, recursive=False):

    node = get(path)
    if node is None:
        raise FSError(f"{path}: No such file or folder")
    target = resolve(path)
    for keep in (HOME, CWD):
        if target == "/" or keep == target or keep.startswith(target + "/"):
            raise FSError(f"{path}: can't delete this, Mashell needs it")
    if node["type"] == "dir" and not recursive:
        raise FSError(f"{path}: is a folder (use rm -r)")
    parent, name = parent_of(path)
    del parent["children"][name]
    save()

def cd(path):

    global CWD
    node = get(path)
    if node is None:
        raise FSError(f"{path}: No such folder")
    if node["type"] != "dir":
        raise FSError(f"{path}: is a file, not a folder")
    CWD = resolve(path)

def short(path):

    if path == HOME or path.startswith(HOME + "/"):
        return "~" + path[len(HOME):]
    return path

def read(path):

    node = get(path)
    if node is None:
        raise FSError(f"{path}: No such file")
    if node["type"] == "dir":
        raise FSError(f"{path}: is a folder, not a file")
    return node["content"]


def save():

    with open(SAVE_FILE, "w", encoding="utf-8") as f:
        json.dump(ROOT, f, indent=2)


def load():

    if os.path.exists(SAVE_FILE):
        with open(SAVE_FILE, encoding="utf-8") as f:
            saved = json.load(f)
        ROOT.clear()         
        ROOT.update(saved)   