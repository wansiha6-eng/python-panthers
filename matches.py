import json
from pathlib import Path


def load_match(path):
    """Return one match file as a dict."""
    with open(path, encoding="utf-8") as f:
        return json.load(f)


path = Path("data/matches/match_01.json")

print("Terminal is folder mein hai:", Path.cwd())
print("File dhundi ja rahi hai:", path.resolve())
print("File maujood hai?", path.exists())

if path.exists():
    match = load_match(path)
    print(list(match.keys()))
    print(match["info"]["teams"])
    print(len(match["innings"]), "innings")
    