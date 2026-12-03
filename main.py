import os

LINE = "Next week your wallet gains a dust token worth eleven cents and loses forty dollars in gas claiming it."

def main():
    dest = os.environ.get("ENTRY_OUT", "/output")
    path = dest if dest.endswith("entry.txt") else os.path.join(dest, "entry.txt")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
