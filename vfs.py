HOME = "/home/guest"   # the folder Mashell starts in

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
        parts = HOME.strip("/").split("/")  # relative path: start from HOME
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


def mkdir(path):

    full = resolve(path)
    parent_path, name = full.rsplit("/", 1)
    parent = get(parent_path or "/")
    if parent is None or parent["type"] != "dir":
        raise FSError(f"{path}: the folder it goes in doesn't exist")
    if name in parent["children"]:
        raise FSError(f"{path}: already exists")
    parent["children"][name] = {"type": "dir", "children": {}}