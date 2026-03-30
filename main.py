from pathlib import Path
import sys

def init():
    repo = Path('.mygit')
    if repo.exists():
        print('A .mygit directory exists already')
    else:
        try:
            (repo / "objects").mkdir(parents=True)
            Path('.mygit/refs/heads').mkdir(parents=True)
            Path('.mygit/HEAD').write_text("ref: refs/heads/main\n")
            Path('.mygit/index').write_text("{}")
            print("directory succesfully initialised")
        except Exception as e:
            print(f"Error when initialising: {e}")


def main():
    if len(sys.argv)<2:
        print("Verwendung: python3 mygit <command>")
        return

    if sys.argv[1] == "init" :
        init()

if __name__ == "__main__":
    main()
