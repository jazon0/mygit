from pathlib import Path
import sys

def init():
    try:
        Path('.mygit/objects').mkdir(parents=True)
        Path('.mygit/refs/heads').mkdir(parents=True)
        Path('.mygit/HEAD').write_text("ref: refs/heads/main\n")
        Path('.mygit/index').write_text("{}")
        print("Projekt erfolgreich initialisiert")
    except FileExistsError:
        print("Das Projekt wurde bereits initialisiert")

def main():
    if (sys.argv[1] == "init"):
        init()

if __name__ == "__main__":
    main()
