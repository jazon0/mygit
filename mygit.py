from pathlib import Path
import sys
import json
import hashlib


repo = Path('.mygit')


def init():
    if repo.exists():
       print('A .mygit directory exists already')
    else:
        try:
            (repo / "objects").mkdir(parents=True)
            (repo / "refs" / "heads").mkdir(parents=True)
            (repo / "HEAD").write_text("ref: refs/heads/main\n", encoding="utf-8")
            (repo / "index").write_text("{}", encoding="utf-8")
            print("directory successfully initialized")
        except Exception as e:
            print(f"Error when initialising: {e}")

def add():
    repoRoot=findRepoRoot()
    if repoRoot is None:
        print(".mygit directory not found")
        return

    if len(sys.argv)<3:
        print ("command: python3 add <filename>")
        return

    # check if added file exists
    filename = sys.argv[2]
    target= Path(f"{filename}")
    if not target.exists():
        print(f"file {target} was not found")
        return
    else:
        print(f"file {target} was found")
    if target.is_dir():
        print("only files are supported")
        return
    else:
        try:
            fileContent = target.read_text(encoding="utf-8")
            print(f"FileContent:\n{fileContent}")
        except Exception as e:
            print(f"error when reading file: {e}")
            return
    #create and save blob
    blob = {
        "type" : "blob",
        "content" : fileContent
    }
    serialized = json.dumps(blob, sort_keys=True)
    blob_hash = hashlib.sha1(serialized.encode("utf-8")).hexdigest()
    print(serialized)
    print(blob_hash)
    objPath = repoRoot / "objects" / blob_hash
    objPath.write_text(serialized, encoding="utf-8")




def findRepoRoot():
    currentPath = Path.cwd()
    if (currentPath/".mygit").exists():
        return currentPath
    else:
        for path in currentPath.parents:
            if (path / ".mygit").exists():
                print(f"found .mygit in {path}")
                return path
    return None

def main():
    if len(sys.argv)<2:
        print("Verwendung: python3 mygit <command>")
        return

    if sys.argv[1] == "init" :
        init()
    elif sys.argv[1] == "add":
        add()

if __name__ == "__main__":
    main()

"""
[x] add-Befehl in main()

[x] Repo-Prüfung

[x] Pfad-Prüfung

[x] Datei lesen

[x] Blob serialisieren

[x] Hash berechnen

[ ] Objekt speichern

[ ] Index laden

[ ] Indexeintrag setzen

[ ] Index speichern

[ ] Erfolgsmeldung
"""
